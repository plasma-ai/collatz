"""Actual missed windows, signed rank charges, and shallow meeting witnesses."""

from . import quotient as qs
from .common import need


def native(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2


def v3(x):
    need("windows.py: x", x)
    r = 0
    while x % 3 == 0:
        x //= 3
        r += 1
    return r


def center_landing(a, r):
    t = 0
    o = 0
    while r:
        need("windows.py: a % 3", a % 3)
        if a % 2:
            a = (a + 3 ** (r - 1)) // 2
            r -= 1
            o += 1
        else:
            a //= 2
        t += 1
    return (a, t, o)


def actual_checks(fixtures):
    out = []
    for fixture in fixtures:
        j = fixture["j"]
        A = 121033243190 + 125524238436 * j
        N = 181549864782 + 188286357654 * j
        H = 256
        x = (pow(3, A, 2**H) - 10) % 2**H
        z = (pow(3, A + 13, 2**H) - 1) % 2**H
        o = b = 0
        C = -10
        D = -1
        rows = []
        for t in range(122):
            need("windows.py: x", x)
            q = qs.v2(x)
            need("windows.py: q < H - t", q < H - t)
            rr = v3(C + 2 ** (t + q))
            need("windows.py: rr < A + o", rr < A + o)
            need("windows.py: 3 ** 12 > 2 ** 19", 3**12 > 2**19)
            need("windows.py: A > 24 * (t - o + q) + 36", A > 24 * (t - o + q) + 36)
            need(
                "rank residual is greater than minus one binary logarithm",
                A + o > abs(C + 2 ** (t + q)).bit_length() + 2,
            )
            need(
                "canonical rank exceeds the unchanged original by exact exponents",
                19 * (A + o - rr) > 12 * (N + t + q - rr + 1),
            )
            e = 13 + b - o
            U = 3 ** max(-e, 0)
            V = 3 ** max(e, 0)
            gnum = U * (D + 2**t) - V * (C + 2**t)
            need("windows.py: gnum % 2 ** t == 0", gnum % 2**t == 0)
            rows.append(dict(t=t, o=o, C=C, b=b, D=D, q=q, r=rr, e=e, g=gnum // 2**t))
            if t == 121:
                break
            xb = x % 2
            zb = z % 2
            if xb:
                o += 1
                C = 3 * C + 2**t
            if zb:
                b += 1
                D = 3 * D + 2**t
            x = native(x) % 2 ** (H - t - 1)
            z = native(z) % 2 ** (H - t - 1)
        expected = {
            63: (1, 0),
            64: (1, 0),
            113: (-1, 0),
            119: (1, 0),
            120: (1, -1),
            121: (0, 0),
        }
        for t, pair in expected.items():
            need(
                "windows.py: (rows[t]['e'], rows[t]['g']) == pair",
                (rows[t]["e"], rows[t]["g"]) == pair,
            )
        need(
            "windows.py: rows[113]['q'] == 1 and rows[114]['q'] == 0",
            rows[113]["q"] == 1 and rows[114]["q"] == 0,
        )
        row = rows[113]
        rr = row["o"] - 13
        L, ell, _ = center_landing(-row["C"] - 3**rr, rr)
        need("windows.py: (L, ell) == (0, 115)", (L, ell) == (0, 115))
        need(
            "windows.py: (rows[121]['o'], rows[121]['b']) == (69, 56)",
            (rows[121]["o"], rows[121]["b"]) == (69, 56),
        )
        need(
            "windows.py: rows[121]['C'] == rows[121]['D'] == 1648691966868149746225273614651054085",
            rows[121]["C"] == rows[121]["D"] == 1648691966868149746225273614651054085,
        )
        need("windows.py: A + 13 < N - 1", A + 13 < N - 1)
        charges = []
        for lo, hi in ((64, 120), (120, 121), (64, 121)):
            a, c = (rows[lo], rows[hi])
            l3 = c["o"] - a["o"] - c["r"] + a["r"]
            l2 = c["r"] - a["r"] - (hi + c["q"] - lo - a["q"])
            charges.append(
                dict(
                    lo=lo,
                    hi=hi,
                    log3_coefficient=l3,
                    integer_term=l2,
                    start_residual_numerator=a["C"] + 2 ** (lo + a["q"]),
                    start_residual_power=A + a["o"],
                    end_residual_numerator=c["C"] + 2 ** (hi + c["q"]),
                    end_residual_power=A + c["o"],
                )
            )
        out.append(
            dict(
                P=fixture["peak"],
                j=j,
                A=A,
                N=N,
                source_clock=N + 157,
                head_clock=A + 134,
                checkpoints=[rows[t] for t in (63, 64, 67, 113, 114, 119, 120, 121)],
                charges=charges,
                max_resolved_even=max((t["t"] - t["o"] + t["q"] for t in rows)),
                price="2^(A+13) < 2^(N-1) < R",
            )
        )
    return out


def shallow_meeting_family():
    out = []
    for q in (4, 16, 64, 128):
        mod = 2 ** (q + 1)
        k0 = (2**q - 411) * pow(729, -1, mod) % mod
        k = next(
            (k0 + b * mod for b in range(3) if (287 + 512 * (k0 + b * mod)) % 3 != 2)
        )
        n = 287 + 512 * k
        m = 273 + 486 * k
        need(
            "windows.py: n % 2 and n % 3 != 2 and m % 2 and (m % 3 == 0) and (0 < m < n)",
            n % 2 and n % 3 != 2 and m % 2 and (m % 3 == 0) and (0 < m < n),
        )
        need("windows.py: qs.v2(n + 1) == 5", qs.v2(n + 1) == 5)
        x = n
        bits = []
        for _ in range(9):
            bits.append(x % 2)
            x = native(x)
            need("windows.py: x > n", x > n)
        need(
            "windows.py: ''.join(map(str, bits)) == '111110100'",
            "".join(map(str, bits)) == "111110100",
        )
        need(
            "windows.py: x == 410 + 729 * k == native(m)",
            x == 410 + 729 * k == native(m),
        )
        need("windows.py: qs.v2(x + 1) == q", qs.v2(x + 1) == q)
        for _ in range(q):
            need("windows.py: x % 2", x % 2)
            x = native(x)
            need("windows.py: x > n", x > n)
        out.append(
            dict(
                q=q,
                k=k,
                n=n,
                m=m,
                source_clock=9,
                donor_clock=1,
                first_odd_run=5,
                no_own_descent_through=9 + q,
            )
        )
    n = 381727
    m = 362343
    x = n
    for _ in range(9):
        x = native(x)
    need("windows.py: x == native(m) == 543515", x == native(m) == 543515)
    x = n
    t = 0
    while x >= n:
        x = native(x)
        t += 1
    need("windows.py: t == 173 and x == 323434", t == 173 and x == 323434)
    return dict(
        parametric=out,
        record=dict(
            n=n, m=m, meeting=543515, source_clock=9, donor_clock=1, own_descent_clock=t
        ),
    )
