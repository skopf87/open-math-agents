from test_wiki_workflow import Sandbox, ID, DATA
import json
import statistics
import time

path = "/api/desk/taken?ids=" + ID + "&by=tester"
reply = {"taken": {}}
s = Sandbox()
try:
    s.env["OMA_PREFLIGHT"] = "1"
    for response, status in [((503, {}), "unknown"), ((200, {}), "unknown"),
                             ((200, {"taken": {ID: {"why": "pr", "pr": 42}}}), "match"),
                             ((200, reply), "no_reported_match")]:
        s.server.overrides[path] = response
        packet = s.start() if not s.server.log else json.loads(s.oma("research-context", ID))
        assert packet["preflight"]["status"] == status and packet["data"] == DATA
    requests = [r for r in s.server.log if r[0] == path]
    assert len(requests) == 4 and all("X-Attempt" not in r[3] for r in requests)
finally:
    s.close()

for delay in (0, 0.15):
    samples = [[], []]
    for i in range(6):
        for j in (i % 2, 1 - i % 2):
            s = Sandbox()
            try:
                s.server.overrides[path] = (200, reply)
                s.server.delay = delay
                s.env["OMA_PREFLIGHT"] = str(j)
                start = time.perf_counter()
                packet = s.start()
                if not j:
                    assert json.loads(s.run("curl", "-fsS", s.url + path)) == reply
                    assert not s.run("git", "ls-files", "--", "proofs/" + ID + ".lean")
                else:
                    assert packet["preflight"] == dict(status="no_reported_match", evidence=None, tracked_locally=False)
                samples[j].append(1000 * (time.perf_counter() - start))
                assert packet["data"] == DATA and len(s.server.log) == 6
            finally:
                s.close()
    print(delay, [round(statistics.median(row), 1) for row in samples])
