"""Exact literal binary carry construction; exploratory claims are scoped.

No imported Collatz or matrix helper is used. The source values are computed
independently by affine composition, then every bit gate is checked against
their 2-adic residues. All writes stay beside this script.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json

def rational_cycle(e, a=3, c=1):
    den = (1 << sum(e)) - a ** len(e)
    num = 0
    s = 0
    for k in e:
        num = a * num + c * (1 << s)
        s += k
    y = Fraction(num, den)
    vals = []
    for k in e:
        vals.append(y)
        y = (a * y + c) / (1 << k)
    if not y == vals[0]:
        raise AssertionError('Failed obligation: y == vals[0]')
    return vals

def trajectory(a, c, seed, count=None):
    y = seed
    vals, e = ([], [])
    while count is None or len(e) < count:
        vals.append(y)
        z = a * y + c
        v = (z & -z).bit_length() - 1
        if not v > 0:
            raise AssertionError('Failed obligation: v > 0')
        e.append(v)
        y = z >> v
        if count is None and y == seed:
            break
        if not len(e) < 10000:
            raise AssertionError('Failed obligation: len(e) < 10000')
    return (e, vals, y)

def cap(e):
    k, total, s = (len(e), sum(e), 0)
    for j, v in enumerate(e, 1):
        s += v
        if k * s > total * j + k - 1:
            return False
    return True

def bit_rows(e, c=1, depth=100):
    """For positive odd c and multiplier 3, retain full physical forcing.

    b_ij + b_i,j-1 + c_j + h_i,j-1
      = b_i+1,j-e_i + 2 h_ij.
    The quotient carry h can be 2 for changed forcing; at unit forcing it
    belongs to {0,1}. b is uniquely determined modulo 2 at each new level.
    """
    k = len(e)
    bits, carries = ([], [])
    h = [0] * k
    for j in range(depth):
        cj = c >> j & 1
        previous = bits[-1] if bits else [0] * k
        bj, hj = ([], [])
        for i, v in enumerate(e):
            target = bits[j - v][(i + 1) % k] if j >= v else 0
            q = previous[i] + h[i] + cj - target
            bit = q % 2
            carry = (q + bit) // 2
            if not carry in (0, 1, 2):
                raise AssertionError('Failed obligation: carry in (0, 1, 2)')
            if c == 1:
                if not carry in (0, 1):
                    raise AssertionError('Failed obligation: carry in (0, 1)')
            bj.append(bit)
            hj.append(carry)
            if not bit + previous[i] + h[i] + cj == target + 2 * carry:
                raise AssertionError('Failed obligation: bit + previous[i] + h[i] + cj == target + 2 * carry')
        bits.append(bj)
        carries.append(hj)
        h = hj
    return (bits, carries)

def inspect(e, c=1, depth=100):
    vals = rational_cycle(e, c=c)
    bits, carries = bit_rows(e, c, depth)
    residues = [0] * len(e)
    empty_columns = []
    extinction = None
    for j, (bj, hj) in enumerate(zip(bits, carries)):
        modulus = 1 << j + 1
        for i in range(len(e)):
            residues[i] += bj[i] << j
            if not residues[i] == vals[i].numerator * pow(vals[i].denominator, -1, modulus) % modulus:
                raise AssertionError('Failed obligation: residues[i] == vals[i].numerator * pow(vals[i].denominator, -1, modulus) % modulus')
        if j > 1 and (not any(bj)) and (not any(hj)):
            empty_columns.append(j)
        if j >= c.bit_length() and (not any(hj)):
            pending = all((not any(bits[t]) for t in range(max(0, j - max(e) + 1), j + 1)))
            if pending and extinction is None:
                extinction = j
    integer = all((v.denominator == 1 for v in vals))
    if extinction is not None:
        if not (integer and all((v >= 0 for v in vals))):
            raise AssertionError('Failed obligation: integer and all((v >= 0 for v in vals))')
    if integer and all((v > 0 for v in vals)) and (depth > max((int(v).bit_length() for v in vals)) + max(e) + c.bit_length()):
        if not extinction is not None:
            raise AssertionError('Failed obligation: extinction is not None')
    r = residues[0]
    empty_revival = next((j for j in empty_columns if any((any(bits[t]) or any(carries[t]) for t in range(j + 1, depth)))), None)
    return dict(word=list(e), c=c, values=[str(v) for v in vals], cap=cap(e), integer=integer, extinction=extinction, empty_revival=empty_revival, first_columns=[dict(bit=b, carry=h) for b, h in zip(bits[:16], carries[:16])], last_residue=str(r))

def comps(total, k):
    for cuts in combinations(range(1, total), k - 1):
        points = (0,) + cuts + (total,)
        yield tuple((points[i + 1] - points[i] for i in range(k)))

def main():
    report = {}
    for name, c, e in [('rational_1^4_2^6', 1, [1] * 4 + [2] * 6), ('cleared_1^4_2^6', 499, [1] * 4 + [2] * 6), ('rational_1114', 1, [1, 1, 1, 4]), ('cleared_1114', 47, [1, 1, 1, 4])]:
        report[name] = inspect(e, c)
    for name, c, y in [('unit', 1, 1), ('offset5_17', 5, 187), ('offset59', 59, 217)]:
        e, values, end = trajectory(3, c, y)
        if not end == y:
            raise AssertionError('Failed obligation: end == y')
        report[name] = inspect(e, c)
    for y, k in [(27, 37), (41, 37), (73, 37), (31, 35), (47, 35), (63, 34), (71, 32), (257, 17)]:
        e, vals, end = trajectory(3, 1, y, k)
        report[f'transient_{y}_{k}'] = inspect(e)
        report[f'transient_{y}_{k}']['actual_end'] = end
    count = 0
    first_empty = None
    for k in range(2, 9):
        for total in range((3 ** k).bit_length(), 2 * k):
            for e in comps(total, k):
                if min((e[i:] + e[:i] for i in range(k))) != e:
                    continue
                vals = rational_cycle(e)
                if min(vals) <= 1:
                    continue
                out = inspect(e, depth=48)
                count += 1
                if not not out['integer']:
                    raise AssertionError("Failed obligation: not out['integer']")
                if first_empty is None and out['empty_revival'] is not None:
                    first_empty = out
    report['small_grid'] = dict(count=count, first_empty_revival=first_empty)
    Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
    for name, v in report.items():
        if name != 'small_grid':
            print(name, 'cap', v['cap'], 'extinction', v['extinction'], 'empty_revival', v['empty_revival'])
    print('grid', count, 'first_empty', None if first_empty is None else (first_empty['word'], first_empty['empty_revival']))
if __name__ == '__main__':
    main()
