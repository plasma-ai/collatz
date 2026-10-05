#!/usr/bin/env python3
"""Independent re-derivation of the lift-bit and block-height claims.

Written from the DISPLAYED RULES on the lead pages and from the corpus's
own cell-word definitions; it shares no code with the other checkers
beside this file.  Every quantity is recomputed from its stated rule,
not read from another checker's artifact.

Sections:
  A  C1/C2  — lift-bit dictionary and the run/exit/gap/hop cosets.
  B  C6     — the theta identity nu(v) = -1 - (1-2^-g) xi f_q(xi).
  C  C6     — the Vaananen-Wallisser parameter certificate, exact integers.
  D  C7     — the general block telescoping and the height criterion.
  E  C7     — the STRATA-2 greedy word, built from the CORPUS rule.
  F  C7     — the 8/5 ray: scores, pd, clearance, height growth.
  G  C4     — the L614 slack computation (why the size demand escapes).
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, isqrt, log

FAILS: list[str] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    if not ok:
        FAILS.append(name)
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word(seed: int, length: int) -> list[int]:
    w, x = [], seed
    for _ in range(length):
        w.append(x & 1)
        x = T(x)
    return w


def mod2(fr: Fraction, N: int) -> int:
    """The residue of a 2-adic-integral rational modulo 2**N."""
    m = 1 << N
    assert fr.denominator % 2 == 1, "not 2-adically integral"
    return (fr.numerator * pow(fr.denominator, -1, m)) % m


# ---------------------------------------------------------------- A. C1/C2
def lift_data(word: list[int]) -> dict[str, list[int]]:
    """C, O, R, eta, alpha computed straight from the stated definitions."""
    C = O = 0
    Cs, Os, Rs, alphas, etas = [0], [0], [0], [0], []
    for N, om in enumerate(word):
        C = 3 * C + (1 << N) if om else C
        O = O + 1 if om else O
        m = 1 << (N + 1)
        R = (-C * pow(pow(3, O, m), -1, m)) % m
        etas.append((R - Rs[-1]) >> N)
        Cs.append(C)
        Os.append(O)
        Rs.append(R)
        alphas.append((pow(3, O) * R + C) >> (N + 1))
    return {"C": Cs, "O": Os, "R": Rs, "alpha": alphas, "eta": etas}


def section_A() -> None:
    print("\n=== A. C1/C2 — dictionary and grammar cosets (independent) ===")
    words: list[tuple[str, list[int]]] = []
    for seed in range(1, 501):
        words.append((f"orbit{seed}", parity_word(seed, 60)))
    words.append(("L614_d0_4", l614_word(2000)))
    words.append(("STRATA2", strata2_word(2000)))

    n_alpha = n_eta = n_run = n_exit = n_gap = n_hop = 0
    for label, w in words:
        d = lift_data(w)
        n = len(w)
        for N in range(n + 1):
            G = pow(3, d["O"][N])
            a = d["alpha"][N]
            if not (0 <= a < G):
                check(f"C1 alpha bound {label} N={N}", False, (a, G))
                return
            # alpha_N = T^N(R_N)
            x = d["R"][N]
            for _ in range(N):
                x = T(x)
            if x != a:
                check(f"C1 alpha=T^N(R_N) {label} N={N}", False, (a, x))
                return
            n_alpha += 1
        for N in range(n):
            # eta_N = (alpha_N + omega_N) mod 2, and = bit_N(Rhat_N) xor omega_N
            G = pow(3, d["O"][N])
            m = 1 << (N + 1)
            Rhat = (-d["C"][N] * pow(pow(3, d["O"][N], m), -1, m)) % m
            beta = Rhat >> N
            if d["eta"][N] != (d["alpha"][N] + w[N]) % 2 or d["eta"][N] != beta ^ w[N]:
                check(f"C1 eta triple {label} N={N}", False, "")
                return
            n_eta += 1
        # grammar cosets at every maximal 1-run
        N = 0
        while N < n:
            if w[N] != 1:
                N += 1
                continue
            D = 0
            while N + D < n and w[N + D] == 1:
                D += 1
            r, G, a = N, pow(3, d["O"][N]), d["alpha"][N]
            q = sum(d["eta"][r + j] << j for j in range(D))
            if q != (-(a + 1) * pow(G, -1, 1 << D)) % (1 << D):
                check(f"C2 (2.3) {label} r={r}", False, "")
                return
            n_run += 1
            if r + D < n:  # even exit present
                q1 = sum(d["eta"][r + j] << j for j in range(D + 1))
                mo = 1 << (D + 1)
                if q1 != ((1 << D) - a - 1) * pow(G, -1, mo) % mo:
                    check(f"C2 (2.5) {label} r={r}", False, "")
                    return
                n_exit += 1
                # even gap 0^g 1 from the exit
                e = r + D
                g = 0
                while e + g < n and w[e + g] == 0:
                    g += 1
                if e + g < n:  # a following 1 exists
                    ae, Ge = d["alpha"][e], pow(3, d["O"][e])
                    qg = sum(d["eta"][e + j] << j for j in range(g + 1))
                    mo = 1 << (g + 1)
                    if qg != ((1 << g) - ae) * pow(Ge, -1, mo) % mo:
                        check(f"C2 (2.7) {label} e={e}", False, "")
                        return
                    n_gap += 1
                    # combined hop 1^D 0^g  (2.8) and the forward map (2.9)
                    L, mo = D + g, 1 << (D + g)
                    qh = sum(d["eta"][r + j] << j for j in range(L))
                    tgt = ((1 << D) * pow(pow(3, D, 1 << g), -1, 1 << g) - a - 1)
                    if qh != tgt * pow(G, -1, mo) % mo:
                        check(f"C2 (2.8) {label} r={r}", False, "")
                        return
                    hh = (a + G * qh + 1) >> D
                    rp = r + D + g
                    if hh % 2 != 1 or d["alpha"][rp] != (pow(3, D) * hh - 1) >> g:
                        check(f"C2 (2.9) {label} r={r}", False, "")
                        return
                    if pow(3, d["O"][rp]) != pow(3, D) * G:
                        check(f"C2 (2.9 conductor) {label} r={r}", False, "")
                        return
                    n_hop += 1
            N = r + D
    check("C1 alpha bound 0<=alpha_N<G_N and alpha_N=T^N(R_N)", True, n_alpha)
    check("C1 eta = (alpha+omega) mod 2 = bit_N(Rhat) xor omega", True, n_eta)
    check("C2 (2.3) in-run coset", True, n_run)
    check("C2 (2.5) maximal-run coset", True, n_exit)
    check("C2 (2.7) gap coset", True, n_gap)
    check("C2 (2.8)+(2.9) anchor-hop coset and forward map", True, n_hop)

    # C3: the conductor-before-depth forcing, checked as a live implication
    viol = 0
    for label, w in words[:200]:
        d = lift_data(w)
        N, n = 0, len(w)
        while N < n:
            if w[N] != 1:
                N += 1
                continue
            D = 0
            while N + D < n and w[N + D] == 1:
                D += 1
            if pow(3, d["O"][N]) < (1 << D):
                if sum(d["eta"][N + j] for j in range(D)) < 1:
                    viol += 1
            N += D
    check("C3 3^{O_r} < 2^D forces a nonzero lift bit in the window", viol == 0, f"violations={viol}")


# ------------------------------------------------------------------ B. C6
def seed_mod(word: list[int], N: int) -> int:
    """nu(w) mod 2^N straight from L601's definition nu = lim -C_N 3^{-O_N}."""
    C = O = 0
    for k in range(N):
        if word[k]:
            C = 3 * C + (1 << k)
            O += 1
    m = 1 << N
    return (-C * pow(pow(3, O, m), -1, m)) % m


def theta_word(d0: int, c: int, g: int, length: int) -> list[int]:
    out, d = [], d0
    while len(out) < length:
        out += [1] * d + [0] * g
        d += c
    return out[:length]


def theta_closed_form(d0: int, c: int, g: int, N: int) -> int:
    """-1 - (1-2^-g) xi f_q(xi)  mod 2^N, from the displayed formula only."""
    q = Fraction(3 ** c, 2 ** c)
    xi = Fraction(2 ** g) * Fraction(2 ** d0, 3 ** d0)   # 2^g (3/2)^-d0
    total, n = Fraction(0), 0
    while True:
        term = q ** (-comb(n + 1, 2)) * xi ** n
        # 2-adic valuation of the term; stop once the prefactor pushes it past N
        val = c * comb(n + 1, 2) + n * (g + d0)
        if val + d0 >= N + 8:
            break
        total += term
        n += 1
    nu = Fraction(-1) - (1 - Fraction(1, 2 ** g)) * xi * total
    return mod2(nu, N)


def section_B() -> None:
    print("\n=== B. C6 — the theta identity (8), independent both sides ===")
    cases = ok = 0
    for d0 in (1, 2, 4, 5, 9, 18):
        for c in (1, 2, 3, 5):
            for g in (1, 2, 3, 4):
                for N in (64, 200, 400):
                    w = theta_word(d0, c, g, N + 4 * (d0 + c + g) + 64)
                    if len(w) < N:
                        continue
                    a, b = seed_mod(w, N), theta_closed_form(d0, c, g, N)
                    cases += 1
                    ok += (a == b)
                    if a != b:
                        check(f"C6 identity d0={d0} c={c} g={g} N={N}", False, (a, b))
                        return
    check("C6 identity nu(v) = -1-(1-2^-g) xi f_q(xi) (independent)", ok == cases, f"{ok}/{cases} cases")

    # mutation controls of my own: a wrong sign and a shifted exponent must break it
    def mutated(d0, c, g, N, kind):
        q = Fraction(3 ** c, 2 ** c)
        xi = Fraction(2 ** g) * Fraction(2 ** d0, 3 ** d0)
        total, n = Fraction(0), 0
        while n < 40:
            e = comb(n + 1, 2) if kind != "shift" else comb(n + 2, 2)
            total += q ** (-e) * xi ** n
            n += 1
        pre = (1 - Fraction(1, 2 ** g)) if kind != "gap" else Fraction(1)
        return mod2(Fraction(-1) - pre * xi * total, N)

    d0, c, g, N = 4, 1, 1, 128
    w = theta_word(d0, c, g, 4000)
    base = seed_mod(w, N)
    check("C6 mutation: shifted triangular exponent breaks it", mutated(d0, c, g, N, "shift") != base)
    check("C6 mutation: dropped (1-2^-g) factor breaks it", mutated(d0, c, g, N, "gap") != base)

    # the L614 cell word AS THE CORPUS DEFINES IT is the (c,g)=(1,1), d0=4 member
    check("C6 covers the corpus L614 cell word", l614_word(600) == theta_word(4, 1, 1, 600))


# ------------------------------------------------------------------ C. C6
def section_C() -> None:
    print("\n=== C. C6 — Vaananen-Wallisser parameter certificate (exact) ===")
    check("2^8 > 3^5  (=> log2/log3 > 5/8 => gamma < 3/8)", 2 ** 8 > 3 ** 5, f"{2**8} > {3**5}")
    check("16*5 < 9^2 (=> sqrt5 < 9/4 => (3-sqrt5)/2 > 3/8)", 16 * 5 < 9 ** 2, f"{16*5} < {9**2}")
    gamma = 1 - log(2) / log(3)
    T10 = (3 - 5 ** 0.5) / 2
    check("gamma < T(1,0) numerically", gamma < T10, f"gamma={gamma:.9f} < T(1,0)={T10:.9f}")
    # T(l,sigma) formula from the scan, instantiated
    def Tls(l, s):
        return (2 * l * (s + 1) + 1 - (1 + 4 * l * l * (s + 1) ** 2) ** 0.5) / (2 * l * (s + 1))
    check("T(1,0) = (3-sqrt5)/2 from the paper's formula", abs(Tls(1, 0) - T10) < 1e-12, f"{Tls(1,0):.9f}")
    check("T(2,0) = (5-sqrt17)/4 < 1/4 < 1/3 < gamma (two values genuinely fail)",
          Tls(2, 0) < 0.25 < 1 / 3 < gamma, f"T(2,0)={Tls(2,0):.9f}")
    # the threshold IS denominator-positivity of the paper's theta -- internal consistency
    denom = 2 - gamma * (3 + 5 ** 0.5)
    check("gamma < T(1,0) is exactly theta's denominator positivity", denom > 0, f"2-gamma(3+sqrt5)={denom:.9f}")
    # f_q(qx) = x f_q(x) + 1, the paper's functional equation, checked 2-adically
    q, x, N = Fraction(3, 2), Fraction(8, 9), 96
    def f(z):
        t, n = Fraction(0), 0
        while n < 60:
            t += q ** (-comb(n + 1, 2)) * z ** n
            n += 1
        return t
    check("f_q(qx) = x f_q(x) + 1 (the paper's defining equation)",
          mod2(f(q * x), N) == mod2(x * f(x) + 1, N))


# ------------------------------------------------------------------ D. C7
def block_word(ds: list[int], gs: list[int]) -> list[int]:
    out: list[int] = []
    for d, g in zip(ds, gs):
        out += [1] * d + [0] * g
    return out


def block_stats(ds: list[int], gs: list[int]) -> list[dict[str, object]]:
    rows, A, Gs = [], 0, 0
    for j, (d, g) in enumerate(zip(ds, gs)):
        r = A + Gs
        rows.append({"j": j, "A": A, "r": r, "e": r + d, "E": Fraction(2 ** r, 3 ** A)})
        A += d
        Gs += g
    return rows


def telescope_mod(ds: list[int], gs: list[int], N: int) -> int:
    """nu from the displayed general telescope (5), truncated 2-adically."""
    rows = block_stats(ds, gs)
    tot = Fraction(-1)
    for j in range(1, len(rows)):
        e_prev, A_j = rows[j - 1]["e"], rows[j]["A"]
        if e_prev >= N:
            break
        tot -= Fraction((2 ** gs[j - 1] - 1) * 2 ** e_prev, 3 ** A_j)
    return mod2(tot, N)


def section_D() -> None:
    print("\n=== D. C7 — the general block telescoping (5), independent ===")
    import random
    random.seed(20260731)
    cases = ok = 0
    for _ in range(120):
        nb = 14
        ds = [random.randint(1, 7) for _ in range(nb)]
        gs = [random.randint(1, 6) for _ in range(nb)]
        w = block_word(ds, gs)
        for N in (48, 96, 160):
            if len(w) < N + 8:
                continue
            cases += 1
            a, b = seed_mod(w, N), telescope_mod(ds, gs, N)
            ok += (a == b)
            if a != b:
                check("C7 telescope", False, (ds, gs, N, a, b))
                return
    check("C7 general telescope (5) matches L601's direct seed series", ok == cases, f"{ok}/{cases}")

    # exact valuation claim (8): v_2(nu - P_J) = e_J
    ds = [3, 2, 5, 1, 4, 6, 2, 3]
    gs = [1, 3, 2, 4, 1, 2, 5, 1]
    w = block_word(ds, gs)
    rows = block_stats(ds, gs)
    good = True
    for J in range(1, len(ds) - 1):
        N = rows[-1]["e"] + 40
        w2 = block_word(ds + [40], gs + [1])
        nu = seed_mod(w2, N)
        P = Fraction(-1)
        for j in range(1, J + 1):
            P -= Fraction((2 ** gs[j - 1] - 1) * 2 ** rows[j - 1]["e"], 3 ** rows[j]["A"])
        diff = (nu - mod2(P, N)) % (1 << N)
        v = (diff & -diff).bit_length() - 1 if diff else N
        good &= (v == rows[J]["e"])
    check("C7 exact valuation v_2(nu - P_J) = e_J", good)

    # my own mutation: wrong Mersenne coefficient must break the telescope
    def bad_telescope(ds, gs, N):
        rows = block_stats(ds, gs)
        tot = Fraction(-1)
        for j in range(1, len(rows)):
            if rows[j - 1]["e"] >= N:
                break
            tot -= Fraction(2 ** gs[j - 1] * 2 ** rows[j - 1]["e"], 3 ** rows[j]["A"])
        return mod2(tot, N)
    check("C7 mutation: dropping the -1 in (2^g - 1) breaks it",
          bad_telescope(ds, gs, 96) != seed_mod(block_word(ds, gs) + [0] * 200, 96))


# ------------------------------------------------------------------ E. C7
def strata2_word(length: int) -> list[int]:
    """The CORPUS greedy_word rule, re-implemented from the harness's text."""
    out, o, n, j = [1], 1, 1, 4
    while len(out) < length:
        for _ in range(j):
            out += [0] * j
            n += j
            d = 0
            while 3 ** (o + d) < 2 ** (n + d):
                d += 1
            out += [1] * d
            n += d
            o += d
        j += 1
    return out[:length]


def strata2_blocks(max_level: int) -> tuple[list[int], list[int]]:
    """The same rule, read as (d_j, g_j) blocks."""
    ds, gs, o, n = [1], [], 1, 1
    for lev in range(4, max_level + 1):
        for _ in range(lev):
            gs.append(lev)
            n += lev
            d = 0
            while 3 ** (o + d) < 2 ** (n + d):
                d += 1
            ds.append(d)
            n += d
            o += d
    gs.append(max_level + 1)   # pad so len matches
    return ds, gs


def section_E() -> None:
    print("\n=== E. C7 — STRATA-2 built from the CORPUS rule ===")
    ds, gs = strata2_blocks(20)
    check("STRATA-2 block reading reproduces the corpus bit word",
          block_word(ds, gs)[:3000] == strata2_word(3000))
    rows = block_stats(ds, gs)
    # U_i in [1, 3/2) for noninitial runs; d_i >= level+1
    band = depth = True
    for j in range(1, len(ds)):
        U = Fraction(3 ** (rows[j]["A"] + ds[j]), 2 ** rows[j]["e"])
        band &= (1 <= U < Fraction(3, 2))
        depth &= (ds[j] >= gs[j - 1] + 1)
    check("STRATA-2 endpoint multipliers U_i in [1,3/2)", band)
    check("STRATA-2 recovery depths d_i >= level + 1", depth)
    # the height quotient 2^{e_J} / (3^{A_J} H_J) -> infinity
    H, quots = Fraction(1), []
    for j in range(1, len(ds)):
        H += rows[j]["E"]
        quots.append(Fraction(2 ** rows[j]["e"], 3 ** rows[j]["A"]) / H)
    def log2q(x: Fraction) -> int:
        return x.numerator.bit_length() - x.denominator.bit_length()
    mono = all(quots[i] < quots[-1] for i in range(len(quots) - 60, len(quots) - 1))
    check("STRATA-2 height quotient grows without bound",
          quots[-1] > quots[len(quots) // 2] > quots[len(quots) // 4] and mono,
          f"log2(last quotient) ~ {log2q(quots[-1])}")
    for k in (len(quots) // 4, len(quots) // 2, len(quots) - 1):
        print(f"      J={k+1:4d}  2^e/(3^A H) ~ 2^{log2q(quots[k]):+d}")


# ------------------------------------------------------------------ F. C7
def section_F() -> None:
    print("\n=== F. C7 — the 8/5 ray: DIV*, H1, and height growth ===")
    d0, nb = 3, 60
    ds = [d0]
    for _ in range(nb):
        ds.append(-(-8 * ds[-1] // 5))          # ceil(8 d / 5)
    gs = [1] * len(ds)
    rows = block_stats(ds, gs)
    # anchor scores B_{r_i} = 3 d_i - 2 r_i strictly decrease  => every anchor pd (L577(A))
    B = [3 * ds[i] - 2 * rows[i]["r"] for i in range(len(ds))]
    check("8/5 ray: anchor scores strictly decrease (=> every anchor pd)",
          all(B[i + 1] < B[i] for i in range(len(B) - 1)), f"first deltas={[B[i+1]-B[i] for i in range(4)]}")
    check("8/5 ray: score difference equals 3 d_{j+1} - 5 d_j - 2 (L614(a) form)",
          all(B[i + 1] - B[i] == 3 * ds[i + 1] - 5 * ds[i] - 2 for i in range(len(B) - 1)))
    # L577(C) clearance with the decreasing-score suffix max: Q_j = 3 d_{j+1} - 2
    Q = [3 * ds[i + 1] - 2 for i in range(len(ds) - 1)]
    carry_never_wins = all(Q[i] >= Q[i + 1] - 2 * (ds[i + 1] + 1) for i in range(len(Q) - 1))
    check("8/5 ray: L577(C) max is the reset branch, so Q_j = 3 d_{j+1} - 2", carry_never_wins)
    check("8/5 ray: Q_j -> infinity (H1 in TENDING form via L577(E))", Q[-1] > Q[0] and Q[-1] > 10 ** 4, f"Q_last={Q[-1]}")
    check("8/5 ray: pd demand 5 d_j >= Q_j holds at every anchor",
          all(5 * ds[i] >= Q[i] for i in range(len(Q))))
    # DIV*: endpoint multipliers 3^{d_j}/2^{d_j+1} > 1 and product -> infinity
    check("8/5 ray: every block multiplier 3^{d_j}/2^{d_j+1} > 1 (d_j >= 2)",
          all(3 ** d > 2 ** (d + 1) for d in ds))
    # height hypothesis 3: 2^{e_j}/3^{A_j} unbounded
    hs = [rows[i]["e"] * log(2) - rows[i]["A"] * log(3) for i in range(len(ds))]
    check("8/5 ray: e_j log2 - A_j log3 -> +infinity (height hypothesis 3)",
          hs[-1] > hs[len(hs) // 2] > hs[2] and hs[-1] > 50, f"last={hs[-1]:.1f}")
    lam = ds[-1] / ds[-2]
    check("8/5 ray: lambda = 8/5 > log2(3)", lam > log(3) / log(2), f"lambda~{lam:.6f} > {log(3)/log(2):.6f}")
    # and the 3/2 ray (L614 variant) genuinely falls BELOW the threshold
    d2 = [18]
    for _ in range(nb):
        d2.append(-(-3 * d2[-1] // 2))
    r2 = block_stats(d2, [1] * len(d2))
    h2 = [r2[i]["e"] * log(2) - r2[i]["A"] * log(3) for i in range(len(d2))]
    check("ceil(3d/2) ray: height score DECREASES (criterion genuinely misses it)",
          h2[-1] < h2[2] < 0 or h2[-1] < h2[len(h2) // 2], f"last={h2[-1]:.1f}")


# ------------------------------------------------------------------ G. C4
def l614_word(length: int, d0: int = 4) -> list[int]:
    out, d = [], d0
    while len(out) < length:
        out += [1] * d + [0]
        d += 1
    return out[:length]


def section_G() -> None:
    print("\n=== G. C4 — the L614 slack computation (the escape) ===")
    d0, n = 4, 60
    ds = [d0 + i for i in range(n)]
    rows = block_stats(ds, [1] * n)
    ok_D = all(ds[i] == d0 + i for i in range(n))
    ok_O = all(rows[i]["A"] == i * d0 + i * (i - 1) // 2 for i in range(n))
    check("C4 L614: D_i = d_0 + i", ok_D)
    check("C4 L614: O_{r_i} = i d_0 + i(i-1)/2", ok_O)
    slack = [rows[i]["A"] * log(3) / log(2) - ds[i] for i in range(1, n)]
    check("C4 L614: log2(3^{O_r}) - D_r grows quadratically (unbounded slack)",
          slack[-1] > slack[len(slack) // 2] > slack[1] > 0, f"last={slack[-1]:.1f}")
    Q = [3 * ds[i + 1] - 2 for i in range(n - 1)]
    check("C4 L614: Q_i = 3 D_{i+1} - 2 -> infinity (H1 TENDING)", Q[-1] > Q[0], f"Q_last={Q[-1]}")


if __name__ == "__main__":
    # Sections E/F/G are superseded by the surplus_demand_law lead's
    # evidence/strata_and_rays.py: the rays need
    # A_j ~ 10^12, where the exact Fraction form of 2^{r_j}/3^{A_j} is not
    # computable, so those inequalities are done there in logs instead.
    section_A()
    section_B()
    section_C()
    section_D()
    print("\n(sections E/F/G: see ../../surplus_demand_law/evidence/strata_and_rays.py)")
    print(f"\nFAILURES={len(FAILS)}" + (f" -- {FAILS}" if FAILS else ""))
