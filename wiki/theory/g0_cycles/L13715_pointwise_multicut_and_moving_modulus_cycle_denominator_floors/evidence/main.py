#!/usr/bin/env python3
"""Exact integer and Fraction verification suite for L13715.

Verifies:
  1. Clause (a) tightest binary ratio 73/64 (blocks 001, 100 on 0011), mixed
     01 <-> 10 block tapes, b = 3 block tapes, and A V B bound
     (2^(s-k) - 1)(3^k - 2^k) < 3^(s-1) for s = 2..12.
  2. Clause (b) exact moving-modulus residue distributions against
     (sum binom(n-ell, K-j))/binom(n, K) <= (ell + 1)(16/21)^ell for n = 8..13.
  3. Clause (c) 3-run motif obstruction 0^4 (10)^3 (110)^2 (Delta = 63349,
     rho = 134992, g = 143 coprime to 15, 37, -17).
"""

from __future__ import annotations

import itertools
import math
import time
from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def rho_word(word: str) -> int:
    """Compute cycle numerator rho(w) = sum_{w_j = 1} 3^(K - 1 - o_j) 2^j."""
    k_tot = word.count('1')
    acc = 0
    ones_seen = 0
    for idx, ch in enumerate(word):
        if ch == '1':
            acc += (3 ** (k_tot - 1 - ones_seen)) * (1 << idx)
            ones_seen += 1
    return acc


def strip_23(val: int) -> int:
    """Remove all factors of 2 and 3 from positive integer val."""
    while val % 2 == 0:
        val //= 2
    while val % 3 == 0:
        val //= 3
    return val


def max_cyclic_run(seq: list[int], target: int) -> int:
    """Longest cyclic run of target in seq (assuming not all entries == target)."""
    doubled = seq + seq
    best = 0
    cur = 0
    for x in doubled:
        if x == target:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return min(best, len(seq))


def int_log(n: int, base: int) -> int:
    """Return exact floor(log_base(n)) for integers n >= 1, base >= 2."""
    exp = 0
    cur = base
    while cur <= n:
        exp += 1
        cur *= base
    return exp


def divisors(n: int) -> list[int]:
    """Return all divisors > 1 of positive integer n."""
    out: list[int] = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            if d > 1:
                out.append(d)
            if d * d != n:
                out.append(n // d)
        d += 1
    return sorted(out)


def main(argv: list[str] | None = None) -> int:
    """Run the L13715 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13715: pointwise multi-cut and moving-modulus cycle denominator floors.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13715 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): tightest binary ratio 73/64 and multi-cut block checks
    tape_0011 = '001' + '001' + '100' + '100'
    delta_73 = (1 << 12) - (3**4)
    rho_73 = rho_word(tape_0011)
    q_73 = delta_73 // math.gcd(delta_73, rho_73)
    chk.check(
        f'Tightest binary ratio 73/64: blocks 001/100 on 0011 give q(w)={q_73}, Q^2=64',
        q_73 == 73 and Fraction(q_73, 64) == Fraction(73, 64),
    )

    block_cases = [
        (['010', '100'], [0, 1, 0, 1, 1]),  # adjacent swap 01 <-> 10
        (['001', '010', '100'], [0, 1, 2, 0, 2, 1, 1]),  # b = 3 blocks
        (['0101', '0110', '1001'], [0, 1, 2, 0, 0, 1, 2, 2]),  # l = 4, j = 2
    ]
    clause_a_ok = True
    for blocks, pattern in block_cases:
        l_blk = len(blocks[0])
        j_blk = blocks[0].count('1')
        q_blk = 1 << l_blk
        rhos = [rho_word(b) for b in blocks]
        c_min = min(rhos)
        g_val = 0
        for r_v in rhos:
            g_val = math.gcd(g_val, r_v - c_min)
        w_span = (max(rhos) - c_min) // g_val
        g_star = strip_23(g_val)
        full_w = ''.join(blocks[idx] for idx in pattern)
        h_per = len(pattern)
        delta_w = (1 << (l_blk * h_per)) - (3 ** (j_blk * h_per))
        q_w = delta_w // math.gcd(delta_w, rho_word(full_w))
        min_idx = rhos.index(min(rhos))
        max_idx = rhos.index(max(rhos))
        l_run = max(max_cyclic_run(pattern, min_idx), max_cyclic_run(pattern, max_idx))
        b_cnt = len(set(pattern))
        pigeon = int_log(h_per - 1, b_cnt) if h_per >= 2 and b_cnt >= 2 else 0
        exp_req = max(l_run, pigeon)
        if not (q_w * g_star * w_span > q_blk**exp_req):
            clause_a_ok = False
    # 3-block boundary check: 10001100 | 10001010 | 00011001 has q = 169 < 256, g_* = 1, W = 159
    b3_blocks = ['10001100', '10001010', '00011001']
    b3_rhos = [rho_word(b) for b in b3_blocks]
    b3_g = math.gcd(b3_rhos[1] - b3_rhos[0], b3_rhos[2] - b3_rhos[0])
    b3_w_span = (max(b3_rhos) - min(b3_rhos)) // b3_g
    b3_tape = ''.join(b3_blocks)
    b3_delta = (1 << 24) - (3**9)
    b3_rho = rho_word(b3_tape)
    b3_q = b3_delta // math.gcd(b3_delta, b3_rho)
    b3_ok = (
        b3_rhos == [89, 121, 248]
        and strip_23(b3_g) == 1
        and b3_w_span == 159
        and Fraction(b3_rho, b3_delta) == Fraction(173, 169)
        and b3_q == 169 < 256
        and b3_q * strip_23(b3_g) * b3_w_span > 256
    )
    chk.check(
        'Clause (a) multi-cut inequality verified on adjacent-swap, b = 3 tapes, and 173/169 boundary case',
        clause_a_ok and b3_ok,
    )

    avb_ok = True
    for s_len in range(2, 13):
        for k_wt in range(1, s_len):
            lhs = ((1 << (s_len - k_wt)) - 1) * ((3**k_wt) - (1 << k_wt))
            if lhs >= 3 ** (s_len - 1):
                avb_ok = False
    chk.check(
        'Clause (a2) A V B bound (2^(s-k) - 1)(3^k - 2^k) < 3^(s-1) for all 2 <= s <= 12',
        avb_ok,
    )

    # 2. Clause (b): exact moving-modulus residue distributions for n = 8..13
    mm_ok = True
    cells_checked = 0
    for n_len in range(8, 14):
        for k_wt in range((n_len + 2) // 3, (2 * n_len) // 3 + 1):
            delta = (1 << n_len) - (3**k_wt)
            if delta <= 0:
                continue
            cells_checked += 1
            total_words = math.comb(n_len, k_wt)
            all_rhos = []
            for ones_pos in itertools.combinations(range(n_len), k_wt):
                acc = 0
                for idx, pos in enumerate(ones_pos):
                    acc += (3 ** (k_wt - 1 - idx)) * (1 << pos)
                all_rhos.append(acc)
            for d_div in divisors(delta):
                ell = min(int_log(d_div, 3), n_len // 8)
                counts = Counter(r % d_div for r in all_rhos)
                max_prob = Fraction(max(counts.values()), total_words)
                binom_bound = Fraction(
                    sum(
                        math.comb(n_len - ell, k_wt - j)
                        for j in range(ell + 1)
                        if 0 <= k_wt - j <= n_len - ell
                    ),
                    total_words,
                )
                exp_bound = Fraction(ell + 1, 1) * (Fraction(16, 21) ** ell)
                if not (max_prob <= binom_bound <= exp_bound):
                    mm_ok = False
    # Non-tautological Clause (b) checks: (16, 8, 58975) with ell = 2 (binom = 11/15 < 1)
    # and (72, 36, 2^72 - 3^36) with ell = 9 (exp bound < 1)
    d16 = (1 << 16) - (3**8)
    ell16 = min(int_log(d16, 3), 16 // 8)
    tot16 = math.comb(16, 8)
    cnt16: Counter[int] = Counter()
    for ones_pos in itertools.combinations(range(16), 8):
        acc = 0
        for idx, pos in enumerate(ones_pos):
            acc += (3 ** (7 - idx)) * (1 << pos)
        cnt16[acc % d16] += 1
    max_p16 = Fraction(max(cnt16.values()), tot16)
    bin16 = Fraction(sum(math.comb(16 - ell16, 8 - j) for j in range(ell16 + 1)), tot16)
    exp16 = Fraction(ell16 + 1, 1) * (Fraction(16, 21) ** ell16)

    d72 = (1 << 72) - (3**36)
    ell72 = min(int_log(d72, 3), 72 // 8)
    bin72 = Fraction(
        sum(math.comb(72 - ell72, 36 - j) for j in range(ell72 + 1)),
        math.comb(72, 36),
    )
    exp72 = Fraction(ell72 + 1, 1) * (Fraction(16, 21) ** ell72)
    nontriv_mm_ok = (
        d16 == 58975
        and ell16 == 2
        and bin16 == Fraction(11, 15) < 1
        and max_p16 <= bin16 <= exp16
        and ell72 == 9
        and bin72 <= exp72 < 1
    )
    chk.check(
        f'Clause (b) exact moving-modulus bound across {cells_checked} cells (n = 8..13) plus ell = 2 (11/15) & ell = 9 (< 1)',
        mm_ok and cells_checked > 0 and nontriv_mm_ok,
    )

    # 3. Clause (c): 3-run motif obstruction 0^4 (10)^3 (110)^2
    w_obs = '0000' + '101010' + '110110'
    delta_obs = (1 << len(w_obs)) - (3 ** w_obs.count('1'))
    rho_obs = rho_word(w_obs)
    g_obs = math.gcd(delta_obs, rho_obs)
    coprime_diffs = all(math.gcd(g_obs, diff) == 1 for diff in (15, 37, -17))
    chk.check(
        f'Clause (c) 3-run obstruction 0^4 (10)^3 (110)^2: Delta={delta_obs}, rho={rho_obs}, g={g_obs}',
        delta_obs == 63349 and rho_obs == 134992 and g_obs == 143 and coprime_diffs,
    )

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
