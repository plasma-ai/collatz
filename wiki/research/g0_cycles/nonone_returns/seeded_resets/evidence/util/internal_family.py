"""All-parameter right-word obstruction, independent of later left choices.

Proof inputs: after source 11, any surviving left path starts 22, so
X_entry=161+288k, k>=0. At the right phase T,
17Y_entry+103=2**d*(1359+2448k), whose odd factor is -1 mod16.
Pure right R2 motion and its terminal short block depend only on these
four binary digits. Later left choices cannot change this right input.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from outputs import output_path


def v2(n):
    if not n:
        raise RuntimeError("zero valuation input")
    return (n & -n).bit_length() - 1


def req(test, message):
    if not test:
        raise RuntimeError(message)


def verify(r, k):
    d = 12 + 8 * r
    L = (2**d - 101) // 17
    X = 71 + 128 * k
    Y = 2**d * X + L
    req(X > 0 and Y > 0 and (L > 0), "positive seed lift")
    for a, b in [(1, 1), (1, 2)]:
        req(v2(3 * X + 1) == a and v2(3 * Y + 1) == b, "two native seed rows")
        X, Y = ((3 * X + 1) // 2**a, (3 * Y + 1) // 2**b)
    req(X == 161 + 288 * k and X % 32 == 1, "forced next left 22 cylinder")
    W = 1359 + 2448 * k
    req(17 * Y + 103 == 2**d * W and W % 16 == 15, "four frozen right digits")
    q = 3
    right = []
    pure = (1, 1, 2, 2)
    nxt = (1, 2, 3, 0)
    if d % 6 == 0:
        t = 4 * (d // 6) - 1
        final_phase = 2
    elif d % 6 == 2:
        t = 4 * ((d - 2) // 6)
        final_phase = 3
    else:
        t = 4 * ((d - 4) // 6) + 2
        final_phase = 1
    for _ in range(t):
        b = pure[q]
        req(v2(3 * Y + 1) == b, "native pure right row")
        Y = (3 * Y + 1) // 2**b
        right.append(b)
        q = nxt[q]
    req(q == final_phase, "terminal pure phase")
    if d % 6 in (0, 2):
        req(v2(3 * Y + 1) >= 3, "forbidden right valuation at forced two")
    else:
        req(v2(3 * Y + 1) == 2, "forced right R1 short block")
        Y = (3 * Y + 1) // 4
        right.append(2)
        q = 3
        req((17 * Y + 103) % 8 == 2 and v2(3 * Y + 1) == 1, "right T refuses next one")
    req(2 + len(right) <= d, "short complete path")
    aa = bb = 0
    for i, b in enumerate(right):
        aa += (2, 2, 1, 1)[i % 4]
        bb += b
        req(aa - bb >= 0, "all left alternatives keep debt >= d-1")
    return {
        "r": r,
        "d": d,
        "k": k,
        "tail_rows": len(right),
        "right_tail": "".join(map(str, right)),
        "terminal_phase": q,
        "terminal_actual_exponent": v2(3 * Y + 1),
        "entry_odd_factor": W,
    }


def main():
    rows = [verify(r, k) for r in range(121) for k in (0, 1, 2, 3, 8, 17, 1001)]
    result = {
        "cases": len(rows),
        "max_d": max(row["d"] for row in rows),
        "examples": rows[:21],
    }
    output_path("internal_family.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
