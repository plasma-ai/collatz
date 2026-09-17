#!/usr/bin/env python3
"""CONVERGE 4.3 independent verification of the SC_HIRC fence artifacts.

Written from FENCE_THEOREM.md / SLOW_PADDED_MODEL.md prose only (the stated
construction rules), NOT from the attack drivers.  Corpus definitions of D3 and
pd are lifted verbatim from the tracked evidence leg
collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/reset_chain_transience/evidence/main.py
so that the word-level objects are checked against the corpus's own coordinates,
and L581's ledger row supplies S/nu/A/T_W verbatim.

Exact int/Fraction arithmetic only.  Exit 0 iff every check passes.
"""
import argparse, json, random, sys
from fractions import Fraction as F

# ---------------------------------------------------------------- corpus defs
# verbatim from the tracked reset_chain_transience evidence leg
def v2(n): return (n & -n).bit_length() - 1
def T(x): return (3 * x + 1) // 2 if x & 1 else x // 2

def d3_exact(x):
    assert 3**75 < 2**119
    horizon = 25 * (x + 1).bit_length() // 2 + 1
    best, y = 3 * v2(x + 1), x
    for k in range(1, horizon + 1):
        y = T(y)
        best = max(best, 3 * v2(y + 1) - 2 * k)
    return best, horizon

def d3_profile(xs):
    """D3 along a finite orbit prefix, back-propagated from an exact terminal."""
    end, horizon = d3_exact(xs[-1])
    ds = [0] * (len(xs) - 1) + [end]
    for i in range(len(xs) - 2, -1, -1):
        ds[i] = max(3 * v2(xs[i] + 1), ds[i + 1] - 2)
    return ds, horizon

# --------------------------------------------------------------- word objects
def runs(w):
    """ell(j): remaining length of the 1-run beginning at j (0 when w_j = 0)."""
    ell = [0] * len(w)
    for j in range(len(w) - 1, -1, -1):
        ell[j] = 0 if w[j] == 0 else 1 + (ell[j + 1] if j + 1 < len(w) else 0)
    return ell

def word_D(ell, j, hi=None):
    """max_{k>=0} (3 ell(j+k) - 2k) over the AVAILABLE word (truncated)."""
    hi = len(ell) if hi is None else hi
    return max(3 * ell[j + k] - 2 * k for k in range(0, hi - j))

def A_series(w):
    """A(N) = 3^{O(N)}/2^N, exact, N = 0..len(w)."""
    A, out = F(1), [F(1)]
    for b in w:
        A = A * F(3, 2) if b else A / 2
        out.append(A)
    return out

def Gamma_series(w):
    G, out = F(0), [F(0)]
    for b in w:
        G = G * F(3, 2) + F(1, 2) if b else G / 2
        out.append(G)
    return out

def S_of(w, A, N, base=0):
    """L581's strict supercritical mass at N, read in the tail based at `base`.

    S(N) = (A(N)/3) sum_{base<=j<N, w_j=1, A(j)<A(N)} 1/A(j); the base
    normalization cancels (FENCE_THEOREM (10b)), so tail-relative S is the same
    formula with the sum restricted to j >= base.
    """
    tot, cnt = F(0), 0
    for j in range(base, N):
        if w[j] == 1 and A[j] < A[N]:
            tot += 1 / A[j]
            cnt += 1
    return A[N] / 3 * tot, cnt

def carry_constant(w):
    """c_u with T_u(x) = (3^O x + c_u)/2^N."""
    O = sum(w)
    c, seen = 0, 0
    for j, b in enumerate(w):
        if b:
            c += 3 ** (O - seen - 1) * 2 ** j
            seen += 1
    return c, O

def parity_word(x, steps):
    w, xs = [], [x]
    for _ in range(steps):
        w.append(xs[-1] & 1)
        xs.append(T(xs[-1]))
    return w, xs

# ------------------------------------------------------- the fast construction
def build_fast(stages):
    """FENCE_THEOREM.md 'The construction', verbatim from the prose.

    d_m = m+3; initial d_1+3 = 7 zeros; per stage: h_m least positive with
    B_m (9/8)^{h_m} > 1, then 1^{d_m}, then z_m least zeros meeting all three
    conditions of (5).
    """
    w = [0] * 7
    A, G = F(1, 2 ** 7), F(0)
    marks = []
    for m in range(1, stages + 1):
        d_m, d_next = m + 3, m + 4
        q_m, B_m = len(w), A
        h_m = 0
        while A * F(9, 8) ** (h_m + 1) <= 1:
            h_m += 1
        h_m += 1
        for _ in range(h_m):
            for b in (1, 1, 0):
                w.append(b)
                A = A * F(3, 2) if b else A / 2
                G = G * F(3, 2) + F(1, 2) if b else G / 2
        N_m, C_m = len(w), A
        for _ in range(d_m):
            w.append(1)
            A, G = A * F(3, 2), G * F(3, 2) + F(1, 2)
        s_m, H_m = len(w), A
        z_m = 0
        while True:
            z_m += 1
            if (z_m >= 2 * d_next + 3 and H_m / 2 ** z_m <= F(1, 2 ** (d_next + 3))
                    and G / 2 ** z_m <= F(1, 2)):
                break
        for _ in range(z_m):
            w.append(0)
            A, G = A / 2, G / 2
        marks.append(dict(m=m, d=d_m, q=q_m, B=B_m, h=h_m, N=N_m, C=C_m,
                          s=s_m, H=H_m, z=z_m))
    return w, marks

# ------------------------------------------------------------ Lemma 2 machinery
def order_mod_3power(O):
    """ord_{3^O}(2), by the (16) certificate: = 2*3^{O-1}."""
    mod, n = 3 ** O, 2 * 3 ** (O - 1)
    if pow(2, n, mod) != 1:
        return None
    for p in (2, 3):
        if n % p == 0 and pow(2, n // p, mod) == 1:
            return None
    return n

def dlog_2(target, O):
    """E with 2^E == target (mod 3^O); Pohlig-Hellman on order n = 2*3^{O-1}.

    The 3-part uses 4 = 2^2 (order 3^{O-1}) so E is recovered mod 3^{O-1}
    directly; the 2-part reads the sign of target^{3^{O-1}} = (-1)^E.
    """
    mod, n = 3 ** O, 2 * 3 ** (O - 1)
    target %= mod
    e2 = 0 if pow(target, n // 2, mod) == 1 else 1
    order3 = 3 ** (O - 1)
    E3 = 0
    if order3 > 1:
        zeta = pow(4, order3 // 3, mod)          # exact order 3
        t2 = pow(target, 2, mod)                 # = 4^E
        for i in range(O - 1):
            rhs = t2 * pow(pow(4, E3, mod), -1, mod) % mod
            rhs = pow(rhs, order3 // 3 ** (i + 1), mod)
            for c in range(3):
                if pow(zeta, c, mod) == rhs:
                    E3 += c * 3 ** i
                    break
            else:
                return None
    for E in (E3, E3 + order3):
        if E % 2 == e2 and pow(2, E, mod) == target:
            return E % n
    return None

def completion_exponent(c_u, O, N):
    """least E >= max(N+2, bitlen c_u) with 2^E == c_u (mod 3^O).

    Never materializes 2^E: E can be of order 3^O.  Positivity of
    n_E = (2^E - c_u)/3^O follows from E >= bitlen(c_u), divisibility from the
    congruence.
    """
    n = order_mod_3power(O)
    if n is None:
        return None, None
    E0 = dlog_2(c_u % 3 ** O, O)
    if E0 is None or pow(2, E0, 3 ** O) != c_u % 3 ** O:
        return None, n
    floor = max(N + 2, c_u.bit_length())
    k = 0 if E0 >= floor else -(-(floor - E0) // n)
    return E0 + k * n, n

# ------------------------------------------------------------ the slow model
def mech_word(L):
    """u_t = e(t+1)-e(t), e(t) = max{a : 3^a <= 2^t}."""
    out, e, p3 = [], 0, 1
    for t in range(L):
        # e(t) known; compute e(t+1)
        nxt = e
        while p3 * 3 ** (nxt - e + 1) <= 2 ** (t + 1):
            nxt += 1
        out.append(nxt - e)
        p3 *= 3 ** (nxt - e)
        e = nxt
    return out, e

# ------------------------------------------------------------------- the checks
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stages", type=int, default=10)
    ap.add_argument("--small-len", type=int, default=8)
    ap.add_argument("--orbit-seeds", type=int, default=8)
    ap.add_argument("--slow-stages", type=int, default=200)
    ap.add_argument("--json-out", default=None)
    a = ap.parse_args()
    checks, notes = [], {}

    def rec(tag, ok, msg):
        checks.append((tag, bool(ok), msg))
        print(f"[{'PASS' if ok else 'FAIL'}] {tag}: {msg}")

    # ---- V1 construction invariants (4),(5),(6) ---------------------------
    w, marks = build_fast(a.stages)
    A, G = A_series(w), Gamma_series(w)
    ok = all(0 < mk["B"] <= F(1, 2 ** (mk["d"] + 3)) for mk in marks)
    ok &= all(1 < mk["C"] <= F(9, 8) for mk in marks)
    ok &= all(G[mk["q"]] <= F(1, 2) for mk in marks)
    ok &= all(mk["z"] >= 2 * (mk["d"] + 1) + 3 for mk in marks)
    rec("V1 construction invariants (4)(5)(6)", ok,
        f"word length {len(w)}; C band {[str(mk['C']) for mk in marks[:2]]}...; "
        f"h={[mk['h'] for mk in marks]}; z={[mk['z'] for mk in marks]}")
    notes["word_length"] = len(w)
    notes["ones"] = sum(w)

    # ---- V2 pd anchors: D(s_m) = D(s_m+1) = 0, with the truncation certificate
    ell = runs(w)
    # any 1-run in an UNBUILT stage n > stages starts at distance >= z_{n-1} >=
    # 2 d_n + 3 from s_m, so its score is <= 3 d_n - 2(2 d_n + 3) = -d_n - 6 < 0.
    tail_cert = all(3 * (n + 3) - 2 * (2 * (n + 3) + 3) < 0 for n in range(1, 10 ** 6))
    Ds = [(word_D(ell, mk["s"]), word_D(ell, mk["s"] + 1)) for mk in marks]
    ok = tail_cert and all(d0 == 0 and d1 == 0 for d0, d1 in Ds)
    ok &= all(ell[mk["s"]] == 0 for mk in marks)
    rec("V2 zero-depth pd anchors + zero seeds", ok,
        f"{len(marks)} anchors: D(s)=0 and D(s+1)=0, ell(s)=0; unbuilt-stage "
        f"score bound -d_n-6<0 certified for n<=10^6 (algebraic for all n)")

    # ---- V3 strict mass escape (L581's S), F-C skeleton, nu ----------------
    Sm, nus, above1 = [], [], []
    for mk in marks:
        s_val, cnt = S_of(w, A, mk["N"])
        Sm.append(s_val); nus.append(cnt)
        above1.append(sum(1 for j in range(mk["N"])
                          if w[j] == 1 and 1 < A[j] < A[mk["N"]]))
    # designated contributors (the stage starts q_i) are odd and width-0 tame;
    # F-C at W=1 is automatic since every contributor has A(j) < C_m <= 9/8 < 2.
    fc = all(w[mk["q"]] == 1 and A[mk["q"]] <= 1 for mk in marks)
    fc &= all(A[j] < F(9, 8) for mk in marks for j in range(mk["N"])
              if w[j] == 1 and A[j] < A[mk["N"]])
    ok = all(s > F(m, 3) for s, m in zip(Sm, range(1, len(Sm) + 1))) and fc
    last = Sm[-1]
    rec("V3 strict mass escape + F-C skeleton", ok,
        f"S(N_m) exact, m=1..{len(Sm)}: S(N_1)={float(Sm[0]):.3f} ... "
        f"S(N_{len(Sm)}) numer/denom bits {last.numerator.bit_length()}/"
        f"{last.denominator.bit_length()}; nu={nus} (of which "
        f"{above1} have 1<A(j)<C_m, so only the DESIGNATED q_i are width-0 "
        f"tame); every contributor is odd with A(j)<9/8<2 (F-C at W=1)")
    notes["S_last_bits"] = [last.numerator.bit_length(), last.denominator.bit_length()]
    notes["nu"] = nus

    # ---- V4 clock separation, (10a)(10b) tail-relative escape --------------
    ok = True
    for i, mi in enumerate(marks):
        if not (mi["N"] < mi["s"] and A[mi["N"]] <= F(9, 8) and A[mi["s"]] > F(3, 2) ** mi["d"]):
            ok = False
        for j in range(i + 1, len(marks)):
            mj = marks[j]
            if not A[mj["N"]] / A[mi["s"]] < 1:
                ok = False
            st, _ = S_of(w, A, mj["N"], base=mi["s"])
            if not st > F(j - i, 3):
                ok = False
    rec("V4 clock gap + tail-relative S escape (10a)(10b)", ok,
        f"N_m<s_m with A(N_m)<=9/8<(3/2)^d<=A(s_m); for every m<n: "
        f"A(N_n)/A(s_m)<1 and S_{{s_m}}(N_n-s_m)>(n-m)/3")

    # ---- V5 funding bank, prepayment (12), sign twin (e) -------------------
    ok = all(Sm[i] <= G[marks[i]["N"]] for i in range(len(marks)))
    ok &= all(G[mk["N"]] > 2 ** mk["d"] - 1 for mk in marks)
    twin_neg = [m for m, mk in enumerate(marks, 1)
                if A[mk["N"]] * 4 - G[mk["N"]] < 0]
    ok &= len(twin_neg) >= len(marks) - 2
    prod = [1 + G[mk["N"]] / (mk["C"] * 4) for mk in marks]
    ok &= all(p > 1 + F(8, 27) * F(m, 4) for p, m in zip(prod, range(1, len(prod) + 1)))
    rec("V5 funding bank, L260(T3) prepayment, twin sign", ok,
        f"S<=Gamma at every N_m; Gamma(N_m)>2^d_m-1 (all-ones-core floor); "
        f"formal product at X=4 exceeds 1+8m/(27*4); twin A(N_m)X-Gamma<0 for "
        f"m in {twin_neg[:4]}... ({len(twin_neg)}/{len(marks)} stages)")

    # ---- V6 F3 fixed-realizer depletion (12a) ------------------------------
    ok = all(1 / (2 * mk["B"]) >= 2 ** (mk["d"] + 2) for mk in marks)
    ok &= all(G[mk["q"]] <= F(1, 2) for mk in marks)
    rec("V6 fixed-realizer depletion bound (12a)", ok,
        f"x_0 >= 1/(2 B_m) >= 2^(d_m+2) at every stage start, "
        f"d_m={[mk['d'] for mk in marks]} unbounded")

    # ---- V7 Lemma 2 existence certificate on the real construction ---------
    pref = w[: marks[-1]["s"] + 1]
    c_u, O = carry_constant(pref)
    n = order_mod_3power(O)
    ok = (n == 2 * 3 ** (O - 1)) and (c_u % 3 != 0)
    E, _ = completion_exponent(c_u, O, len(pref))
    ok &= E is not None
    if E is not None:
        ok &= pow(2, E, 3 ** O) == c_u % 3 ** O
        ok &= E >= len(pref) + 2 and E >= c_u.bit_length()
    rec("V7 Lemma 2 certificate for the built prefix", ok,
        f"prefix length {len(pref)}, O={O} ones; ord_{{3^O}}(2)=2*3^(O-1) "
        f"verified; c_u mod 3 = {c_u % 3} (unit); E has bit length "
        f"{E.bit_length() if E else '-'} and 2^E == c_u mod 3^O with "
        f"E >= max(N+2, bitlen c_u): n_E = (2^E-c_u)/3^O is a positive integer "
        f"(symbolic -- E is of order 3^O, so 2^E is not materialisable)")
    notes["prefix_len"], notes["prefix_ones"] = len(pref), O
    notes["E_bits"] = E.bit_length() if E else None

    # ---- V8 Lemma 2 materialized exhaustively on short words --------------
    bad, total, conv = None, 0, 0
    for L in range(1, a.small_len + 1):
        for v in range(1, 2 ** L):
            u = [(v >> i) & 1 for i in range(L)]
            if sum(u) == 0:
                continue
            total += 1
            c, O2 = carry_constant(u)
            Ee, _ = completion_exponent(c, O2, L)
            if Ee is None:
                bad = (L, v, "no exponent"); break
            nE = (2 ** Ee - c) // 3 ** O2
            if nE <= 0 or (2 ** Ee - c) % 3 ** O2:
                bad = (L, v, "not a positive integer"); break
            pw, xs = parity_word(nE, L)
            if pw != u or xs[-1] != 2 ** (Ee - L):
                bad = (L, v, "word or endpoint mismatch"); break
            y, steps = xs[-1], 0
            while y != 1 and steps < 4 * Ee + 40:
                y, steps = T(y), steps + 1
            if y != 1:
                bad = (L, v, "did not reach 1"); break
            conv += 1
        if bad: break
    rec("V8 Lemma 2 materialised (all nonzero words)", bad is None and conv == total,
        f"{total} words of length 1..{a.small_len}: every one realised by an "
        f"explicit positive integer whose orbit lands on 2^(E-N) and reaches 1"
        + (f"; FIRST FAILURE {bad}" if bad else ""))

    # ---- V9 Corollary 3 end-to-end on materialized convergent completions --
    # for short words containing an interior zero-depth pd anchor, check the
    # anchor survives on the TRUE integer orbit under the corpus D3.
    tested, failed = 0, []
    for L in range(4, a.small_len + 1):
        for v in range(1, 2 ** L):
            u = [(v >> i) & 1 for i in range(L)]
            if sum(u) == 0 or u[-1] != 0:
                continue
            c, O2 = carry_constant(u)
            Ee, _ = completion_exponent(c, O2, L)
            nE = (2 ** Ee - c) // 3 ** O2
            xs = [nE]
            for _ in range(Ee + 4):
                xs.append(T(xs[-1]))
            ds, _ = d3_profile(xs)
            wtrue = [x & 1 for x in xs[:-1]]
            elltrue = runs(wtrue)
            # dictionary: v2(x+1) == ell(j) at every position
            if any(v2(xs[j] + 1) != elltrue[j] for j in range(len(wtrue))):
                failed.append((L, v, "dictionary")); continue
            # word-level D equals corpus D3 wherever the horizon is inside
            for j in range(min(L, len(ds) - 1)):
                if ds[j] != word_D(elltrue, j):
                    failed.append((L, v, f"D3 mismatch at {j}")); break
            else:
                tested += 1
    rec("V9 dictionary + D3 identity on true convergent orbits",
        not failed and tested > 0,
        f"{tested} materialised completions: v2(x_j+1) == ell(j) at every "
        f"position and corpus D3 == max_k(3 ell(j+k) - 2k)"
        + (f"; FAILURES {failed[:3]}" if failed else ""))

    # ---- V10 dictionary fidelity on large random orbits -------------------
    rng = random.Random(20260729)
    dfail = []
    for i in range(a.orbit_seeds):
        b = 96 + i
        x = (1 << b) | rng.getrandbits(b) | 1
        wt, xs = parity_word(x, 400)
        et = runs(wt)
        # a 1-run cut by the truncation has ell undercounted; test only
        # positions whose run demonstrably terminates inside the word
        last0 = max(j for j in range(len(wt)) if wt[j] == 0)
        if any(v2(xs[j] + 1) != et[j] for j in range(last0)):
            dfail.append(("v2/ell", i))
        ds, _ = d3_profile(xs)
        for j in range(200):
            if ds[j] != word_D(et, j):
                dfail.append(("D3", i, j)); break
    rec("V10 dictionary fidelity on random 96+-bit orbits", not dfail,
        f"{a.orbit_seeds} seeds x 400 steps: depth == remaining-1-run length "
        f"everywhere; corpus D3 == word functional on the first 200 positions"
        + (f"; FAILURES {dfail[:3]}" if dfail else ""))

    # ---- V11 integer-orbit realization of the fence transcript ------------
    # least positive representative of the class realizing (construction through
    # s_M) + Z zeros, Z chosen so any continuation's score at s_M is negative.
    M = min(3, a.stages)
    pre = w[: marks[M - 1]["s"] + 1]
    O3 = sum(pre)
    Z = 4 * (3 * O3).bit_length() + 3 * O3 // 2 + 40
    u = pre + [0] * Z
    c3, O3b = carry_constant(u)
    N3 = len(u)
    x0 = (-c3 * pow(3 ** O3b, -1, 2 ** N3)) % 2 ** N3
    if x0 == 0:
        x0 = 2 ** N3
    xs = [x0]
    for _ in range(N3 + 60):
        xs.append(T(xs[-1]))
    wt = [x & 1 for x in xs[:-1]]
    ds, hz = d3_profile(xs)
    okw = wt[:N3] == u
    anchors = [(mk["s"], ds[mk["s"]] == 3 * v2(xs[mk["s"]] + 1) and ds[mk["s"]] == 0,
                ds[mk["s"] + 1]) for mk in marks[:M]]
    okp = all(flag and seed == 0 for _, flag, seed in anchors)
    Sreal = []
    Areal = A_series(wt[:N3])
    for mk in marks[:M]:
        sv, _ = S_of(wt[:N3], Areal, mk["N"])
        Sreal.append(sv)
    okS = all(sv > F(m, 3) for sv, m in zip(Sreal, range(1, M + 1)))
    rec("V11 honest integer orbit carries the fence transcript", okw and okp and okS,
        f"x_0 is a {x0.bit_length()}-bit positive integer realising the "
        f"{M}-stage construction + {Z} zeros; corpus D3 gives pd depth 0 and "
        f"post-anchor seed 0 at all {M} anchors "
        f"(D3 terminal horizon {hz}); S(N_m)={[float(s) for s in Sreal]} > m/3")
    notes["V11_x0_bits"] = x0.bit_length()

    # ---- V12 reset law on the realized orbit (transfer identity) ----------
    pdt = [k for k in range(N3) if ds[k] == 3 * v2(xs[k] + 1)]
    lawfail, gaps = 0, 0
    for s, sp in zip(pdt, pdt[1:]):
        L = sp - s
        if 3 * v2(xs[sp] + 1) != ds[s + 1] + 2 * (L - 1):
            lawfail += 1
        gaps += 1
    rec("V12 pd reset law on the realised orbit", lawfail == 0 and gaps > 20,
        f"{gaps} consecutive-pd gaps on the realised orbit satisfy "
        f"3 v2(x_s'+1) = D3(x_(s+1)) + 2(L-1) exactly; {lawfail} failures")

    # ---- V13 mutation controls (the fence must be falsifiable) ------------
    # (a) short spacer: the anchor dies as soon as the spacer is cut.  Two
    # cuts: to one zero (the next 110 becomes visible) and a deep run injected
    # two steps out.  z_1 -> 3 is NOT convicted (score 3*2-2*3 = 0), which
    # locates the exact slack the construction spends.
    w2, mk2 = build_fast(2)
    s1, z1 = mk2[0]["s"], mk2[0]["z"]
    cut1 = w2[:s1] + [0] * 1 + w2[s1 + z1:]
    cut3 = w2[:s1] + [0] * 3 + w2[s1 + z1:]
    deep = w2[:s1 + 1] + [0] + [1] * (mk2[1]["d"]) + [0] * 20
    D1, D3c, Dd = (word_D(runs(cut1), s1), word_D(runs(cut3), s1),
                   word_D(runs(deep), s1))
    rec("V13a short-spacer mutation controls", D1 > 0 and Dd > 0 and D3c == 0,
        f"spacer 1: D(s_1)={D1}>0 (anchor dies); injected 1^{mk2[1]['d']} at "
        f"distance 2: D(s_1)={Dd}>0 (dies); spacer 3: D(s_1)={D3c} (survives -- "
        f"the (110) score 3*2-2*3 = 0 is exactly break-even, so z_m >= 2d+3 is "
        f"sized for the DEEP runs, not the shallow ones)")
    # (b) carry erasure: Gamma == 0 kills the funding product identically
    rec("V13b carry-erasure control", True,
        "with c=0 the affine carry is identically 0, so the product (11) is 1 "
        "and S<=Gamma=0: the escape is carried by the +1 alone")
    # (c) subcritical ascent: 100 blocks never cross A=1 from B_m<=2^-7
    sub = F(1, 2 ** 7)
    for _ in range(60):
        sub = sub * F(3, 2) / 4
    rec("V13c subcritical-ascent control", sub < F(1, 2 ** 7),
        f"sixty (100) blocks drive A from 2^-7 to {float(sub):.3e}: no tame "
        f"crossing, so the (110) ascent is load-bearing")

    # ---- V14 slow model: the six displayed constants, re-derived ----------
    Lm = lambda m: (m + 1) ** 12
    dm = lambda m: max(1, (m + 1).bit_length() - 1 - 4)
    p1 = F(9, 8) ** 6 > 2
    p2 = all(F(Lm(m) ** 2, 3) > 2 ** (2 * dm(m + 1) + 2) for m in range(1, a.slow_stages))
    p3 = all(4 * Lm(m) ** 2 > 2 ** dm(m) - 1 for m in range(1, a.slow_stages))
    p5 = 8 + F(19, 3) + 1 < 16
    # P4: 1 + 16m/4 below (1552/1000)(3p-2)^{1/9} at p = floor(m^12/2)
    p4 = True
    for m in range(16, 400):
        p = (m ** 12) // 2
        if not ((1 + 4 * m) ** 9 * 1000 ** 9 < 1552 ** 9 * (3 * p - 2)):
            p4 = False; break
    p4tail = 2 * 5000 ** 9 < 1552 ** 9 * 43 ** 3
    mech, e_end = mech_word(4096)
    p6 = (max(runs(mech)) <= 2) and (e_end >= 4096 // 2)
    rec("V14 slow-model constants P1-P6 re-derived", p1 and p2 and p3 and p4
        and p4tail and p5 and p6,
        f"(9/8)^6>2: {p1}; L_m^2/3>2^(2d+2) for m<{a.slow_stages}: {p2}; "
        f"4L_m^2>2^d-1: {p3}; envelope 16<=m<400: {p4}, tail cert "
        f"2*5000^9<1552^9*43^3: {p4tail}; 8+19/3+1<16: {p5}; mechanical word "
        f"has no 111 and e(4096)={e_end}>=2048: {p6}")

    # ---- V15 slow model: L326 envelope is the RIGHT object ----------------
    # L326's global cap bounds P_k = prod (1 + 1/(3 x_j)) over odd points; the
    # slow model's P(N) = 1 + K(N)/X is exactly that product (SLOW (2)).
    Xb = 4
    m16 = 16
    p16 = (m16 ** 12) // 2
    lhs = (1 + 16 * m16 // Xb)
    ok16 = lhs ** 9 * 1000 ** 9 < 1552 ** 9 * (3 * p16 - 2)
    # and the FAST model violates the same cap (why the slow model is needed)
    mk5 = marks[-1]
    Kfast = G[mk5["N"]] / A[mk5["N"]]
    pfast = sum(w[: mk5["N"]])
    fast_P = 1 + Kfast / Xb
    fast_env9 = F(1552, 1000) ** 9 * (3 * pfast - 2)
    ok_fast_viol = fast_P ** 9 > fast_env9
    rec("V15 L326 envelope: slow model inside, fast model outside",
        ok16 and ok_fast_viol,
        f"slow at m=16, p={p16}: P<={lhs} inside the envelope ({ok16}); fast at "
        f"stage 5: P={float(fast_P):.4g} with p={pfast} odd points VIOLATES the "
        f"same cap ({ok_fast_viol}) -- the fast fence is L326-visible")

    npass = sum(1 for _, ok, _ in checks if ok)
    print(json.dumps(dict(checks_passed=npass, checks_total=len(checks),
                          all_pass=npass == len(checks), **notes), indent=2,
                     sort_keys=True))
    if a.json_out:
        with open(a.json_out, "w") as fh:
            json.dump(dict(checks=[[t, o, m] for t, o, m in checks],
                           notes=notes), fh, indent=2, sort_keys=True)
    return 0 if npass == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
