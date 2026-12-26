"""Experimental, advisory Lean diagnostics over JSON lines for trusted scratch edits."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time


def send(stream, packet):
    raw = json.dumps(packet).encode()
    stream.write(b"Content-Length: %d\r\n\r\n" % len(raw) + raw)
    stream.flush()


def receive(stream):
    size = None
    while True:
        line = stream.readline(4096)
        if not line:
            raise EOFError("Lean server disconnected")
        if not line.strip():
            break
        if line.lower().startswith(b"content-length:"):
            size = int(line.split(b":", 1)[1])
    if size is None or not 0 < size <= 64000000:
        raise ValueError("invalid LSP frame")
    return json.loads(stream.read(size))


def run(root, file, edits, cmd=("lake", "env", "lean", "--server")):
    uri = file.resolve().as_uri()
    start = time.monotonic()
    proc = subprocess.Popen(cmd, cwd=root, stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def notify(method, params, **extra):
        send(proc.stdin, dict(jsonrpc="2.0", method=method, params=params, **extra))

    def request(method, params, seq):
        notify(method, params, id=seq)
        diagnostics = None
        while True:
            msg = receive(proc.stdout)
            if "method" in msg and "id" in msg:
                # The worker does not advertise any optional client services.
                send(proc.stdin, dict(jsonrpc="2.0", id=msg["id"],
                                      error=dict(code=-32601, message="Unsupported request")))
            elif msg.get("method") == "textDocument/publishDiagnostics":
                p = msg["params"]
                if p.get("uri") == uri and p.get("version") == seq:
                    if diagnostics is None or not p.get("isIncremental"):
                        diagnostics = []
                    diagnostics.extend(p["diagnostics"])
            elif msg.get("id") == seq:
                if "error" in msg:
                    raise RuntimeError(msg["error"])
                return diagnostics

    try:
        request("initialize", dict(processId=None, rootUri=root.resolve().as_uri(),
                capabilities={"textDocument": {"publishDiagnostics": {"versionSupport": True}}}), 0)
        notify("initialized", {})
        startup = time.monotonic() - start
        for seq, text in enumerate(edits, 1):
            if not isinstance(text, str):
                raise ValueError("supply one JSON string per revision")
            begin = time.monotonic()
            doc = dict(uri=uri, version=seq)
            if seq == 1:
                notify("textDocument/didOpen", dict(textDocument=dict(doc, languageId="lean4", text=text)))
            else:
                notify("textDocument/didChange", dict(textDocument=doc, contentChanges=[dict(text=text)]))
            messages = request("textDocument/waitForDiagnostics", doc, seq)
            yield dict(version=seq, diagnostics=messages, advisory=True,
                       startup_ms=round(1000 * startup, 2) if seq == 1 else 0,
                       edit_ms=round(1000 * (time.monotonic() - begin), 2))
        request("shutdown", None, -1)
        notify("exit", None)
        proc.wait(timeout=5)
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()
        proc.stdin.close()
        proc.stdout.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    parser.add_argument("scratch", type=Path)
    args = parser.parse_args()
    for result in run(args.project.resolve(), args.scratch.resolve(), (json.loads(x) for x in sys.stdin)):
        print(json.dumps(result), flush=True)
