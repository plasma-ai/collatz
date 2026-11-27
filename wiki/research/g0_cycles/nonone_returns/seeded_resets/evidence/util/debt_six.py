"""All-parameter one-stage certificate at debt six, for u >= 26.

At inverse depth t and right division sum B the integer family is
M_t=(2^B Q 3^(u-t)+C)/17. Enumerate every grammar branch using C modulo
three. This is independent of Q while t<u. The positive lower bound at
Q=1,u=26 proves negativity of the carry on every branch for all Q>=1.
The main R2 boundary at depth four is a declared continuing boundary.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from outputs import output_path

GO = {(0, 1): 1, (0, 2): 3, (1, 1): 2, (1, 2): 3, (2, 2): 3, (3, 2): 0}
BACK = {}
for (p, a), q in GO.items():
    BACK.setdefault((q, a), []).append(p)


def run():
    root = (6, -4599, 0, 0, 0, 0)
    queue = [root]
    rows = []
    seen = set()
    while queue:
        s = queue.pop()
        if not s not in seen:
            raise AssertionError(("unexpected repeated affine state", s))
        seen.add(s)
        d, C, p, q, t, B = s
        if not t <= 25:
            raise AssertionError("t <= 25")
        lower = 2**B * 3 ** (26 - t) + C
        if not lower > 0:
            raise AssertionError("lower > 0")
        if not C % 2 == 1:
            raise AssertionError("C % 2 == 1")
        stop = (d, C, p, q, t, B) == (6, -4599, 0, 0, 4, 6)
        children = []
        rejected = []
        if not stop:
            for a in (1, 2):
                for b in (1, 2):
                    for pp in BACK.get((p, a), []):
                        for qq in BACK.get((q, b), []):
                            dd = d - a + b
                            if not dd >= 3:
                                raise AssertionError("dd >= 3")
                            num = 2**b * C - 17 * (2**dd - 1)
                            if num % 3:
                                rejected.append((a, b, pp, qq, num % 3))
                                continue
                            child = (dd, num // 3, pp, qq, t + 1, B + b)
                            children.append((child, a, b))
                            queue.append(child)
        rows.append(
            {
                "state": s,
                "positive_numerator_lower_bound": lower,
                "continuing_boundary": stop,
                "children": children,
                "nonintegral_candidates": rejected,
            }
        )
    if not len(rows) == 125:
        raise AssertionError("len(rows) == 125")
    if not sum(r["continuing_boundary"] for r in rows) == 1:
        raise AssertionError("sum((r['continuing_boundary'] for r in rows)) == 1")
    if not max(r["state"][4] for r in rows) == 25:
        raise AssertionError("max((r['state'][4] for r in rows)) == 25")
    if not min(r["state"][0] for r in rows) == 6:
        raise AssertionError("min((r['state'][0] for r in rows)) == 6")
    if not max(r["state"][0] for r in rows) == 10:
        raise AssertionError("max((r['state'][0] for r in rows)) == 10")
    report = {
        "precision": 26,
        "states": 125,
        "max_depth": 25,
        "min_positive_numerator": min(
            r["positive_numerator_lower_bound"] for r in rows
        ),
        "rows": rows,
    }
    output_path("debt_six.json").write_text(json.dumps(report, indent=2) + "\n")
    print({k: v for k, v in report.items() if k != "rows"})


if __name__ == "__main__":
    run()
