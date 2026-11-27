"""Full ordinary depth and full original cap on the 32-block chain lift.

The exact cutoff applies to each recorded cut. This is one finite history,
not an infinite realization, and the source is reconstructed from its word.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from .arithmetic import need, residue, step

HERE = Path(__file__).resolve().parents[1] / 'output'


def trajectory(source, cuts):
    last = max(cuts)
    selected = set(cuts)
    vals, depths, count, t, x = {}, [], 0, 0, source
    horizon = last
    cycle = False
    while t <= horizon:
        depth = ((x + 1) & -(x + 1)).bit_length() - 1
        depths.append(depth)
        if t in selected:
            vals[t] = (x, count, depth)
            horizon = max(horizon, t + 13 * (x + 1).bit_length())
        if t >= last and x == 1:
            cycle = True
            break
        count += x & 1
        x, t = step(x), t + 1
    need(8 * 27**13 < 32**13, 'exact ordinary future cutoff')
    D, cur = {}, 0
    for s in range(len(depths) - 1, -1, -1):
        cur = max(3 * depths[s], cur - 2)
        if s in selected:
            D[s] = cur
    return vals, D, {'steps': len(depths) - 1, 'reached_one': cycle, 'cutoff': horizon}


def main():
    asset = json.loads((Path(__file__).resolve().parents[1]
                        / 'assets/paid_chain_word.json').read_text())
    w = asset['input_word']
    need(set(w) <= {'0', '1'}, 'retained word is binary')
    seedword = w + '11111'
    n = residue(seedword) + (1 << len(seedword))
    power_three = 1
    for t, e in enumerate(w, 1):
        if e == '1':
            power_three *= 3
        need(power_three.bit_length() > t, 'every original input prefix multiplier is at least one')
    cuts = asset['cuts']
    need(cuts == sorted(set(cuts)) and 0 <= cuts[0] < cuts[-1] < len(w),
         'distinct ordered cuts inside retained word')
    xrows, Dx, xinfo = trajectory(n, cuts)
    out = []
    for p in (9, 17):
        m = p * ((n + 1) // 32) - 1
        need(0 < m < n, 'original contraction')
        if p == 9:
            smaller = (n - 7) // 8
            need(smaller % 4 == 3 and step(step(smaller)) == m,
                 'two literal odd steps from the original one-eighth pole')
        yrows, Dy, yinfo = trajectory(m, cuts)
        rows = []
        for t in cuts:
            x, ox, dx = xrows[t]
            y, oy, dy = yrows[t]
            C = F(y + 1, x + 1) * F(3)**(ox - oy)
            need(Dx[t] == 3 * dx == 138, 'globally shallow input pd cut')
            need(C <= F(9, 10), 'full original completion budget at this finite cut')
            rows.append({'cut': t, 'input_envelope': Dx[t], 'input_depth': dx,
                         'output_envelope': Dy[t], 'output_depth': dy,
                         'input_bits': x.bit_length(), 'output_bits': y.bit_length(),
                         'input_weight': ox, 'output_weight': oy,
                         'completion_cap_9_10': True,
                         'completion_ratio_floor_1e12': (10**12 * C.numerator) // C.denominator})
        out.append({'p': p, 'rows': rows, 'output_trajectory': yinfo})
        print(json.dumps({'p': p, 'input': xinfo, 'output': yinfo,
                          'cuts': len(rows), 'maximum_full_output_envelope': max(r['output_envelope'] for r in rows),
                          'minimum_output_bits': min(r['output_bits'] for r in rows),
                          'last_envelopes': [r['output_envelope'] for r in rows[-8:]]}), flush=True)
    (HERE / 'paid_chain.json').write_text(json.dumps({
        'input_word': w, 'source_formula': 'residue(input_word+11111)+2^len(input_word+11111)',
        'input_trajectory': xinfo, 'input_prefix_noncontracting': True,
        'outputs': out}, indent=2) + '\n')


if __name__ == '__main__':
    main()
