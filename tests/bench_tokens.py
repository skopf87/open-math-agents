"""Count ordinary content tokens. Optional comparison against installed tiktoken."""
import json
import subprocess
import sys
from pathlib import Path
from replay_public import packets, compact, encode, expand

rows = list(packets(json.loads(Path(sys.argv[1]).read_bytes())))
for n in (1, 2, 5, 20):
    rows.append(("synthetic-" + str(n), n, {"data": ["∀ n : Nat, example repeated lemma " * 12] * n}))
texts = []
for key, n, packet in rows:
    reduced = compact(packet)
    assert expand(reduced) == packet
    texts.append([json.dumps(packet, separators=(",", ":")), encode(packet), encode(reduced)])
result = subprocess.check_output(["node", str(Path(__file__).with_name("o200k_count.mjs")), sys.argv[2]],
                                 input=json.dumps(texts).encode())
counts = json.loads(result)
if "--check-tiktoken" in sys.argv:
    import tiktoken
    codec = tiktoken.get_encoding("o200k_base")
    assert [[len(codec.encode_ordinary(x)) for x in group] for group in texts] == counts
for (key, _, _), row in zip(rows, counts):
    print(key, *row)
