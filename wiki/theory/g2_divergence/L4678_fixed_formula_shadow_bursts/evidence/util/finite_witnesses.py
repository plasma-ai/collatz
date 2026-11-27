"""Replay whole original pairs, finite floors, full D, and charge failures.

Witnesses are finite mathematical inputs. Their discovery searches are not
rerun. Both prescribed original residues are reconstructed from the complete
word, including the six final guard bits, before checking the actual orbits.
"""

from fractions import Fraction as F
import json

from common import ASSETS, OUTPUT, require
from core import A, D, Jless, T, d, depthword
from families import lift, orbit_cycle
from model import B0, guard_bits


def full_depths(values):
    ds = [0] * len(values)
    ds[-1] = D(values[-1])
    for t in range(len(values) - 2, -1, -1):
        ds[t] = max(3 * d(values[t]), ds[t + 1] - 2)
    return ds


def pair_trace(n, m, es, hs):
    require(n > 0 and m > 0 and F(m) == A * (n + 1) + B0 - 1,
            'literal original formula')
    require(Jless(m, n), 'strict original payment')
    x, y, delta, b = n, m, 0, B0
    states, ratios = [], 0
    for t in range(len(es) + 1):
        a = A * F(3) ** delta
        require(y + 1 == a * (x + 1) + b, ('affine coordinates', t))
        require(not Jless(x, n), ('whole stated forward floor', t))
        states.append((x, y, delta, b))
        if t == len(es):
            break
        eps, eta = x % 2, y % 2
        require((eps, eta) == (es[t], hs[t]), ('literal two-source word', t))
        ap = a * F(3) ** (eta - eps)
        bp = (3**eta * b + 1 - eta - ap * (1 - eps)) / 2
        xx, yy = T(x), T(y)
        # The normalized coordinate ratio uses both positive originals.
        require(ap * F(xx + 1, yy + 1) == a * F(x + 1, y + 1)
                * (1 + F(1 - eps, x + 1)) / (1 + F(1 - eta, y + 1)),
                ('signed-tail ratio identity', t))
        if b < 0 and bp < 0:
            c, cp = -b, -bp
            W, Wp = F(y + 1) / c, F(yy + 1) / cp
            ratio = (1 + F(1 - eta, 3**eta * (y + 1))) / (
                1 + (ap * (1 - eps) - (1 - eta)) / (3**eta * c))
            require(Wp / W == ratio, ('nonlinear charge identity', t))
            if eta:
                require(Wp <= W and ((Wp < W) == (eps == 0)),
                        ('output-odd charge sign', t))
            ratios += 1
        x, y, delta, b = xx, yy, delta + eta - eps, bp
    return states, ratios


def circuits(name):
    obj = json.loads((ASSETS / f'{name}.json').read_text())
    spec = obj.get('final', obj)
    es, hs = list(map(int, spec['input_bits'])), list(map(int, spec['output_bits']))
    rows = obj['circuits']
    last = rows[-1]
    w = es + guard_bits(last['delta'], F(last['carry']))
    answer = []
    for mod3 in (0, 1):
        n = lift(w, mod3)
        mq = A * (n + 1) + B0 - 1
        require(mq.denominator == 1, 'original source integrality')
        m = int(mq)
        if name == 'circuits' and mod3 == 0:
            require(n == int(spec['n']) and m == int(spec['source']), 'exact circuit input')
        if name == 'margins':
            f = next(f for f in obj['fixtures'] if f['mod3'] == mod3)
            require(n == int(f['n']) and m == int(f['source']), 'exact margin input')
        ss, checks = pair_trace(n, m, es, hs)
        xs, ys = [s[0] for s in ss], [s[1] for s in ss]
        dx, dy = full_depths(xs), full_depths(ys)
        require(dx[0] == 12, 'whole initial input D')
        count = sum(dx[t] == 3 * d(xs[t]) and dx[t] <= 39 for t in range(len(ss)))
        require(count == (407 if name == 'circuits' else 496), 'pd cuts with full D at most 39')
        previous_end, previous_cut = 20, 0
        for row in rows:
            t = row['return_time']
            end = t - row['reset']
            start = end - row['K']
            require(all(h == 1 for h in hs[start:end]) and all(h == 0 for h in hs[end:t]),
                    'complete burst and reset bits')
            require(3 * row['K'] - 2 * (start - previous_end) == row['margin'], 'cover margin')
            require(ss[t][2:] == (row['delta'], F(row['carry'])), 'exact carry return')
            require(F(ys[t] + 1, ys[previous_cut] + 1)
                    * ss[previous_cut][3] / ss[t][3] > 1, 'W increases across selected circuit')
            previous_end, previous_cut = end, t
        if name == 'circuits':
            require(dy[0] == 29 and min(dy[20:665]) == 27, 'whole output cover on the stated window')
            require(len(es) == 785 and n.bit_length() == 2072 + mod3, 'circuit size')
            x, y, delta, b = ss[632]
            xx, yy, dd, bb = ss[785]
            require(delta == dd == -36 and sum(es[632:]) == sum(hs[632:]) == 97,
                    'equal-defect counterexample')
            require(b == -F(11993432800028873357, 44472484532444184)
                    and bb == -F(213662222769548547641, 1067339628778660416), 'counterexample carries')
            require(xx > x and yy > y and -bb < -b and all(s[3] < 0 for s in ss[632:]),
                    'finite charge counterexample signs')
            require(3**97 > 2**153, 'counterexample homogeneous expansion')
            shadow_rows = []
            for row, transient in zip(rows, (257, 220, 377, 310, 500, 404)):
                start = row['return_time'] - row['reset'] - row['K']
                x, y, delta, b = ss[start]
                q = -b / (A * F(3)**delta) - 1
                cy = orbit_cycle(q, limit=2000)
                require(cy is not None and len(cy[0]) == transient, 'actual shadow transient')
                require(row['K'] < transient, 'burst ends before the shadow cycle')
                if start == 460:
                    require(q == 56892500057120636633150911 and len(cy[2]) == 2
                            and set(cy[2]) == {F(1), F(2)},
                            'ordinary integer shadow and its reached cycle')
                else:
                    require(len(cy[2]) == 11 and sum(cy[3]) == 3, 'eleven-cycle shadow')
                shadow_rows.append((start, str(q), transient, ''.join(map(str, cy[3]))))
            for start, K in ((36, 32), (99, 32), (158, 48)):
                require(3**sum(es[start:start + K]) > 2**K, 'expanding entire shadow burst')
        else:
            require(len(es) == 962 and n.bit_length() == 2452, 'margin fixture size')
            require(dy[-1] == (4332 if mod3 == 0 else 4326), 'full final source D beyond finite floor')
        answer.append(dict(mod3=mod3, n_bits=n.bit_length(), steps=len(es),
                           Dn=dx[0], Dm=dy[0], pd_count=count, ratio_checks=checks,
                           returns=[dict(t=row['return_time'], Dx=dx[row['return_time']],
                                         Dy=dy[row['return_time']]) for row in rows]))
    return answer


def reset_witnesses():
    obj = json.loads((ASSETS / 'reset_witnesses.json').read_text())
    counts = {}
    for group, cases in obj.items():
        count = 0
        for case in cases:
            for row in case.get('fixtures', []):
                n, m, t_end = int(row['n']), int(row['source']), row['return_time']
                require(n % 3 == row['mod3'] and m > 0 and F(m) == A*(n + 1) + B0 - 1,
                        'reset original, integrality and ternary guard')
                require(Jless(m, n), 'reset original payment')
                x, y, odds_x, odds_y, first_fail = n, m, 0, 0, None
                for t in range(t_end + 1):
                    if first_fail is None and Jless(x, n):
                        first_fail = t
                    if t < t_end:
                        odds_x += x % 2
                        odds_y += y % 2
                        x, y = T(x), T(y)
                delta = odds_y - odds_x
                b = y + 1 - A * F(3)**delta * (x + 1)
                require((first_fail, delta, b) == (row['floor_fail'], row['delta'], F(row['carry'])),
                        'reset floor and signed endpoint')
                require((D(n), D(x), D(y)) == (row['Dn'], row['Dx_return'], row['Dy_return']),
                        'reset whole depth values')
                count += 1
        counts[group] = count
    require(counts == {'resets': 12, 'extra_growth': 8, 'shortened': 24}, 'declared reset witness domain')
    require([r['fixtures'][0]['floor_fail'] for r in obj['resets']] == [204,335,408,568,675,909],
            'six immediate reset failure clocks')
    return counts


def initial_floor():
    w = depthword([(dd, 1) for dd in (4, 2, 3, 2, 4)]) + [1, 1, 0] * 5
    odds = 0
    for t in range(28):
        depth = 0
        for bit in w[t:]:
            if not bit:
                break
            depth += 1
        require(F(3)**(9*odds) / F(2)**(9*t + 8*depth - 32) >= 1, 'initial homogeneous floor')
        odds += w[t]
    require(3**39 > 2**55 and 3**123 < 2**220 and 3**26 > 2**40, 'exact rate comparisons')
    five = [1, 3, 8, 4, 2]
    require(all(((5*x+1)//2 if x % 2 else x//2) == five[(i+1) % 5]
                for i, x in enumerate(five)), 'native quinary cycle')
    d5 = lambda x: ((3*x+1) & -(3*x+1)).bit_length() - 1
    require(max(3*d5(x)-2*t for t,x in enumerate(five)) == 6, 'full quinary D at one')


def main():
    initial_floor()
    result = dict(circuits=circuits('circuits'), margins=circuits('margins'), resets=reset_witnesses())
    (OUTPUT / 'finite_witnesses.json').write_text(json.dumps(result, indent=2) + '\n')
    print(result)


if __name__ == '__main__':
    main()
