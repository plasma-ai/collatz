#!/usr/bin/env python3
"""pod_P12 round 1, part 2: the jaws.

J1  Agreement lemma: agr(c_alpha, s_m^inf) = q_{m+1} + q_m - 2.
J2  Jaw 2 (characteristic phase): exact demand table + true minimal
    realizers of c_alpha prefixes (the theorem's content, empirically).
J3  Phase-agreement law + residue probe: for mechanical words of angle
    alpha, phase rho, compute per-position agreement with the scale-m
    periodic extension, and the forced seed floor
        V_m = max_n [ agr_m(n) - 1 - o_u(n) L3 - s n - c_B ] ,
    which lower-bounds h_0 of ANY divergent orbit with this word.
    Kill of (alpha, rho) <=> V_m unbounded in m.
"""
from fractions import Fraction
from math import floor, ceil, log2

L3 = log2(3)


def cf_alpha_and_convergents(cf, depth=None):
    """alpha (Fraction) of [0; cf...] plus convergents p_m/q_m
    (index m = 1, 2, ... matching q_1 = a_1 etc.)."""
    ps, qs = [0, 1], [1, 0]
    for a in [0] + list(cf):
        ps.append(a * ps[-1] + ps[-2])
        qs.append(a * qs[-1] + qs[-2])
    alpha = Fraction(ps[-1], qs[-1])
    return alpha, ps[3:], qs[3:]


def mech_word_int(P, Q, rN, rD, length):
    """w_n = floor((n+1)P/Q + rN/rD) - floor(nP/Q + rN/rD), n=0..len-1."""
    den = Q * rD
    prev = (0 * P * rD + rN * Q) // den
    w = []
    for n in range(1, length + 1):
        cur = (n * P * rD + rN * Q) // den
        w.append(cur - prev)
        prev = cur
    return w


def word_data(u):
    o, A = 0, 0
    for i, letter in enumerate(u):
        if letter:
            A = 3 * A + (1 << i)
            o += 1
    return o, A


def min_realizer(u):
    """Minimal positive integer whose T-word starts with u. O(k) bigint."""
    k = len(u)
    r = 0
    x = 0          # x = T^i(r) as we go; r built bit by bit
    o = 0          # ones so far
    pw3 = 1        # 3^o
    for i in range(k):
        if (x & 1) != u[i]:
            r += 1 << i
            x += pw3          # adding 2^i to seed adds 3^{o_i} to T^i value
        if x & 1:
            x = (3 * x + 1) >> 1
            o += 1
            pw3 *= 3
        else:
            x >>= 1
    return r if r > 0 else r + (1 << k)


# ------------------------------------------------------------------ J1
def j1():
    print("== J1: agreement(c_alpha, s_m^inf) = q_{m+1} + q_m - 2 ==")
    angles = [
        [1, 2] + [1] * 22,               # 1-tail
        [1, 2] + [2] * 15,               # 2-tail
        [1, 3] + [1, 2] * 10,            # (1,2)-tail
        [1, 2, 3, 1, 4, 2, 1, 1, 3, 2, 1, 4, 1, 2, 3, 1],
        [1, 9] + [1] * 20,               # high-s
        [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3],  # ~log2(3)
        [1, 4, 1, 1, 2, 1, 5, 1, 1, 3, 2, 2, 1, 6, 1, 1],
    ]
    tested = scales = 0
    offsets = {}
    for cf in angles:
        alpha, ps, qs = cf_alpha_and_convergents(cf)
        assert Fraction(55, 100) < alpha < 1, cf
        # only test scales with q_{m+1}+q_m small vs the rational-model
        # denominator (word of P/Q = word of the irrational there)
        N = min(140000, qs[-1] // 2)
        for rN, rD, tag in [(0, 1, "rho=0"),
                            (alpha.numerator, alpha.denominator, "rho=alpha")]:
            w = mech_word_int(alpha.numerator, alpha.denominator, rN, rD, N)
            for m in range(1, len(qs) - 2):
                qm, qm1 = qs[m], qs[m + 1]
                if qm < 3 or qm1 + qm > N - 2:
                    continue
                agr = 0
                while agr < N and w[agr] == w[agr % qm]:
                    agr += 1
                off = agr - (qm1 + qm)
                offsets.setdefault(tag, set()).add(off)
                scales += 1
        tested += 1
    print(f"  {tested} angles, {scales} (angle, scale, phase) cells")
    for tag, offs in offsets.items():
        print(f"  {tag}: agreement - (q_(m+1)+q_m) takes values {sorted(offs)}")


# ------------------------------------------------------------------ J2
def j2():
    print("== J2: characteristic-phase kill (demand table + realizers) ==")
    for cf, label in [([1, 2] + [1] * 30, "1-tail s~0.15"),
                      ([1, 2] + [2] * 20, "2-tail s~0.12"),
                      ([1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55,
                        1, 4, 3, 1, 1, 4, 6], "~log2/3 edge")]:
        alpha, ps, qs = cf_alpha_and_convergents(cf)
        s = float(alpha) * L3 - 1
        print(f"  alpha={float(alpha):.5f} ({label}) s={s:.4f}")
        N = min(qs[-1] // 2, 60000)
        w = mech_word_int(alpha.numerator, alpha.denominator,
                          alpha.numerator, alpha.denominator, N)  # rho=alpha
        print(f"    {'m':>2} {'q_m':>5} {'k_m':>6} {'o_u':>5} "
              f"{'demand':>8} {'log2(minreal)':>13}")
        for m in range(2, len(qs) - 2):
            qm, qm1 = qs[m], qs[m + 1]
            km = qm1 + qm - 2
            if km > 2200 or km < 4 or km > N - 2:
                continue
            u = w[:qm]
            o, A = word_data(u)
            qpole = 3 ** o - 2 ** qm
            if qpole <= 0:
                print(f"    {m:>2} {qm:>5}  subcritical scale, skipped")
                continue
            floor_val = (2 ** km - A + qpole - 1) // qpole
            demand = log2(floor_val)
            n0 = min_realizer(w[:km])
            assert n0 >= floor_val - 1  # exact floor (ceil rounding slack)
            print(f"    {m:>2} {qm:>5} {km:>6} {o:>5} "
                  f"{demand:>8.1f} {log2(n0):>13.1f}")
        print()


# ------------------------------------------------------------------ J3
def seed_floor_probe(cf, rhos, N, label, mmax=None, use_log_supply=False):
    alpha, ps, qs = cf_alpha_and_convergents(cf)
    s = float(alpha) * L3 - 1
    Csup = (3 * 2 ** L3) / (2 * (1 - 2 ** (-max(s, 1e-9)))) if s > 0 else None
    cB = L3 + (log2(1 + Csup) if Csup else 0.0)
    print(f"  alpha={float(alpha):.6f} ({label}) s={s:.4f} "
          f"supply const c_B={cB:.2f}" + ("  [LOG SUPPLY]" if use_log_supply else ""))
    P, Q = alpha.numerator, alpha.denominator
    scales = [(m, qs[m], qs[m + 1]) for m in range(1, len(qs) - 1)
              if qs[m] >= 3 and qs[m + 1] < N // 3]
    if mmax:
        scales = scales[:mmax]
    all_rhos = [(P, Q, "alpha (char)")] + list(rhos)
    for rN, rD, rlabel in all_rhos:
        w = mech_word_int(P, Q, rN, rD, N)
        # prefix ones for sliding window counts
        pref = [0]
        for letter in w:
            pref.append(pref[-1] + letter)
        rows = []
        for m, qm, qm1 in scales:
            # M(n) = lcp(w[n:], w[n+qm:]) by backward scan
            best = -1e18
            bestn = -1
            M = 0
            # scan n from high to low; cap n range at 6*(qm1+qm)
            nmax = min(N - qm - 1, 8 * (qm1 + qm))
            Marr = [0] * (nmax + 1)
            M = 0
            for n in range(N - qm - 1, -1, -1):
                M = M + 1 if w[n] == w[n + qm] else 0
                if n <= nmax:
                    Marr[n] = M
            for n in range(nmax + 1):
                agr = qm + Marr[n]
                ou = pref[n + qm] - pref[n]
                if ou * L3 <= qm:  # subcritical window (cheap check; exact boundary never hit at these scales)
                    continue
                if use_log_supply:
                    supply = log2(1 + 2.0 * n)  # s=0: x_n <= x_0 + (3/2) n
                else:
                    supply = s * n + cB
                val = (agr - 1 - ou * L3) - supply
                if val > best:
                    best, bestn = val, n
            rows.append((m, qm, qm1, best, bestn))
        tab = " ".join(f"m{m}:q{qm}:V={best:7.1f}@n={bestn}"
                       for m, qm, qm1, best, bestn in rows[-6:])
        vlist = [r[3] for r in rows]
        trend = ("GROWING -> KILL" if len(vlist) >= 4 and
                 vlist[-1] > vlist[-3] + 2 and vlist[-1] > 8 else
                 "flat/negative -> resists single-event pricing")
        print(f"    rho={rlabel:<12} Vlast6: " +
              " ".join(f"{v:7.1f}" for v in vlist[-6:]) + f"   [{trend}]")
        print(f"      detail {tab}")


def j3():
    print("== J3: phase-agreement residue probe ==")
    rhos = [(0, 1, "0"), (355, 1130, "0.3142"),
            (5771, 10000, "0.5771"), (8191, 9973, "0.8213")]
    N = 260000
    print(" [control: quotient 12 i.o. -> jaw-3 kill expected]")
    seed_floor_probe([1, 2] + [1, 1, 12] * 14, rhos, N, "12s i.o.")
    print(" [residue candidate: 1-tail, low s]")
    seed_floor_probe([1, 2] + [1] * 60, rhos, N, "1-tail")
    print(" [residue candidate: 2-tail]")
    seed_floor_probe([1, 2] + [2] * 40, rhos, N, "2-tail")
    print(" [residue candidate: high-s bounded quotients]")
    seed_floor_probe([1, 9] + [1] * 60, rhos, N, "s~0.44 1-tail")
    print(" [near-edge angle: log2/3's actual CF then 1-tail, log supply]")
    seed_floor_probe([1, 1, 1, 2, 2, 3, 1, 5, 2] + [1] * 45, rhos, N,
                     "near-gamma", use_log_supply=True)


if __name__ == "__main__":
    j1(); print()
    j2()
    j3()
    print("\nJAWS CHECKS DONE")
