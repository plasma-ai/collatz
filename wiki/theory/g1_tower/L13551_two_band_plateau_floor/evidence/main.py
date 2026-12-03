#!/usr/bin/env python3
"""Exact checks of the steps in the proof of L13551 (two-band plateau floor).

The claim bounds from below every positive integer whose orbit begins with
M blocks 1^(o_i) 0^(l_i) whose run lengths stay in two bands. Its proof uses
clause (i) of L13486 through its proof, which this run does not rerun. The
run checks the arithmetic of the proof page on windows of real orbits with
varying run lengths, the constants of its section 7, and the conclusion at
the stated parameters on a few words. Integer and rational arithmetic is
exact; logarithms are taken in ball arithmetic (python-flint arb, 256
bits), where a comparison counts only when it is certain for every real
number in the balls.

Checks:

1. The constants: 2^1584 < 3^1000 < 2^1585; the bounds of (1.4); the two
   rows of the table of section 7, that is k, K_1, R, the bounds on beta
   against (M - 5)/2, the coefficient and the right side of (7.2), and
   the failure of (7.2) at M = 64 and at M = 4096; and the constants of
   section 8.
2. On 300 windows of 7 to 12 blocks with odd runs d - 1, ..., d + 2 and
   even runs 1, 2, 3 (d from 6 to 14, the least positive integer that
   follows each word, found block by block and checked letter by letter):
   the block identity (1.2), the identity (1.3) at every N, the lower
   bound (1.5), the three bounds of Lemma 2.1 and the four of Lemma 2.2.
3. On the same windows, for every degree m from 1 to 3 with a non-zero
   minor vector: the vector is in the kernel of T_m, the four bounds
   (3.1), the two bounds on sizes of Lemma 3.2, the contact N of the pair
   is at least 2m + 1, the number I of Lemma 4.1 lies in Z[1/2], its
   valuation at 2 is at least the bound (4.2) at N, its size is below the
   bound of the proof, and so log|I| - v_2(I) is below the bound that
   (4.1) uses, in its form before the constants; the number
   D^m 3^(K_Q) Q(q) of Lemma 6.1 lies in Z[1/2] with the stated
   valuation; and the bound of Lemma 6.1 on the numerator.
4. Control: at N one above the contact of the pair, the valuation bound
   (4.2) fails for some pairs, so the contact is what gives it.
5. The two differences of the functional F used in Lemma 5.1, as
   identities in exact rationals on 2000 random parameters.
6. The spread of a binary tape about its empirical slope is at most M/4,
   on 2000 random tapes, and equals M/4 on the tape 1^(M/2) 0^(M/2).
7. At d = 600 and M = 64, on six words inside the hypothesis (two with
   both tapes of spread at most one, two with constant tapes, two with
   other run lengths in the bands): W <= d/100, and the least positive
   integer that follows the word has more than dM/25 bits.

What the run does not check: clause (i) of L13486, on which the facts on
convergents rest; the conclusion for all words, which the proof
establishes; and any forced row, since none occurs on the windows of
checks 2 and 3. Finite checks accompany the proof and do not replace it.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13551_two_band_plateau_floor/evidence/main.py

Runtime: a few seconds; --quick uses fewer windows.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction

from flint import arb, ctx, fmpq

from tools import Checker, evidence_parser

SEED = 13551
WINDOWS = 300
QUICK_WINDOWS = 60
IDENTITIES = 2000
TAPES = 2000
MAX_DEGREE = 3


def v2(n: int) -> int:
    """Return the 2-adic valuation of the nonzero integer n."""
    return (n & -n).bit_length() - 1


def vp(w: Fraction, p: int) -> int:
    """Return the p-adic valuation of the nonzero rational w."""
    count = 0
    num, den = w.numerator, w.denominator
    while num % p == 0:
        num //= p
        count += 1
    while den % p == 0:
        den //= p
        count -= 1
    return count


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def least_follower(blocks: list[tuple[int, int]]) -> int:
    """Return the least positive integer whose orbit begins with the blocks."""
    y = z = length = odd = 0
    for o, g in blocks:
        # y + j 2^length has image z + 3^odd j after the letters read so far;
        # the block is followed exactly when 3^o (image + 1) = 2^o mod 2^(o+g)
        modulus = 1 << (o + g)
        j = (-(3**o * z + 3**o - 2**o) * pow(3 ** (odd + o), -1, modulus)) % modulus
        y += j << length
        z += 3**odd * j
        top = 3**o * (z + 1)
        if top % (1 << o) or ((top >> o) - 1) % (1 << g):
            raise ArithmeticError("block congruence not met")
        z = ((top >> o) - 1) >> g
        length += o + g
        odd += o
    return y


def follows(y: int, blocks: list[tuple[int, int]]) -> bool:
    """Return whether the orbit of y begins with the blocks, letter by letter."""
    x = y
    for o, g in blocks:
        for bit in [1] * o + [0] * g:
            if (x & 1) != bit:
                return False
            x = step(x)
    return True


def block_values(y: int, blocks: list[tuple[int, int]]) -> list[int]:
    """Return the values y_0, ..., y_M at the starts of the blocks and after."""
    out = [y]
    for o, g in blocks:
        y = (((3**o * (y + 1)) >> o) - 1) >> g
        out.append(y)
    return out


def log2(x: object) -> arb:
    """Return the base-2 logarithm of a positive number as a ball."""
    if isinstance(x, Fraction):
        x = fmpq(x.numerator, x.denominator)
    return arb(x).log() / arb(2).log()


def ball(x: Fraction) -> arb:
    """Return the rational x as a ball."""
    return arb(fmpq(x.numerator, x.denominator))


def determinant(rows: list[list[Fraction]]) -> Fraction:
    """Return the determinant of a square rational matrix."""
    m = [row[:] for row in rows]
    n = len(m)
    det = Fraction(1)
    for i in range(n):
        pivot = next((r for r in range(i, n) if m[r][i] != 0), None)
        if pivot is None:
            return Fraction(0)
        if pivot != i:
            m[i], m[pivot] = m[pivot], m[i]
            det = -det
        det *= m[i][i]
        for r in range(i + 1, n):
            factor = m[r][i] / m[i][i]
            for c in range(i, n):
                m[r][c] -= factor * m[i][c]
    return det


class Window:
    """The data of section 1 and 2 of the proof page for one word."""

    def __init__(self: Window, d: int, blocks: list[tuple[int, int]],
                 slopes: tuple[Fraction, Fraction] | None = None) -> None:
        """Compute the follower, the tapes and the coefficients.

        The slopes (rho, sigma) default to the empirical ones, cut to [0, 1].
        """
        self.d = d
        self.blocks = blocks
        self.count = len(blocks)
        self.y = least_follower(blocks)
        self.values = block_values(self.y, blocks)
        self.s = [0]
        self.t = [0]
        for o, g in blocks:
            self.s.append(self.s[-1] + g - 1)
            self.t.append(self.t[-1] + o - d)
        m = self.count
        if slopes is None:
            slopes = (min(Fraction(1), max(Fraction(0), Fraction(self.s[m], m))),
                      min(Fraction(1), max(Fraction(0), Fraction(self.t[m], m))))
        self.rho, self.sigma = slopes
        e = [self.s[i] - self.rho * i for i in range(m + 1)]
        f = [self.t[i] - self.sigma * i for i in range(m + 1)]
        self.e, self.f = e, f
        self.e_hi, self.e_lo, self.f_hi, self.f_lo = max(e), min(e), max(f), min(f)
        self.u = Fraction(2, 3) ** d
        self.q = 2 * self.u
        self.v = Fraction(2, 3)
        self.k = [(1 << g) - 1 for _, g in blocks]
        self.h = [Fraction(2) ** self.s[i] * self.v ** self.t[i + 1] * self.k[i]
                  for i in range(m)]
        self.cap_a = [Fraction(2) ** self.s[i] * self.v ** self.t[i] for i in range(m + 1)]
        self.r = self.rho + self.sigma
        self.big_u = self.e_lo + self.f_lo
        self.big_v = self.f_hi + self.sigma
        alpha = arb(3).log() / arb(2).log()
        self.alpha = alpha
        self.delta = alpha - 1
        self.slope = ball(self.rho) - self.delta * ball(self.sigma)
        self.big_e = (ball(self.e_hi) - self.delta * ball(self.f_lo) + 1
                      + ball(self.rho) - self.delta * ball(self.sigma))
        self.big_w = (ball(self.e_hi - self.e_lo)
                      + alpha * (ball(self.f_hi - self.f_lo) + 2))

    def identities(self: Window) -> bool:
        """Check (1.2), (1.3) at every N and (1.5)."""
        z = [y + 1 for y in self.values]
        ok = follows(self.y, self.blocks) and self.y > 0
        for i, (o, g) in enumerate(self.blocks):
            eps, b = o - self.d, g - 1
            ok &= z[i] == (-self.u * self.v**eps * self.k[i]
                           + self.q * Fraction(2) ** b * self.v**eps * z[i + 1])
        bits = self.y.bit_length()
        g_prime = (self.alpha * (self.d + ball(self.sigma)) - (self.d + 1)
                   - ball(self.r))
        for n in range(1, self.count + 1):
            head = sum(self.h[i] * self.q**i for i in range(n))
            ok &= z[0] + self.u * head == self.cap_a[n] * self.q**n * z[n]
            lower = (bits - 1 + g_prime * n - ball(self.e_hi - self.e_lo)
                     - self.delta * ball(self.f_hi - self.f_lo))
            ok &= bool(log2(z[n]) > lower)
        return ok

    def heights(self: Window) -> bool:
        """Check Lemma 2.1 and Lemma 2.2."""
        ok = True
        for i, w in enumerate(self.h):
            ok &= bool(log2(w) <= self.slope * i + self.big_e)
            ok &= vp(w, 2) >= self.r * i + self.big_u
            ok &= -vp(w, 3) <= self.sigma * i + self.big_v
        v_ball, u_ball = ball(self.big_v), ball(self.big_u)
        ok &= bool(self.alpha * v_ball + self.big_e - u_ball <= self.big_w)
        ok &= bool(self.alpha * v_ball - u_ball <= self.big_w)
        ok &= bool(self.big_e - ball(self.e_lo) + self.delta * ball(self.f_hi)
                   <= self.big_w)
        ok &= bool(self.big_e <= self.big_w)
        return ok

    def minor_pair(self: Window, m: int) -> tuple[list[Fraction], list[Fraction]] | None:
        """Return the minor vector of T_m and the numerator P, or None if it is 0."""
        rows = [[self.h[i - j] for j in range(m + 1)] for i in range(m + 1, 2 * m + 1)]
        qhat = []
        for k in range(m + 1):
            minor = [[row[j] for j in range(m + 1) if j != k] for row in rows]
            qhat.append((-1) ** k * determinant(minor))
        if not any(qhat):
            return None
        if any(sum(row[j] * qhat[j] for j in range(m + 1)) != 0 for row in rows):
            raise ArithmeticError("minor vector not in the kernel")
        numer = [sum(qhat[k] * self.h[n - k] for k in range(n + 1)) for n in range(m + 1)]
        return qhat, numer

    def contact(self: Window, qhat: list[Fraction], numer: list[Fraction]) -> int:
        """Return the contact of the pair, capped at the number of blocks."""
        m = len(qhat) - 1
        for n in range(self.count):
            value = sum(qhat[k] * self.h[n - k] for k in range(min(m, n) + 1))
            if n <= m:
                value -= numer[n]
            if value != 0:
                return n
        return self.count

    def rows(self: Window) -> tuple[bool, int, int]:
        """Check Lemmas 3.1, 3.2, 4.1 and 6.1 on the minor pairs; count the controls."""
        ok = True
        pairs = broken = 0
        d, q, u = self.d, self.q, self.u
        big_d = 3**d
        length = self.alpha * d
        z0 = self.y + 1
        for m in range(1, MAX_DEGREE + 1):
            if 2 * m + 1 > self.count:
                break
            pair = self.minor_pair(m)
            if pair is None:
                continue
            pairs += 1
            qhat, numer = pair
            for k, w in enumerate(qhat):
                if w == 0:
                    continue
                index = m * m + k
                ok &= bool(log2(abs(w)) <= ball(Fraction(m, 2)) * log2(m)
                           + self.slope * index + m * self.big_e)
                ok &= vp(w, 2) >= self.r * index + m * self.big_u
                ok &= -vp(w, 3) <= self.sigma * index + m * self.big_v
            for n, w in enumerate(numer):
                if w != 0:
                    ok &= -vp(w, 3) <= self.sigma * (m * m + n) + (m + 1) * self.big_v
            norm = sum(abs(w) * q**k for k, w in enumerate(qhat))
            value_q = sum(w * q**k for k, w in enumerate(qhat))
            value_p = sum(w * q**n for n, w in enumerate(numer))
            norm_bound = (1 + ball(Fraction(m, 2)) * log2(m) + self.slope * m * m
                          + m * self.big_e)
            ok &= bool(log2(norm) < norm_bound)
            if value_p != 0:
                ok &= bool(log2(abs(value_p)) < self.big_e + 1 + log2(norm))
            contact = self.contact(qhat, numer)
            ok &= contact >= 2 * m + 1
            # Lemma 4.1: the number I, its ring, its valuation and its size
            big_k = (self.sigma * (m * m + m) + (m + 1) * self.big_v).__floor__()
            number = big_d ** (m + 1) * 3**big_k * (z0 * value_q + u * value_p)
            ok &= big_k >= 0
            ok &= number.denominator & (number.denominator - 1) == 0
            if number != 0:
                floor_v2 = (d + 1 + self.r) * contact + self.r * m * m + (m + 1) * self.big_u
                ok &= vp(number, 2) >= floor_v2
                # log(z_0 + u 2^(E+1)), which the page bounds by B + 1/100
                head = (ball(Fraction(z0))
                        + ball(u) * 2 * (self.big_e * arb(2).log()).exp()).log() / arb(2).log()
                size = (m + 1) * length + self.alpha * big_k + head + norm_bound
                ok &= bool(log2(abs(number)) < size)
                # the bound that (4.1) uses, before the constants
                l_prime = self.alpha * (d + ball(self.sigma))
                general = (l_prime * m + m * self.big_w + ball(Fraction(m, 2)) * log2(m)
                           + length + self.big_w + 1 + head
                           - ball(d + 1 + self.r) * contact)
                ok &= bool(log2(abs(number)) - vp(number, 2) < general)
                if contact < self.count:
                    next_floor = floor_v2 + d + 1 + self.r
                    broken += vp(number, 2) < next_floor
            # Lemma 6.1: the denominator and the numerator
            k_q = (self.sigma * (m * m + m) + m * self.big_v).__floor__()
            lower = big_d**m * 3**k_q * value_q
            ok &= lower.denominator & (lower.denominator - 1) == 0
            if lower != 0:
                ok &= vp(lower, 2) >= self.r * m * m + m * self.big_u
            residual = Fraction(0)
            for j in range(contact, contact + m):
                coefficient = sum(qhat[k] * self.h[j - k] for k in range(m + 1)
                                  if 0 <= j - k < contact)
                residual += coefficient * q**j
            if residual != 0:
                left = log2(abs(residual) / (self.cap_a[contact] * q**contact))
                ok &= bool(left < ball(Fraction(m, 2)) * log2(m) + self.slope * m * m
                           + m * self.big_e + self.big_w + log2(2 * m))
        return ok, pairs, broken


def random_window(rng: random.Random) -> Window:
    """Return a window with varying odd and even run lengths."""
    d = rng.randint(6, 14)
    count = rng.randint(7, 12)
    blocks = [(d + rng.choice((-1, 0, 0, 1, 1, 2)), rng.choice((1, 1, 2, 2, 3)))
              for _ in range(count)]
    return Window(d, blocks)


def check_constants(checker: Checker) -> None:
    """Check 1: the constants of sections 1, 7 and 8."""
    checker.check("2^1584 < 3^1000 < 2^1585", 2**1584 < 3**1000 < 2**1585)
    lo, hi = Fraction(1584, 1000), Fraction(1585, 1000)
    d = 600
    checker.check(
        "(1.4): 0.584 d - 2 > 0.58 d at d = 600, and 3 < 2 alpha, 1 + 3 alpha < 6",
        ((lo - 1) * d - 2 > Fraction(58, 100) * d) and (2 * lo > 3) and (1 + 3 * hi < 6),
    )
    checker.check(
        "section 7: L - A' + 1.01 + W < 0.6 d, that is 0.595 d + 0.01 < 0.6 d at d = 600",
        (hi - 1) * d - 1 + Fraction(101, 100) + Fraction(d, 100) < Fraction(6, 10) * d,
    )
    two_minus = 2 - hi
    rows = (
        (64, Fraction(1, 100), Fraction(395, 1000), Fraction(1025, 1000), Fraction(252, 100),
         Fraction(102, 1000), Fraction(253, 100), Fraction(226, 1000), Fraction(312, 100)),
        (4096, Fraction(1, 4), Fraction(155, 1000), Fraction(1265, 1000), Fraction(488, 100),
         Fraction(259, 1000), Fraction(490, 100), Fraction(35, 10000), Fraction(672, 100)),
    )
    for left, half_log, k, k1, r_bound, slope, shift, coefficient, right in rows:
        radius = Fraction(6, 10) / k + 1
        # alpha < 1.585 strictly, so 2 - alpha > 0.415
        ok = two_minus >= Fraction(415, 1000)
        ok &= Fraction(415, 1000) - Fraction(1, 100) - half_log >= k
        ok &= Fraction(1005, 1000) + Fraction(1, 100) + half_log <= k1
        ok &= radius < r_bound
        ok &= (Fraction(4, 100) / k < slope) and (1 / (k * d) + r_bound < shift)
        ok &= (slope * left + shift < Fraction(left - 5, 2)) and (slope < Fraction(1, 2))
        ok &= Fraction(33, 100) - Fraction(4, 100) * k1 / k > coefficient
        ok &= k1 * r_bound + Fraction(524, 1000) + (k1 / k - 1) / d < right
        ok &= coefficient * left > right
        checker.check(
            f"section 7, range from M = {left}: k = {float(k)}, K_1 = {float(k1)},"
            f" R < {float(r_bound)}, beta below (M - 5)/2, and (7.2) fails",
            ok,
        )
    checker.check(
        "section 7: 3 <= 0.005 d, 1 + 0.02 d + d/2 <= 0.524 d and 6 <= 0.01 d at d = 600",
        (Fraction(5, 1000) * d >= 3) and (1 + Fraction(52, 100) * d <= Fraction(524, 1000) * d)
        and (Fraction(d, 100) >= 6),
    )
    checker.check(
        "section 8: (1 + alpha)/400 <= 0.0065 and 0.0065 * 6400 + 3.17 <= 64, 2 alpha < 3.17",
        ((1 + hi) / 400 <= Fraction(65, 10000))
        and (Fraction(65, 10000) * 6400 + Fraction(317, 100) <= 64)
        and (2 * hi <= Fraction(317, 100)),
    )


def check_windows(checker: Checker, rng: random.Random, windows: int) -> None:
    """Checks 2, 3 and 4: the identities, the heights and the rows on windows."""
    bad_identity = bad_height = bad_rows = pairs = broken = 0
    for _ in range(windows):
        window = random_window(rng)
        bad_identity += not window.identities()
        bad_height += not window.heights()
        ok, found, control = window.rows()
        bad_rows += not ok
        pairs += found
        broken += control
    checker.check(
        f"{windows} windows with varying run lengths: (1.2), (1.3) at every N and (1.5)",
        bad_identity == 0,
        f"{bad_identity} windows failed",
    )
    checker.check(
        f"{windows} windows: the bounds of Lemma 2.1 and of Lemma 2.2",
        bad_height == 0,
        f"{bad_height} windows failed",
    )
    checker.check(
        f"{windows} windows, degrees 1 to {MAX_DEGREE}: (3.1), Lemma 3.2, the number I of"
        " Lemma 4.1 and the two bounds of Lemma 6.1",
        (bad_rows == 0) and (pairs >= windows),
        f"{bad_rows} windows failed, {pairs} pairs",
    )
    checker.check(
        "control: one above the contact, the valuation bound (4.2) fails for some pairs",
        broken > 0,
        f"{broken} pairs",
    )


def check_functional(checker: Checker, rng: random.Random) -> None:
    """Check 5: the two differences of F in Lemma 5.1."""
    bad = 0
    for _ in range(IDENTITIES):
        a_prime = Fraction(rng.randint(600, 900)) + Fraction(rng.randint(0, 200), 100)
        g_prime = Fraction(rng.randint(1, 500), 7)
        l_prime = a_prime + g_prime
        const = Fraction(rng.randint(0, 5000), 3)
        theta = [Fraction(0)]
        for _ in range(80):
            theta.append(theta[-1] + Fraction(rng.randint(0, 40), 9))

        def functional(n: int, m: int, a_prime: Fraction = a_prime,
                       l_prime: Fraction = l_prime, const: Fraction = const,
                       theta: list[Fraction] = theta) -> Fraction:
            """Return F(n, m) with the given slopes, constant and Theta."""
            return a_prime * n - l_prime * m - const - theta[m]

        low = rng.randint(0, 30)
        mid = rng.randint(low, 40)
        first = (functional(low + mid + 1, low) - functional(2 * mid + 1, mid)
                 == g_prime * (mid - low) + theta[mid] - theta[low])
        beta = rng.randint(low, 40)
        half = rng.randint(beta + 2, 79)
        second = (functional(low + half, low) - functional(2 * beta + 1, beta)
                  == a_prime * (half - beta - 1) + g_prime * (beta - low)
                  + theta[beta] - theta[low])
        bad += not (first and second)
    checker.check(
        f"{IDENTITIES} random parameters: the two differences of F in Lemma 5.1",
        bad == 0,
        f"{bad} failed",
    )


def spread(tape: list[int]) -> Fraction:
    """Return the spread of a binary tape about its empirical slope."""
    count = len(tape)
    slope = Fraction(sum(tape), count)
    total, values = 0, [Fraction(0)]
    for i, bit in enumerate(tape):
        total += bit
        values.append(total - slope * (i + 1))
    return max(values) - min(values)


def check_tapes(checker: Checker, rng: random.Random) -> None:
    """Check 6: the spread of a binary tape is at most M/4."""
    bad = 0
    for _ in range(TAPES):
        count = rng.randint(2, 200)
        weight = rng.random()
        tape = [int(rng.random() < weight) for _ in range(count)]
        bad += spread(tape) > Fraction(count, 4)
    checker.check(f"{TAPES} random binary tapes: spread at most M/4", bad == 0,
                  f"{bad} tapes failed")
    checker.check("the tape 1^32 0^32 has spread exactly 64/4",
                  spread([1] * 32 + [0] * 32) == 16)


def sturmian(count: int, slope: Fraction) -> list[int]:
    """Return the binary tape with prefix sums floor(slope i)."""
    return [(slope * (i + 1)).__floor__() - (slope * i).__floor__() for i in range(count)]


def check_instances(checker: Checker) -> None:
    """Check 7: the conclusion on six words at d = 600, M = 64."""
    d, count = 600, 64
    zero = [0] * count
    eps_other = [(-1 if i % 16 == 3 else 1 if i % 16 == 11 else 0) for i in range(count)]
    gap_other = [(1 if i % 8 == 5 else 0) for i in range(count)]
    # each word: the tape of the odd runs with its slope sigma, then the tape of
    # the even runs with its slope rho
    third, fifth = Fraction(1, 3), Fraction(2, 5)
    words = {
        "odd-run tape of slope 1/3, even-run tape of slope 2/5": (
            sturmian(count, third), third, sturmian(count, fifth), fifth),
        "odd-run tape of slope 7/9, even-run tape of slope 1/7": (
            sturmian(count, Fraction(7, 9)), Fraction(7, 9),
            sturmian(count, Fraction(1, 7)), Fraction(1, 7)),
        "constant runs d and 1": (zero, Fraction(0), zero, Fraction(0)),
        "constant runs d + 1 and 2": ([1] * count, Fraction(1), [1] * count, Fraction(1)),
        "odd runs d - 1, d, d + 1": (eps_other, Fraction(0), zero, Fraction(0)),
        "odd runs d - 1, d, d + 1 and even runs 1, 2": (
            eps_other, Fraction(0), gap_other, Fraction(1, 8)),
    }
    for name, (eps, sigma, gaps, rho) in words.items():
        blocks = [(d + eps[i], 1 + gaps[i]) for i in range(count)]
        window = Window(d, blocks, (rho, sigma))
        inside = bool(window.big_w <= fmpq(d, 100))
        bits = window.y.bit_length()
        checker.check(
            f"d = 600, M = 64, {name}: W <= d/100 and the least follower has"
            f" {bits} bits, above dM/25 = 1536",
            inside and follows(window.y, blocks) and (window.y >= 2 ** 1536),
            f"W = {window.big_w}, bits = {bits}",
        )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    rng = random.Random(SEED)
    check_constants(checker)
    check_windows(checker, rng, QUICK_WINDOWS if args.quick else WINDOWS)
    check_functional(checker, rng)
    check_tapes(checker, rng)
    check_instances(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
