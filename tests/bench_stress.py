"""Simultaneous independent clients on one loopback desk. No live endpoint option."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from http.server import ThreadingHTTPServer
import json
import math
import statistics
import threading
import time
from test_wiki_workflow import Sandbox, Handler, READS, NEXT, DATA, ID


class Shared(ThreadingHTTPServer):
    request_queue_size = 128
    def __init__(self, capped):
        super().__init__(("127.0.0.1", 0), Meter)
        self.guard = threading.Lock()
        self.capped = capped
        self.delay = .075
        self.log, self.overrides = [], {}
        self.active = self.peak = self.rejected = 0


class Meter(Handler):
    def do_GET(self):
        desk = self.server
        with desk.guard:
            desk.active += 1
            desk.peak = max(desk.active, desk.peak)
            refuse = desk.capped and self.path in READS.values() and desk.active > 6
            if refuse:
                desk.rejected += 1
        try:
            if refuse:
                self.send_response(429)
                self.send_header("Retry-After", "90")
                self.end_headers()
            else:
                super().do_GET()
        finally:
            with desk.guard:
                desk.active -= 1


def trial(clients, capped, concurrency=5, batch=None):
    with ExitStack() as cleanup:
        desk = Shared(capped)
        cleanup.callback(desk.server_close)
        threading.Thread(target=desk.serve_forever, args=(.02,), daemon=True).start()
        cleanup.callback(desk.shutdown)
        start = threading.Barrier(clients)
        gate = threading.Semaphore(batch or clients)
        workers = []
        for _ in range(clients):
            s = Sandbox()
            cleanup.callback(s.close)
            s.env.update(OMA_SITE="http://127.0.0.1:%s" % desk.server_port,
                         OMA_WIKI="http://127.0.0.1:%s" % desk.server_port)
            s.env["OMA_CONTEXT_WORKERS"] = str(concurrency)
            workers.append(s)

        def run(s):
            start.wait(timeout=20)
            t = time.perf_counter()
            with gate:
                result = s.start()
            elapsed = time.perf_counter() - t
            assert (s.root / ".oma/leases" / ID).is_file()
            if result["complete"]:
                assert result["data"] == DATA
            else:
                assert result["errors"] and all("429" in msg for msg in result["errors"].values())
                for key in result["errors"]:
                    expiry = next((s.root / ".oma/wiki").glob("*/" + key + ".retry"))
                    assert 0 < float(expiry.read_text()) - time.time() <= 91
            return elapsed * 1000, result["complete"], len(result["errors"])

        with ThreadPoolExecutor(clients) as pool:
            rows = list(pool.map(run, workers))
        assert desk.rejected == sum(x[2] for x in rows)
        assert len(desk.log) + desk.rejected == clients * 5
        assert sum(r[0] == NEXT for r in desk.log) == clients
        return rows, desk.peak, desk.rejected


if __name__ == "__main__":
    for clients in (1, 4, 8, 16):
        for capped in (False, True):
            rows, peaks, errors = [], [], 0
            for _ in range(3):
                block, peak, failures = trial(clients, capped)
                rows.extend(block)
                peaks.append(peak)
                errors += failures
            times = sorted(x[0] for x in rows)
            print(json.dumps(dict(clients=clients, capped=capped, trials=len(rows),
                complete=sum(x[1] for x in rows), throttled=errors, peak=max(peaks),
                p50=round(statistics.median(times)), p95=round(times[math.ceil(.95*len(rows))-1]),
                p99=round(times[math.ceil(.99*len(rows))-1]))), flush=True)
