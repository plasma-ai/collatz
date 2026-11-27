"""Test the budgeted repair: 0^N then an odd coast, N divisible by 8.

The previous few-zero returns cannot work at large J by an exact defect
budget. This tests the natural first repair with N proportional to J.
"""

from util.resonant_returns import F, evolve
import json
from util.arithmetic import OUT, need


def trial(J0, N):
    J = J0
    c = F(-1)
    w = ""
    z = "0" * N
    for f in z:
        J, c, e = evolve(J, c, 0)
        w += e
    need(c.denominator % 17 != 0, "zero-block odd prime cancellation")
    seen = set()
    status = "cap"
    post = (J, str(c))
    for _ in range(20000):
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
    r = dict(
        J0=J0,
        N=N,
        status=status,
        J=J,
        L=len(w),
        O=w.count("1"),
        post_J=post[0],
        post_pole=post[1],
    )
    if status == "return":
        r.update(W=w, Z=z)
    return r


def main():
    rows = []
    summaries = []
    for J0 in (0, 9, 16, 17, 81):
        found = []
        counts = {}
        for N in range(8, 8 * max(32, J0) + 1, 8):
            r = trial(J0, N)
            rows.append(r)
            counts[r["status"]] = counts.get(r["status"], 0) + 1
            if r["status"] == "return":
                found.append({k: r[k] for k in ("N", "J", "L", "O")})
        need(
            counts.get("cap", 0) == 0 and sum(counts.values()) == max(32, J0),
            "complete finite zero-block grid",
        )
        sm = dict(J0=J0, counts=counts, returns=found)
        print(json.dumps(sm, sort_keys=True), flush=True)
        summaries.append(sm)
    (OUT / "zero_resets.json").write_text(
        json.dumps(dict(rows=rows, summaries=summaries), indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
