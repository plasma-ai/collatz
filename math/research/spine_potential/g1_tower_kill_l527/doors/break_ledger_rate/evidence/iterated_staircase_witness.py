"""Evidence: The ITERATED near-critical staircase: closes the accumulated
reading of the rank-1 door's cost currency as well as the per-window one.

Construction: prescribe the parity word

    d_0 odd, 1 even, d_1 odd, 1 even, ..., d_{L-1} odd, 1 even, d_L odd

with the near-critical recurrence d_{i+1} = ceil(d_i * log2 3) (exact: least k
with 3^{d_i} <= 2^k).  Realize the word by the classical parity-vector lifting
(a length-n word pins x_0 mod 2^n), then run the actual orbit and measure, for
every scheduled window:

    E_i      = even steps in the window            (= 1 by construction)
    beta_i   = log2 m_{i+1} - log2 m_i             (bracketed by exact integers)
    Q_i      = the clearance, from L577(B)'s closed anchor form on the orbit
    pd flags = global suffix-maximum test on the orbit run to 1

The point: per-window cost E_i + |beta_i| stays O(1) -- certified by the exact
integer inequalities m_{i+1} < m_i < 4 m_{i+1} -- while Q_i grows geometrically,
so the ACCUMULATED cost over L windows is O(L) against an accumulated demand
exponential in L.  Hence no per-window law and no stretch-rate law in the
(E, |bank increment|) currency can hold.

Exact integers decide every verdict.
"""

import sys


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def ceil_dlog2_3(d):
    k, p3 = 0, 3 ** d
    while 2 ** k < p3:
        k += 1
    return k


def solve_word(word):
    """Least positive x with the prescribed parity word (True = odd step).

    Classical parity-vector lifting: x mod 2^j determines the first j parities,
    so choose the bits of x from the bottom up.
    """
    r, n = 0, len(word)
    for j in range(n):
        for bit in (0, 1):
            cand = r + bit * 2 ** j
            x, ok = cand, True
            for t in range(j + 1):
                if (x % 2 == 1) != word[t]:
                    ok = False
                    break
                x = T(x)
            if ok:
                r = cand
                break
        else:
            raise RuntimeError(f"no lift at bit {j}")
    r += 2 ** n if r == 0 else 0
    return r, n


def orbit(seed, cap=4_000_000):
    xs, x = [seed], seed
    while x != 1:
        x = T(x)
        xs.append(x)
        if len(xs) > cap:
            raise RuntimeError("cap")
    return xs


def anchor_rows(xs):
    a = [v2(x + 1) for x in xs]
    B = [3 * a[t] - 2 * t for t in range(len(xs))]
    suf, run = [0] * len(xs), -10 ** 40
    for t in range(len(xs) - 1, -1, -1):
        run = max(run, B[t])
        suf[t] = run
    rows = []
    for t in range(len(xs)):
        if a[t] >= 1 and (t == 0 or a[t - 1] == 0):
            rows.append({"rho": t, "d": a[t], "e": t + a[t],
                         "m": (xs[t] + 1) >> a[t], "pd": B[t] == suf[t]})
    for i, r in enumerate(rows):
        best = None
        for j in range(i + 1, len(rows)):
            val = 3 * rows[j]["d"] - 2 * (rows[j]["rho"] - r["e"])
            best = val if best is None else max(best, val)
        r["Q"] = max(0, best if best is not None else 0)
    return rows


def bracket_log2(num, den, denom=32):
    """Largest k/denom with 2^(k/denom) <= num/den, plus the next step."""
    lhs, rhs, k = num ** denom, den ** denom, 0
    while rhs * 2 ** (k + 1) <= lhs:
        k += 1
    return k / denom, (k + 1) / denom


def main():
    d0 = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    levels = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    depths = [d0]
    for _ in range(levels):
        depths.append(ceil_dlog2_3(depths[-1]))
    word = []
    for d in depths:
        word += [True] * d
        word += [False]        # one even step per gap; the trailing one
                               # terminates the last run so its length -- hence
                               # the last prescribed depth -- is exact
    seed, n = solve_word(word)
    print(f"SCHEDULE depths={depths} gaps=all 1 word_len={n} "
          f"seed_bits={seed.bit_length()}")
    xs = orbit(seed)
    rows = anchor_rows(xs)
    print(f"SEED {seed}")
    print(f"REACHES_ONE_AT {len(xs)-1} MAX_ORBIT_BITS "
          f"{max(x.bit_length() for x in xs)} ANCHORS {len(rows)}")
    got = [r["d"] for r in rows[:len(depths)]]
    print(f"REALIZED_DEPTH_PREFIX {got} match={got == depths}")
    total_cost_hi = 0.0
    total_Q = 0
    all_ok = True
    for i in range(len(depths) - 1):
        s, t = rows[i], rows[i + 1]
        g = t["rho"] - s["e"]
        thmU = t["m"] * 2 ** (t["d"] + g) == 3 ** s["d"] * s["m"] + (2 ** g - 1)
        drain = t["m"] < s["m"]
        cert = s["m"] < 4 * t["m"]                   # => |beta| < 2, exactly
        lo, hi = bracket_log2(s["m"], t["m"])
        total_cost_hi += g + hi
        total_Q += s["Q"]
        ok = thmU and drain and cert and s["pd"] and t["pd"] and g == 1
        all_ok = all_ok and ok
        print(f"  win {i}: d={s['d']:4d} g={g} d'={t['d']:4d} Q={s['Q']:5d} "
              f"E={g} |beta| in [{lo:.3f},{hi:.3f}] cost<{g+2} "
              f"m'<m={drain} m<4m'={cert} thmU={thmU} "
              f"pd={s['pd']},{t['pd']} Q==3d'-2g={s['Q'] == 3*t['d']-2*g}")
    print(f"ACCUMULATED over {len(depths)-1} windows: cost < "
          f"{total_cost_hi:.2f}  vs  sum Q = {total_Q}  "
          f"(mean cost/window < {total_cost_hi/(len(depths)-1):.2f}, "
          f"min Q = {min(rows[i]['Q'] for i in range(len(depths)-1))})")
    print("RESULT", "GREEN" if all_ok else "RED")


main()
