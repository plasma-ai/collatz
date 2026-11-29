#!/usr/bin/env python3
"""Certified constants and finite checks for L13495 (H1 residence exponent).

The claim concerns divergent orbits of the shortcut map that satisfy H1.
No such orbit is known, and the orbits a computer can follow reach 1: on
them H1 fails and every stretch of values below a ceiling is short. So
this run does not test the claim. It checks the constants the pages
print, the steps of the proof that hold on every orbit, the H1 step on a
formal word that satisfies H1, and controls that fail when a hypothesis
is dropped. Integers are exact. Real constants are balls (python-flint
arb, 256 bits): a comparison counts only when it is certain for every
real number in the balls. Finite checks accompany the proof; they do not
replace it.

Notation: alpha = log2 3, p = 1/alpha, q = (p - 2/5)/(3/5),
l1 = -log2 q, l0 = -log2(1 - q), H2(z) = -z log2 z - (1-z) log2(1-z),
s* = (3/5) H2(q), g(f) = (1 - f) H2((p - f)/(1 - f)) for 0 <= f < p. On an
orbit x_t = T^t(n): w_t = x_t mod 2, d_t = v2(x_t + 1),
D_t = max_(h >= 0) (3 d_(t+h) - 2h), and t is pd when D_t = 3 d_t.

Checks:

1. Constants. The integer certificates 3^5 < 2^8, 3^7 > 2^10,
   3^631 > 2^1000 and 3^231 5^369 2^580 > 8^600. Enclosures of p, q,
   H2(q), s*, 1/s* and g(0) = H2(p) inside the decimals the pages print;
   q < 1/2; the identity (p - 2/5) l1 + (1 - p) l0 = s*; q equal to the
   constant rho* of THEOREM D and that theorem's dimension limit equal to
   s*; g(2/5) = s*; g decreasing on a grid; the root f* of g(f) = 1/2 by
   certified bisection, and mu* = 1/f* - 1 with
   alpha - 1 < mu* < 3/2 < 1/(alpha - 1); the price per letter
   1/128 + (p - 2/5) log2(8/3) + (1 - p) log2(8/5) < 59/100 of the
   finite lemma; the constants of the formal word (gamma < 3/2 and the
   two margins).
2. Steps that hold on every orbit, exactly, on real orbits: the run law;
   the recursion for D_t against the direct future maximum (sampled);
   0 <= D_t and 2^(D_t) <= (x_t + 1)^3; 0 <= D_t + 2 - D_(t+1) <= 5 [t pd];
   on every interval [b, b+N) of the orbit prefix, 5 #pd >= 2N + D_b -
   D_(b+N), the confined form 8 * 2^(2N - 5 #pd) <= (3X + 3)^3 with X the
   interval maximum, the cylinder identity 2^N x_(b+N) = 3^O x_b + C and
   the ones bound 2 * 3^O <= 2^N (3X + 1). Exhaustively for L = 1..12 on
   [1, 2^(L+2)]: equal parity words of length L imply congruence modulo
   2^L.
3. The collision chain on stretches of real orbits, with c_r taken as the
   number of pd times of depth below r in the stretch (H1 gives a
   constant there): distinct windows; the coding inequality
   M log2 M <= sum of prices; on every offset class, the ones bound on
   each shifted class, every pd time of depth >= r starting 1^r, and the
   pd count; and the final inequality
   log2 M <= L (1/r + s*) + L Err / M, all certified.
4. The midpoint congruences of the finite lemma at every interior time of
   real orbit prefixes, for k = 6, 12, 20. And a second check by a
   different construction: for every pair of six-letter words, a positive
   midpoint built from the two congruences whose past and future replay
   as those words.
5. The formal word of the proof page at base depth 4000, cells drawn
   pseudo-randomly with a fixed seed: the segment-end band
   beta log2(i+1) <= (alpha - 1) S_i - (100 - 37 alpha) M_i
   < beta log2(i+1) + 100 - 37 alpha; m_i >= 56,
   100 m_i < gamma d_i + 100 and the margin Delta_i = 3 d_(i+1) - 200 m_i
   > 484 at every segment; and, by a direct suffix-maximum scan of the
   scores 3 v_t - 2t (v_t the run of ones starting at t), no pd position
   in any gap and the pd positions of each run exactly those of depth at
   least Delta_i / 5, the least of them at least 97. The scan is exact on
   the prefix of S segments, of length W: every score at a position u >= W
   is at most 3 d_(S+1) - 2W, the score at W. A run position of segment i
   scores at most its segment's first, 3 d_i - 2 s_i; a gap position scores
   at most 111 - 2u < 3 d_i - 2 s_i, since gap runs have at most 37 ones
   and 111 < 5 d_i; and 3 d_i - 2 s_i decreases with i, since d increases
   by at most 1 per segment and a segment has more than d_i >= 1000 letters.
6. Controls. At base depth 1000 the same word has pd positions of depth
   at most 2, so the H1 step (every pd position starts 1^r) fails there
   for r = 3. On every real orbit a pd time of depth 0 occurs in the
   late half (H1 fails). On the cycle 1, 2 the windows repeat and the
   coding inequality fails (distinct values dropped). For the map
   G(x) = x/2 (x even), x + 2 (x odd), 1 and 3 have the same parity word
   of length 8 and are not congruent modulo 2^8 (the 3x+1 form dropped).

What the run does not check: the claim, which concerns orbits no
computation reaches; the limits taken in the proof; the reduction to the
finite lemma, which is a proof, and the finite lemma itself, which is
open. No published theorem is used, so none is rerun.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13495_h1_residence_exponent/evidence/main.py

Runtime: about 1 s with --quick (four orbits with intervals up to 300,
150 segments of each formal word), about 3 s full (twelve orbits with
intervals up to 1200, 1500 segments of each word).
"""

import random
import sys

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

# decimals the pages print; each is a truncation, the value lies in
# [x, x + 10^-k) for a k-digit decimal x
PRINTED = {
    "p": "0.6309297535",
    "q": "0.3848829226",
    "H2(q)": "0.9614177966",
    "s*": "0.5768506779",
    "1/s*": "1.7335508792",
    "H2(p)": "0.9499555271",
    "f*": "0.4516320444",
    "mu*": "1.2141918",
    "price": "0.58484",
}
# orbit starts of the exact tests; three 200-bit and three 64-bit starts
# are added from the seed
FIXED_STARTS = [27, 77031, 837799, 63728127, 2**60 - 1, 2**100 - 1]
QUICK_STARTS = [27, 77031, 837799, 2**60 - 1]
ORBIT_SEED = 20261129
FULL_CAP = 1200
QUICK_CAP = 300
# block lengths of the collision chain
CHAIN_R = (4, 8)
# lengths of the midpoint congruence check
MIDPOINT_K = (6, 12, 20)
# lengths of the exhaustive parity-word check
TERRAS_L = range(1, 13)
# formal word
WORD_SEED = 1129
FULL_SEGMENTS = 1500
QUICK_SEGMENTS = 150
BETA = fmpq(39, 20)
# certified bisection for the root f* of g(f) = 1/2
BISECT_STEPS = 180


def log2(value: arb | fmpq | int) -> arb:
    """Return the base-2 logarithm as a ball."""
    return arb(value).log() / arb(2).log()


def entropy(z: arb) -> arb:
    """Return the binary entropy H2(z), logarithms to base 2."""
    return -(z * log2(z) + (1 - z) * log2(1 - z))


def truncated(value: arb, text: str) -> bool:
    """Return whether value lies in [x, x + 10^-k) for the decimal x of text."""
    whole, _, digits = text.partition(".")
    scale = 10 ** len(digits)
    low = fmpq(int(whole + digits), scale)
    return bool(value >= low) and bool(value < low + fmpq(1, scale))


class Constants:
    """The real constants of the claim, as balls."""

    def __init__(self) -> None:
        """Compute every constant from alpha = log2 3."""
        self.alpha = log2(3)
        self.p = 1 / self.alpha
        self.q = (self.p - fmpq(2, 5)) / fmpq(3, 5)
        self.l1 = -log2(self.q)
        self.l0 = -log2(1 - self.q)
        self.star = fmpq(3, 5) * entropy(self.q)

    def g(self, f: fmpq | arb) -> arb:
        """Return g(f) = (1 - f) H2((p - f)/(1 - f)) for 0 <= f < p."""
        f = arb(f)
        return (1 - f) * entropy((self.p - f) / (1 - f))


def check_constants(checker: Checker, c: Constants) -> tuple[fmpq, fmpq]:
    """Check section 1 and return the bracket [lo, hi] of f*."""
    print("1. constants")
    checker.check("3^5 < 2^8 (alpha < 8/5)", 3**5 < 2**8)
    checker.check("3^7 > 2^10 (alpha > 10/7, so q < 1/2)", 3**7 > 2**10)
    checker.check("3^631 > 2^1000 (p < 631/1000)", 3**631 > 2**1000)
    checker.check(
        "3^231 5^369 2^580 > 8^600 (231 alpha + 369 log2 5 > 1220)",
        3**231 * 5**369 * 2**580 > 8**600,
    )
    half = fmpq(1, 2)
    values = {
        "p": c.p,
        "q": c.q,
        "H2(q)": entropy(c.q),
        "s*": c.star,
        "1/s*": 1 / c.star,
        "H2(p)": c.g(0),
    }
    for name, value in values.items():
        checker.check(
            f"{name} = {PRINTED[name]}...",
            truncated(value, PRINTED[name]),
            value.str(20),
        )
    checker.check("q < 1/2, so l1 > l0", bool(c.q < half) and bool(c.l1 > c.l0))
    identity = (c.p - fmpq(2, 5)) * c.l1 + (1 - c.p) * c.l0 - c.star
    checker.check(
        "(p - 2/5) l1 + (1 - p) l0 = (3/5) H2(q), to 2^-200",
        bool(abs(identity) < arb(2) ** -200),
    )
    checker.check(
        "g(2/5) = s*, to 2^-200",
        bool(abs(c.g(fmpq(2, 5)) - c.star) < arb(2) ** -200),
    )
    # THEOREM D: rho* = (5 - 2 alpha)/(3 alpha), and the limit
    # lam H2(rho*)/(lam + 1 - rho* alpha) with lam = alpha - 1
    lam = c.alpha - 1
    rho = (5 - 2 * c.alpha) / (3 * c.alpha)
    limit = lam * entropy(rho) / (lam + 1 - rho * c.alpha)
    checker.check(
        "THEOREM D: rho* = q and its dimension limit = s*, to 2^-200",
        bool(abs(rho - c.q) < arb(2) ** -200)
        and bool(abs(limit - c.star) < arb(2) ** -200),
    )
    grid = [fmpq(63 * i, 4000) for i in range(41)]
    falling = all(bool(c.g(a) > c.g(b)) for a, b in zip(grid, grid[1:]))
    checker.check("g strictly decreasing on 41 grid points of [0, 63/100]", falling)
    lo, hi = fmpq(2, 5), half
    bracket = bool(c.g(lo) > half) and bool(c.g(hi) < half)
    for _ in range(BISECT_STEPS):
        mid = (lo + hi) / 2
        value = c.g(mid)
        if value > half:
            lo = mid
        elif value < half:
            hi = mid
        else:
            bracket = False
            break
    root = arb((lo + hi) / 2, (hi - lo) / 2)
    mu = 1 / root - 1
    checker.check(
        f"g(f*) = 1/2 at f* = {PRINTED['f*']}... (bracket of width 2^-{BISECT_STEPS})",
        bracket and truncated(root, PRINTED["f*"]),
        root.str(20),
    )
    checker.check(
        f"mu* = 1/f* - 1 = {PRINTED['mu*']}..., inside (alpha - 1, 3/2)",
        truncated(mu, PRINTED["mu*"])
        and bool(mu > c.alpha - 1)
        and bool(mu < fmpq(3, 2)),
        mu.str(20),
    )
    checker.check(
        "3/2 < 1/(alpha - 1), so the weight 3/2 lies in the range of the remark",
        bool(fmpq(3, 2) < 1 / (c.alpha - 1)),
    )
    price = (
        fmpq(1, 128)
        + (c.p - fmpq(2, 5)) * log2(fmpq(8, 3))
        + (1 - c.p) * log2(fmpq(8, 5))
    )
    checker.check(
        f"finite lemma: price per letter {PRINTED['price']}... < 59/100",
        truncated(price, PRINTED["price"]) and bool(price < fmpq(59, 100)),
        price.str(20),
    )
    checker.check(
        "finite lemma: (1 + alpha)/2 > 41/100",
        bool((1 + c.alpha) / 2 > fmpq(41, 100)),
    )
    den = 100 - 37 * c.alpha
    gamma = 100 * (c.alpha - 1) / den
    checker.check("formal word: gamma = 100(alpha - 1)/(100 - 37 alpha) < 3/2",
                  bool(gamma < fmpq(3, 2)))
    checker.check(
        "formal word: (3 - 2 gamma) 4000 - 200 > 484",
        bool((3 - 2 * gamma) * 4000 - 200 > 484),
    )
    checker.check(
        "formal word: (gamma/100) 4000 - (39/20)/(100 - 37 alpha) - 1 > 55",
        bool(gamma * 40 - BETA / den - 1 > 55),
    )
    checker.check(
        "formal word: at base 1000 the bound (3 - 2 gamma) 1000 - 200 is negative",
        bool((3 - 2 * gamma) * 1000 - 200 < 0),
    )
    return lo, hi


def orbit(n: int) -> list[int]:
    """Return the orbit of n under T up to and including its first 1."""
    xs = [n]
    while xs[-1] != 1:
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x & 1 else x // 2)
    return xs


def v2(m: int) -> int:
    """Return the 2-adic valuation of the positive integer m."""
    return (m & -m).bit_length() - 1


def ladder(xs: list[int]) -> tuple[list[int], list[int], list[int], list[bool]]:
    """Return letters, depths, D values and pd flags along the orbit.

    After its final 1 the orbit continues 2, 1, 2, ...: the scores from
    the final 1 are 3, -2, -1, -6, ..., so D = 3 there and D = 1 at the 2
    after it (list index len(xs)).
    """
    w = [x & 1 for x in xs]
    d = [v2(x + 1) for x in xs]
    size = len(xs)
    big_d = [0] * (size + 1)
    big_d[size] = 1
    for t in range(size - 1, -1, -1):
        big_d[t] = max(3 * d[t], big_d[t + 1] - 2)
    pd = [big_d[t] == 3 * d[t] for t in range(size)]
    return w, d, big_d, pd


def check_orbit_steps(xs: list[int], cap: int) -> dict[str, int]:
    """Check the steps of section 2 on one orbit; return failure counts."""
    w, d, big_d, pd = ladder(xs)
    size = len(xs)
    bad = dict.fromkeys(
        ("run", "recursion", "bounds", "increment", "count", "confined",
         "cylinder", "ones"), 0
    )
    tail_w = w + [0, 1] * 8
    tail_d = d + [0, 1] * 8
    for t in range(size):
        if d[t] >= 1:
            bad["run"] += not (all(tail_w[t + i] == 1 for i in range(d[t]))
                               and tail_w[t + d[t]] == 0)
        bad["bounds"] += not (big_d[t] >= 0 and (1 << big_d[t]) <= (xs[t] + 1) ** 3)
        inc = big_d[t] + 2 - big_d[t + 1]
        bad["increment"] += not (0 <= inc <= (5 if pd[t] else 0))
    for t in range(0, size, max(1, size // 200)):
        direct = max(3 * tail_d[t + h] - 2 * h for h in range(len(tail_d) - t))
        bad["recursion"] += direct != big_d[t]
    prefix_pd = [0]
    for t in range(size):
        prefix_pd.append(prefix_pd[-1] + pd[t])
    upper = min(size - 1, cap)
    intervals = 0
    for b in range(upper):
        top = 0
        carry = 0
        odd = 0
        power = 1
        for n in range(1, upper - b + 1):
            t = b + n - 1
            top = max(top, xs[t])
            if w[t]:
                carry = 3 * carry + (1 << (n - 1))
                odd += 1
                power *= 3
            npd = prefix_pd[b + n] - prefix_pd[b]
            bad["count"] += 5 * npd < 2 * n + big_d[b] - big_d[b + n]
            excess = 2 * n - 5 * npd
            if excess >= 0:
                bad["confined"] += 8 * (1 << excess) > (3 * top + 3) ** 3
            bad["cylinder"] += (1 << n) * xs[b + n] != power * xs[b] + carry
            bad["ones"] += 2 * power > (1 << n) * (3 * top + 1)
            intervals += 1
    bad["intervals"] = intervals
    bad["late_shallow"] = int(any(pd[t] and d[t] == 0 for t in range(size // 2, size)))
    return bad


def parity_word(y: int, length: int) -> int:
    """Return the parity word of y of the given length, letter t as bit t."""
    word = 0
    for t in range(length):
        if y & 1:
            word |= 1 << t
            y = (3 * y + 1) // 2
        else:
            y //= 2
    return word


def check_terras(length: int) -> bool:
    """Check on [1, 2^(length+2)] that equal words imply congruence mod 2^length."""
    residues: dict[int, set[int]] = {}
    for y in range(1, 1 << (length + 2)):
        residues.setdefault(parity_word(y, length), set()).add(y % (1 << length))
    return all(len(found) == 1 for found in residues.values())


def prices(c: Constants, r: int) -> list[arb]:
    """Return -log2 Q_r(z) for a block z of length r with k ones, k = 0..r."""
    out = []
    for k in range(r + 1):
        mass = fmpq(1, 2) * c.q**k * (1 - c.q) ** (r - k)
        if k == r:
            mass += fmpq(1, 2)
        out.append(-log2(mass))
    return out


def check_chain(
    c: Constants, xs: list[int], b: int, n: int, r: int
) -> dict[str, bool] | None:
    """Check the collision chain of section 3 on the stretch [b, b+n)."""
    w, d, _, pd = ladder(xs)
    top = max(xs[b:b + n])
    bits = top.bit_length()
    window = r * -(-bits // r)
    starts = n - window + 1
    if starts < 2:
        return None
    out = dict.fromkeys(("distinct", "ones", "deep", "count", "coding", "final"), True)
    words = {tuple(w[s:s + window]) for s in range(b, b + starts)}
    out["distinct"] = len(words) == starts
    block_ones = [sum(w[t:t + r]) for t in range(b, b + n - r + 1)]
    shallow = sum(1 for t in range(b, b + n - r + 1) if pd[t] and d[t] < r)
    table = prices(c, r)
    counts = [0] * (r + 1)
    for j in range(window // r):
        first = b + j * r
        cls = range(first, first + starts)
        for t in cls:
            counts[block_ones[t - b]] += 1
        all_one = sum(1 for t in cls if block_ones[t - b] == r)
        deep = sum(1 for t in cls if pd[t] and d[t] >= r)
        out["deep"] &= all_one >= deep
        for i in range(r):
            ones = sum(w[first + i:first + i + starts])
            out["ones"] &= 2 * 3**ones <= (1 << starts) * (3 * top + 1)
        npd = sum(1 for t in cls if pd[t])
        excess = 2 * starts - 5 * npd
        out["count"] &= excess < 0 or 8 * (1 << excess) <= (3 * top + 3) ** 3
    total = sum(counts[k] * table[k] for k in range(r + 1))
    out["coding"] = bool(starts * log2(starts) <= total)
    err = c.p * (c.l1 - c.l0) * log2(fmpq(3 * top + 1, 2)) + c.l1 * (
        fmpq(3, 5) * log2(fmpq(3 * top + 3, 2)) + shallow
    )
    out["final"] = bool(
        log2(starts) <= window * (fmpq(1, r) + c.star) + window * err / starts
    )
    return out


def carry(word: list[int]) -> int:
    """Return C_z = sum_i z_i 2^i 3^(number of ones of z after i)."""
    value = 0
    for i, letter in enumerate(word):
        if letter:
            value = 3 * value + (1 << i)
    return value


def check_midpoints(xs: list[int], k: int) -> tuple[int, int]:
    """Check both congruences at every interior time; return (times, failures)."""
    w = [x & 1 for x in xs]
    times = bad = 0
    for t in range(k, len(xs) - k):
        past, future = w[t - k:t], w[t:t + k]
        j = sum(past)
        ok = ((1 << k) * xs[t] - carry(past)) % 3**j == 0
        ok = ok and (3 ** sum(future) * xs[t] + carry(future)) % (1 << k) == 0
        times += 1
        bad += not ok
    return times, bad


def chart(word: int, length: int) -> tuple[int, int]:
    """Return (3^(ones), C) for the word, letter t as bit t."""
    odds = 0
    value = 0
    for t in range(length):
        if (word >> t) & 1:
            odds += 1
            value = 3 * value + (1 << t)
    return 3**odds, value


def replay(x: int, length: int) -> tuple[int, int]:
    """Return (parity word of x, T^length(x))."""
    word = 0
    for t in range(length):
        if x & 1:
            word |= 1 << t
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return word, x


def check_gluing(k: int) -> tuple[int, int]:
    """Build a positive midpoint for each pair of k-letter words.

    Return (pairs, failures). The midpoint solves both congruences by the
    Chinese remainder theorem; its past start and both halves are replayed.
    """
    dyadic = 1 << k
    charts = [chart(word, k) for word in range(dyadic)]
    bad = 0
    for past, (ternary, past_carry) in enumerate(charts):
        past_class = past_carry * pow(dyadic, -1, ternary) % ternary
        for future, (mult, offset) in enumerate(charts):
            future_class = -offset * pow(mult, -1, dyadic) % dyadic
            lift = (past_class - future_class) * pow(dyadic, -1, ternary) % ternary
            middle = future_class + dyadic * lift
            if middle == 0:
                middle = dyadic * ternary
            start, rem = divmod(dyadic * middle - past_carry, ternary)
            ok = rem == 0 and start > 0
            ok = ok and replay(start, k) == (past, middle)
            ok = ok and replay(middle, k)[0] == future
            bad += not ok
    return dyadic**2, bad


def schedule(c: Constants, base: int, segments: int) -> tuple[list[int], list[int]]:
    """Return d_i and m_i for i = 1..segments+1 (list index i - 1)."""
    den = 100 - 37 * c.alpha
    d = []
    m = []
    total = 0
    previous = 0
    for i in range(1, segments + 2):
        root = 0
        while (1 << ((root + 1) ** 2)) <= i + 1:
            root += 1
        d.append(base + root)
        total += base + root
        level = ((c.alpha - 1) * total - BETA * log2(i + 1)) / den
        floor = level.floor().unique_fmpz()
        if floor is None:
            raise ArithmeticError(f"integer part of Y_{i} is not certified")
        m.append(int(floor) - previous)
        previous = int(floor)
    return d, m


def build_runs(
    d: list[int], m: list[int], segments: int, rng: random.Random
) -> tuple[list[tuple[int, int, int, bool]], int]:
    """Return the runs of ones and the length of the word.

    A run is (start, length, segment index, whether it is the run 1^(d_i)).
    """
    runs = []
    position = 0
    for i in range(segments):
        runs.append((position, d[i], i, True))
        position += d[i]
        for _ in range(m[i]):
            ones = sorted(rng.sample(range(1, 99), 37))
            first = previous = ones[0]
            for place in ones[1:] + [None]:
                if place is not None and place == previous + 1:
                    previous = place
                    continue
                runs.append((position + first, previous - first + 1, i, False))
                if place is not None:
                    first = previous = place
            position += 100
    return runs, position


def scan_word(
    runs: list[tuple[int, int, int, bool]], end: int, future: int, segments: int
) -> tuple[list[int], list[int], list[int]]:
    """Return, per segment, the run's pd count and least pd depth, and the gap pd count.

    A position u has score 3 v_u - 2u, v_u the run of ones starting at u.
    The scan runs from the end with best = the largest score after the
    current position, starting from the bound future for positions >= end.
    """
    run_pd = [0] * segments
    least = [0] * segments
    gap_pd = [0] * segments
    best = future
    upto = end
    for start, length, segment, anchor in reversed(runs):
        low = start + length
        if low < upto:
            limit = (-best) // 2 if best <= 0 else -1
            gap_pd[segment] += max(0, min(upto - 1, limit) - low + 1)
            best = max(best, -2 * low)
        head = 3 * length - 2 * start
        if head >= best:
            last = min(length - 1, (head - best) // 5)
            if anchor:
                run_pd[segment] = last + 1
                least[segment] = length - last
            else:
                gap_pd[segment] += last + 1
        best = max(best, head)
        upto = start
    return run_pd, least, gap_pd


def check_word(
    checker: Checker, c: Constants, base: int, segments: int, control: bool
) -> None:
    """Build the formal word at one base depth and check section 5 or 6."""
    d, m = schedule(c, base, segments)
    runs, end = build_runs(d, m, segments, random.Random(WORD_SEED))
    future = 3 * d[segments] - 2 * end
    run_pd, least, gap_pd = scan_word(runs, end, future, segments)
    margins = [3 * d[i + 1] - 200 * m[i] for i in range(segments)]
    gamma = 100 * (c.alpha - 1) / (100 - 37 * c.alpha)
    values = sorted(set(m[:segments]))
    print(f"  base {base}: {segments} segments, {end} letters, m in {values},"
          f" margins {min(margins)}..{max(margins)}, least pd depth {min(least)},"
          f" gap pd positions {sum(gap_pd)}")
    if control:
        checker.check(
            f"control, base {base}: some margin Delta_i <= 111",
            min(margins) <= 111,
        )
        checker.check(
            f"control, base {base}: a pd position of depth <= 2, so the H1 step"
            " fails at r = 3",
            min(least) <= 2,
        )
        return
    den = 100 - 37 * c.alpha
    band = True
    total = cells = 0
    for i in range(segments):
        # segment i + 1 ends with S = total and M = cells
        total += d[i]
        cells += m[i]
        level = (c.alpha - 1) * total - den * cells
        low = BETA * log2(i + 2)
        band = band and bool(level >= low) and bool(level < low + den)
    checker.check(
        f"base {base}: segment-end band beta log2(i+1) <= (alpha - 1) S_i"
        " - (100 - 37 alpha) M_i < beta log2(i+1) + 100 - 37 alpha",
        band,
    )
    checker.check(
        f"base {base}: m_i >= 56 and 100 m_i < gamma d_i + 100 at every segment",
        all(m[i] >= 56 and bool(100 * m[i] - 100 < gamma * d[i])
            for i in range(segments)),
    )
    checker.check(
        f"base {base}: Delta_i = 3 d_(i+1) - 200 m_i > 484 at every segment",
        min(margins) > 484,
        f"least margin {min(margins)}",
    )
    checker.check(f"base {base}: no pd position in any gap", sum(gap_pd) == 0)
    expected = [d[i] - (-(-margins[i] // 5)) + 1 for i in range(segments)]
    checker.check(
        f"base {base}: pd positions of each run are those of depth >= Delta_i / 5",
        run_pd == expected
        and all(least[i] == -(-margins[i] // 5) for i in range(segments)),
    )
    checker.check(f"base {base}: least pd depth >= 97", min(least) >= 97)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    c = Constants()
    check_constants(checker, c)

    print("2. steps that hold on every orbit")
    if args.quick:
        starts, cap = QUICK_STARTS, QUICK_CAP
    else:
        rng = random.Random(ORBIT_SEED)
        starts = FIXED_STARTS + [rng.getrandbits(200) | 1 for _ in range(3)]
        starts += [rng.getrandbits(64) for _ in range(3)]
        cap = FULL_CAP
    totals: dict[str, int] = {}
    for n in starts:
        bad = check_orbit_steps(orbit(n), cap)
        for key, value in bad.items():
            totals[key] = totals.get(key, 0) + value
    scope = f"{len(starts)} orbits"
    every = f"{len(starts)} orbits, {totals['intervals']} intervals"
    labels = {
        "run": "run law: d_t >= 1 gives d_t ones and then a zero"
        f" ({scope}, every time)",
        "recursion": "D_t = max(3 d_t, D_(t+1) - 2) equals the direct future maximum"
        f" ({scope}, sampled times)",
        "bounds": f"0 <= D_t and 2^(D_t) <= (x_t + 1)^3 ({scope}, every time)",
        "increment": f"0 <= D_t + 2 - D_(t+1) <= 5 [t pd] ({scope}, every time)",
        "count": f"5 #pd >= 2N + D_b - D_(b+N) ({every})",
        "confined": f"8 * 2^(2N - 5 #pd) <= (3X + 3)^3 ({every})",
        "cylinder": f"2^N x_(b+N) = 3^O x_b + C ({every})",
        "ones": f"2 * 3^O <= 2^N (3X + 1) ({every})",
    }
    for key, label in labels.items():
        checker.check(label, totals[key] == 0, f"{totals[key]} failures")
    checker.check(
        "equal parity words of length L imply congruence mod 2^L, L = 1..12",
        all(check_terras(length) for length in TERRAS_L),
    )
    checker.check(
        "control: every orbit has a pd time of depth 0 in its late half (H1 fails)",
        totals["late_shallow"] == len(starts),
    )

    print("3. the collision chain on stretches of real orbits")
    chain_starts = starts[3:6] if not args.quick else starts[1:4]
    stretches = 0
    chain_bad: dict[str, int] = {}
    for n in chain_starts:
        xs = orbit(n)
        size = len(xs) - 1
        for b, length in ((0, size), (size // 2, size - size // 2)):
            for r in CHAIN_R:
                result = check_chain(c, xs, b, length, r)
                if result is None:
                    continue
                stretches += 1
                for key, ok in result.items():
                    chain_bad[key] = chain_bad.get(key, 0) + (not ok)
    chain_labels = {
        "distinct": "the windows of length L are distinct",
        "coding": "M log2 M <= sum of prices under the product law",
        "ones": "ones bound on every shifted offset class",
        "deep": "every pd time of depth >= r starts 1^r",
        "count": "pd count on every offset class",
        "final": "log2 M <= L (1/r + s*) + L Err / M",
    }
    for key, label in chain_labels.items():
        checker.check(
            f"{label} ({stretches} stretches)",
            stretches > 0 and chain_bad[key] == 0,
            f"{chain_bad.get(key)} failures",
        )
    # control: the cycle 1, 2 repeats its windows; values are not distinct
    cycle = [1, 2] * 100
    table = prices(c, 2)
    words = [tuple(x & 1 for x in cycle[s:s + 2]) for s in range(len(cycle) - 1)]
    total = sum(table[sum(word)] for word in words)
    checker.check(
        f"control: on the cycle 1, 2 the {len(words)} windows take {len(set(words))}"
        " values and M log2 M > sum of prices",
        len(set(words)) < len(words) and bool(len(words) * log2(len(words)) > total),
    )
    # control: G(x) = x/2 (x even), x + 2 (x odd) has distinct values, one word
    g_orbit = [1]
    for _ in range(20):
        x = g_orbit[-1]
        g_orbit.append(x // 2 if x % 2 == 0 else x + 2)
    same = all(g_orbit[s] & 1 for s in range(len(g_orbit)))
    checker.check(
        "control: for G the values 1 and 3 have the same parity word of length 8"
        " and differ modulo 2^8",
        same and len(set(g_orbit)) == len(g_orbit) and (3 - 1) % 2**8 != 0,
    )

    print("4. the midpoint congruences")
    times = bad = 0
    for n in starts:
        xs = orbit(n)
        for k in MIDPOINT_K:
            found, failed = check_midpoints(xs, k)
            times += found
            bad += failed
    checker.check(
        f"both congruences at every interior time ({times} times, k = 6, 12, 20)",
        times > 0 and bad == 0,
        f"{bad} failures",
    )
    pairs, failed = check_gluing(6)
    checker.check(
        f"a positive midpoint for each of the {pairs} pairs of six-letter words",
        pairs == 4096 and failed == 0,
        f"{failed} failures",
    )

    print("5. the formal word, and 6. its control")
    segments = QUICK_SEGMENTS if args.quick else FULL_SEGMENTS
    check_word(checker, c, 4000, segments, control=False)
    check_word(checker, c, 1000, segments, control=True)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
