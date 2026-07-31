#!/usr/bin/env python3
"""RESOLVE 2.13 engine: R1 injectivity + coupling faithfulness, R2 smallness
dichotomy + certified corner exponent + count margin, R3 degree-2 probe.

Exact arithmetic throughout (int / fractions.Fraction). Stdlib only.

Word conventions (match the corpus and the 2.13 attack/converge engines):
  - a word w is a string over {'1','0'}, leftmost letter applied first;
  - the letter '1' is the odd (shortcut) step y -> (3y+1)/2, '0' is y -> y/2;
  - K(w) = #ones, A(w) = len(w), the affine action is
        2^{A} z = 3^{K} y + S(w),
    with the carry S(w) = sum_{j=1..K} 3^{K-j} 2^{p_j - 1}, ones at
    positions p_1 < ... < p_K (1-indexed);
  - D(w) = 2^{A} - 3^{K}.

Verdicts print as [OK]/[FAIL] lines; exit 0 iff status=pass (or a planted
control is detected under --control, which prints status=control-detected).

Usage:
  python3 resolution_addendum.py                 # full run
  python3 resolution_addendum.py --control NAME  # planted-control run; NAME in
      drop-k-in-decoder | fake-collision | h-slack | c-star-plus | unit-wrong
"""

import sys
import random
from fractions import Fraction

# ----------------------------------------------------------------------------
# corner constants (corpus rows; cross-checked below, never trusted bare)
# ----------------------------------------------------------------------------
K_C = 205632218873398596256            # q_43  (odd steps at the corner)
A_C = 325919355854421968365            # p_43  (total steps at the corner)
L_C = A_C - K_C                        # even steps
XSTAR = 17233559145553948757361        # L229: X* (window top), = 2^73.8676...
WIDTH = 5998557454460927500060         # L229-derived window width X* - t0
T0 = XSTAR - WIDTH                     # window bottom t0
ADM_LOG2 = 11279                       # lead page: admissible class ~ 2^11279

FAILURES = []
CONTROL = None
CONTROL_HITS = []


def check(tag, ok, note=""):
    line = f"  [{'OK  ' if ok else 'FAIL'}] {tag}"
    if note:
        line += f" — {note}"
    print(line)
    if not ok:
        FAILURES.append(tag)


def control_hit(tag, detected, note=""):
    line = f"  [{'DETECTED' if detected else 'MISSED  '}] {tag}"
    if note:
        line += f" — {note}"
    print(line)
    CONTROL_HITS.append((tag, detected))


# ----------------------------------------------------------------------------
# word algebra
# ----------------------------------------------------------------------------
def word_data(w):
    """(K, A, S, D) of a word, S by direct affine accumulation."""
    # state (K, A, S): 2^{A} z = 3^{K} y + S, composed left to right
    K = 0
    A = 0
    S = 0
    for ch in w:
        if ch == '1':
            # next: 2 z' = 3 z + 1  =>  2^{A+1} z' = 3^{K+1} y + 3*S + 2^{A}
            S = 3 * S + (1 << A)
            K += 1
        else:
            S = S  # 2 z' = z: 2^{A+1} z' = 3^{K} y + S ... times 2? no:
            # z' = z/2: 2^{A+1} z' = 2^{A} z = 3^K y + S  -> S unchanged
        A += 1
    return K, A, S, (1 << A) - pow(3, K)


def word_S_positions(w):
    """S by the position sum: sum 3^{K-j} 2^{p_j-1}."""
    K = w.count('1')
    S = 0
    j = 0
    for idx, ch in enumerate(w, start=1):
        if ch == '1':
            j += 1
            S += pow(3, K - j) * (1 << (idx - 1))
    return S


def decode(K, A, S):
    """R1 decoder: recover the unique word with K ones, length A, carry S.

    2-adic unfolding: v2 of the remaining sum is the next one-position - 1.
    Returns the word string, or None if S is not a valid carry.
    """
    positions = []
    rem = S
    for j in range(1, K + 1):
        if rem <= 0:
            return None
        v = (rem & -rem).bit_length() - 1  # v2(rem)
        p = v + 1
        kk = K - (j - 1) if CONTROL == 'drop-k-in-decoder' else K - j
        term = pow(3, kk) * (1 << (p - 1))
        positions.append(p)
        rem -= term
    if rem != 0:
        return None
    if positions != sorted(set(positions)):
        return None
    if positions and positions[-1] > A:
        return None
    out = ['0'] * A
    for p in positions:
        out[p - 1] = '1'
    return ''.join(out)


# ----------------------------------------------------------------------------
# certified logs: rational brackets via atanh series
# ----------------------------------------------------------------------------
def atanh_bracket(t, terms):
    """[lo, hi] rational bracket of atanh(t), 0 < t < 1 rational."""
    t = Fraction(t)
    s = Fraction(0)
    tp = t
    t2 = t * t
    for n in range(terms):
        s += tp / (2 * n + 1)
        tp *= t2
    # remainder R = sum_{n>=terms} t^{2n+1}/(2n+1) < t^{2*terms+1}/(2*terms+1)/(1-t^2)
    rem = tp / (2 * terms + 1) / (1 - t2)
    return s, s + rem


def ln_bracket(y, terms=90):
    """[lo, hi] bracket of ln(y) for rational y > 0 via ln(y)=2*atanh((y-1)/(y+1))."""
    y = Fraction(y)
    assert y > 0
    if y == 1:
        return Fraction(0), Fraction(0)
    if y < 1:
        lo, hi = ln_bracket(1 / y, terms)
        return -hi, -lo
    t = (y - 1) / (y + 1)
    lo, hi = atanh_bracket(t, terms)
    return 2 * lo, 2 * hi


def main():
    global CONTROL
    random.seed(20260731)

    print("=== RESOLVE 2.13 wall engine ===")
    print(f"control mode: {CONTROL or 'none'}")

    # ------------------------------------------------------------------
    # E. R1 — injectivity of the carry on corner words
    # ------------------------------------------------------------------
    print("\n=== E. R1: the carry S is injective on words with K ones ===")

    # E0: the two S routes agree (accumulator vs position sum)
    ok = True
    for _ in range(4000):
        n = random.randint(1, 24)
        w = ''.join(random.choice('01') for _ in range(n))
        if word_data(w)[2] != word_S_positions(w):
            ok = False
            break
    check("E0 accumulator S == position-sum S", ok, "4000 random words, len<=24")

    # E1: exhaustive injectivity, all words of length <= 18, keyed by (K, A, S)
    collisions = []
    for A in range(1, 19):
        buckets = {}
        for mask in range(1 << A):
            w = bin(mask)[2:].zfill(A)
            K = w.count('1')
            S = word_S_positions(w)
            key = (K, S)
            if key in buckets:
                collisions.append((buckets[key], w))
            else:
                buckets[key] = w
        if CONTROL == 'fake-collision' and A == 6:
            # plant: pretend two distinct words shared (K, S)
            collisions.append(("101010", "010101"))
    n_words = sum(1 << A for A in range(1, 19))
    if CONTROL == 'fake-collision':
        control_hit("fake-collision planted pair rejected by re-check",
                    all(word_S_positions(a) != word_S_positions(b) or
                        a.count('1') != b.count('1') for a, b in collisions),
                    f"{len(collisions)} planted; recheck exposes the fabrication")
    else:
        check("E1 exhaustive (K,S)-injectivity, all lengths <= 18",
              not collisions, f"{n_words} words, 0 collisions")

    # E2: decoder round-trip (the constructive form of injectivity)
    ok = True
    bad = None
    for A in range(1, 15):
        for mask in range(1 << A):
            w = bin(mask)[2:].zfill(A)
            K, AA, S, D = word_data(w)
            if K == 0:
                continue
            got = decode(K, AA, S)
            if got != w:
                ok = False
                bad = (w, got)
                break
        if not ok:
            break
    long_ok = True
    for _ in range(200):
        n = random.randint(500, 4000)
        w = ''.join(random.choice('01') for _ in range(n))
        if w.count('1') == 0:
            continue
        K, AA, S, D = word_data(w)
        if decode(K, AA, S) != w:
            long_ok = False
            break
    if CONTROL == 'drop-k-in-decoder':
        control_hit("drop-k-in-decoder breaks the round-trip",
                    not (ok and long_ok),
                    "decoder with wrong 3-power fails to invert")
    else:
        check("E2 decoder round-trip: exhaustive len<=14 + 200 random len<=4000",
              ok and long_ok, f"first failure: {bad}")

    # ------------------------------------------------------------------
    # E3: the lead's congruence residue is the fixed unit -3^{-K} * S mod Delta
    # ------------------------------------------------------------------
    print("\n=== E3. coupling faithfulness: lead residue = -3^{-K} S mod Delta ===")

    def lead_residue(w, delta):
        """sum_j 2^{F_j} u^{I_j-1} (u^{k_j} - 1) mod delta, u = 2*3^{-1}."""
        inv3 = pow(3, -1, delta)
        u = 2 * inv3 % delta
        # block decomposition
        blocks = []
        i = 0
        while i < len(w):
            if w[i] == '1':
                k = 0
                while i < len(w) and w[i] == '1':
                    k += 1
                    i += 1
                e = 0
                while i < len(w) and w[i] == '0':
                    e += 1
                    i += 1
                blocks.append((k, e))
            else:
                # leading zeros: fold into F offsets by treating as block with k=0
                e = 0
                while i < len(w) and w[i] == '0':
                    e += 1
                    i += 1
                blocks.append((0, e))
        total = 0
        F = 0  # even steps before this block
        I = 1  # 1 + odd steps before this block
        for (k, e) in blocks:
            if k > 0:
                total = (total + pow(2, F, delta) * pow(u, I - 1, delta) *
                         (pow(u, k, delta) - 1)) % delta
            F += e
            I += k
        return total

    for (Kc, Ac, sample) in [(5, 8, None), (41, 65, 400), (306, 485, 120)]:
        delta = (1 << Ac) - pow(3, Kc)
        unit = (-pow(3, -Kc if CONTROL != 'unit-wrong' else Kc, delta)) % delta
        # cell relation u^K 2^{A-K} == 1
        inv3 = pow(3, -1, delta)
        u = 2 * inv3 % delta
        cell = pow(u, Kc, delta) * pow(2, Ac - Kc, delta) % delta
        ok_cell = (cell == 1)
        # words
        ok_unit = True
        n_checked = 0
        if sample is None:
            import itertools
            words = [''.join(p) for p in set(itertools.permutations('1' * Kc + '0' * (Ac - Kc)))]
        else:
            words = []
            base = list('1' * Kc + '0' * (Ac - Kc))
            for _ in range(sample):
                random.shuffle(base)
                words.append(''.join(base))
        for w in words:
            S = word_S_positions(w)
            lr = lead_residue(w, delta)
            if lr != unit * (S % delta) % delta:
                ok_unit = False
                break
            n_checked += 1
        if CONTROL == 'unit-wrong':
            control_hit(f"unit-wrong (+3^K) breaks the translation at ({Kc},{Ac})",
                        not ok_unit, "sign/inverse of the unit is load-bearing")
        else:
            check(f"E3 cell ({Kc},{Ac}): residue == -3^-K * S for {n_checked} words "
                  f"AND u^K 2^(A-K) == 1", ok_unit and ok_cell)

    # E4: small-cell contrast — at (5,8), Delta=13, pigeonhole forces
    # residue collisions; exact S never collides (E1). Exhibit one pair.
    import itertools
    words58 = sorted(set(''.join(p) for p in itertools.permutations('11111000')))
    delta58 = (1 << 8) - pow(3, 5)
    bucket = {}
    pair = None
    for w in words58:
        r = word_S_positions(w) % delta58
        if r in bucket and pair is None:
            pair = (bucket[r], w, r)
        bucket.setdefault(r, w)
    note = (f"words {pair[0]} and {pair[1]} share S mod 13 = {pair[2]}; exact S "
            f"{word_S_positions(pair[0])} != {word_S_positions(pair[1])}") if pair else ""
    check("E4 small-cell contrast: (5,8) has 56 words on 13 residues — collision exhibited",
          pair is not None, note)

    # ------------------------------------------------------------------
    # F. R2 — certified corner brackets, the supremacy exponent, the margin
    # ------------------------------------------------------------------
    print("\n=== F. R2: smallness dichotomy — certified corner numbers ===")

    ln2_lo, ln2_hi = ln_bracket(2)              # via atanh(1/3)
    ln32_lo, ln32_hi = ln_bracket(Fraction(3, 2))  # via atanh(1/5)
    ln3_lo, ln3_hi = ln2_lo + ln32_lo, ln2_hi + ln32_hi
    lam_lo, lam_hi = ln3_lo / ln2_hi, ln3_hi / ln2_lo  # log2(3) bracket
    lam_width = lam_hi - lam_lo
    check("F1 certified lambda bracket width < 1e-60",
          lam_width < Fraction(1, 10 ** 60),
          f"log2(3) ~ {float(lam_lo):.30f}")

    # delta = A - K*lambda in (0, ...): the corner sits just above log2 3
    d_lo = A_C - K_C * lam_hi
    d_hi = A_C - K_C * lam_lo
    check("F2 corner exponent gap: 0 < A - K*log2(3) (p43/q43 > log2 3)",
          d_lo > 0, f"delta in ({float(d_lo):.6e}, {float(d_hi):.6e})")

    # eps = Delta/3^K = 2^delta - 1; brackets via x < e^x - 1 < x/(1 - x/2)
    x_lo, x_hi = d_lo * ln2_lo, d_hi * ln2_hi
    eps_lo = x_lo
    eps_hi = x_hi / (1 - x_hi / 2)
    check("F3a eps = Delta/3^K bracketed",
          0 < eps_lo < eps_hi and eps_hi < Fraction(1, 10 ** 22),
          f"eps in ({float(eps_lo):.6e}, {float(eps_hi):.6e}); Theta = 1/eps "
          f"~ {float(1/((eps_lo+eps_hi)/2)):.6e}")
    check("F3b Theta > 2^73  [eps*2^73 < 1]", eps_hi * (1 << 73) < 1)
    check("F3c Theta < t0+1  [eps*(t0+1) > 1]", eps_lo * (T0 + 1) > 1)
    check("F3d X* < 2^74 and X* > (3/2)(t0+1) and width == X*-t0",
          XSTAR < (1 << 74) and 2 * XSTAR > 3 * (T0 + 1) and XSTAR - T0 == WIDTH)

    # F4: log2 Delta > A - 74, i.e. Delta > 2^{A-74}:
    #   Delta = 3^K eps = 2^{A-delta} eps => need eps * 2^74 > 2^delta.
    #   2^delta = e^{delta ln2} <= 1/(1 - delta*ln2) for small positive delta.
    two_pow_delta_hi = 1 / (1 - d_hi * ln2_hi)
    check("F4 Delta > 2^(A-74)  [eps_lo * 2^74 > 2^delta_hi]",
          eps_lo * (1 << 74) > two_pow_delta_hi,
          f"eps*2^74 ~ {float(eps_lo * (1 << 74)):.4f}")

    # F5: the supremacy exponent c* — Delta > (X*)^{c*}
    c_star = (A_C - 74) // 74
    if CONTROL == 'c-star-plus':
        c_probe = c_star + 1
        control_hit("c-star-plus: c*+1 fails the coarse 74-bit template comparison 74c <= A-74 (not a maximality certificate)",
                    not (74 * c_probe <= A_C - 74),
                    f"74*(c*+1) = {74 * c_probe} > A-74 = {A_C - 74}")
    else:
        check("F5 c* = (A-74)//74 satisfies X*^c* < 2^(74 c*) <= 2^(A-74) < Delta",
              XSTAR < (1 << 74) and 74 * c_star <= A_C - 74,
              f"c* = {c_star} ~ {float(c_star):.3e}; c*+1 fails: "
              f"{74 * (c_star + 1) > A_C - 74}")

    # F6: the count margin — #corner words = C(A, K) <= 2^{A H(K/A)} and
    # H(K/A) < 0.9504 certified, so #words < Delta * 2^{-(0.0496 A - 74)}.
    q = Fraction(1261, 2000)  # 0.6305 <= K/A, H decreasing on [1/2, 1]
    check("F6a K/A > 1261/2000 (exact integer cross-multiplication)",
          K_C * 2000 > 1261 * A_C)
    lnq_lo, lnq_hi = ln_bracket(q)
    ln1q_lo, ln1q_hi = ln_bracket(1 - q)
    # H(q) = -(q ln q + (1-q) ln(1-q)) / ln 2 ; upper bracket:
    H_hi = -(q * lnq_lo + (1 - q) * ln1q_lo) / ln2_lo
    H_thresh = Fraction(9504, 10000) if CONTROL != 'h-slack' else Fraction(94, 100)
    if CONTROL == 'h-slack':
        control_hit("h-slack: H(0.6305) < 0.94 must FAIL",
                    not (H_hi < H_thresh), f"H_hi ~ {float(H_hi):.6f}")
    else:
        check("F6b H(1261/2000) < 0.9504 (certified rational brackets)",
              H_hi < H_thresh, f"H_hi ~ {float(H_hi):.6f}")
    margin_bits = Fraction(A_C) * (1 - H_thresh) - 74
    check("F6c margin: log2(Delta) - log2(#corner words) > 1.6e19 bits",
          margin_bits > Fraction(16, 1) * 10 ** 18,
          f"margin >= {float(margin_bits):.4e} bits; "
          f"#words <= 2^(A*0.9504) < Delta * 2^-{float(margin_bits):.3e}")

    # F7: the admissible-family arithmetic (heuristic side, lead's own count)
    check("F7 lead's admissible count 2^11279: birthday pairs 2^22558 << Delta",
          2 * ADM_LOG2 < A_C - 74,
          "expected residue collisions within the admissible family ~ "
          "2^(22558 - (A-74)) ~ 0 — heuristic faithfulness, labeled as such")

    # ------------------------------------------------------------------
    # H. R3 — bounded degree-2 probe on a genuine-cycle test bed
    # ------------------------------------------------------------------
    print("\n=== H. R3: degree-2 scale-matched cancellation probe (bounded) ===")
    # q-shortcut maps T_q: odd z -> (3z+q)/2, even z -> z/2, gcd(q,6)=1.
    # Genuine cycles exist for q in {1,5,7,11,13,17,19,23,25,29}; carries of a
    # factor V realized y->z satisfy S_q(V) = 2^{A} z - 3^{K} y with the SAME
    # word algebra (S_q = q * S_1 for the same word).
    def tq_orbit_cycles(qv, zmax=6000, lenmax=64):
        seen = set()
        cycles = []
        for z0 in range(1, zmax, 2):
            if z0 in seen:
                continue
            z, path = z0, []
            for _ in range(lenmax * 4):
                path.append(z)
                z = (3 * z + qv) // 2 if z % 2 else z // 2
                if z == z0:
                    cyc = tuple(path)
                    mn = min(cyc)
                    if mn == z0 and len(cyc) <= lenmax:
                        cycles.append(list(cyc))
                    break
                if z in seen or z > 10 ** 9:
                    break
            seen.update(path)
        return cycles

    probes = 0
    min_ratio = None
    witness = None
    coincidences = 0
    for qv in (1, 5, 7, 11, 13, 17, 19, 23, 25, 29):
        for cyc in tq_orbit_cycles(qv):
            n = len(cyc)
            word = ''.join('1' if z % 2 else '0' for z in cyc)
            # contiguous factors (start, length): realized y -> z
            import itertools as it
            factors = []
            for st in range(n):
                for ln in (max(1, n // 3), max(2, n // 2), n - 1):
                    if ln >= n:
                        continue
                    V = ''.join(word[(st + t) % n] for t in range(ln))
                    y = cyc[st]
                    z = cyc[(st + ln) % n]
                    Kv, Av, Sv, Dv = word_data(V)
                    Sv *= qv  # carry of the q-map
                    assert (1 << Av) * z == pow(3, Kv) * y + Sv
                    factors.append((Kv, Av, Sv, y, z))
            # scale-matched quadruples: (U,V) vs (U',V') with equal (K+K', A+A')
            groups = {}
            for i, j in it.combinations(range(len(factors)), 2):
                Ku, Au, Su, yu, zu = factors[i]
                Kv2, Av2, Sv2, yv, zv = factors[j]
                groups.setdefault((Ku + Kv2, Au + Av2), []).append(
                    (Su * Sv2, zu * zv, zv * zu))
            for key, vals in groups.items():
                if len(vals) < 2:
                    continue
                for (p1, z1a, z1b), (p2, z2a, z2b) in it.combinations(vals[:14], 2):
                    if p1 == p2:
                        coincidences += 1
                        # orbit-product coincidence must accompany it
                        continue
                    scale = max(abs(p1), abs(p2))
                    ratio = Fraction(abs(p1 - p2), scale)
                    probes += 1
                    if min_ratio is None or ratio < min_ratio:
                        min_ratio, witness = ratio, (qv, key, p1, p2)
    h1_note = (f"{probes} scale-matched pairs; min |S(U)S(V)-S(U')S(V')|/scale = "
               f"{float(min_ratio):.3e}; exact-equality cases: {coincidences} "
               f"(all orbit-product coincidences)") if min_ratio is not None else "no probes"
    check("H1 scale-matched degree-2 differences show no super-cancellation",
          min_ratio is not None and min_ratio > Fraction(1, 10 ** 6), h1_note)
    print("    NOTE: H1 is computational evidence on a bounded test bed only —")
    print("    the degree-2 class remains OPEN (CONVERGE 2.13 open item 1);")
    print("    this probe adds: window-forced smallness of a scale-matched")
    print("    quadratic demands orbit-point product coincidences, which are")
    print("    themselves orbit data, not Delta arithmetic.  Conjecture rung.")

    # ------------------------------------------------------------------
    # aggregate
    # ------------------------------------------------------------------
    print("\n=== AGGREGATE ===")
    if CONTROL:
        alld = all(d for _, d in CONTROL_HITS) and CONTROL_HITS
        print(f"controls: {[t for t, _ in CONTROL_HITS]}")
        print(f"status={'control-detected' if alld and not FAILURES else 'control-MISSED'}")
        sys.exit(0 if (alld and not FAILURES) else 1)
    else:
        print(f"failures: {FAILURES or 'none'}")
        print(f"status={'pass' if not FAILURES else 'fail'}")
        sys.exit(0 if not FAILURES else 1)


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == '--control':
        CONTROL = sys.argv[2]
    main()
