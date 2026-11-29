#!/usr/bin/env python3
"""Exact checks of each step in the proof of L13484 (kernel floor).

No positive cycle of the shortcut map is known in the family the claim
concerns, so the run exercises the proof on the integer cycles of the maps
x -> (3x + d)/2 (x odd), x -> x/2 (x even) that have the same circuit
structure: k odd steps, then l or l+1 even steps, l = floor(k log2 3) - k.
On such a cycle the proof gives claim (i) with d (2r+1) 2^(z_(2r)) in
place of (2r+1) 2^(z_(2r)), and claim (ii) with d (2r+1) 4^r in place of
(2r+1) 4^r. All arithmetic is exact (integers, Fractions, flint).

Checks:

1. Kernel-vector chain, on sampled gap words (run lengths k up to 32,
   periods m up to 30), from the least circuit start and the start of
   index m // 2 (one start when they coincide), levels r = 1..10, and
   every vector of an LLL-reduced basis of the kernel lattice:
   - the seed identity, in its closed form
     x_0 (1 - 2^(m1) Y_0^m) = -(d c / 3^k) A(Y_0);
   - the vector lies in the kernel lattice; every gamma_n is an integer
     and |gamma_n| <= |q|_1 4^r;
   - I_0 is an integer, and the size bound (A) holds;
   - the valuation floor (F) whenever I_0 is not zero;
   - rigidity: every gamma_n = 0 forces I_0 = 0 and 2r >= m/gcd(m, m1);
   - no carry: Gamma(q) < 2^lam with some gamma_n != 0 forces I_0 != 0,
     and v2(I_0) equals the valuation of the first nonzero term exactly;
   - claim (i) wherever its hypotheses hold;
   - some kernel vector meets the pigeonhole bound max |q_i| < (2r+1) 4^r.
2. Claim (ii) in exact integer form,
   (x_min + d (2r+1) 4^r) 3^((2r+1)k) (2r+1)^2 4^r > 2^(lam (3r+1)),
   on every primitive gap word with a positive cycle (k = 6..9,
   m = 3..13 in the full run) and every r with (2r+1)^2 16^r <= 2^lam
   and 2r < m/gcd(m, m1).
3. Rigidity of the series alone, on every primitive gap word of period
   2..14: the reduced denominator of A(Y)/(1 - 2^(m1) Y^m) has a degree
   that is a positive multiple of m/gcd(m, m1).
4. Control: the no-carry hypothesis is needed. Among vectors with
   Gamma(q) >= 2^lam, some evaluation has I_0 = 0 or v2(I_0) different
   from the valuation of its first nonzero term.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/main.py

Runtime: about 5 s with --quick, about 20 s full.
"""

import random
import sys
from fractions import Fraction
from math import gcd

from flint import fmpq_poly, fmpz_mat

from tools import Checker, evidence_parser

# sampled run lengths, periods, words per pair and levels of check 1
FULL_K = (2, 3, 4, 8, 12, 16, 20, 24, 32)
FULL_M = (9, 10, 14, 21, 30)
QUICK_K = (2, 4, 8, 16)
QUICK_M = (9, 10, 14)
WORDS = 10
MAX_R = 10
# census of check 2 and periods of check 3
FULL_CENSUS_K = range(6, 10)
FULL_CENSUS_M = range(3, 14)
QUICK_CENSUS_K = range(6, 8)
QUICK_CENSUS_M = range(3, 11)
FULL_PERIODS = range(2, 15)
QUICK_PERIODS = range(2, 11)
SEED = 13484


def params(k: int) -> tuple[int, int]:
    """Return (lam, l) for run length k: lam = floor(k log2 3), l = lam - k."""
    lam = (3**k).bit_length() - 1
    return lam, lam - k


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    n = abs(n)
    return (n & -n).bit_length() - 1


def is_primitive(word: list[int]) -> bool:
    """Return whether no proper rotation of the word equals it."""
    m = len(word)
    return not any(
        (m % d == 0) and (word == word[d:] + word[:d]) for d in range(1, m)
    )


def cycle_points(k: int, word: list[int]) -> tuple[list[int], int] | None:
    """Return (x, d) for the integer cycle of the gap word, or None.

    The circuit starts x_i are integers on the map with the odd constant
    d. None is returned when the word has no positive cycle.
    """
    lam, l = params(k)
    m = len(word)
    betas = []
    total = 0
    for start in range(m):
        beta, exponent = 0, 0
        for i in range(m):
            gap = l + word[(start + i) % m]
            beta = 3**k * beta + ((1 << gap) - 1) * (1 << exponent)
            exponent += k + gap
        betas.append(beta)
        total = exponent
    delta = (1 << total) - 3 ** (k * m)
    if delta <= 0:
        return None
    common = delta
    for beta in betas:
        common = gcd(common, beta)
    d = delta // common
    return [((beta // common) << k) - d for beta in betas], d


def kernel_basis(rows: list[list[int]], n: int) -> list[list[int]]:
    """Return an LLL-reduced basis of the integer kernel of the rows."""
    r = len(rows)
    bits = max(abs(entry) for row in rows for entry in row).bit_length()
    weight = 1 << (bits * (r + 1) + 4 * n + 64)
    lattice = [[0] * (n + r) for _ in range(n)]
    for i in range(n):
        lattice[i][i] = 1
        for j in range(r):
            lattice[i][n + j] = weight * rows[j][i]
    basis = []
    for row in fmpz_mat(lattice).lll().tolist():
        row = [int(entry) for entry in row]
        if all(entry == 0 for entry in row[n:]) and any(row[:n]):
            basis.append(row[:n])
    return basis


def sample_word(k: int, m: int, trial: int, rng: random.Random) -> list[int]:
    """Return a primitive gap word of length m with a positive cycle."""
    while True:
        if trial % 2 == 0:
            # near the least density of long gaps that a positive cycle allows
            lam, _ = params(k)
            least = next(
                m1 for m1 in range(m + 1) if (1 << (m * lam + m1)) > 3 ** (k * m)
            )
            m1 = min(m - 1, least + rng.randint(0, 2))
            word = [1] * m1 + [0] * (m - m1)
            rng.shuffle(word)
        else:
            word = [rng.randint(0, 1) for _ in range(m)]
        if is_primitive(word) and (0 < sum(word) < m) and cycle_points(k, word):
            return word


def check_chain(checker: Checker, ks: tuple[int, ...], ms: tuple[int, ...]) -> None:
    """Run check 1 and the control of check 4."""
    rng = random.Random(SEED)
    names = (
        "seed identity",
        "kernel vectors solve the kernel equations",
        "kernel lattice has rank at least r + 1",
        "gamma_n integral, |gamma_n| <= |q|_1 4^r",
        "I_0 is an integer",
        "size bound (A)",
        "valuation floor (F)",
        "rigidity: all gamma_n = 0 forces I_0 = 0 and 2r >= m/gcd(m, m1)",
        "no carry: I_0 != 0 with the first-term valuation",
        "claim (i)",
        "a kernel vector meets the pigeonhole bound",
    )
    bad = dict.fromkeys(names, 0)
    seen = dict.fromkeys(names, 0)
    carries = 0

    def record(name: str, ok: bool) -> None:
        seen[name] += 1
        bad[name] += not ok

    for k in ks:
        lam, _ = params(k)
        p3 = 3**k
        c = p3 - 2**k
        y0 = Fraction(1 << lam, p3)
        ypow = [y0**i for i in range(max(max(ms), 2 * MAX_R) + 1)]
        for m in ms:
            for trial in range(WORDS):
                word = sample_word(k, m, trial, rng)
                xs, d = cycle_points(k, word)
                m1 = sum(word)
                g = gcd(m, m1)
                for start in sorted({min(range(m), key=lambda t: xs[t]), m // 2}):
                    x0 = xs[start]
                    zeta = [word[(start + i) % m] for i in range(m)]
                    prefix = [0]
                    for letter in zeta:
                        prefix.append(prefix[-1] + letter)

                    def z(j: int, prefix: list[int] = prefix) -> int:
                        return (j // m) * m1 + prefix[j % m]

                    a_poly = sum((1 << z(j)) * ypow[j] for j in range(m))
                    record(
                        "seed identity",
                        x0 * (1 - ypow[m] * (1 << m1)) == -Fraction(d * c, p3) * a_poly,
                    )
                    for r in range(1, MAX_R + 1):
                        n = 2 * r + 1
                        rows = [
                            [1 << (z(nn - i) - z(nn - 2 * r)) for i in range(n)]
                            for nn in range(2 * r + 1, 3 * r + 1)
                        ]
                        basis = kernel_basis(rows, n)
                        record("kernel lattice has rank at least r + 1", len(basis) > r)
                        record(
                            "a kernel vector meets the pigeonhole bound",
                            any(
                                max(abs(e) for e in q) < n * 4**r for q in basis
                            ),
                        )
                        for q in basis:
                            record(
                                "kernel vectors solve the kernel equations",
                                all(
                                    sum(q[i] << z(nn - i) for i in range(n)) == 0
                                    for nn in range(2 * r + 1, 3 * r + 1)
                                ),
                            )
                            norm = sum(abs(e) for e in q)
                            p = [
                                sum(q[i] << z(nn - i) for i in range(nn + 1))
                                for nn in range(n)
                            ]
                            q_at = sum(q[i] * ypow[i] for i in range(n))
                            p_at = sum(p[i] * ypow[i] for i in range(n))
                            i0 = p3 ** (2 * r) * (p3 * x0 * q_at + d * c * p_at)
                            record("I_0 is an integer", i0.denominator == 1)
                            i0 = i0.numerator
                            top = 3 * r + 1
                            gs = [
                                sum(q[i] << z(top + nn - i) for i in range(n))
                                for nn in range(m)
                            ]
                            integral = all(
                                gs[nn] % (1 << z(nn + r + 1)) == 0 for nn in range(m)
                            )
                            gamma = [gs[nn] >> z(nn + r + 1) for nn in range(m)]
                            big_gamma = max(abs(e) for e in gamma)
                            record(
                                "gamma_n integral, |gamma_n| <= |q|_1 4^r",
                                integral and (big_gamma <= norm * 4**r),
                            )
                            size = p3**n * norm * (x0 + d * n * (1 << z(2 * r)))
                            record("size bound (A)", abs(i0) < size)
                            floor = lam * top + z(r + 1)
                            if i0 != 0:
                                record("valuation floor (F)", v2(i0) >= floor)
                            if not any(gamma):
                                record(
                                    "rigidity: all gamma_n = 0 forces I_0 = 0"
                                    " and 2r >= m/gcd(m, m1)",
                                    (i0 == 0) and (2 * r * g >= m),
                                )
                                continue
                            first = next(nn for nn in range(m) if gamma[nn])
                            predicted = (
                                lam * top
                                + lam * first
                                + z(first + r + 1)
                                + v2(gamma[first])
                            )
                            if big_gamma < (1 << lam):
                                record(
                                    "no carry: I_0 != 0 with the first-term valuation",
                                    (i0 != 0) and (v2(i0) == predicted),
                                )
                                if 2 * r * g < m:
                                    record("claim (i)", size > (1 << floor))
                            elif (i0 == 0) or (v2(i0) != predicted):
                                carries += 1
    for name in names:
        checker.check(
            f"{name} ({seen[name]} cases)",
            (seen[name] > 0) and (bad[name] == 0),
            f"{bad[name]} of {seen[name]} failed",
        )
    checker.check(
        f"control: outside no carry the first-term valuation can fail ({carries} cases)",
        carries > 0,
    )


def check_explicit(checker: Checker, ks: range, ms: range) -> None:
    """Run check 2: claim (ii) in exact form on a census of integer cycles."""
    cases = bad = 0
    for k in ks:
        lam, _ = params(k)
        for m in ms:
            for code in range(1, (1 << m) - 1):
                word = [(code >> i) & 1 for i in range(m)]
                if not is_primitive(word):
                    continue
                points = cycle_points(k, word)
                if points is None:
                    continue
                xs, d = points
                g = gcd(m, sum(word))
                r = 1
                while (2 * r + 1) ** 2 * 16**r <= (1 << lam):
                    if 2 * r * g < m:
                        n = 2 * r + 1
                        left = (min(xs) + d * n * 4**r) * 3 ** (n * k) * n**2 * 4**r
                        cases += 1
                        bad += left <= (1 << (lam * (3 * r + 1)))
                    r += 1
    scope = f"k = {ks[0]}..{ks[-1]}, m = {ms[0]}..{ms[-1]}"
    checker.check(
        f"claim (ii) in exact form ({cases} cases, {scope})",
        (cases > 0) and (bad == 0),
        f"{bad} of {cases} failed",
    )


def check_rigidity(checker: Checker, periods: range) -> None:
    """Run check 3: the reduced denominator degree of the periodic series."""
    words = bad = shorter = 0
    for m in periods:
        for code in range(1, (1 << m) - 1):
            word = [(code >> i) & 1 for i in range(m)]
            if not is_primitive(word):
                continue
            m1 = sum(word)
            prefix = [0]
            for letter in word:
                prefix.append(prefix[-1] + letter)
            numerator = fmpq_poly([1 << prefix[j] for j in range(m)])
            denominator = fmpq_poly([1] + [0] * (m - 1) + [-(1 << m1)])
            degree = m - numerator.gcd(denominator).degree()
            words += 1
            shorter += degree < m
            bad += (degree < 1) or (degree % (m // gcd(m, m1)) != 0)
    checker.check(
        "rigidity: reduced denominator degree is a positive multiple of"
        f" m/gcd(m, m1) ({words} words, periods {periods[0]}..{periods[-1]},"
        f" {shorter} with degree below m)",
        (words > 0) and (bad == 0),
        f"{bad} of {words} failed",
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    checker = Checker()
    if args.quick:
        check_chain(checker, QUICK_K, QUICK_M)
        check_explicit(checker, QUICK_CENSUS_K, QUICK_CENSUS_M)
        check_rigidity(checker, QUICK_PERIODS)
    else:
        check_chain(checker, FULL_K, FULL_M)
        check_explicit(checker, FULL_CENSUS_K, FULL_CENSUS_M)
        check_rigidity(checker, FULL_PERIODS)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
