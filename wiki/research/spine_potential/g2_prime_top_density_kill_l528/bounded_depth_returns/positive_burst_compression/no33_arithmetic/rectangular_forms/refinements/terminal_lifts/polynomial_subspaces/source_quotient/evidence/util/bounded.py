import json
import math

import flint
from common import require, vq
from quotient import sat_kernel

"""First test of the second prime on bounded schedules, including rational controls."""
flint.ctx.threads = 1
Q = flint.fmpq
for name in ("constant", "period2", "sturmian"):
    for n in (3, 6, 12):
        M = 4 * n
        d = 2 * n
        length = M + n + 3
        if name == "constant":
            m = [1] * length
        elif name == "period2":
            m = [1 + j % 2 for j in range(length)]
        else:
            floors = [(math.isqrt(5 * j * j) - j) // 2 for j in range(length + 1)]
            m = [1 + floors[j + 1] - floors[j] for j in range(length)]
        aa = [0]
        bb = [0]
        f = [Q(1)]
        for x in m:
            aa.append(aa[-1] + 3 * x + 4)
            bb.append(bb[-1] + 2 * x + 3)
            f.append(Q(2 ** aa[-1], 3 ** bb[-1]))
        rows = []
        for i in range(M + 1, M + n + 1):
            vals = [f[i - k] for k in range(d + 1)]
            den = math.lcm(*(int(x.q) for x in vals))
            row = [int(x * den) for x in vals]
            g = math.gcd(*row)
            rows.append([x // g for x in row])
        K = sat_kernel(rows)
        pref = []
        s = Q(0)
        for x in f:
            s += x
            pref.append(s)
        records = []
        E = bb[M]
        V = aa[M - n + 1]
        for r in K:
            A = sum((r[k] * pref[M - k] for k in range(d + 1)), Q(0))
            B = sum(r)
            if not A and (not B):
                continue
            R = max((abs(x) for x in r))
            height_bound = 3 * (d + 1) * R * 3**E
            rec = dict(
                v3ratio=vq(A, 3) - vq(Q(B), 3) if A and B else None,
                A_zero=not A,
                B_zero=not B,
                guard_margin_upper=V - height_bound.bit_length() + 1,
            )
            records.append(rec)
        if name == "constant":
            require(
                records and all((rec["v3ratio"] == 5 for rec in records)),
                "records and all((rec['v3ratio'] == 5 for rec in records))",
            )
        if name == "period2":
            require(
                records and all(rec["v3ratio"] == 7 for rec in records),
                "period-two rational head",
            )
        if name == "sturmian":
            require(
                records
                and all(
                    rec["v3ratio"] < 0 and rec["guard_margin_upper"] < 0
                    for rec in records
                ),
                "bounded aperiodic price remains negative",
            )
        print(
            json.dumps(dict(name=name, n=n, rank=len(K), E=E, V=V, records=records)),
            flush=True,
        )
