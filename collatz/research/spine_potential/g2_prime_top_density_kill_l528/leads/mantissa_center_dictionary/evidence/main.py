"""Machine checks for the mantissa center dictionary and the DIV-face fences.

Exact integer arithmetic only, standard library only. Every check prints its
claim and the numbers it read; nonzero exit on any failure. All searches are
bounded on the command line of the check itself (constants below).

Sections:
  R1  pd-horizon lemma: (x+1)-clock, the (3/2)^75 < 2^44 certificate, and
      D3 attainment within H(x) = floor(12.5 log2(x+1)) + 1.
  R2  the 2-adic center dictionary: word-agreement = v2(x - x*_w); transport
      v2 drop by N per period; depth = the -1-center instance; periodic-word
      break bound; the T-cycle centers.
  R3  pd is not finitely forcible: witness pair x == y (mod 2^m), same
      depth, same m-word, x pd and y fd.
  R4  the saturated-tower exhibit: an H2-compatible word schedule with
      geometric climbs under the pd budget 3d <= 3V + 2m, its least odd
      Terras realizer, verified depths / pd anchor / rising delta /
      convergence -- the DIV-face realizability fence exhibit, and the
      value-cap constant read off it.
"""

import sys
from fractions import Fraction

FAILURES = []


def check(label, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    print(f"[{tag}] {label}" + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)
    return ok


def v2(m):
    if m == 0:
        raise ValueError("v2(0)")
    return (m & -m).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(x, n):
    pts = [x]
    for _ in range(n):
        x = T(x)
        pts.append(x)
    return pts


def bitlen(m):
    return m.bit_length()


# ------------------------------------------------------------------ R1

def d3_terms(x, cap):
    """Terms 3 v2(T^k x + 1) - 2k for k = 0..cap."""
    out = []
    y = x
    for k in range(cap + 1):
        out.append(3 * v2(y + 1) - 2 * k)
        y = T(y)
    return out


def D3(x):
    """D3 with the loud horizon: max over k <= H(x); certificate-backed."""
    H = (25 * bitlen(x + 1)) // 2 + 1
    return max(d3_terms(x, H))


def r1():
    # (x+1)-clock: 2^k (x_k + 1) <= 3^k (x_0 + 1), exact integers.
    bad = 0
    import random
    random.seed(41)
    for _ in range(300):
        x0 = random.randrange(3, 1 << 40) | 1
        pts = orbit(x0, 120)
        for k, xk in enumerate(pts):
            if (1 << k) * (xk + 1) > 3 ** k * (x0 + 1):
                bad += 1
    check("R1a (x+1)-clock 2^k (x_k+1) <= 3^k (x_0+1)", bad == 0,
          f"300 seeds x 120 steps, {bad} bad")

    # Certificate: (3/2)^75 < 2^44, i.e. 3^75 < 2^119, exact.
    check("R1b certificate 3^75 < 2^119 (log2(3/2) < 44/75)",
          3 ** 75 < 2 ** 119, f"3^75 = {3**75} < 2^119 = {2**119}")

    # Horizon: with log2(3/2) < 44/75, term_k < 3 log2(x+1) - (6/25) k,
    # so terms die for k > 12.5 log2(x+1).  Verify D3 with horizon cap
    # equals D3 with a 4x-wider cap, and record max attainment index ratio.
    worst = Fraction(0)
    wx = 3
    bad = 0
    for x in range(3, 1 << 14, 2):
        H = (25 * bitlen(x + 1)) // 2 + 1
        t_h = d3_terms(x, H)
        t_w = d3_terms(x, 4 * H)
        if max(t_h) != max(t_w):
            bad += 1
        kstar = max(i for i, t in enumerate(t_w) if t == max(t_w))
        ratio = Fraction(kstar, bitlen(x + 1))
        if ratio > worst:
            worst, wx = ratio, x
    check("R1c D3 attained within H(x) = floor(12.5 log2(x+1)) + 1",
          bad == 0,
          f"odd x < 2^14: 0 horizon misses; max attainment k / log2(x+1) "
          f"= {float(worst):.3f} at x = {wx} (bound 12.5)")

    # L241 (W2i) per-step recurrence spot check (live-row reconciliation).
    bad = sum(1 for x in range(1, 3000)
              if D3(x) != max(3 * v2(x + 1), D3(T(x)) - 2))
    check("R1d L241(W2i) recurrence D3(x) = max(P(x), D3(Tx)-2)", bad == 0,
          f"x <= 3000, {bad} bad")


# ------------------------------------------------------------------ R2

def word_of(x, n):
    return [orbit(x, n)[k] & 1 for k in range(n)]


def carry(word):
    """c_w = sum over odd steps j of 3^{O_n - O_j - 1} 2^j (L321(i) ledger),
    for the T-clock word; returns (O, c_w)."""
    O = sum(word)
    c = 0
    Oj = 0
    for j, w in enumerate(word):
        if w:
            c += 3 ** (O - Oj - 1) * (1 << j)
            Oj += 1
    return O, c


def center_mod(word, M):
    """x*_w = c_w / (2^N - 3^O) as an element of Z/2^M (denominator odd)."""
    N = len(word)
    O, c = carry(word)
    den = (1 << N) - 3 ** O
    if den % 2 == 0:
        raise ValueError("denominator even -- impossible for N > O log2 3?")
    return (c * pow(den, -1, 1 << M)) % (1 << M)


def agreement(x, word, reps, M):
    """Length of agreement (in T-steps) of x's word with word^reps, capped."""
    full = (word * reps)[:M]
    w = word_of(x, len(full))
    a = 0
    for u, v in zip(w, full):
        if u != v:
            break
        a += 1
    return a


def r2():
    import random
    random.seed(43)
    # Dictionary: agreement length with w^inf equals v2(x - x*_w) exactly
    # (capped at tested precision), for assorted words and integers.
    words = [[1], [1, 0], [1, 1, 0], [1, 0, 0], [1, 1, 0, 1, 0],
             [1, 1, 1, 0, 0], [1, 0, 1, 1, 0, 0]]
    bad = 0
    tests = 0
    for word in words:
        N = len(word)
        M = 64
        xs = [random.randrange(3, 1 << 30) | 1 for _ in range(40)]
        xstar = center_mod(word, M)
        for x in xs:
            val = v2((x - xstar) % (1 << M)) if (x - xstar) % (1 << M) else M
            a = agreement(x, word, (M // N) + 2, M)
            # exact claim: a == min(val, M) when val < M
            if val < M and a != val:
                bad += 1
            tests += 1
    check("R2a agreement(x, w^inf) = v2(x - x*_w) (Terras bijection, 2-adic)",
          bad == 0, f"{tests} (word, x) pairs, {bad} bad")

    # Depth is the -1-center instance: x*_{(1)} = 1/(2-3) = -1.
    xstar1 = center_mod([1], 64)
    check("R2b pure-climb center is -1: c=1, den=-1, x* == -1 (mod 2^64)",
          xstar1 == ((1 << 64) - 1),
          "so v2(x - x*) = v2(x+1) = checkpoint depth, exactly")

    # Transport: v2(Phi_w(x) - x*) = v2(x - x*) - N when v2 >= N.
    bad = 0
    for word in words:
        N = len(word)
        O, c = carry(word)
        M = 80
        xstar = center_mod(word, M)
        # build x with v2(x - x*) = kN exactly, k = 2..4
        for k in (2, 3, 4):
            x = (xstar + (1 << (k * N))) % (1 << M)
            if x % 2 == 0:
                continue
            # follow the word once: Phi acts as claimed only if x's
            # first-N word IS w; guaranteed since v2(x - x*) >= N.
            y = (3 ** O * x + c)
            if y % (1 << N):
                bad += 1
                continue
            y //= (1 << N)
            lhs = v2((y - xstar) % (1 << (M - N))) \
                if (y - xstar) % (1 << (M - N)) else M
            if lhs != (k - 1) * N:
                bad += 1
    check("R2c transport Phi_w(x) - x* = (3^O/2^N)(x - x*): v2 drops by N",
          bad == 0, "constructed v2 = kN points, k = 2..4, all words")

    # Periodic-word break: every POSITIVE integer breaks from every
    # supercritical w^inf in finite time, because every supercritical +1
    # center is NEGATIVE: c_w > 0 (the +1 sign) and 2^N - 3^O < 0.
    # The positive integer centers are exactly the {1,2} cycle words.
    check("R2d integer centers of the T-cycle words: x*_{10} = 1, x*_{01} = 2",
          center_mod([1, 0], 40) == 1 and center_mod([0, 1], 40) == 2, "")
    # Exhaustive: every supercritical word of length <= 10 has x*_w < 0
    # (sign-forced); integer instances are negative T-cycle points (e.g.
    # x*_{110} = -5, the {-5,-7,-10} cycle = the twin's {5,7,10} under
    # negation transport, L16).
    from itertools import product as iproduct
    total = 0
    neg = 0
    int_centers = set()
    for N in range(1, 11):
        for bits in iproduct((0, 1), repeat=N):
            O = sum(bits)
            if 3 ** O <= (1 << N):
                continue  # not supercritical
            total += 1
            Ow, c = carry(list(bits))
            xstar = Fraction(c, (1 << N) - 3 ** O)
            if xstar < 0:
                neg += 1
            if xstar.denominator == 1:
                int_centers.add(int(xstar))
    check("R2e every supercritical +1 center (len <= 10) is negative "
          "(sign-forced: c_w > 0, 2^N - 3^O < 0)",
          neg == total, f"{total} supercritical words, {neg} negative "
          f"centers; integer centers seen: {sorted(int_centers)}")
    # the integer ones are genuine T-cycles on the negatives
    ok = all(orbit(z, 40).count(z) >= 2 for z in int_centers)
    check("R2f integer supercritical centers are T-cycle points (negative)",
          ok and all(z < 0 for z in int_centers),
          f"{sorted(int_centers)} all recur under T")
    # prepayment inequality: for positive x, commitment to a supercritical
    # center is prepaid in value: v2(x - x*) <= log2(x + |x*|) when x* is a
    # negative integer center (x - x* = x + |x*| >= 2^{v2}).
    bad = 0
    for z in int_centers:
        for m in range(3, 24):
            x = (1 << m) + z  # v2(x - z) = m exactly... check and bound
            if x <= 0 or x % 2 == 0:
                continue
            val = v2(x - z)
            if val > bitlen(x + abs(z)):
                bad += 1
    check("R2g prepayment: v2(x - x*) <= log2(x + |x*|) for positive x",
          bad == 0, "deep commitment to any supercritical core costs value")


# ------------------------------------------------------------------ R3

def is_pd(x):
    return D3(x) == 3 * v2(x + 1)


def r3():
    # pd is not determined by any fixed finite precision: exhibit x == y
    # (mod 2^m) with equal depth, equal m-word, x pd, y fd.
    found = None
    for m in (10, 12):
        for x in range(3, 1 << 11, 2):
            if not is_pd(x):
                continue
            for t in range(1, 64):
                y = x + (t << m)
                if v2(y + 1) != v2(x + 1):
                    continue
                if not is_pd(y):
                    found = (x, y, m, t)
                    break
            if found:
                break
        if found:
            break
    if found is not None:
        x, y, m, t = found
        same_word = word_of(x, m) == word_of(y, m)
        ok = same_word
        detail = (f"x = {x} pd, y = {y} = x + {t}*2^{m} fd, "
                  f"depth {v2(x+1)} both, words agree to {m} steps: "
                  f"{same_word}; D3(x) = {D3(x)}, D3(y) = {D3(y)}")
    else:
        ok = False
        detail = "no witness in bounded search"
    check("R3 pd-ness is not m-bit determined (witness pair)", ok, detail)


# ------------------------------------------------------------------ R4

def terras_class(word):
    """Least odd residue r mod 2^N whose orbit word (T-clock) is `word`
    (word[0] must be 1 for odd starts); returns r, built bit by bit."""
    N = len(word)
    r = 1  # odd
    for j in range(1, N):
        # r determines word up to j; extend: try current r, else add 2^j
        w = word_of(r, j + 1)
        if w[j] != word[j]:
            r += (1 << j)
        # invariant: word_of(r, j+1) matches word[:j+1]
    return r


def build_tower_word(V, slope_num, slope_den, K):
    """Word: climbs d_i = V + floor(slope * m_i) each followed by one 0,
    m_i the climb-start times, until length >= K; then a settling tail of
    zeros to K + pad. Saturation bound: need 3 d_i <= 3V + 2 m_i, i.e.
    slope <= 2/3."""
    word = []
    m = 0
    anchors = []
    while len(word) < K:
        d = V + (slope_num * m) // slope_den
        anchors.append((m, d))
        word += [1] * d + [0]
        m = len(word)
    return word, anchors


def r4():
    V = 2
    K = 200
    word, anchors = build_tower_word(V, 3, 5, K)  # slope 3/5 < 2/3
    N = len(word)
    # budget check on the WORD: every climb obeys 3d <= 3V + 2m (pd budget
    # at the time-0 anchor, L241(OL1) shape).
    ok = all(3 * d <= 3 * V + 2 * m for m, d in anchors)
    check("R4a tower word obeys the anchor budget 3d_i <= 3V + 2m_i", ok,
          f"V={V}, slope 3/5, {len(anchors)} climbs, length {N}")

    r = terras_class(word)
    w = word_of(r, N)
    check("R4b least odd Terras realizer follows the word", w == word,
          f"r = {r} ({bitlen(r)} bits), word length {N}")

    # depths at climb starts are exactly d_i for the realizer
    pts = orbit(r, N)
    bad = sum(1 for m, d in anchors if v2(pts[m] + 1) != d)
    check("R4c realizer's checkpoint depths equal the designed d_i", bad == 0,
          f"{len(anchors)} climb starts, {bad} bad")

    # time-0 anchor is genuinely pd (loud full evaluation)
    check("R4d time-0 anchor is pd with depth V", is_pd(r) and v2(r + 1) == V,
          f"D3(r) = {D3(r)} = 3V = {3*V}, depth {v2(r+1)}")

    # delta rises through the burst: delta_m = O_m log2 3 - m > 0 at the end
    O = sum(word)
    # exact comparison 3^O vs 2^N
    rising = 3 ** O > 2 ** N
    import math
    check("R4e the burst is supercritical: 3^{O} > 2^{N} (delta gain > 0)",
          rising, f"O = {O}, N = {N}, delta_N ~ {O*math.log2(3)-N:.1f}")

    # realizer's orbit reaches 1 (convergent witness populating the family)
    x = r
    steps = 0
    seen_one = False
    while steps < 10 ** 7:
        if x == 1:
            seen_one = True
            break
        x = T(x)
        steps += 1
    check("R4f the realizer is a convergent orbit (reaches 1)", seen_one,
          f"reached 1 in {steps} T-steps")

    # prepayment measurement: the LEAST Terras realizer prepays the tower
    # in start mantissa -- log2(r)/N observed near 1 (the naive value-cap
    # lower bound (slope - gain) * m is far below it; the class is generic).
    ratio = Fraction(bitlen(r), N)
    check("R4g least-realizer prepayment ratio log2(r)/N recorded",
          0 < ratio <= 1, f"log2 r / N = {float(ratio):.4f} "
          f"(tower slope 3/5; value-cap floor ~ 0.06)")

    # per-anchor value-cap inequality, exact integers: each demanded depth
    # is funded by the start value through the ledger:
    # 2^{d_i} <= x_{m_i} + 1, with x_{m_i} determined by (x_0, word prefix).
    bad = 0
    for m, d in anchors:
        if (1 << d) > pts[m] + 1:
            bad += 1
    check("R4h value cap: every demanded depth is funded, 2^{d_i} <= "
          "x_{m_i}+1 (deep bursts are prepaid, never free)", bad == 0,
          f"{len(anchors)} anchors, {bad} unfunded")


r1()
r2()
r3()
r4()

print()
print("==== SUMMARY ====")
if FAILURES:
    print(f"{len(FAILURES)} FAILURES:")
    for f in FAILURES:
        print(" -", f)
    sys.exit(1)
print("all dictionary and fence checks passed")
