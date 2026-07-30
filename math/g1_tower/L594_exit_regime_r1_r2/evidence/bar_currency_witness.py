"""Evidence: Witnesses that the rank-1 door's per-window cost currency
(even steps E plus mantissa-bank increment, absolute value included) admits NO
lower law phi(Q) with phi -> infinity.

Construction (single-anchor pd hop, gap 1, near-critical landing depth):
fix d, put d' = ceil(d*log2 3) and demand the parity word
    d odd steps, 1 even step, d' odd steps ...
Realizing it means solving   3^d * m = 2^(d'+1) * m' - 1   with m, m' odd,
i.e.  m = the least positive odd solution of  3^d m + 1 = 0 (mod 2^(d'+1))
with v2(3^d m + 1) exactly d'+1.  The seed is x = 2^d m - 1 (so the source
anchor is time 0 and its score 3d is the largest available).

Then, on the real orbit:
    Q_0 = clearance at the source anchor (L577(B) closed form, computed from
          the orbit, not from the construction)
    E   = even steps in the window = g = 1
    beta = log2(m_1) - log2(m_0), reported as an exact rational bracket
so the per-window cost E + |beta| stays below 3 while Q_0 grows linearly in d.

Everything that decides a verdict is an exact integer comparison; the only
floats are the printed decimal renderings of log ratios, and each is bracketed
by an exact integer inequality printed beside it.
"""

from fractions import Fraction


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def ceil_log2_3_times(d):
    """ceil(d * log2 3), by exact integer comparison 3^d vs 2^k."""
    k = 0
    p3 = 3 ** d
    while 2 ** k < p3:
        k += 1
    return k


def orbit(seed, cap=2_000_000):
    xs = [seed]
    x = seed
    while x != 1:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
        if len(xs) > cap:
            raise RuntimeError("cap")
    return xs


def anchors(xs):
    a = [v2(x + 1) for x in xs]
    rows = []
    for t in range(len(xs)):
        if a[t] >= 1 and (t == 0 or a[t - 1] == 0):
            d = a[t]
            rows.append({"rho": t, "d": d, "e": t + d, "m": (xs[t] + 1) >> d,
                         "B": 3 * d - 2 * t})
    suf, run = [0] * len(xs), -10 ** 30
    B = [3 * a[t] - 2 * t for t in range(len(xs))]
    for t in range(len(xs) - 1, -1, -1):
        run = max(run, B[t])
        suf[t] = run
    for r in rows:
        r["pd"] = B[r["rho"]] == suf[r["rho"]]
    for i, r in enumerate(rows):
        best = None
        for j in range(i + 1, len(rows)):
            val = 3 * rows[j]["d"] - 2 * (rows[j]["rho"] - r["e"])
            best = val if best is None else max(best, val)
        r["Q"] = max(0, best if best is not None else 0)
    return rows


def build(d):
    """Least odd m with v2(3^d m + 1) == d'+1 for d' = ceil(d log2 3)."""
    dp = ceil_log2_3_times(d)
    mod = 2 ** (dp + 1)
    inv = pow(3 ** d % mod, -1, mod)
    m = (-inv) % mod                       # 3^d m == -1 (mod 2^(dp+1))
    if m % 2 == 0:
        m += mod                           # keep m odd (m is odd already: 3^d m odd)
    while v2(3 ** d * m + 1) != dp + 1:
        m += mod
    return m, dp


def log2_bracket(num, den, denom=64):
    """Exact bracket [k/denom, (k+1)/denom] for log2(num/den), num >= den >= 1.

    Integer-only: k is the largest integer with 2^k <= (num/den)^denom, found by
    comparing (num)^denom against 2^k * den^denom.
    """
    lhs = num ** denom
    rhs = den ** denom
    k = 0
    while rhs * 2 ** (k + 1) <= lhs:
        k += 1
    assert rhs * 2 ** k <= lhs < rhs * 2 ** (k + 1)
    return Fraction(k, denom), Fraction(k + 1, denom)


def main():
    print("d, d'=ceil(d*log2 3), Q_0 (from the orbit), E, |beta| bracket, "
          "cost = E+|beta|, pd flags")
    for d in (6, 10, 20, 40, 80):
        m, dp = build(d)
        seed = 2 ** d * m - 1
        xs = orbit(seed)
        rows = anchors(xs)
        s, t = rows[0], rows[1]
        g = t["rho"] - s["e"]
        assert s["d"] == d and t["d"] == dp and g == 1, (s["d"], t["d"], g)
        assert t["m"] * 2 ** (dp + g) == 3 ** d * s["m"] + (2 ** g - 1)
        lo, hi = log2_bracket(s["m"], t["m"])      # = -beta, positive here
        cost_lo, cost_hi = g + lo, g + hi
        print(f"d={d:3d} d'={dp:3d} Q_0={s['Q']:5d} E={g} "
              f"|beta| in [{float(lo):.4f}, {float(hi):.4f}] "
              f"cost in [{float(cost_lo):.4f}, {float(cost_hi):.4f}] "
              f"pd(src)={s['pd']} pd(dst)={t['pd']} "
              f"reach1={len(xs)-1} seed_bits={seed.bit_length()}")
        # exact integer certificate that cost < 3:  m_0 < 4 * m_1  =>  |beta| < 2
        print(f"      exact: m_0 < 4*m_1 is {s['m'] < 4 * t['m']}  "
              f"(so |beta| < 2 and cost < 3);  Q_0 = {s['Q']} "
              f"= 3d'-2g = {3 * dp - 2 * g}")


main()
