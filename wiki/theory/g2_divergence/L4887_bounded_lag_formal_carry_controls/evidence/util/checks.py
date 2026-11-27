"""Finite certificate, ordinary witnesses, and exact construction checks."""

import json
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path

from carry import (T, complete_pair, depth, ordinary_source, plus_carry,
                   replay, require)
from preparation import preparation

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
ENTRY = '001111111111111111111111011110111010110110111011101111010111'
LOWER, UPPER = F(205, 512), F(5103, 512)


def certificate():
    rows = json.loads((ASSETS / 'controller.json').read_text())
    keys = {(a, c, r) for a in (-5, -4, -3) for c in range(512) for r in (5, 6)}
    require(len(rows) == len(keys), 'controller row count')
    table = {}
    for a, c, r, word, fs, aa, saved_beta in rows:
        key = a, c, r
        require(key in keys and key not in table, 'controller coverage')
        require(len(word) == 9 and set(word) <= {'0', '1'}, 'output word')
        end, forced, states = replay((a, c), word)
        require(forced == fs and fs.count('1') == r and end[0] == aa, 'row replay')
        require(all(-5 <= b <= -3 for b, _ in states), 'intermediate band')
        beta = (F(plus_carry(fs), 512)
                - F(plus_carry(word), 512*3**(-aa)))
        require(beta == F(saved_beta) and LOWER <= beta <= UPPER, 'row forcing')
        for lift in (-2, -10000):
            actual = c + 512*lift
            (ab, cd), gs, _ = replay((a, actual), word)
            require((ab, gs) == (aa, fs), 'residue lift')
            require(F(cd, 3**(-ab)) == F(3**r, 512)*F(actual, 3**(-a))+beta,
                    'normalized affine map')
        # Independently realize one row at positive ordinary endpoint values.
        # These endpoints are not claimed to be the original half-source pair.
        actual = c - 512*10000
        y_residue = ordinary_source(word)
        q = 3**(-a)
        x = ((y_residue+actual-q+1)*pow(q, -1, 512)) % 512 + 512
        y = q*(x+1) - actual - 1
        label = a
        for f, e in zip(fs, word):
            require((x % 2, y % 2) == (int(f), int(e)), 'endpoint parities')
            label += int(f)-int(e)
            x, y = T(x), T(y)
        require(label == aa and 3**(-label)*(x+1)-(y+1) == cd,
                'endpoint carry')
        table[key] = word
    require(set(table) == keys, 'exhaustive controller coverage')
    require(replay((1, 0), ENTRY)[0] == (-4, -69201), 'entry')
    for r in (5, 6):
        numerators = [plus_carry(''.join(w)) for w in product('01', repeat=9)
                      if w.count('1') == r]
        require(min(numerators) == 2**r*(2**(9-r)-1), 'minimum numerator')
        require(max(numerators) == 3**r*(2**(9-r)-1), 'maximum numerator')
    require(max(plus_carry(''.join(w)) for w in product('01', repeat=9)) == 6561,
            'unrestricted numerator')
    return table


def controller_check():
    return {'verified_rows': len(certificate())}


def control_constructions():
    table = certificate()
    summaries = []
    for mode, blocks in (('feedback', 4096), ('growth', 1024)):
        (a, c), initial_fs, _ = replay((1, 0), ENTRY)
        outputs, inputs = [ENTRY], [initial_fs]
        for j in range(blocks):
            C, R = F(-c, 3**(-a)), 1000+isqrt(j)
            if mode == 'feedback':
                require(F(2, 5)*R <= C <= F(3, 2)*R, 'feedback invariant')
            r = 6 if mode == 'growth' or C < R else 5
            word = table[a, c % 512, r]
            (aa, cc), fs, states = replay((a, c), word)
            require(all(d < 0 for _, d in states), 'negative whole block')
            beta = F(cc, 3**(-aa))-F(3**r, 512)*F(c, 3**(-a))
            require(LOWER <= beta <= UPPER, 'construction forcing')
            outputs.append(word)
            inputs.append(fs)
            a, c = aa, cc
        # One common initial odd letter leaves (1,0) fixed and pays the floor.
        ew, fw = '1'+''.join(outputs), '1'+''.join(inputs)
        require(replay((1, 0), ew)[1] == fw, 'full original lock replay')
        tail_f, tail_e = ''.join(inputs[1:]), ''.join(outputs[1:])
        require(max(map(len, tail_f.split('0'))) <= 12, 'input odd runs')
        require(max(map(len, tail_e.split('0'))) <= 16, 'output odd runs')
        sources = []
        for H in (256, 512, 1024, 2048):
            n = ordinary_source('1'+fw[:H])
            require(n > 1 and n & 1, 'positive ordinary original')
            x, y, low = T(n), (n-1)//2, n
            for f, e in zip(fw[:H], ew[:H]):
                require((x % 2, y % 2) == (int(f), int(e)), 'half-source parities')
                low = min(low, x)
                x, y = T(x), T(y)
            require(min(low, x) >= n, 'entire displayed original floor')
            sources.append(n.bit_length())
        summaries.append((mode, blocks, sources))
    return summaries


def comparability_and_loops():
    count = 0
    for H in range(8):
        for paired in product(range(4), repeat=H):
            wx = wy = F(1)
            sx = sy = tx = ty = F(0)
            a = low = high = 1
            for letter in paired:
                f, e = letter // 2, letter % 2
                sx += wx
                sy += wy
                if not f:
                    tx += wx
                if not e:
                    ty += wy
                wx *= F(2, 3) if f else 2
                wy *= F(2, 3) if e else 2
                a += f-e
                low, high = min(low, a), max(high, a)
                require(wy/wx == F(3)**(a-1), 'weight ratio')
            require(sx+3*wx == 3+4*tx and sy+3*wy == 3+4*ty, 'total mass')
            require(F(3)**(low-1)*(3+4*tx) <= 3+4*ty
                    <= F(3)**(high-1)*(3+4*tx), 'potential comparison')
            count += 1
    for word in ('000111010000', '1000111010000'):
        end, _, states = replay((1, 0), word)
        require(end == (1, 0) and all(abs(a) <= 2 for a, _ in states), 'loop code')
        require((0, 0) not in states, 'equal-clock merger')
    require(replay((1, 0), '01')[0] == (0, 0), 'K=1 merger')
    require(replay((1, 0), '00')[0] == (2, -6), 'K=1 band exit')
    return {'word_pairs': count, 'prefix_free_loops': 2}


def near_cycle_prefixes():
    rows = []
    for H in (256, 512, 1024, 2048):
        word, P = '', F(1)
        while len(word) < H:
            target = F((64+len(word))**2, 64**2)
            token = '110' if P < max(target, F(4, 3)) else '10'
            for bit in token:
                word += bit
                P *= F(3, 2) if bit == '1' else F(1, 2)
        word = word[:H]
        n = ordinary_source(word)
        require(n > 0, 'near-cycle positive source')
        x, seen, P, tau = n, set(), F(1), F(0)
        values = []
        for bit in word:
            require(x % 2 == int(bit) and x >= n and x not in seen, 'stall prefix')
            seen.add(x)
            values.append(x)
            if bit == '0':
                tau += 1/P
            x = T(x)
            P *= F(3, 2) if bit == '1' else F(1, 2)
        s = word.count('1')
        require(x >= n and x not in seen, 'stall endpoint floor and distinctness')
        require(2**H*(x+1)-3**s*(n+1) == plus_carry(word) == 3**s*tau,
                'integer near-cycle numerator')
        potentials = [F(0)]*(H+1)
        for t in range(H-1, -1, -1):
            potentials[t] = (F(2, 3)*potentials[t+1] if word[t] == '1'
                             else 1+2*potentials[t+1])
        minimum = min(potentials[H//4:H//2])
        rows.append((H, n.bit_length(), float(minimum)))
    return rows


def ordinary_witnesses():
    n = 17023
    xs, ys, states, dx, dy = complete_pair(n)
    require((xs[23], ys[23], states[23], dx[23], dy[23])
            == (131041, 43685, (1, -16), 4, 31), 'fresh-bit counterexample')
    old_v = max((abs(c) & -abs(c)).bit_length()-1 for _, c in states[:23] if c)
    require(old_v == 3 and depth(ys[27]) == 13, 'valuation record and run')
    require(states[40] == (-2, -324) and all(c < 0 for _, c in states[27:41]),
            'nonlocking run')
    require(min(xs[:41]) >= n and max(abs(a) for a, _ in states[:41]) <= 3,
            'displayed floor and lag')
    data = json.loads((ASSETS / 'ordinary_prefixes.json').read_text())
    sources = []
    for row in data['rows']:
        n, ew, fw = int(row['original']), row['output'], row['input']
        require(n == ordinary_source('1'+fw), 'least original residue')
        end, forced, _ = replay((1, 0), ew)
        require(forced == fw and list(end) == row['endpoint'], 'preparation prefix')
        xs, ys, states, dx, dy = complete_pair(n)
        H = len(ew)
        require(''.join(str(x & 1) for x in xs[:H]) == fw, 'original input')
        require(''.join(str(y & 1) for y in ys[:H]) == ew, 'original companion')
        require(min(xs[:H+1]) >= n, 'preparation original floor')
        sources.append(n)
    first, last = sources
    H = len(data['rows'][0]['output'])
    require(last-first == 4299644990491*2**(H+1), 'source extension price')
    _, first_y, _, _, _ = complete_pair(first)
    mismatch = next(t for t, e in enumerate(data['rows'][1]['output'])
                    if first_y[t] % 2 != int(e))
    require(mismatch == 36, 'fixed-original continuation mismatch')
    xs, ys, states, dx, dy = complete_pair(last)
    normalized = []
    for t, d, positions, c0, ce in ((24, 12, [4, 9], -176, -21870),
                                   (60, 19, [5, 14], -1824, -4035015)):
        require(depth(ys[t]) == d, 'complete Y odd run')
        require([i for i, x in enumerate(xs[t:t+d]) if not x & 1] == positions,
                'input interruption positions')
        require(states[t] == (-3, c0) and states[t+d] == (-5, ce), 'run boundaries')
        correction = 27*(F(2, 3)**positions[0]+3*F(2, 3)**positions[1])
        require(F(2**d*ce, 3**d) == c0+correction, 'whole run subtraction')
        normalized.append(F(2**d*ce, 3**d))
    require(normalized[1]-normalized[0] == F(-97525760, 59049), 'nonzero residual')
    require((2**19-2**12) % 3 == 1, 'ternary unit')
    require([1+sum(x & 1 for x in xs[:t]) for t in (24, 60)] == [17, 42],
            'complete input prefix counts')
    require([sum(y & 1 for y in ys[:t]) for t in (24, 60)] == [20, 45],
            'complete output prefix counts')
    require(F(-1824)-F(3**25, 2**36)*(-176) == F(1486154355969, 4294967296),
            'unequal-prefix boundary')
    require(dx[36] == dy[36] == 9 and min(xs[:80]) >= last, 'complete quiet cut')
    return {'fresh_bit_source': 17023, 'preparation_sources': sources,
            'unit_window_lengths': (12, 19)}


def finite_preparations():
    rows = []
    for d, backward, cap, forward_count, cylinder_count in (
        (24, 6, 600000, 131353, 154863),
        (32, 7, 1200000, 788060, 839512),
    ):
        result = preparation(d, backward, cap)
        require(result['status'] == f'no preparation of length at most {3*d//2}',
                'finite preparation exclusion')
        require(result['forward_states'] == forward_count
                and result['backward_counts'][-1] == cylinder_count,
                'finite search coverage')
        rows.append((d, 3*d//2, forward_count, cylinder_count))
    result = preparation(19, 6, 600000, start_c=-21870)
    require(result['status'] == 'found' and result['prep_length'] <= 24,
            'shorter successful preparation control')
    return rows


def entry_unit_minima():
    rows = []
    for d, expected, guarded in ((12, 160, 176), (18, 1216, 1824),
                                 (24, 492736, 591872), (256, None, None)):
        modulus = 2**d
        powers = [F(2, 3)**i for i in range(d)]
        minima = [None, None]
        for i in range(d):
            for j in range(i+1, d):
                if max(i, j-i-1, d-j-1) > d//2:
                    continue
                amount = 27*(powers[i]+3*powers[j])
                C = amount.numerator*pow(amount.denominator, -1, modulus) % modulus
                if C <= amount:
                    C += (int((amount-C)//modulus)+1)*modulus
                for guard in (0, 1):
                    candidate = C + (modulus if guard and C % 3 == 1 else 0)
                    if minima[guard] is None or candidate < minima[guard][0]:
                        minima[guard] = candidate, i, j
        for guard, row in enumerate(minima):
            C, i, j = row
            _, fs, states = replay((-3, -C), '1'*d)
            require([k for k, f in enumerate(fs) if f == '0'] == [i, j],
                    'minimal entry interruption positions')
            require(all(c < 0 and -5 <= a <= -3 for a, c in states),
                    'minimal negative entry replay')
            require(not guard or (-C) % 3 in (0, 1), 'entry ternary unit')
        if expected is not None:
            require(minima[0][0] == expected and minima[1][0] == guarded,
                    'exact entry minima')
        else:
            C = minima[0][0]
            require(C.bit_length() == 245 and (C & -C).bit_length()-1 == 128,
                    'large entry odd-unit control')
            require(F(3, 2)**392*(1000+F(1, 27)) < F(C+1, 27),
                    'necessary preparation exceeds 392 clocks')
        rows.append((d, minima[0][0], minima[1][0]))
    return rows
