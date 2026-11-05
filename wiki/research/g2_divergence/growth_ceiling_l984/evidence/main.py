"""Exact finite checks for the growth-ceiling research page; --quick shortens.

Run from the repository root with uv run --no-sync python and this path.
Uses exact integers, fractions, numpy integer arrays and tools.Checker;
writes no files. The default run takes under half a minute and --quick a
few seconds. It checks:

1. the canonical density-one word w_lin = 1 0 11 0 111 0 ...: its 2-adic
   seed reproduces w_lin, equals -(1 + T_q(4/3))/2 with q = 2/3, and is
   not a positive integer below 2^2048 (2^512 with --quick);
2. the Tschakaloff pair of L774's shape for T_q at Y = 4/3: exact order
   2n + 1, remainder valuation n(3n+1)/2 + 2(2n+1), and the Liouville
   margin, largest at n = 17 and negative for 35 <= n <= 60 (n <= 40
   with --quick);
3. the window identity behind the real shadow on sample orbits;
4. the window-density survey: for every start x_0 with 2^(b-1) <= x_0 < 2^b,
   4 <= b <= 20 (4 <= b <= 14 with --quick), the largest O_t/t over
   t >= A log_2(x_0 + 1), with witness rows pinned.
The page's mathematical statements rest on its arguments; these checks
cover only the finite facts it quotes.
"""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np

from tools import Checker, evidence_parser

Q = Fraction(2, 3)
U = Fraction(4, 3)


def wlin(length: int) -> list[int]:
    """Return the first ``length`` letters of 1 0 11 0 111 0 ...."""
    word: list[int] = []
    run = 1
    while len(word) < length:
        word += [1] * run + [0]
        run += 1
    return word[:length]


def seed_residue(word: list[int], bits: int) -> int:
    """Return -sum_(t<bits) w_t 2^t 3^(-O_(t+1)) modulo 2^bits."""
    modulus = 1 << bits
    total = 0
    ones = 0
    for t in range(bits):
        if word[t]:
            ones += 1
            total += pow(2, t, modulus) * pow(3, -ones, modulus)
    return (-total) % modulus


def follows(x: int, word: list[int]) -> bool:
    """Return whether the shortcut orbit of the 2-adic residue x follows word."""
    for letter in word:
        if x & 1 != letter:
            return False
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    return True


def v2(value: Fraction) -> int:
    """Return the 2-adic valuation of a nonzero rational."""
    num, den = value.numerator, value.denominator
    out = 0
    while num % 2 == 0:
        num //= 2
        out += 1
    while den % 2 == 0:
        den //= 2
        out -= 1
    return out


def tschakaloff_pair(
    n: int, powers: dict[int, Fraction]
) -> tuple[list[Fraction], list[Fraction]]:
    """Return the coefficient lists of L774's Q_n and P_n for T_q, q = 2/3."""

    def qpow(e: int) -> Fraction:
        if e not in powers:
            powers[e] = Q**e
        return powers[e]

    gauss = [Fraction(1)]
    for k in range(1, n + 1):
        gauss.append(gauss[-1] * (1 - qpow(n - k + 1)) / (1 - qpow(k)))
    q_coeffs = [(-1) ** k * gauss[k] * qpow(k * n) for k in range(n + 1)]
    p_coeffs = [
        sum(q_coeffs[k] * qpow((ell - k) * (ell - k - 1) // 2) for k in range(ell + 1))
        for ell in range(n + 1)
    ]
    return q_coeffs, p_coeffs


def window_survey(
    bits: int, ratios: tuple[float, ...]
) -> dict[float, tuple[int, int, int]]:
    """Return, per A, the best (O, t, x_0) with t >= A log_2(x_0+1) over 2^(b-1) <= x_0 < 2^b."""
    lo, hi = 1 << (bits - 1), 1 << bits
    x0 = np.arange(lo, hi, dtype=np.uint64)
    log_size = np.log2(x0.astype(np.float64) + 1.0)
    t_min = {a: np.ceil(a * log_size).astype(np.int64) for a in ratios}
    horizon = math.ceil(max(ratios) * bits) + 600
    x = x0.copy()
    odd = np.zeros(x.size, dtype=np.int64)
    best = dict.fromkeys(ratios, (0, 1, 0))
    for t in range(1, horizon + 1):
        mask = (x & np.uint64(1)).astype(bool)
        if int(x.max()) >= 1 << 62:
            raise OverflowError('orbit value too large for uint64')
        odd += mask
        x = np.where(
            mask, (np.uint64(3) * x + np.uint64(1)) >> np.uint64(1), x >> np.uint64(1)
        )
        for a in ratios:
            eligible = t >= t_min[a]
            if not eligible.any():
                continue
            cand = np.where(eligible, odd, -1)
            i = int(np.argmax(cand))
            o_best, t_best, _ = best[a]
            if cand[i] >= 0 and cand[i] * t_best > o_best * t:
                best[a] = (int(cand[i]), t, int(x0[i]))
    if not bool(np.all(x <= np.uint64(2))):
        raise RuntimeError(
            'some orbit had not reached the cycle 1 <-> 2 by the horizon'
        )
    return best


def main() -> int:
    """Run the research-page checks and return the exit code."""
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()

    # 1. the canonical word, its seed, theta form and finite certificate
    bits = 512 if args.quick else 2048
    word = wlin(bits + 256)
    seed = seed_residue(word, bits)
    checks.check(
        f'seed of w_lin mod 2^{bits} follows w_lin for {bits} steps',
        follows(seed, word[:bits]),
    )
    modulus = 1 << bits
    theta = 0
    j = 0
    while j * (j + 1) // 2 < bits:
        theta = (
            theta
            + pow(2, j, modulus)
            * pow(2, j * (j + 1) // 2, modulus)
            * pow(3, -(j * (j + 1) // 2), modulus)
        ) % modulus
        j += 1
    checks.check('T_q(4/3) = sum 2^j (2/3)^(j(j+1)/2) is odd in Z_2', theta % 2 == 1)
    checks.check(
        'seed of w_lin = -(1 + T_q(4/3))/2 mod 2^(bits-1)',
        (seed - ((-(1 + theta)) // 2)) % (1 << (bits - 1)) == 0,
    )
    longer = seed_residue(word, bits + 256)
    checks.check(
        f'no positive integer below 2^{bits} has parity word w_lin',
        longer >= 1 << bits,
        'the residue at 2^(bits+256) is below 2^bits',
    )

    # 2. the L774-shaped Tschakaloff pair at q = 2/3, Y = 4/3
    top = 40 if args.quick else 60
    powers: dict[int, Fraction] = {}
    order_ok = valuation_ok = True
    margins: dict[int, float] = {}
    for n in range(1, top + 1):
        q_coeffs, p_coeffs = tschakaloff_pair(n, powers)
        tail = [
            sum(
                q_coeffs[k] * Q ** ((ell - k) * (ell - k - 1) // 2)
                for k in range(n + 1)
            )
            for ell in range(n + 1, 2 * n + 2)
        ]
        order_ok &= all(c == 0 for c in tail[:n]) and tail[n] != 0
        lead = tail[n] * U ** (2 * n + 1)
        valuation = v2(lead)
        # every later term is deeper: v_2 of the k-th coefficient of Q_n is kn (the
        # Gaussian binomials are 2-adic units), so the term of degree ell >= 2n+2 has
        # valuation >= n^2 + (ell-n)(ell-n-1)/2 + 2 ell, increasing in ell
        units = all(v2(c) == k * n for k, c in enumerate(q_coeffs))
        later_bound = n * n + (n + 2) * (n + 1) // 2 + 2 * (2 * n + 2)
        later_deeper = units and later_bound > valuation
        valuation_ok &= later_deeper and valuation == n * (3 * n + 1) // 2 + 2 * (
            2 * n + 1
        )
        q_at = sum(c * U**k for k, c in enumerate(q_coeffs))
        p_at = sum(c * U**k for k, c in enumerate(p_coeffs))
        den = max(q_at.denominator, p_at.denominator)
        margins[n] = valuation - math.log2(den) - math.log2(abs(q_at) + abs(p_at))
    checks.check(f'Q_n T_q - P_n has exact order 2n+1 for n <= {top}', order_ok)
    checks.check(
        f'remainder valuation at 4/3 is n(3n+1)/2 + 2(2n+1) for n <= {top}',
        valuation_ok,
    )
    peak = max(margins, key=margins.get)
    checks.check(
        'the Liouville margin is largest at n = 17, between 24 and 25',
        peak == 17 and 24 < margins[17] < 25,
    )
    negative_from = 35
    checks.check(
        f'the margin is negative for {negative_from} <= n <= {top}',
        all(margins[n] < 0 for n in range(negative_from, top + 1))
        and margins[negative_from - 1] > 0,
    )

    # 3. the window identity 2^(L-t) y_L = 3^(O_L-O_t) y_t + sum over zeros j in [t, L)
    identity_ok = True
    for x_start in (27, 703, 159487, 2**40 - 1, 3**30 + 2):
        values = [x_start]
        for _ in range(200):
            x = values[-1]
            values.append((3 * x + 1) // 2 if x & 1 else x // 2)
        letters = [v & 1 for v in values]
        for t in range(0, 150, 7):
            for length in (1, 13, 50):
                end = t + length
                ones_t = sum(letters[:t])
                ones_end = sum(letters[:end])
                shadow = sum(
                    2 ** (j - t) * 3 ** (ones_end - sum(letters[:j]))
                    for j in range(t, end)
                    if letters[j] == 0
                )
                lhs = 2**length * (values[end] + 1)
                rhs = 3 ** (ones_end - ones_t) * (values[t] + 1) + shadow
                identity_ok &= lhs == rhs
    checks.check(
        'window identity of the real shadow on five sample orbits', identity_ok
    )

    # 4. the window-density survey with pinned witness rows
    ratios = (1.5, 2.0, 3.0, 4.0, 6.0)
    top_bits = 14 if args.quick else 20
    overall = dict.fromkeys(ratios, (0, 1, 0, 0))
    rows = {}
    for b in range(4, top_bits + 1):
        best = window_survey(b, ratios)
        rows[b] = best
        for a in ratios:
            o, t, x0 = best[a]
            ob, tb, _, _ = overall[a]
            if o * tb > ob * t:
                overall[a] = (o, t, x0, b)
        print(
            f'  b={b:2d} '
            + '  '.join(f'A={a}:{best[a][0]}/{best[a][1]}' for a in ratios)
        )
    checks.check(
        'witness row b=13, A=1.5: 18/20 at x_0 = 8191', rows[13][1.5] == (18, 20, 8191)
    )
    checks.check(
        'witness row b=5, A=3: 15/19 at x_0 = 31', rows[5][3.0] == (15, 19, 31)
    )
    if not args.quick:
        checks.check(
            'witness row b=18, A=1.5: 24/26 at x_0 = 159487',
            rows[18][1.5] == (24, 26, 159487),
        )
        checks.check(
            'witness row b=18, A=2: 32/35 at x_0 = 159487',
            rows[18][2.0] == (32, 35, 159487),
        )
        checks.check(
            'over b <= 20 the maxima for A = 2, 3, 4, 6 are 32/35, 15/19, 17/22, 3/4',
            [Fraction(overall[a][0], overall[a][1]) for a in (2.0, 3.0, 4.0, 6.0)]
            == [Fraction(32, 35), Fraction(15, 19), Fraction(17, 22), Fraction(3, 4)],
        )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
