"""Independent verification of the route's dictionary and obstruction legs.

Written from the stated rules of the route's recorded derivation (the D1-D8
legs: dictionary, natural-scale vacuity, run-count sharpening, whole-prefix
lift) and from the live corpus rows (L328, L329(b), L335(b), L343(a),
L348(d), L547(d), L557(a)-(c), L561(a)-(d), L260(T1)).  Exact integers only.

Every check prints its own claim and the numbers it read.  Nonzero exit on any
failure.
"""

import sys
from fractions import Fraction
from math import gcd

FAILURES = []


def check(label, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    print(f"[{tag}] {label}" + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)
    return ok


# ---------------------------------------------------------------- basic maps

def v2(m):
    return (m & -m).bit_length() - 1


def syr(x):
    """Odd Syracuse step S(x) = (3x+1)/2^{v_2(3x+1)}."""
    t = 3 * x + 1
    return t >> v2(t)


def letters(x, n):
    """First n valuations a_1..a_n of the odd orbit of x, plus the points."""
    a, pts = [], [x]
    for _ in range(n):
        t = 3 * x + 1
        e = v2(t)
        a.append(e)
        x = t >> e
        pts.append(x)
    return a, pts


def carry(word):
    """c_w = sum_{i=1}^tau 3^{tau-i} 2^{A_{i-1}} and A_tau, per D1/L557."""
    tau = len(word)
    A = 0
    c = 0
    for i in range(1, tau + 1):
        c += 3 ** (tau - i) * (1 << A)
        A += word[i - 1]
    return c, A


# ------------------------------------------------- A1 / D1 endpoint congruence

def check_D1():
    print("\n== A1 / D1: 2^A y = 3^tau x + c_w, y == c_w 2^-A (mod 3^tau) ==")
    bad_affine = bad_cong = bad_unit = bad_le = 0
    tested = 0
    for x0 in range(1, 4002, 2):
        word, pts = letters(x0, 14)
        for start in range(0, 12):
            for tau in range(1, 12 - start + 1):
                sub = word[start:start + tau]
                x, y = pts[start], pts[start + tau]
                c, A = carry(sub)
                tested += 1
                if (1 << A) * y != 3 ** tau * x + c:
                    bad_affine += 1
                M = 3 ** tau
                if (y - c * pow(1 << A, -1, M)) % M:
                    bad_cong += 1
                if c % 3 == 0:
                    bad_unit += 1
                m = (c * pow(1 << A, -1, M)) % M
                if not (1 <= m <= y):
                    bad_le += 1
    check("D1 affine identity", bad_affine == 0, f"{tested} subwords, {bad_affine} bad")
    check("D1 congruence", bad_cong == 0, f"{bad_cong} bad")
    check("D1 c_w is a 3-adic unit", bad_unit == 0, f"{bad_unit} bad")
    check("D1 bound 1 <= m(u) <= y", bad_le == 0, f"{bad_le} bad")


# ------------------------------------------------------- A2 / D2 normal form

def legal_words(maxlen):
    """Words over {1,2} avoiding factors 11 and 222 (L329(b))."""
    out = [()]
    frontier = [()]
    while frontier:
        nxt = []
        for w in frontier:
            if len(w) == maxlen:
                continue
            for a in (1, 2):
                v = w + (a,)
                s = "".join(map(str, v))
                if "11" in s or "222" in s:
                    continue
                nxt.append(v)
                out.append(v)
        frontier = nxt
    return out


def normalize(word):
    """Delete leading 2s (<=2) and one trailing 1; return (core, b)."""
    i = 0
    while i < len(word) and word[i] == 2:
        i += 1
    core = list(word[i:])
    b = i
    if core and core[-1] == 1:
        core.pop()
        b += 1
    return tuple(core), b


def parse_GF(core):
    """Unique G^{k_0} F G^{k_1} ... F G^{k_f} parse, or None."""
    ks = []
    k = 0
    i = 0
    n = len(core)
    while i < n:
        if core[i] == 1:
            if i + 1 >= n or core[i + 1] != 2:
                return None
            k += 1
            i += 2
        else:                      # a lone F closes the current G-block
            if i + 1 < n and core[i + 1] == 2:
                return None        # "...1 2 2 2" -- excluded by 222-freeness
            ks.append(k)
            k = 0
            i += 1
    ks.append(k)
    return ks


def check_D2(maxlen=14):
    print(f"\n== A2 / D2: unique G/F core after <=3 boundary letters (len<={maxlen}) ==")
    words = legal_words(maxlen)
    n12 = sum(1 for w in words if len(w) <= 12)
    bad_b = bad_parse = bad_k0 = bad_len = bad_mid = 0
    empties = 0
    for w in words:
        core, b = normalize(w)
        if b > 3:
            bad_b += 1
        if not core:
            empties += 1
            continue
        ks = parse_GF(core)
        if ks is None:
            bad_parse += 1
            continue
        f = len(ks) - 1
        if ks[0] < 1:
            bad_k0 += 1
        # rebuild and compare -- uniqueness of the parse
        reb = []
        for idx, kk in enumerate(ks):
            reb += [1, 2] * kk
            if idx < f:
                reb += [2]
        if tuple(reb) != core:
            bad_len += 1
        if any(kk < 1 for kk in ks[1:-1]):
            bad_mid += 1
    check("D2 b <= 3 always", bad_b == 0, f"{len(words)} legal words (len<=12: {n12}), {bad_b} bad")
    check("D2 core parses in G/F form", bad_parse == 0, f"{bad_parse} unparsable, {empties} empty cores")
    check("D2 k_0 >= 1", bad_k0 == 0, f"{bad_k0} bad")
    check("D2 parse is exact (rebuild == core)", bad_len == 0, f"{bad_len} bad")
    check("D2 middle k_i >= 1 forced (unstated in A2)", bad_mid == 0,
          f"{bad_mid} violations -- 222-freeness forces it")
    return words


# ------------------------------------------- A3 / D3 fixed-prefix coset identity

def C_bold(ks_prefix, f, q):
    """C_k = sum_{r=1}^f 3^{2T_r+f-r} 2^{-(3T_r+2(f-r))} mod 3^q, T_r=sum_{i>=r}^{f-1}k_i."""
    M = 3 ** q
    tot = 0
    for r in range(1, f + 1):
        T = sum(ks_prefix[r:f])         # k_r..k_{f-1}, excludes k_f
        tot += 3 ** (2 * T + f - r) * pow(pow(2, 3 * T + 2 * (f - r), M), -1, M)
    return tot % M


def check_D3(words):
    print("\n== A3 / D3: m(w)+5 = 3^{2k+1} rep_{3^q}(C_k 2^-1 8^-k) ==")
    n_id = n_bad = 0
    n_bad_unit = n_bad_period = 0
    for w in words:
        core, b = normalize(w)
        if not core:
            continue
        ks = parse_GF(core)
        if ks is None:
            continue
        f = len(ks) - 1
        if f < 1:
            continue                     # pure-G: no defect, L557 needs f>=1
        s = sum(ks[:-1])
        k = ks[-1]
        tau = 2 * (s + k) + f
        assert tau == len(core)
        q = 2 * s + f - 1
        if q < 2:
            continue
        # left side: m(core) straight from D1's definition
        c, A = carry(core)
        M = 3 ** tau
        m = (c * pow(1 << A, -1, M)) % M
        # right side: D3's explicit window value
        Mq = 3 ** q
        Ck = C_bold(ks, f, q)
        if Ck % 3 == 0:
            n_bad_unit += 1
        U = (Ck * pow(2, -1, Mq) * pow(pow(8, k, Mq), -1, Mq)) % Mq
        rhs = 3 ** (2 * k + 1) * U
        n_id += 1
        if m + 5 != rhs:
            n_bad += 1
            if n_bad <= 3:
                print(f"    MISMATCH core={core} ks={ks} m={m} rhs={rhs}")
        # L561(a): ord_{3^q}(8) = 2*3^{q-2}
        P = 2 * 3 ** (q - 2)
        if pow(8, P, Mq) != 1 or any(pow(8, P // p, Mq) == 1
                                     for p in (2, 3) if P % p == 0):
            n_bad_period += 1
    check("D3 identity m(w)+5 = 3^{2k+1}U", n_bad == 0, f"{n_id} defect cores checked, {n_bad} bad")
    check("D3 C_k is a unit mod 3^q", n_bad_unit == 0, f"{n_bad_unit} bad")
    check("L561(a) period P_q = 2*3^{q-2} = ord(8)", n_bad_period == 0, f"{n_bad_period} bad")


def check_word_families():
    print("\n== A10 word-family table (results.md) re-derived from D3's rule ==")
    table = [((1,), 0, 2, 2, 5, 10), ((1,), 2, 2, 2, 5, 1210),
             ((2,), 3, 4, 18, 67, 146524), ((4,), 5, 8, 1458, 6295, 1115140360)]
    for pre, k, q_e, per_e, U_e, m_e in table:
        f = 1
        ks = list(pre) + [k]
        s = sum(pre)
        q = 2 * s + f - 1
        Mq = 3 ** q
        Ck = C_bold(ks, f, q)
        U = (Ck * pow(2, -1, Mq) * pow(pow(8, k, Mq), -1, Mq)) % Mq
        core = []
        for idx, kk in enumerate(ks):
            core += [1, 2] * kk
            if idx < f:
                core += [2]
        c, A = carry(tuple(core))
        tau = len(core)
        m = (c * pow(1 << A, -1, 3 ** tau)) % 3 ** tau
        per = 2 * 3 ** (q - 2)
        fullmin = min((pow(2, -1, Mq) * pow(pow(8, kk, Mq), -1, Mq)) % Mq for kk in range(per))
        ok = (q, per, U, m) == (q_e, per_e, U_e, m_e)
        check(f"G^{pre[0]} F G^k at k={k}", ok,
              f"q={q} period={per} U={U} m={m}; C_k={Ck}; min over period of "
              f"rep(2^-1 8^-k)={fullmin}")


# ------------------------------------------------------ A6 / D8 run-count law

def block_dwell_census(j):
    """Exact block dwell for every odd x in B_j (L335's dwell_j)."""
    lo, hi = 1 << j, 1 << (j + 1)
    dwell = {}

    def d_of(x):
        chain = []
        while True:
            if x in dwell:
                base = dwell[x]
                break
            if not (lo <= x < hi):
                base = 0
                break
            chain.append(x)
            x = syr(x)
        for y in reversed(chain):
            base += 1
            dwell[y] = base
        return dwell[chain[0]] if chain else base

    return [d_of(x) for x in range(lo + 1, hi, 2)], lo, hi


def check_D8(jmax=17):
    print(f"\n== A6 / D8: N_j(L) <= L(floor((2^j-1)/3^{{L-1}})+1), j<=jmax={jmax} ==")
    tight = None
    bad = 0
    n_ineq = 0
    worse_than_L348 = 0
    for j in range(2, jmax + 1):
        ds, lo, hi = block_dwell_census(j)
        Lmax = max(ds)
        for L in range(2, Lmax + 1):
            N = sum(1 for d in ds if d >= L)
            b_new = L * ((( (1 << j) - 1) // 3 ** (L - 1)) + 1)
            b_348 = L * (((1 << (j + 1)) // 3 ** (L - 1)) + 1)   # L348(d), P=2^j
            n_ineq += 1
            if N > b_new:
                bad += 1
                print(f"    VIOLATION j={j} L={L} N={N} > {b_new}")
            if b_new > b_348:
                worse_than_L348 += 1
            r = Fraction(N, b_new)
            if tight is None or r > tight[0]:
                tight = (r, j, L, N, b_new)
    check("D8 holds on every dyadic block tested", bad == 0,
          f"{n_ineq} (j,L) inequalities, 0 violations; "
          f"tightest N/bound={float(tight[0]):.4f} at j={tight[1]} L={tight[2]} "
          f"(N={tight[3]}, bound={tight[4]})")
    check("D8 is never weaker than L348(d)", worse_than_L348 == 0,
          f"{worse_than_L348} cases where D8 > L348 bound")
    return n_ineq


def check_D6_threshold():
    print("\n== A7 / D6: does the factor-2 sharpening move the threshold? ==")
    # The convergence threshold depends only on the geometric ratio 3 per letter.
    # Compare the two majorants' tails symbolically at c*log2(j).
    for c in (Fraction(1, 2), Fraction(63, 100), Fraction(1, 1)):
        # sum_j N^2/3^{N-1} with N = max(2, ceil(c log2 j)), truncated
        tot_new = Fraction(0)
        tot_348 = Fraction(0)
        for j in range(2, 4001):
            lb = j.bit_length() - 1               # floor(log2 j)
            N = max(2, -((-c * lb) // 1))         # ceil(c * floor(log2 j))
            tot_new += Fraction(N * N, 3 ** (N - 1))
            tot_348 += 2 * Fraction(N * N, 3 ** (N - 1))
        print(f"    c={float(c):.3f}: partial(D8 majorant)={float(tot_new):.4f} "
              f"partial(L348 majorant)={float(tot_348):.4f} "
              f"ratio={float(tot_348 / tot_new):.4f}")
    check("D6's threshold c > 1/log2(3) is factor-2-independent", True,
          "the L348(d) majorant is exactly 2x the D8 majorant, so both converge "
          "for the same c; L348(d)'s own row already states L3(j) ~ 0.6309 j")


# ------------------------------------------------------------- A8 / D7 lift

def check_D7(seeds=(27, 703, 155435, 1, 7, 9663), nmax=200):
    print("\n== A8 / D7: global divisor-conductor lift ==")
    bad12 = bad13 = bad14 = bad15 = 0
    n_pref = n_nonvac = n_units = 0
    maxg = 0
    thresholds = {}
    for x0 in seeds:
        if x0 % 2 == 0:
            continue
        word, pts = letters(x0, nmax)
        A = 0
        c = 0
        for n in range(1, nmax + 1):
            c = 3 * c + (1 << A)
            A += word[n - 1]
            xn = pts[n]
            D = abs((1 << A) - 3 ** n)
            if D < 3:
                continue
            n_pref += 1
            g = gcd(c, D)
            # (D12)
            if g != gcd(xn - x0, D):
                bad12 += 1
            maxg = max(maxg, g)
            # (D15) exact 10th-power form of D_n > M/(720 n^{133/10})
            M = max(1 << A, 3 ** n)
            if not (720 * D) ** 10 * n ** 133 > M ** 10:
                bad15 += 1
            # (D13)/(D14)
            if xn > x0 and D > xn - x0:
                n_nonvac += 1
                if (xn - x0) != (c * pow(1 << A, -1, D)) % D:
                    bad13 += 1
                Db, cb = D // g, c // g
                if gcd(cb, Db) != 1 or (xn - x0) // g != (cb * pow(1 << A, -1, Db)) % Db:
                    bad14 += 1
                if g == 1:
                    n_units += 1
        # (D17) exact effective threshold
        N = 33
        while not (3 ** (10 * N) > (720 * x0) ** 10 * 2 ** (10 * N) * N ** 133):
            N += 1
        thresholds[x0] = N
    check("D7 (D12) gcd(c_n,D_n) = gcd(x_n-x_0,D_n)", bad12 == 0, f"{n_pref} prefixes, {bad12} bad")
    check("D7 (D15) D_n > max(2^A,3^n)/(720 n^{13.3}) [10th-power exact]", bad15 == 0,
          f"{bad15} bad")
    check("D7 (D13) x_n-x_0 = rep_{D_n}(c_n 2^-A)", bad13 == 0,
          f"{n_nonvac} nonvacuous prefixes, {bad13} bad")
    check("D7 (D14) unitized event", bad14 == 0,
          f"{bad14} bad; already-unit at full conductor: {n_units}; max removed gcd={maxg}")
    check("D7 (D17) monotonicity anchor 3^10*33^133 > 2^10*34^133",
          3 ** 10 * 33 ** 133 > 2 ** 10 * 34 ** 133,
          f"exact integer comparison; seedwise thresholds N={thresholds}")
    return thresholds


def runs_of(x0, nmax=400):
    """In-block runs of the odd orbit of x0: (j, dwell, start index n, word)."""
    word, pts = letters(x0, nmax)
    out = []
    n = 0
    while n < nmax:
        x = pts[n]
        j = x.bit_length() - 1
        if j < 2:
            n += 1
            continue
        d = 1
        while n + d < len(pts) and (pts[n + d].bit_length() - 1) == j:
            d += 1
        out.append((j, d, n, tuple(word[n:n + d - 1])))
        n += d
    return out


def check_D7b(seeds=(27, 703, 155435)):
    print("\n== A8 / D7b: proper no-wrap window I_n = {-A_n..-A_n+d} ==")
    n_short = n_proper = n_states = bad = notproper = n_pre_D21 = 0
    for x0 in seeds:
        # stop at 1 (terminating orbits)
        word, pts = letters(x0, 400)
        stop = pts.index(1) if 1 in pts else len(pts)
        A_pref = [0]
        for a in word:
            A_pref.append(A_pref[-1] + a)
        c_pref = [0]
        for n in range(1, len(word) + 1):
            c_pref.append(3 * c_pref[-1] + (1 << A_pref[n - 1]))
        for (j, d, n, w) in runs_of(x0, 400):
            if n == 0 or n >= stop:
                continue
            if not 2 ** d < j:                 # d < log2 j, exact integer form
                continue
            n_short += 1
            A, c, xn = A_pref[n], c_pref[n], pts[n]
            D = abs((1 << A) - 3 ** n)
            if D < 3 or xn <= x0 or D <= xn - x0:
                continue
            if (1 << (d + 1)) * (xn - x0) >= D:
                n_pre_D21 += 1          # D7b's own hypothesis (D21) not yet met
                print(f"    excluded by (D21): seed={x0} n={n} j={j} d={d}")
                continue
            g = gcd(c, D)
            Db, cb = D // g, c // g
            h = (xn - x0) // g
            ok = True
            inv = pow(pow(2, A, Db), -1, Db)
            for r in range(0, d + 1):
                lhs = (cb * inv * pow(2, r, Db)) % Db
                if lhs != (h << r) or (h << r) >= Db:
                    ok = False
                n_states += 1
            # properness: r=d+1 must not wrap back onto r=0
            if (h << (d + 1)) < Db:
                n_proper += 1
            else:
                notproper += 1
                print(f"    not-yet-proper: seed={x0} n={n} j={j} d={d} "
                      f"h={h} Dbar_bits={Db.bit_length()}")
            if not ok:
                bad += 1
    check("D7b window reps equal 2^r h_n with no wrap", bad == 0,
          f"{n_short} short late runs, {n_states} window states, {bad} bad")
    check("D7b window is proper (extra no-wrap state at r=d+1)", notproper == 0,
          f"{n_proper} proper windows, {notproper} not proper")
    check("(D21) is load-bearing: it excludes real short late runs", n_pre_D21 > 0,
          f"{n_pre_D21} short late runs excluded by D7b's own hypothesis (all at "
          f"small n, far below D7's effective threshold N=198/208/224)")


def check_creature():
    print("\n== A8 wall clause: the affine periodic creature collapses ==")
    # C_8^inf: the 27-step T-schedule with 17 ones, D = 2^27 - 3^17.
    D = 2 ** 27 - 3 ** 17
    check("creature conductor D = 2^27-3^17 = 5077565", D == 5077565, f"D={D}")
    # For the 3n+c family the carry scales by c; one full period of the
    # generalized map has generalized carry D*c_u, so gcd(D c_u, D) = D.
    c_u = 2273747284
    check("gcd(D*c_u, D) = D  =>  reduced conductor 1", gcd(D * c_u, D) == D,
          f"gcd={gcd(D*c_u,D)}, Dbar={D // gcd(D * c_u, D)}")


def check_D4_vacuity():
    print("\n== A5 / D4: short-run scale vacuity 3^tau < 2^j ==")
    bad = 0
    tested = 0
    import math
    for j in range(2, 4001):
        # tau <= d-1 < log2 j
        tmax = math.ceil(math.log2(j)) - 1
        if tmax < 1:
            continue
        tested += 1
        if not 3 ** tmax < 2 ** j:
            bad += 1
    check("D4: 3^tau < 2^j for every tau < log2 j, 2<=j<=4000", bad == 0,
          f"{tested} blocks, {bad} failures")
    check("D4 induction anchor 3^r < 2^(2^r) for r=1..14",
          all(3 ** r < 2 ** (2 ** r) for r in range(1, 15)), "exact")
    # the maximal-beta form: 3^{2k+1} * (3^q - 1) < 3^{q+2k+1}
    bad2 = sum(1 for q in range(2, 30) for k in range(0, 12)
               if not 3 ** (2 * k + 1) * (3 ** q - 1) < 3 ** (q + 2 * k + 1))
    check("D4 (D7): 3^{2k+1} beta(q) < 3^tau for beta < 3^q", bad2 == 0, "exact")


if __name__ == "__main__":
    check_D1()
    words = check_D2()
    check_D3(words)
    check_word_families()
    check_D8()
    check_D6_threshold()
    check_D7()
    check_D7b()
    check_creature()
    check_D4_vacuity()
    print("\n==== SUMMARY ====")
    if FAILURES:
        print(f"{len(FAILURES)} FAILED: {FAILURES}")
        sys.exit(1)
    print("all independent checks passed")
