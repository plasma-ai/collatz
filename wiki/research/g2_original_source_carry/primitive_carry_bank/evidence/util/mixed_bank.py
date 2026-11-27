"""Three originally paid sources through the same dense actual input histories."""
from .core import require
from fractions import Fraction as F
from math import log2
from random import Random
from .tiles import I, lift, iterate_z, J_z
from .bank import fast_D

def advance(z, count):
    ones = 0
    for _ in range(count):
        if z & 1:
            z = z + 1 >> 1
        else:
            z = 3 * z >> 1
            ones += 1
    return (z, ones)

def logq(q):
    return log2(q.numerator) - log2(q.denominator)

def complete_cut_depths(z, cuts):
    """One finite scan certifies the full future D at every requested cut."""
    final = max(cuts)
    horizon = 15 * z.bit_length() + 10 * final
    values = []
    for t in range(horizon + 1):
        d = (z & -z).bit_length() - 1
        values.append(3 * d - 2 * t)
        z = z + 1 >> 1 if z & 1 else 3 * z >> 1
    wanted = set(cuts)
    answer = {}
    envelope = -2 * final
    for t in range(horizon, -1, -1):
        envelope = max(envelope, values[t])
        if t in wanted:
            answer[t] = 2 * t + envelope
    return [answer[c] for c in cuts]

def main():
    U = I * 4 + '0' + I * 2
    entry = U + I * 32 + '1' * 16 + '0' + I * 9
    rng = Random(73)
    cases = (('depth3', [3] * 256), ('mixed2345', [2, 3, 2, 4, 2, 5] * 64), ('dense_random', [rng.randrange(2, 17) for _ in range(160)]), ('growing_excursions', sum(([2] * 8 + [e] for e in range(3, 80)), [])), ('H2_deep', sum(([2] * (2 * e) + [e] for e in range(7, 41)), [])))
    for name, ds in cases:
        word = entry + ''.join(('1' * e + '0' for e in ds)) + I * 5
        z = lift(word)
        a0s = (F(1, 2), F(3, 4), F(5913, 16384))
        ms = [F(1, 2) * (z + 4) - 4, F(3, 4) * (z + 4) - 4, F(5913, 16384) * z + F(2841, 4096)]
        require(all((m.denominator == 1 and m > 1 and (J_z(int(m)) < J_z(z)) for m in ms)), 'mixed_bank: all((m.denominator == 1 and m > 1 and (J_z(int(m)) < J_z(z)) for m in ms))')
        ms = list(map(int, ms))
        t = len(entry)
        s = t - 16
        oi = entry.count('1')
        x = iterate_z(z, entry)
        states = [advance(m, s) for m in ms]
        heights = [v[0] for v in states]
        os = [v[1] for v in states]
        best_ratio = F((x + 4) ** 3, max(heights) ** 4)
        worst_each = [F((x + 4) ** 3, y ** 4) for y in heights]
        max_carry = [F(-1)] * 3
        input_cuts = []
        source_cuts = []
        carries = []
        first_join = None
        for e in ds:
            u = '1' * e + '0'
            x = iterate_z(x, u)
            t += len(u)
            s += len(u)
            oi += e
            for j in range(3):
                heights[j], delta = advance(heights[j], len(u))
                os[j] += delta
                aa = a0s[j] * F(3) ** (os[j] - oi) * F(2) ** (t - s)
                bb = heights[j] - aa * x
                max_carry[j] = max(max_carry[j], bb / (aa * x))
                worst_each[j] = max(worst_each[j], F((x + 4) ** 3, heights[j] ** 4))
            best_ratio = max(best_ratio, F((x + 4) ** 3, max(heights) ** 4))
            if first_join is None:
                for j, k in ((0, 1), (1, 0)):
                    y = heights[j]
                    odd = int(y % 2 == 0)
                    next_y = 3 * y >> 1 if odd else y + 1 >> 1
                    if next_y == heights[k]:
                        left = a0s[j] * F(3) ** os[j] * F(3 if odd else 1, 2)
                        right = a0s[k] * F(3) ** os[k]
                        require(left == right, 'mixed_bank: left == right')
                        first_join = (s, j, k)
            input_cuts.append(t)
            source_cuts.append(s)
            carries.append([heights[j] / (a0s[j] * F(3) ** (os[j] - oi) * F(2) ** (t - s) * x) - 1 for j in range(3)])
        input_depths = complete_cut_depths(z, input_cuts)
        bank_depths = [complete_cut_depths(m, source_cuts) for m in ms]
        selected = [i for i, v in enumerate(input_depths) if v <= 15]
        require(selected, 'mixed_bank: selected')
        worst_choice = max((min((bank_depths[j][i] for j in range(3))) for i in selected))
        failed15 = [(i, input_depths[i], [bank_depths[j][i] for j in range(3)]) for i in selected if min((bank_depths[j][i] for j in range(3))) > 15]
        chosen_carry = max((carries[i][min(range(3), key=lambda j: bank_depths[j][i])] for i in selected))
        expected={'depth3':(256,4,(343,0,1)), 'mixed2345':(384,10,None), 'dense_random':(13,10,(175,0,1)), 'growing_excursions':(99,8,(1418,0,1)), 'H2_deep':(1309,15,(745,0,1))}
        require((len(selected),worst_choice,first_join)==expected[name], 'complete finite bank table '+name)
        require(not failed15 and chosen_carry < 1, 'selected bank full-D and relative carry bounds')
        power={'mixed2345':77, 'dense_random':324, 'H2_deep':173}.get(name)
        if power is not None:
            require(best_ratio > 2**(4*power), 'best-bank power counterexample '+name)
        print('BANK', name, 'original bits', z.bit_length(), 'source full D', [fast_D(m) for m in ms], 'final height bits', [v.bit_length() for v in heights], 'max log2 power deficit by source', [round(logq(v) / 4, 6) for v in worst_each], 'max log2 power deficit even using best source', round(logq(best_ratio) / 4, 6), 'max relative carries', [round(logq(v), 6) if v > 0 else str(v) for v in max_carry], 'first certified one-clock formal join', first_join, flush=True)
        print('FULL-D selected input cuts', len(selected), 'of', len(ds), 'input threshold 15', 'largest best-source full D', worst_choice, 'first failures at source threshold 15', failed15[:3], 'chosen-source maximum carry log2', round(logq(chosen_carry), 6) if chosen_carry > 0 else str(chosen_carry), flush=True)
    print('ALL BANK ORIGINALS AND WHOLE HISTORIES RETAINED. No cofinal extraction supplied.')
