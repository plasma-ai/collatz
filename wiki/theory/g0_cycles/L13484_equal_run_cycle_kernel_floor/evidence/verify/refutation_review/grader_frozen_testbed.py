#!/usr/bin/env python3
"""Grader's measurements on the frozen evidence's own testbed (L13484).

The frozen evidence's check 1 draws its gap words with a fixed seed. This
program redraws exactly the same words with the frozen sampling code
(params, v2, is_primitive, cycle_points, kernel_basis and sample_word are
copied from the extracted evidence/main.py with only their docstrings and
comments removed) and measures what the review's findings assert about
that evidence:

  G1. how many circuit starts each sampled word is checked from (the
      evidence says "two circuit starts each");
  F1. in how many "claim (i)" cases of check 1 the additive d-term alone,
      and the x_0-term alone, exceeds the right side 2^(lam(3r+1)+z(r+1));
      and the same for the "claim (ii) in exact form" cases of check 2,
      on the frozen census with the frozen cycle generator;
  F6. how the control's deviating evaluations split into v2(I_0) above the
      first-term valuation, below it, and I_0 = 0.

It also recounts, by the Moebius formula for binary Lyndon words, the
necklace and word counts of checks 2 and 3 (F7). All arithmetic is exact.
With --quick it measures the testbed of the frozen evidence's --quick run
instead. Exit status 0 means every recomputed total equals the frozen
evidence's in the same mode.
"""

import random
import sys
from fractions import Fraction
from math import gcd

from flint import fmpz_mat

FULL_K = (2, 3, 4, 8, 12, 16, 20, 24, 32)
FULL_M = (9, 10, 14, 21, 30)
QUICK_K = (2, 4, 8, 16)
QUICK_M = (9, 10, 14)
WORDS = 10
MAX_R = 10
SEED = 13484


# --- copied from the extracted evidence/main.py, docstrings removed --------
def params(k: int) -> tuple[int, int]:
    lam = (3**k).bit_length() - 1
    return lam, lam - k


def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1


def is_primitive(word: list[int]) -> bool:
    m = len(word)
    return not any(
        (m % d == 0) and (word == word[d:] + word[:d]) for d in range(1, m)
    )


def cycle_points(k: int, word: list[int]) -> tuple[list[int], int] | None:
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
    while True:
        if trial % 2 == 0:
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
# --------------------------------------------------------------------------


def lyndon_count(n: int) -> int:
    """Number of binary Lyndon words of length n (Moebius formula)."""
    def mobius(x: int) -> int:
        result, p = 1, 2
        while p * p <= x:
            if x % p == 0:
                x //= p
                if x % p == 0:
                    return 0
                result = -result
            p += 1
        return -result if x > 1 else result
    total = sum(mobius(e) * 2 ** (n // e) for e in range(1, n + 1) if n % e == 0)
    assert total % n == 0
    return total // n


def main() -> int:
    quick = "--quick" in sys.argv[1:]
    ks, ms = (QUICK_K, QUICK_M) if quick else (FULL_K, FULL_M)
    census_ks, census_ms = (range(6, 8), range(3, 11)) if quick else (range(6, 10), range(3, 14))
    print("mode:", "--quick" if quick else "full")
    rng = random.Random(SEED)
    words = one_start = starts_total = 0
    claim_i = dterm_alone = xterm_alone = 0
    control = {"above": 0, "below": 0, "zero": 0}
    no_carry = rigidity = 0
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
                starts = sorted({min(range(m), key=lambda t: xs[t]), m // 2})
                words += 1
                starts_total += len(starts)
                one_start += len(starts) == 1
                for start in starts:
                    x0 = xs[start]
                    zeta = [word[(start + i) % m] for i in range(m)]
                    prefix = [0]
                    for letter in zeta:
                        prefix.append(prefix[-1] + letter)

                    def z(j: int, prefix: list[int] = prefix) -> int:
                        return (j // m) * m1 + prefix[j % m]

                    for r in range(1, MAX_R + 1):
                        n = 2 * r + 1
                        rows = [
                            [1 << (z(nn - i) - z(nn - 2 * r)) for i in range(n)]
                            for nn in range(2 * r + 1, 3 * r + 1)
                        ]
                        for q in kernel_basis(rows, n):
                            norm = sum(abs(e) for e in q)
                            p = [
                                sum(q[i] << z(nn - i) for i in range(nn + 1))
                                for nn in range(n)
                            ]
                            q_at = sum(q[i] * ypow[i] for i in range(n))
                            p_at = sum(p[i] * ypow[i] for i in range(n))
                            i0 = p3 ** (2 * r) * (p3 * x0 * q_at + d * c * p_at)
                            assert i0.denominator == 1
                            i0 = i0.numerator
                            top = 3 * r + 1
                            gs = [
                                sum(q[i] << z(top + nn - i) for i in range(n))
                                for nn in range(m)
                            ]
                            gamma = [gs[nn] >> z(nn + r + 1) for nn in range(m)]
                            big_gamma = max(abs(e) for e in gamma)
                            floor = lam * top + z(r + 1)
                            if not any(gamma):
                                rigidity += 1
                                continue
                            first = next(nn for nn in range(m) if gamma[nn])
                            predicted = (
                                lam * top + lam * first + z(first + r + 1)
                                + v2(gamma[first])
                            )
                            if big_gamma < (1 << lam):
                                no_carry += 1
                                if 2 * r * g < m:
                                    claim_i += 1
                                    factor = p3**n * norm
                                    dterm = factor * d * n * (1 << z(2 * r))
                                    dterm_alone += dterm > (1 << floor)
                                    xterm_alone += factor * x0 > (1 << floor)
                            elif i0 == 0:
                                control["zero"] += 1
                            elif v2(i0) > predicted:
                                control["above"] += 1
                            elif v2(i0) < predicted:
                                control["below"] += 1
    print(f"G1: {words} sampled words, {starts_total} (word, start) pairs, "
          f"{one_start} words checked from one start only")
    print(f"F1: claim (i) cases {claim_i}; decided by the d-term alone {dterm_alone}; "
          f"by the x_0-term alone {xterm_alone}")
    print(f"F6: control deviations {sum(control.values())}: above {control['above']}, "
          f"below {control['below']}, I_0 = 0 {control['zero']}")
    print(f"    (no-carry cases {no_carry}, all-gamma-zero cases {rigidity})")
    # F1 for check 2: the frozen census, with the frozen cycle generator
    census = census_dterm = census_xterm = 0
    for k in census_ks:
        lam, _ = params(k)
        for m in census_ms:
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
                        factor = 3 ** (n * k) * n**2 * 4**r
                        right = 1 << (lam * (3 * r + 1))
                        census += 1
                        census_dterm += d * n * 4**r * factor > right
                        census_xterm += min(xs) * factor > right
                    r += 1
    print(f"F1: check 2 cases {census}; decided by the d-term alone {census_dterm}; "
          f"by the x_min-term alone {census_xterm}")
    lyndon = {n: lyndon_count(n) for n in range(2, 15)}
    necklaces = sum(lyndon.values())
    word_total = sum(n * lyndon[n] for n in lyndon)
    quick_words = sum(n * lyndon[n] for n in range(2, 11))
    print(f"F7: binary Lyndon words of length 2..14: {necklaces}; "
          f"with rotations {word_total}; length 2..10 with rotations {quick_words}")
    # totals the frozen run of the same mode printed
    if quick:
        frozen = (228, 2190, 7898, 3827, 22, 2439)
    else:
        frozen = (861, 16661, 36947, 8700, 90, 51146)
    expected = (starts_total == frozen[0], claim_i == frozen[1], no_carry == frozen[2],
                rigidity == frozen[3], sum(control.values()) == frozen[4],
                census == frozen[5], word_total == 32474, quick_words == 1964)
    print("totals equal the frozen evidence's:", all(expected), expected)
    return 0 if all(expected) else 1


if __name__ == "__main__":
    sys.exit(main())
