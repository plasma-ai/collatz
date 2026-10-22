#!/usr/bin/env python3
"""Evidence for the sign-run exclusion lead (stdlib, exact integers).

What this checks
----------------
1. Proposition AP word.  The word W_0 C_1 W_1 C_2 ... is built from PB4's
   source xi* = prod 1^n 0, without flips and with every allowed flip, on a
   prefix of length N.  For each stage m inside the prefix: the planned
   anti-agreement run of shift L_m = ceil(P_m/7) on [P_m - L_m, P_m) is present
   with length at least L_m, and its score 7R - (i_0+k) log_2(243/128) is at
   least P_m/14, by the exact comparison
   2^(98R) * 128^(14P_m) >= 2^(P_m) * 243^(14P_m).
2. Run scores on the prefix. Over every shift k < N, maximal positive
   agreement and anti-agreement intervals with an in-prefix break are
   enumerated. Proper suffix starts are omitted. Each enumerated
   agreement score is below 100 (the scale of PB4's E(d*), between 99 and
   105), every enumerated agreement run with i_0 + k >= N/4 has a negative
   score, and each satisfies R <= 4 sqrt(i_0 + k) + 64; these are finite
   corroborations of E(d) < infinity, not a proof. The largest
   anti-agreement score exceeds the largest agreement score by more than 20.
3. Direct collision scan.  The depth germ d = 2 + mu(xi) of the prefix is
   scanned for maximal positive equal-factor intervals (s, t, M), with
   an in-prefix break, over every shift h = t - s; the largest enumerated
   PB1 main term (7/2)M - c t stays below 100 while
   the anti-agreement scores of item 1 grow, so the anti-runs create no
   collision of d on the prefix (a finite check of the section 2 argument).
4. Placement facts on the prefix.  Outside W_0 the word contains no factor
   xi*[0, 55); both symbols have density above 1/12 on the prefix; the
   flipped and unflipped words differ.
5. The 27 test.  For the five reference families at r = 1..12, every
   saturated kernel basis vector Q has N_P = 128^(2r) [QF]_(2r) (mod 243),
   with N_P = 243^(2r) P_Q(128/243); 27 divides A/2 = -27(115z+154)/2 for
   every z = 0 mod 4 below 10^4; evaluating at 127/243 instead of 128/243
   breaks the congruence.

Arithmetic: exact integers in every verdict path. The rational enclosure
9/10 < log_2(243/128) < 1 bounds every run score; floats only display
observed maxima. Deterministic.

Usage: uv run --no-sync python <this file> [--quick]
Runtime: about 15 s (--quick about 2 s).
"""

import math
import random
import re
import sys

from tools import Checker, evidence_parser

DESCRIPTION = 'Evidence for the sign-run exclusion lead.'
TWO_C = math.log2(243 / 128)  # display only; verdicts use integer bounds


def xi_star(length):
    out, n = [], 1
    while len(out) < length:
        out += [1] * n + [0]
        n += 1
    return out[:length]


def ap_word(length, flips):
    """Proposition AP word as a 0/1 list, with its stage table."""
    star = xi_star(4 * length + 200)
    word = star[:64]
    cursor = 64  # next unused position of xi*
    stages = []
    while len(word) < length:
        P = len(word)
        L = -(-P // 7)
        tail = word[P - L:]
        word += [1 - x for x in tail]
        stages.append((P, L))
        block = star[cursor:cursor + P]
        if flips:
            # First complete base run in the first half, excluding a truncated head.
            run_start = None
            for i in range(P // 2):
                if block[i] == 1 and (block[i - 1] == 0 if i else star[cursor - 1] == 0):
                    run_start = i
                if block[i] == 1 and (i + 1 == len(block) or block[i + 1] == 0) and run_start is not None:
                    if i - run_start + 1 >= 21:
                        mid = (run_start + i) // 2
                        block = block[:mid] + [0] + block[mid + 1:]
                        break
        word += block
        cursor += P
    return word[:length], [(P, L) for P, L in stages if P + L <= length]


def runs_by_shift(bits, sign):
    """Maximal positive sign intervals (k, i0, R) with an in-prefix break."""
    n = len(bits)
    packed = int(''.join(map(str, reversed(bits))), 2)  # bit i is bits[i]
    for k in range(1, n):
        width = n - k
        diff = (packed ^ (packed >> k)) & ((1 << width) - 1)  # bit i: bits[i] xor bits[i+k]
        text = format(diff, f'0{width}b')[::-1]
        for match in re.finditer('0+' if sign == 1 else '1+', text):
            i0, end = match.start(), match.end()
            if end < n - k:  # a breaking letter exists inside the prefix
                yield k, i0, end - i0


def score_at_least(R, x, bits_target):
    """Exact test of 7R - x log_2(243/128) >= bits_target."""
    return 2 ** (7 * R) * 128 ** x >= 2 ** bits_target * 243 ** x


# ------------------------------------------------- reference families (27 test)
def family(name, length, seed=0x5350):
    if name == 'pb4':
        return [(-1) ** b for b in xi_star(length + 1)]
    if name == 'thue_morse':
        return [(-1) ** (bin(j).count('1') % 2) for j in range(length + 1)]
    if name == 'pseudorandom':
        rng = random.Random(seed)
        return [rng.choice((-1, 1)) for _ in range(length + 1)]
    if name == 'fibonacci':
        w = '0'
        while len(w) <= length:
            w = ''.join('01' if c == '0' else '0' for c in w)
        return [(-1) ** int(c) for c in w[:length + 1]]
    out = [1]
    for n in range(1, length + 1):
        m = n
        while m % 2 == 0:
            m //= 2
        out.append(1 if m % 4 == 1 else -1)
    return out


def int_kernel(matrix):
    rows = [list(r) for r in matrix]
    n = len(rows[0])
    unimod = [[int(i == j) for j in range(n)] for i in range(n)]

    def colop(c1, c2, a, b, c, d):
        for block in (rows, unimod):
            for row in block:
                x, y = row[c1], row[c2]
                row[c1], row[c2] = a * x + b * y, c * x + d * y

    piv = 0
    for i in range(len(rows)):
        cols = [c for c in range(piv, n) if rows[i][c] != 0]
        if not cols:
            continue
        while len(cols) > 1:
            cols.sort(key=lambda c: abs(rows[i][c]))
            c0 = cols[0]
            for c in cols[1:]:
                colop(c0, c, 1, 0, -(rows[i][c] // rows[i][c0]), 1)
            cols = [c for c in range(piv, n) if rows[i][c] != 0]
        if cols[0] != piv:
            colop(piv, cols[0], 0, 1, 1, 0)
        piv += 1
    return [[unimod[i][c] for i in range(n)] for c in range(piv, n)]


def main():
    args = evidence_parser(DESCRIPTION).parse_args()
    checker = Checker()
    checker.check('exact drift enclosure: 9/10 < log2(243/128) < 1',
                  243 ** 10 > 2 ** 79 and 243 < 256)
    N = 2500 if args.quick else 9000
    plain, stages = ap_word(N, flips=False)
    flipped, _ = ap_word(N, flips=True)
    checker.check(f'AP word built to length {N} with {len(stages)} complete stages', len(stages) >= 5, str(len(stages)))
    for name, bits in (('unflipped', plain), ('flipped', flipped)):
        planned_ok = True
        for P, L in stages:
            if any(bits[i + L] == bits[i] for i in range(P - L, P)):
                planned_ok = False
                continue
            R = L
            while P + R < N and bits[P - L + R + L] != bits[P - L + R]:
                R += 1
            if not 2 ** (98 * R) * 128 ** (14 * P) >= 2 ** P * 243 ** (14 * P):
                planned_ok = False
        checker.check(f'{name}: planned anti-runs present with score >= P_m/14 (exact)', planned_ok)
        # Each verdict reduces the same interval stream; retaining all tuples
        # is unnecessary, including for the doubled depth word below.
        agree_count = anti_count = 0
        best_agree = best_anti = -math.inf
        below_100 = late_negative = envelope_ok = True
        anti_at_least_120 = False
        for k, i0, R in runs_by_shift(bits, 1):
            agree_count += 1
            x = i0 + k
            best_agree = max(best_agree, 7 * R - TWO_C * x)
            below_100 = below_100 and 70 * R - 9 * x < 1000
            if 4 * x >= N:
                late_negative = late_negative and 70 * R - 9 * x < 0
            envelope_ok = envelope_ok and R <= 4 * math.isqrt(x) + 64
        for k, i0, R in runs_by_shift(bits, -1):
            anti_count += 1
            x = i0 + k
            best_anti = max(best_anti, 7 * R - TWO_C * x)
            if not anti_at_least_120 and 70 * R - 9 * x >= 1200:
                anti_at_least_120 = score_at_least(R, x, 120)
        checker.check(f'{name}: enumerated agreement scores below 100 (max {best_agree:.2f})', below_100)
        checker.check(f'{name}: enumerated late agreement runs have negative scores', late_negative)
        checker.check(f'{name}: enumerated agreement runs within R <= 4 sqrt(i_0+k) + 64', envelope_ok)
        checker.check(f'{name}: largest anti score {best_anti:.1f} exceeds largest agreement score',
                      below_100 and anti_at_least_120)
        print(f'  {name}: {agree_count} agreement runs, {anti_count} anti runs; '
              f'max agreement score {best_agree:.2f}, max anti score {best_anti:.2f}')
        depth = []
        for x in bits:
            depth += [x, 1 - x]  # d - 2 = mu(xi): pairs (x, 1-x)
        c_half = TWO_C / 2  # display only
        best_collision = -math.inf
        collision_ok = True
        for h, s0, M in runs_by_shift(depth, 1):
            best_collision = max(best_collision, 3.5 * M - c_half * (s0 + h))
            collision_ok = collision_ok and 70 * M - 9 * (s0 + h) < 2000
        checker.check(f'{name}: enumerated collision main terms below 100 (max {best_collision:.2f})',
                      collision_ok)
        text = ''.join(map(str, bits))
        target = ''.join(map(str, xi_star(55)))
        checker.check(f'{name}: no factor xi*[0,55) outside W_0', text.find(target, 1) == -1)
        zeros = bits.count(0)
        checker.check(f'{name}: both symbols have density above 1/12 on the prefix',
                      12 * zeros > N and 12 * (N - zeros) > N)
    checker.check('flipped and unflipped words differ', plain != flipped)

    # the 27 test
    congruence_ok = True
    mutation_broken = 0
    vectors = 0
    for name in ('pb4', 'thue_morse', 'pseudorandom', 'fibonacci', 'paperfolding'):
        a = family(name, 3 * 12 + 2)
        for r in range(1, 13):
            M = [[a[j - k] for k in range(2 * r + 1)] for j in range(2 * r + 1, 3 * r + 1)]
            for q in int_kernel(M):
                vectors += 1
                p = [sum(q[k] * a[j - k] for k in range(j + 1)) for j in range(2 * r + 1)]
                NP = sum(c * 128 ** k * 243 ** (2 * r - k) for k, c in enumerate(p))
                if (NP - 128 ** (2 * r) * p[2 * r]) % 243:
                    congruence_ok = False
                NP_mut = sum(c * 127 ** k * 243 ** (2 * r - k) for k, c in enumerate(p))
                if (NP_mut - 128 ** (2 * r) * p[2 * r]) % 243:
                    mutation_broken += 1
    checker.check(f'27 test: N_P = 128^(2r) [QF]_(2r) mod 243 on {vectors} kernel basis vectors', congruence_ok)
    checker.check('27 test: 27 | A/2 for every z = 0 mod 4 below 10^4',
                  all((27 * (115 * z + 154) // 2) % 27 == 0 and (115 * z + 154) % 2 == 0 for z in range(0, 10000, 4)))
    checker.check('27 test: evaluating at 127/243 breaks the congruence', mutation_broken > 0, str(mutation_broken))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
