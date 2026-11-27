"""Test three-zero pole returns after exact odd-prime cancellation.

Only R,S satisfying the exact mod-17 endpoint equation are followed.
No output choices after the third zero: coast until -1, crossing, or a
repeated integer pole. Finite caps remain explicit.
"""

from util.resonant_returns import F, evolve
import json
from util.arithmetic import OUT, need


def trial(J0, R, S):
    z = "0" + "1" * R + "0" + "1" * S + "0"
    w = ""
    J = J0
    c = F(-1)
    for f in z:
        J, c, e = evolve(J, c, int(f))
        w += e
    need(c.denominator % 17 != 0, "three-zero 17 cancellation")
    post = str(c)
    seen = set()
    status = "cap"
    for _ in range(5000):
        if c == -1:
            status = "return"
            break
        if c > -1:
            status = "cross"
            break
        if c in seen:
            status = "cycle"
            break
        seen.add(c)
        J, c, e = evolve(J, c, 1)
        w += e
        z += "1"
    out = dict(J0=J0, R=R, S=S, status=status, J=J, L=len(w), O=w.count("1"), post=post)
    if status == "return":
        out.update(W=w, Z=z)
    return out


def main():
    rows = []
    summaries = []
    for J0 in (0, 9, 16, 17):
        counts = {}
        ret = []
        for R in range(97):
            A = (pow(3, R, 17) + 2 * pow(2, R, 17)) % 17
            if not A:
                continue
            choices = [
                S
                for S in range(16)
                if (pow(3, S, 17) * A + pow(2, R + S + 2, 17)) % 17 == 0
            ]
            need(len(choices) == 1, "unique allowed second gap mod 16")
            for S in range(choices[0], 97, 16):
                r = trial(J0, R, S)
                counts[r["status"]] = counts.get(r["status"], 0) + 1
                if r["status"] == "return":
                    ret.append(r)
                    rows.append(r)
        need(
            counts.get("cap", 0) == 0 and sum(counts.values()) == 552,
            "complete finite three-zero grid",
        )
        summary = dict(
            J0=J0,
            counts=counts,
            targets=sorted({r["J"] for r in ret}),
            promising=[
                {k: r[k] for k in ("J", "R", "S", "L", "O")} for r in ret if r["J"] > J0
            ],
        )
        print(json.dumps(summary, sort_keys=True), flush=True)
        summaries.append(summary)
    (OUT / "three_zero_returns.json").write_text(
        json.dumps(dict(rows=rows, summaries=summaries), indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
