"""Test native continuation from the whole strong subcone, not only seeds."""

import json
from collections import deque
from outputs import output_path
from paid_common import step


def run(maxd=17, cap=3000000):
    # Global exact caching: an exhausted component is safe. Local frontier
    # records predecessors so a counterexample has one actual native path.
    done = set()
    cases = []
    count = 0
    for e in range(7, maxd + 1):
        local_n = 0
        for M in range(1, 1 << e, 2):
            for p in range(4):
                for q in range(4):
                    root = (e, -M, p, q)
                    count += 1
                    if root in done:
                        continue
                    seen = {root: None}
                    queue = deque([root])
                    bad = None
                    while queue:
                        s = queue.popleft()
                        local_n += 1
                        if s[0] <= 0 or -s[1] >= (1 << (2 * s[0])):
                            bad = s
                            break
                        for a, b, z in step(s):
                            if z in seen or z in done:
                                continue
                            seen[z] = (s, a, b)
                            queue.append(z)
                            if len(seen) + len(done) > cap:
                                raise RuntimeError(
                                    ("state cap", e, M, p, q, len(seen), len(done))
                                )
                    if bad is not None:
                        path = []
                        z = bad
                        while seen[z] is not None:
                            prev, a, b = seen[z]
                            path.append((a, b, z))
                            z = prev
                        path.reverse()
                        return {
                            "closed_through": cases,
                            "tested_roots": count,
                            "root": root,
                            "path": path,
                            "bad": bad,
                            "unique_states": len(done),
                        }
                    done.update(seen)
        cases.append(
            {
                "e": e,
                "roots": 8 * (1 << e),
                "new_states": local_n,
                "cumulative_states": len(done),
            }
        )
        print(cases[-1], flush=True)
    return {"closed_through": cases, "tested_roots": count, "unique_states": len(done)}


if __name__ == "__main__":
    r = run()
    if "bad" in r or r["tested_roots"] != 2096128 or r["unique_states"] != 2894195:
        raise RuntimeError(("declared complete large-entry domain", r))
    output_path("large_entry.json").write_text(json.dumps(r, indent=2) + "\n")
    print("result", {k: v for k, v in r.items() if k != "closed_through"}, flush=True)
