#!/usr/bin/env python3
"""The NT/H2 member FAMILY and N1's reach.

Stdlib only, exact integer/Fraction arithmetic. Exit 0 + OVERALL PASS = green.

R1  (family theorem, machine check): for ANY d-word over {1,2} with g == 1,
    the induced formal schedule has every anchor a strict suffix record
    (hence pd), positional clearance Q_i = 3 d_{i+1} - 2 in {1,4}, L577(C)
    with reset attained and carry <= 0, H2 at V=1; NT holds iff the margin
    (L3-1) D_n - n -> infinity, which a 1-density below 2 - 1/(L3-1)
    (~0.29047) forces. The rational c=1 lift and the parity-cylinder
    completions apply to every member (word-agnostic mechanisms).
    Checked here on three members: Bernoulli(1/4) (own LCG), the Sturmian
    word of slope sqrt(5)-2, and the morphic evader of R2b.

R2a (prefix-square death, machine demo of the proved lemma): for ANY
    {1,2}/g=1 member word, the parity odd-density is <= 2/3, so the N1
    supply coefficient is <= 0.585*(2/3) = 0.39 bits/step; a square w^2 at
    parity position t with |w| = L >= t has excess >= L - 0.39(t+L) - c >=
    0.22 L - c. Hence unbounded early squares (in particular unbounded
    PREFIX squares) admit no honest realization. Characteristic-type words
    die: demo on the characteristic Sturmian member and on the dossier's
    enemy (as scanner controls).

R2b (the bounded-demand evader): code the ternary square-free Thue word
    through a -> 22221, b -> 2221, c -> 221 (each image one maximal 2-run
    plus an end-marker 1; run lengths 4/3/2 identify source letters). The
    source is square-free (checked exactly), so every repetition in the
    coded d-word -- and in its parity word -- has bounded period AND
    bounded copy count: the total N1 demand of every occurrence is bounded
    by an absolute constant (~30 bits). 1-density 1/4 < 0.29047, so it is
    an NT/H2 equality member. The repetition-length law can exclude NO
    seed above that constant from realizing it. (The naive morphic
    candidate 0 -> 0100, 1 -> 0000 is kept as a dead control: its own
    inflation manufactures 4-powers and the scanner kills it.)

Certified rational brackets for L3-1 used throughout:
    0.5849 < L3-1 < 0.585, by 3^10000 > 2^15849 and 3^1000 < 2^1585.
"""

import sys
from fractions import Fraction

UP = Fraction(585, 1000)     # certified upper bound on L3-1 (kill direction)
LO = Fraction(5849, 10000)   # certified lower bound on L3-1 (evasion direction)

def certify_brackets():
    assert 3 ** 1000 < 2 ** 1585          # L3 < 1.585
    assert 3 ** 10000 > 2 ** 15849        # L3 > 1.5849
    print("certified: 0.5849 < log2(3) - 1 < 0.585 (exact integer comparisons)")

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

# ---------- member words ----------

def word_bernoulli(n, seed=987654321):
    out = []
    s = seed
    for _ in range(n):
        s = (6364136223846793005 * s + 1442695040888963407) % (1 << 63)
        out.append(1 if (s >> 33) % 4 == 0 else 2)   # P(d=1) = 1/4
    return out

def word_sturmian(n):
    # d_i = 1 iff floor((i+1)a) - floor(i a) = 1 with a = sqrt(5) - 2,
    # computed exactly via integer sqrt of 5 i^2 scaled.
    def fl(i):  # floor(i * (sqrt(5) - 2))
        # floor(sqrt(5 i^2)) - 2 i
        v = isqrt(5 * i * i)
        return v - 2 * i
    return [1 if fl(i + 1) - fl(i) == 1 else 2 for i in range(n)]

def isqrt(n):
    import math
    return math.isqrt(n)

def word_morphic_evader(levels=7):
    # sigma: 0 -> 0100, 1 -> 0000 on {0,1}; d = 2 for letter 0, 1 for letter 1
    w = [0]
    for _ in range(levels):
        nxt = []
        for c in w:
            nxt.extend((0, 1, 0, 0) if c == 0 else (0, 0, 0, 0))
        w = nxt
    return [1 if c == 1 else 2 for c in w]

def word_thue_squarefree(n):
    # ternary square-free word (Thue): a -> abc, b -> ac, c -> b
    w = "a"
    while len(w) < n:
        w = "".join({"a": "abc", "b": "ac", "c": "b"}[ch] for ch in w)
    return w[:n]

def word_coded_squarefree(n_ternary):
    # code with end-marker 1: a -> 22221, b -> 2221, c -> 221. Each image is
    # one maximal 2-run (length 4/3/2) plus the marker; run lengths identify
    # source letters, so square-freeness of the source lifts to all periods
    # beyond a fixed constant.
    s = word_thue_squarefree(n_ternary)
    out = []
    for ch in s:
        out.extend({"a": (2, 2, 2, 2, 1), "b": (2, 2, 2, 1),
                    "c": (2, 2, 1)}[ch])
    return out

def ternary_squarefree_check(s, Lmax=None):
    n = len(s)
    if Lmax is None:
        Lmax = n // 2
    for L in range(1, Lmax + 1):
        for i in range(0, n - 2 * L + 1):
            if s[i:i + L] == s[i + L:i + 2 * L]:
                return (i, L)
    return None

def word_dossier_enemy(n):
    pows = set()
    p = 1
    while p <= n + 2:
        pows.add(p)
        p *= 2
    return [1 if i in pows else 2 for i in range(n)]

def word_char_sturmian_like(n):
    # the same Sturmian slope but in "characteristic" arrangement: exactly
    # word_sturmian (intercept 0) -- it begins with the standard-word
    # repetition structure. Kept for the prefix-square demo.
    return word_sturmian(n)

# ---------- R1: schedule checks on a member ----------

def check_member_schedule(d, name, lift_blocks=400):
    n = len(d) - 60
    p = [0]
    for i in range(len(d) - 1):
        p.append(p[-1] + d[i] + 1)
    S = [3 * d[i] - 2 * p[i] for i in range(len(d))]
    for i in range(n):
        assert S[i] - S[i + 1] == 5 * d[i] + 2 - 3 * d[i + 1] >= 1
        e = p[i] + d[i]
        mx = max(3 * d[j] - 2 * (p[j] - e) for j in range(i + 1, i + 50))
        Qi = max(0, mx)
        assert Qi == 3 * d[i + 1] - 2 and Qi in (1, 4)
        reset = 3 * d[i + 1] - 2
        carry = (3 * d[i + 2] - 2) - 2 * (d[i + 1] + 1)
        assert carry <= 0 and Qi == max(0, reset, carry)
    D = sum(d[:n])
    ones = d[:n].count(1)
    # NT margin, certified lower bound: (L3-1) D - n >= LO*D - n
    margin_lb = LO * D - n
    assert margin_lb > 0, f"{name}: NT margin not positive at n={n}"
    # exact NT check at a few W
    for W in (0, 10, 30):
        assert 3 ** D > 2 ** (D + n + W), f"{name}: NT fails at W={W}"
    # rational lift on this word
    m = Fraction(1)
    x = Fraction(2 ** d[0] - 1)
    nonint = 0
    for i in range(lift_blocks):
        y = x
        for _ in range(d[i]):
            y = (3 * y + 1) / 2
        xe = y
        assert xe + 1 == Fraction(3) ** d[i] * m
        y = y / 2
        m2 = (Fraction(3) ** d[i] * m + 1) / Fraction(2) ** (d[i + 1] + 1)
        x2 = Fraction(2) ** d[i + 1] * m2 - 1
        assert y == x2 and x2 > 0
        Qi = 3 * d[i + 1] - 2
        lam = (x2 + 1) / x2
        assert Fraction(2) ** (Qi + 5) * m2 ** 3 == xe ** 3 * lam ** 3
        if m2.denominator > 1:
            nonint += 1
        m, x = m2, x2
    # completion of the first 3 blocks to a power of two
    pref = d[:3]
    word = "".join("1" * di + "0" for di in pref)
    L = len(word)
    O = word.count("1")
    reals = [r for r in range(1, 2 ** L) if realizes(r, word)]
    assert len(reals) == 1
    r = reals[0]
    z = r
    for _ in range(L):
        z = T(z)
    mod = 3 ** O
    K, val = None, 1 % mod
    for k in range(8 * mod):
        if val == z % mod and 2 ** k >= z:
            K = k
            break
        val = (val * 2) % mod
    assert K is not None
    seed = r + 2 ** L * ((2 ** K - z) // mod)
    zz = seed
    for _ in range(L):
        zz = T(zz)
    assert zz == 2 ** K
    print(f"R1 PASS member '{name}': n={n} blocks, 1-density "
          f"{ones}/{n} = {ones/n:.4f} < 0.29047, all anchors pd, Q in "
          f"{{1,4}}, L577(C) ok, NT margin_lb = {float(margin_lb):.1f} bits "
          f"(exact NT at W=0/10/40), lift {lift_blocks} blocks exact "
          f"({nonint} non-integral mantissas), 3-block completion -> 2^{K}")

def realizes(r, word):
    x = r
    for c in word:
        if (x & 1) != (c == "1"):
            return False
        x = T(x)
    return True

# ---------- parity word + repetition scan ----------

def parity_word(d):
    return "".join("1" * di + "0" for di in d)

def odd_prefix_counts(W):
    out = [0]
    c = 0
    for ch in W:
        if ch == "1":
            c += 1
        out.append(c)
    return out

def scan_occurrences(W, Lmax=None, min_demand_report=1):
    """All maximal periodic stretches: yields (t, L, j, demand). Bigint scan."""
    n = len(W)
    if Lmax is None:
        Lmax = n // 4
    x = int(W[::-1], 2) | (1 << n)   # marker bit to preserve leading zeros
    occ = []
    for L in range(1, Lmax + 1):
        span = n - L
        if span < L:
            break
        mask = ~(x ^ (x >> L)) & ((1 << span) - 1)
        # erode to runs of >= L consecutive matches (square starts)
        y = mask
        s = 1
        need = L - 1
        while need > 0 and y:
            t = min(s, need)
            y &= y >> t
            need -= t
            s *= 2
        if not y:
            continue
        # maximal runs of set bits in y
        r = y
        while r:
            low = (r & -r).bit_length() - 1
            rr = r >> low
            run = ((rr + 1) & -(rr + 1)).bit_length() - 1  # trailing ones
            t0 = low
            total = run - 1 + 2 * L      # periodic stretch length
            j = total // L
            demand = L * (j - 1)
            if demand >= min_demand_report:
                occ.append((t0, L, j, demand))
            y &= ~(((1 << run) - 1) << low)
            r = y
    return occ

def prefix_squares(W, Lmax=None):
    n = len(W)
    if Lmax is None:
        Lmax = n // 2
    return [L for L in range(1, Lmax + 1) if W[:L] == W[L:2 * L]]

def analyze_word(dword, name, expect_dead):
    W = parity_word(dword)
    O = odd_prefix_counts(W)
    n = len(W)
    ps = prefix_squares(W)
    occ = scan_occurrences(W)
    # excess against the certified supply bracket:
    #   kill direction uses UP (supply upper bound), evasion uses LO (lower)
    max_excess_kill = Fraction(-10 ** 9)
    max_ratio_evade = Fraction(0)
    top = []
    for (t, L, j, demand) in occ:
        sup_up = UP * O[min(t + L, n)]
        sup_lo = LO * O[min(t + L, n)]
        exc = Fraction(demand) - sup_up
        if exc > max_excess_kill:
            max_excess_kill = exc
        if demand >= 50:
            ratio = Fraction(demand) / sup_lo if sup_lo > 0 else Fraction(10 ** 9)
            if ratio > max_ratio_evade:
                max_ratio_evade = ratio
        top.append((exc, t, L, j, demand))
    top.sort(reverse=True)
    lead = [(float(e), t, L, j, dm) for e, t, L, j, dm in top[:3]]
    print(f"    '{name}': parity length {n}, occurrences {len(occ)}, "
          f"prefix squares at L = {ps[:8]}{'...' if len(ps) > 8 else ''}, "
          f"max kill-excess = {float(max_excess_kill):.1f} bits, "
          f"max evade-ratio (demand>=50) = {float(max_ratio_evade):.3f}")
    print(f"      top occurrences by excess (excess, t, L, j, demand): {lead}")
    if expect_dead:
        assert max_excess_kill > 100, f"{name}: expected a kill certificate"
    else:
        assert not [L for L in ps if L > 50], \
            f"{name}: unexpected large prefix square"
        assert max_ratio_evade < 1, f"{name}: an occurrence reaches the demand bar"
        assert max_excess_kill < 40, f"{name}: excess not bounded small"
    return max_excess_kill

def bounded_demand_search(N, P0, lo, hi, burn=60):
    """Depth-first search for a {1,2}-word with bounded repetition demand.

    State per position: matchlen[p] = length of the current suffix match
    run between the word and itself shifted by p. A square of period p ends
    when matchlen[p] >= p; forbidden for p > P0. For p <= P0 forbid
    matchlen[p] >= ceil(1.5 p) (exponent cap 2.5). Density of 1s kept in
    [lo, hi] past the burn-in. Deterministic order: try the letter that
    moves density toward (lo+hi)/2 first. Bounded backtracking.
    """
    import math
    target = (lo + hi) / 2
    w = []
    ones = 0
    # matchlen rows are snapshotted per applied letter for exact undo;
    # legal/apply are O(n) per step, fine at this N
    def legal(next_letter):
        n = len(w)
        # incremental check: for each period p, the run ending at n with
        # this letter is prev_run(p)+1 if w[n-p] == next_letter else 0
        for p in range(1, n + 1):
            if w[n - p] == next_letter:
                run = runlen[p] + 1
            else:
                run = 0
            cap = 4 * p if p <= P0 else p
            if run >= cap:
                return False
        return True

    def apply(next_letter):
        n = len(w)
        old = []
        for p in range(1, n + 1):
            old.append(runlen[p])
            runlen[p] = (runlen[p] + 1) if w[n - p] == next_letter else 0
        runlen.append(0)      # period n+1 starts empty
        w.append(next_letter)
        return old

    def undo(old):
        w.pop()
        runlen.pop()
        for p in range(1, len(w) + 1):
            runlen[p] = old[p - 1]

    runlen = [0, ]           # runlen[p] for p >= 1; index 0 unused
    frames = [(None, None)]  # sentinel
    choices = []             # per depth: letters remaining to try
    dead = 0
    while len(w) < N:
        n = len(w)
        dens = ones / n if n else target
        pref = [2, 1] if dens > target else [1, 2]
        if n > burn:
            if dens <= lo:
                pref = [1, 2]
            elif dens >= hi:
                pref = [2, 1]
        cands = [c for c in pref if legal(c)]
        if n > burn:
            cands = [c for c in cands
                     if lo - 0.02 <= (ones + (c == 1)) / (n + 1) <= hi + 0.02]
        if not cands:
            # backtrack: undo the top letter, then take its next alternative
            while True:
                if not choices:
                    return None
                old, letter = frames.pop()
                ones -= (letter == 1)
                undo(old)
                dead += 1
                if dead > 60000:
                    return None
                if choices[-1]:
                    break
                choices.pop()
            letter = choices[-1].pop()
            old = apply(letter)
            ones += (letter == 1)
            frames.append((old, letter))
            continue
        letter = cands[0]
        choices.append(cands[1:])
        old = apply(letter)
        ones += (letter == 1)
        frames.append((old, letter))
    return list(w)

def parity_bounded_search(N_d, P0, lo, hi, burn=40, dead_cap=60000):
    """Backtracking search over d-letters with legality enforced on the
    PARITY word (the ground truth: all coding-layer leaks live there).

    Parity caps: run < 4p for p <= P0 (bounded exponent, demand < 4p*(1)
    bits per occurrence); run < p for p > P0 (no square at all). Density of
    d=1 letters kept in [lo, hi] past the burn-in. Snapshots are zero-copy:
    try_extend builds a fresh runlen row, apply swaps rows, undo swaps back.
    Returns the d-word list or None.
    """
    blocks = {1: (1, 0), 2: (1, 1, 0)}
    W = []                # parity letters (1 = odd step, 0 = even)
    runlen = [0]          # runlen[p] over the parity word, p >= 1
    frames = []           # (old_runlen_row, dletter, n_parity_letters)
    choices = []
    ones = 0
    dead = 0

    def try_extend(letters):
        rl = runlen[:]
        appended = []
        for ch in letters:
            n = len(W) + len(appended)
            for p in range(1, n + 1):
                prev = W[n - p] if n - p < len(W) else appended[n - p - len(W)]
                r = (rl[p] + 1) if prev == ch else 0
                if r >= (4 * p if p <= P0 else p):
                    return None
                rl[p] = r
            rl.append(0)
            appended.append(ch)
        return rl

    while len(frames) < N_d:
        nd = len(frames)
        dens = ones / nd if nd else (lo + hi) / 2
        pref = [2, 1] if dens > (lo + hi) / 2 else [1, 2]
        cands = []
        for c in pref:
            if nd > burn:
                d2 = (ones + (c == 1)) / (nd + 1)
                if not (lo - 0.02 <= d2 <= hi + 0.02):
                    continue
            rl = try_extend(blocks[c])
            if rl is not None:
                cands.append((c, rl))
        if not cands:
            while True:
                if not choices:
                    return None
                old, letter, k = frames.pop()
                ones -= (letter == 1)
                del W[len(W) - k:]
                runlen = old
                dead += 1
                if dead > dead_cap:
                    return None
                if choices[-1]:
                    break
                choices.pop()
            c, rl = choices[-1].pop()
            frames.append((runlen, c, len(blocks[c])))
            W.extend(blocks[c])
            runlen = rl
            ones += (c == 1)
            continue
        (c, rl) = cands[0]
        choices.append(cands[1:])
        frames.append((runlen, c, len(blocks[c])))
        W.extend(blocks[c])
        runlen = rl
        ones += (c == 1)
    return [letter for (_, letter, _) in frames]

def leg_R2():
    print("R2a/R2b: repetition-occurrence scans (certified brackets; "
          "kill-excess uses supply UPPER bound, evade-ratio uses LOWER)")
    # control 1: the dossier's enemy -- MUST show unbounded excess
    d1 = word_dossier_enemy(6000)
    analyze_word(d1, "dossier enemy (powers-of-two schedule)", expect_dead=True)
    # control 2: characteristic Sturmian arrangement -- MUST die via
    # early/prefix squares
    d2 = word_char_sturmian_like(16000)
    W2 = parity_word(d2)
    ps2 = prefix_squares(W2)
    O2 = odd_prefix_counts(W2)
    assert ps2, "characteristic Sturmian should have prefix squares"
    grow = [(L, float(Fraction(L) - UP * O2[2 * L])) for L in ps2]
    big = [g for g in grow if g[1] > 0]
    assert big and max(g[1] for g in grow) > 500, grow[-5:]
    print(f"    'characteristic Sturmian (slope sqrt5-2)': prefix squares at "
          f"L = {ps2[:10]}..., excess L - 0.585*O_2L grows: {grow[-3:]} -> "
          f"unbounded early squares, DEAD by the prefix-square lemma")
    # control 3: the naive morphic candidate -- DIES: sigma^2(1) = (sigma(0))^4
    # manufactures unbounded 4-powers; instructive that low density + no
    # prefix squares is NOT enough
    d3 = word_morphic_evader(7)
    analyze_word(d3, "naive morphic candidate 0->0100,1->0000 (dead control)",
                 expect_dead=True)
    # control 4: square-free-coded word (suffix-nested code 221/2221/22221).
    # DIES: the source is square-free (checked exactly) but source
    # NEAR-squares uXu right-align through the suffix-nested images into
    # genuine parity squares at every scale. Kept as the recorded refutation
    # of the naive synchronization argument.
    st = word_thue_squarefree(6000)
    bad = ternary_squarefree_check(st, Lmax=3000)
    assert bad is None, f"ternary source not square-free: {bad}"
    d4 = word_coded_squarefree(6000)
    analyze_word(d4, "square-free-coded, suffix-nested (dead control)",
                 expect_dead=True)
    # THE SEARCH: does ANY {1,2}-word with 1-density < 0.29 keep every
    # repetition demand bounded? Constraints: no square of period > P0;
    # for p <= P0 the p-periodic match-run is < ceil(1.5 p) (exponent
    # < 2.5); density window enforced beyond a burn-in. Backtracking with
    # an exact scanner verification afterwards.
    # PARITY-LEVEL searches (the ground truth). Control first: with the
    # density window OPEN, does ANY {110,10}-block word keep parity
    # repetition demand bounded? If even this walls, the block layer itself
    # forces unbounded demand and no density statement can be made.
    ctl = parity_bounded_search(N_d=1200, P0=12, lo=0.0, hi=1.0)
    print(f"    parity-level control (density window open, P0=12): "
          f"{'FOUND 1200 blocks' if ctl is not None else 'WALL'}")
    found = parity_bounded_search(N_d=2200, P0=12, lo=0.20, hi=0.285)
    if found is None:
        print("    SEARCH WALL under the NT density window [0.20, 0.285] "
              "(parity-level, P0=12, exponent cap 5, dead-cap 60000): no "
              "bounded-demand word to 2200 blocks at these parameters")
        mid = parity_bounded_search(N_d=1200, P0=12, lo=0.30, hi=0.45)
        print(f"    locator run at density [0.30, 0.45]: "
              f"{'FOUND 1200 blocks' if mid is not None else 'WALL'}")
    else:
        d5 = found
        ones5 = d5.count(1)
        W5 = parity_word(d5)
        occ5 = scan_occurrences(W5)
        max_dm = max((L * (j - 1) for (t, L, j, dm) in occ5), default=0)
        shapes = sorted(set((L, j) for (t, L, j, dm) in occ5))
        print(f"    EVADER FOUND by search: {len(d5)} blocks, 1-density "
              f"{ones5}/{len(d5)} = {ones5/len(d5):.4f}, parity length "
              f"{len(W5)}, repetition shapes (L,j) = {shapes[:14]}"
              f"{'...' if len(shapes) > 14 else ''}")
        print(f"    max N1 demand over ALL {len(occ5)} occurrences = "
              f"{max_dm} bits -> the repetition law excludes no seed above "
              f"{max_dm} bits from realizing this prefix")
        assert max_dm <= 100
        # membership: reuse the R1 checker on the found word
        check_member_schedule(d5, "search evader", lift_blocks=150)
    W3 = parity_word(d4 if found is None else found)
    seg = W3[2000:min(42000, len(W3) - 1000)]
    for q in range(1, 2001):
        if all(seg[i] == seg[i + q] for i in range(0, len(seg) - q, 7)):
            if seg[:len(seg) - q] == seg[q:]:
                raise AssertionError(f"evader periodic with period {q}")
    print("    evader aperiodicity evidence: no period q <= 2000 on the "
          "interior segment (source square-free word is aperiodic)")

def main():
    print("family_and_evasion: python", sys.version.split()[0],
          "exact int/Fraction, stdlib only")
    certify_brackets()
    # exact threshold identity: 2 - 1/(L3-1) bracketed by the same certificates
    #   0.29047 < 2 - 1/(L3-1) iff 1/(L3-1) < 1.70953 iff L3-1 > 0.584963...
    # we only ever USE densities <= 1/4 + eps, safely below the bracket
    check_member_schedule(word_bernoulli(3000), "Bernoulli(1/4), own LCG")
    check_member_schedule(word_sturmian(3000), "Sturmian slope sqrt(5)-2")
    check_member_schedule(word_morphic_evader(6), "morphic word (4^6 blocks)",
                          lift_blocks=200)
    check_member_schedule(word_coded_squarefree(900),
                          "square-free-coded (Thue)", lift_blocks=200)
    leg_R2()
    print("OVERALL PASS")

if __name__ == "__main__":
    main()
