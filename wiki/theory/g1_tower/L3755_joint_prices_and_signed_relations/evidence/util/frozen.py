"""Exact signed weak-scale and frozen-coordinate applicability checks.

The exact checks do not assert an infinite divergent orbit.  The universal
summability argument is in the proof of L3756, derived from L6000's proof.
"""
from fractions import Fraction as F
from pathlib import Path
import json

from .relations import power_defect, require


def trajectory(n, count, a=3, c=1):
    xs = [n]
    for _ in range(count):
        x = xs[-1]
        xs.append((a * x + c) // 2 if x % 2 else x // 2)
    return xs


def weak_sign(terms, split, lam):
    moments = [power_defect(terms, split, k) for k in (1, 2, 3)]
    first = next(r for r in moments if r['defect'])
    d, defect = first['degree'], first['defect']
    r = lam * len(terms)**2
    require(0 < r < 1, 'uniform logarithm series domain')
    leading = F((-1)**(d + 1) * defect, d) * lam**d
    tail = r**(d + 1) / ((d + 1) * (1 - r))
    require(abs(leading) > tail, 'rational certificate of strict signed mean')
    return dict(N=len(terms), split=split, lambda_=str(lam),
                first_degree=d, defect=defect,
                lower=str(leading-tail), upper=str(leading+tail),
                sign='positive' if leading > 0 else 'negative')


def frozen_check(n, count):
    xs = trajectory(n, count)
    odd, Y, series, product = 0, F(n+1), F(n+1), F(n+1)
    H, ys = [], []
    for t, x in enumerate(xs):
        h = F(2**t, 3**odd)
        now = h * (x + 1)
        require(now == Y == series == product, 'frozen-coordinate exact identities')
        H.append(h)
        ys.append(now)
        if t == count:
            break
        if x % 2:
            odd += 1
        else:
            series += h
            product *= F(x + 2, x + 1)
        Y = F(2**(t+1), 3**odd) * (xs[t+1]+1)
    # Every suffix, including all terminal rows, uses the same original source.
    for t in range(count):
        eps = sum((H[i] / H[t] for i in range(t, count) if xs[i] % 2 == 0), F(0))
        require(eps == (ys[-1] - ys[t]) / H[t], 'additive suffix identity')
        require(eps == (xs[t] + 1) * (ys[-1] / ys[t] - 1), 'multiplicative suffix identity')
    first_repeat = next((t for t, x in enumerate(xs) if x in xs[:t]), None)
    return dict(n=n, count=count, first_repeat=first_repeat,
                Y_initial=str(ys[0]), Y_final=str(ys[-1]),
                final_bits=max(ys[-1].numerator.bit_length(),
                               ys[-1].denominator.bit_length()))


def main():
    (Path(__file__).resolve().parents[1] / 'output').mkdir(exist_ok=True)
    signs = [weak_sign([(0, 1), (1, 1), (2, 1)], 2, F(1, 10000)),
             weak_sign([(0, 1), (1, 1), (3, 1)], 2, F(1, 10000))]
    xs = trajectory(27, 65)
    signs.append(weak_sign([(t, x+1) for t, x in enumerate(xs)], 65, F(1, 10**13)))
    require([r['sign'] for r in signs] == ['negative', 'positive', 'positive'], 'signed controls')
    require(signs[-1]['first_degree'] == 3 and signs[-1]['defect'] == 288, 'actual source-27 cubic defect')
    frozen = [frozen_check(n, count) for n, count in
              ((1, 40), (27, 96), (41, 96), (2**31-1, 160))]
    # The native cycle violates a putative all-orbit finite real limit.
    cyc = trajectory(1, 40)
    for k in range(20):
        require(F(2**(2*k), 3**k) * (cyc[2*k]+1) == 2 * F(4, 3)**k, 'repeated cycle has no finite frozen limit')
    # L6000's exact ternary threshold certificates, including terminal growth.
    require(3**24 < 2**39, 'ternary compression threshold')
    require(5**40 < 2**55 * 3**24, 'binomial threshold')
    require(3**40 < 2**79, 'terminal growth threshold')
    # A fixed point and signed cycle must remain excluded by distinctness.
    require(trajectory(1, 3, 3, -1) == [1, 1, 1, 1], 'signed fixed-point control')
    require(trajectory(5, 3, 3, -1) == [5, 7, 10, 5], 'signed cycle control')
    require(trajectory(13, 7, 5, 1) == [13, 33, 83, 208, 104, 52, 26, 13], 'quinary cycle control')
    data = dict(weak_signs=signs, frozen_identities=frozen,
                infinite_orbit_asserted=False,
                note='The first two signed controls are not orbit graphs; the third is the complete source-27 prefix.')
    (Path(__file__).resolve().parents[1] / 'output' / 'phase_tail_checks.json').write_text(json.dumps(data, indent=2)+'\n')
    print('exact weak-scale signs:', [r['sign'] for r in signs])
    print('complete original-source frozen identities:', len(frozen))

    return data


if __name__ == '__main__':
    main()
