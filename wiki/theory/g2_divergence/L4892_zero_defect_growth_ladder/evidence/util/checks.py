"""Exact finite controls for the growth ladder and original-prefix identities."""

import json
import sys
from fractions import Fraction as F
from math import isqrt, log2
from pathlib import Path

AREA = Path(__file__).resolve().parents[3]
UTIL = AREA / 'L4887_bounded_lag_formal_carry_controls/evidence/util'
sys.path.insert(0, str(UTIL))
from carry import T, plus_carry, replay, require

ENTRY = '001111111111111111111111011110111010110110111011101111010111'
ROWS = json.loads((UTIL.parent / 'assets/controller.json').read_text())
table = {(a, c, r): word for a, c, r, word, *_ in ROWS}


def feedback(blocks=4096):
    (a, c), fw, states = replay((1, 0), '1' + ENTRY)
    ew = '1' + ENTRY
    fs, es = [fw], [ew]
    for j in range(blocks):
        C, R = F(-c, 3 ** (-a)), 1000 + isqrt(j)
        require(F(2, 5) * R <= C <= F(3, 2) * R, 'feedback band')
        word = table[a, c % 512, 6 if C < R else 5]
        (a, c), fw, more = replay((a, c), word)
        fs.append(fw)
        es.append(word)
        states.extend(more[1:])
    return ''.join(fs), ''.join(es), states


def E(state):
    a, c = state
    return F(c, 3 ** max(-a, 0))


def run():
    fs, es, states = feedback()
    r = len(ENTRY) + 1
    rows = []
    for target in (8192, 16384, 32768):
        L = next(j for j in range(target, target + 13) if fs[r + j] == '0')
        u, S = r + L, fs[r : r + L].count('1')
        # Exact certification of |log2(lambda)| <= L/100.
        require(
            2 ** (99 * L) <= 3 ** (100 * S) <= 2 ** (101 * L), 'near-critical average'
        )
        cf, ce = plus_carry(fs[r:u]), plus_carry(es[r:u])
        b = F(cf) - F(3) ** states[u][0] * ce
        require(2**L * E(states[u]) == 3**S * E(states[r]) + b, 'window carry identity')
        hr = F(plus_carry(fs[:r])) - F(3) ** states[r][0] * plus_carry(es[:r])
        require(hr == 2**r * E(states[r]), 'complete initial prefix')
        require(2**u * E(states[u]) == 3**S * hr + 2**r * b, 'original-prefix identity')
        require(fs[r : u + 1].count('1') == S, 'adjacent same odd count')
        require(plus_carry(fs[r : u + 1]) - cf == 2**L, 'adjacent even kick retained')
        require((2 ** (L + 1) - 2**L) % 3 != 0, 'ternary unit')
        # Primitive paired-window numerator: no source-height estimate is assumed.
        den = b.denominator
        rows.append(
            {
                'start': r,
                'lengths': [L, L + 1],
                'odd_count': S,
                'log2_multiplier': S * log2(3) - L,
                'entry': list(states[r]),
                'exit': list(states[u]),
                'signed_window_numerator_nonzero': b != 0,
                'numerator_bits': abs(b.numerator).bit_length(),
                'denominator': den,
            }
        )

    # The exact two-window formula retains unequal original prefixes and ends.
    r1, u1, r2, u2 = r, r + 8192, r + 300, r + 300 + 8193
    window = []
    for start, end in ((r1, u1), (r2, u2)):
        S = fs[start:end].count('1')
        b = F(plus_carry(fs[start:end])) - F(3) ** states[end][0] * plus_carry(
            es[start:end]
        )
        window.append((end - start, S, b, E(states[start]), E(states[end])))
    L1, S1, b1, e1, z1 = window[0]
    L2, S2, b2, e2, z2 = window[1]
    left = F(2**L2, 3**S2) * z2 - F(2**L1, 3**S1) * z1
    right = e2 - e1 + b2 / 3**S2 - b1 / 3**S1
    require(left == right, 'unequal-prefix subtraction')
    require(e1 != e2 and right != 0, 'nonzero boundary residual control')

    # Finite-horizon diagnostic for last exits from dyadic multiplier levels.
    # These are not certified infinite last exits; the theorem is analytic.
    powers, counts, ceilings = 1, [0], [0]
    for t, f in enumerate(fs, 1):
        powers *= 3 if f == '1' else 1
        counts.append(counts[-1] + int(f))
        ceilings.append((powers - 1).bit_length() - t)
    exits = [
        max(t for t, level in enumerate(ceilings) if level <= j)
        for j in range(ceilings[-1] - 1)
    ]
    exit_rows = []
    for j, (start, end) in enumerate(zip(exits, exits[1:])):
        require(start < end < len(fs), 'strict last-exit order')
        L, S = end - start, counts[end] - counts[start]
        numerator, denominator = 3**S, 2**L
        require(
            4 * denominator < 3 * numerator and numerator < 3 * denominator,
            'last-exit multiplier range',
        )
        exit_rows.append(
            {
                'level': j,
                'start': start,
                'length': L,
                'odd_count': S,
                'multiplier': float(F(numerator, denominator)),
                'entry_lag': states[start][0],
                'exit_lag': states[end][0],
            }
        )
    exit_rows.sort(key=lambda row: row['length'], reverse=True)

    # Synthetic fast zero-defect formal pair: merge after 01, then common 110.
    end, fast_fs, _ = replay((1, 0), '01' + '110' * 30)
    require(end == (0, 0) and fast_fs == '00' + '110' * 30, 'fast zero-defect tape')
    require(F(4, 9) / (1 - F(8, 9)) == 4, 'periodic potential')
    # Native signed cycle, with coordinate x-1 and negative even kick.
    native = [5, 7, 10]
    for x, y in zip(native, native[1:] + native[:1]):
        require(((3 * x - 1) // 2 if x & 1 else x // 2) == y, 'signed cycle')
    require([x - 1 for x in native] == [4, 6, 9], 'signed potential normalization')

    # Complete ordinary histories: initial agreement length is exactly v2(x-y).
    ordinary = []
    for n in (27, 23547, 17023):
        h, x, y, a = (n - 1) // 2, T(n), (n - 1) // 2, 1
        seen, clocks, adjacent = set(), 0, 0
        sx, sy, cx, cy = 0, 0, 0, 0
        while (x, y, a) not in seen:
            seen.add((x, y, a))
            q, p = 3 ** max(-a, 0), 3 ** max(a, 0)
            c = q * (x + 1) - p * (y + 1)
            require(
                q * cx - p * cy == 2**clocks * c, 'ordinary complete original identity'
            )
            if x != y:
                v = (abs(x - y) & -abs(x - y)).bit_length() - 1
                xx, yy = x, y
                for _ in range(v):
                    require(xx % 2 == yy % 2, 'agreement bits')
                    xx, yy = T(xx), T(yy)
                require(xx % 2 != yy % 2, 'first disagreement')
            f, e = x & 1, y & 1
            if f == 0:
                adjacent += 1
                require(2 * (T(x) + 1) - (x + 1) == 1, 'ordinary zero boundary')
            cx = 3 * cx if f else cx + 2**clocks
            cy = 3 * cy if e else cy + 2**clocks
            sx, sy = sx + f, sy + e
            a += f - e
            x, y = T(x), T(y)
            clocks += 1
            require(clocks < 100000, 'complete history cutoff')
        ordinary.append(
            {
                'n': n,
                'h': h,
                'complete_pair_clocks': clocks,
                'input_even_boundaries': adjacent,
            }
        )
    return {
        'feedback_blocks': 4096,
        'near_critical_windows': rows,
        'unequal_prefix_test': {
            'starts': [r1, r2],
            'lengths': [L1, L2],
            'entry_difference': str(e2 - e1),
            'residual_nonzero': right != 0,
            'residual_numerator_bits': abs(right.numerator).bit_length(),
            'residual_denominator_bits': right.denominator.bit_length(),
        },
        'fast_zero_defect_periodic_tau': [4, 6, 9],
        'signed_cycle_native_tau': [4, 6, 9],
        'finite_horizon_last_exits': exit_rows[:3],
        'ordinary_histories': ordinary,
    }
