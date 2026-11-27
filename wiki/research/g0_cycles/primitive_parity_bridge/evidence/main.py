"""Fixed parity-coordinate witnesses and a complete bounded target check.

Run from the repository root with uv run --no-sync python -O followed by
this path. Uses integer and Fraction arithmetic only, writes no files,
and does not infer a universal supplier from finite examples.
"""

import json
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path

from tools import evidence_parser
from util.exact import (CHECKER, Quad, coordinate, cycle, free, numerator,
                        require, smaller_targets, smooth_norm, unit6)
from util.selection import run as selection_checks


def jnorm(s):
    return smooth_norm(s.norm())


def two_arcs(word, m, b):
    k, total, delta, xs = cycle(word, m, b)
    for cut in range(1, k):
        a = sum(word[:cut])
        require(2 ** a * xs[cut] - m ** cut * xs[0] == b*numerator(word[:cut], m),
                'first literal arc with full carry')
        require(2 ** (total-a) * xs[0] - m ** (k-cut) * xs[cut] == b*numerator(word[cut:], m),
                'complementary literal arc with full carry')
        require(m ** k - 2 ** total == -delta, 'two-arc determinant')


def construction_checks(fixtures):
    rows = [(w, 3, 1, None) for w in fixtures['diagnostics']]
    rows += [(fixtures['word17'], 3, 1, F(187, 5)), (fixtures['word41'], 3, 1, None)]
    rows += [(c['word'], c['m'], c['b'], c['start']) for c in fixtures['controls']]
    for word, m, b, start in rows:
        if start is not None:
            require(cycle(word, m, b)[3][0] == start, 'fixed literal control/source start')
        for i in range(len(word)):
            w = word[i:] + word[:i]
            two_arcs(w, m, b)
            dat = coordinate(w, m, b)
            require(len(set(dat['xs'])) == len(word), 'primitive diagnostic word')

    control = coordinate([1, 1, 1, 2, 1, 1, 4], 3, -1)
    require([control['z'][j] for j in (0, 9, 2, 11)] == [17, 41, 25, 61], 'context witness states')
    for j in (0, 9, 2, 11):
        require(control['ticks'][j:j+4] == [(1, 0), (0, 1), (1, 0), (0, 1)],
                'matched context has two divisions, not four')
    difference = control['S'][0] - control['S'][2]
    require(difference == Quad(-20, -8, 6) and difference.norm() == 16, 'sharp repaired context divisor')
    require((-8) % 16 != 0 and (-20) % 16 != 0, 'false total-context divisor')
    theta = control['theta']
    associate = Quad(0, -1, 6)*theta
    require(theta == Quad(64, -27, 6) and theta.norm() == -278, 'minus-map conductor')
    require(associate == Quad(162, -64, 6) and associate.norm() == 1668,
            'localized negative-norm unit changes conductor sign')
    require(associate.sign() > 0 and associate.conj().sign() > 0, 'associate totally positive')


def bounded_norms(fixtures):
    dat = coordinate(fixtures['word41'])
    q = 420491770248316829
    require((dat['k'], dat['total'], dat['delta']) == (41, 65, q), 'bounded-pair source totals')
    require(min(dat['xs']) == F(163501538409219679187, q), 'large minimum of pair witness')
    require(max(dat['xs']) == F(1774347281370148593565, q), 'maximum of pair witness')
    ss = dat['S']
    integer_coefficients = []
    for s in ss:
        aa, bb = q*s.a, q*s.b
        require(aa.denominator == bb.denominator == 1, 'fixed common coordinate denominator')
        integer_coefficients.append((int(aa), int(bb)))
    best, count = None, 0
    weights = [F(2) ** u * F(3) ** v for u in range(-8, 9) for v in range(-8, 9)]
    # Pair reversal changes the expression by a smooth scalar with inverse
    # weight, so these unordered pairs cover the stated ordered domain.
    for (a, b), (c, d) in combinations(integer_coefficients, 2):
        for weight in weights:
            p, den = weight.numerator, weight.denominator
            norm = (p*a-den*c) ** 2 - 6*(p*b-den*d) ** 2
            if norm:
                score_numerator = free(norm)
                best = score_numerator if best is None else min(best, score_numerator)
            count += 1
    require(count == 398242 and best == q*q, 'complete bounded pair minimum is one')
    require(ss[0]/2-ss[1] == Quad(0, -1, 6), 'attained pair boundary')
    triple = ss[34]-ss[41]+ss[50]
    offset = ss[6]/2-ss[43]+1
    require(triple == Quad(F(24413738696621466988, q), F(9966676504304589042, q), 6),
            'fixed three-phase repair coefficients')
    require(triple.norm() == F(2853037647615560, 22131145802542991)
            and jnorm(triple) == F(356629705951945, 22131145802542991) < 1,
            'three-phase repair exact norm')
    require(offset == Quad(F(-129766273917453844480, q), F(-52977558090576227824, q), 6),
            'fixed offset repair coefficients')
    require(offset.norm() == F(-1056194327770545664, q)
            and jnorm(offset) == F(2062879546426847, q) < 1, 'offset repair exact norm')

    small = coordinate([1, 1, 1, 1, 4])
    require(small['xs'] == [F(n, 13) for n in (211, 323, 491, 743, 1121)], 'small triple source')
    scores = []
    for i, j, k in combinations(range(4), 3):
        for u, v in product((-1, 1), repeat=2):
            g = small['S'][i] + u*small['S'][j] + v*small['S'][k]
            require(g.norm() != 0, 'small triple nonzero')
            scores.append(jnorm(g))
    require(len(scores) == 16 and min(scores) == F(23, 13), 'complete signed triple failure')
    g = small['S'][0]-small['S'][1]-1
    require(g == Quad(F(-580, 13), F(-336, 13), 3)
            and g.norm() == F(-176, 13) and jnorm(g) == F(11, 13), 'small offset repair')

    long = coordinate([1]*12+[2, 3, 7])
    g = long['S'][0]-long['S'][1]
    require(g == Quad(F(-1095299901, 2428309), F(-683790336, 2428309), 3)
            and g.norm() == F(-3 ** 13 * 52441, 2428309), 'long diagnostic full-valuation certificate')
    # The entire proposed (5,8) target cell has 35 positive words, each
    # with four half coordinates. Conjugation does not change J of norm.
    target_classes = set()
    words = 0
    for cuts in combinations(range(1, 8), 4):
        points = (0,)+cuts+(8,)
        w = [points[i+1]-points[i] for i in range(5)]
        td = coordinate(w)
        require(min(td['xs']) >= 3, 'long diagnostic target cell minimum')
        target_classes.update(map(jnorm, td['S']))
        words += 1
    fold_classes = set()
    for i, j, k in combinations(range(long['r']), 3):
        for u, v in product((-1, 1), repeat=2):
            fold = long['S'][i]+u*long['S'][j]+v*long['S'][k]
            if fold.norm():
                fold_classes.add(jnorm(fold))
    require(words == 35 and target_classes.isdisjoint(fold_classes),
            'no long-diagnostic signed triple unit reconstruction at totals (5,8)')


def reconstruction(fixtures):
    word = fixtures['word17']
    dat = coordinate(word)
    ss = dat['S']
    require((dat['k'], dat['total'], dat['delta']) == (17, 27, 5077565), 'conjugation source totals')
    require(min(dat['xs']) == F(187, 5), 'source reduced denominator and minimum')
    bounds, targets = smaller_targets(5, 17)
    require(bounds == [5, 5, 28, 13, 159, 28, 17, 59, 28, 159, 45, 28, 78, 40, 159, 59],
            'all proved minimum bounds for shorter targets')
    require(targets == {(19, 31, 49): (1, 1, 3), (23, 37, 29): (1, 2, 2)},
            'complete smaller-period targets of denominator dividing five')
    tt = [s for w in targets.values() for s in coordinate(w)['S']]
    require(min(map(jnorm, ss)) == F(1151, 5) and max(map(jnorm, tt)) == F(47, 5),
            'all source and shorter-target norm classes separated')
    for s in ss:
        aa, bb = s.a*5, s.b*5
        require(aa.denominator == bb.denominator == 1, 'source denominator five coefficients')
        require((int(aa)+int(bb)) % 5 == 0 and (int(aa)-int(bb)) % 5 != 0,
                'source supported on minus split conductor component')
    for s in tt:
        aa, bb = s.a*5, s.b*5
        require(aa.denominator == bb.denominator == 1, 'target denominator five coefficients')
        require((int(aa)-int(bb)) % 5 == 0 and (int(aa)+int(bb)) % 5 != 0,
                'target supported on plus split conductor component')

    gamma = ss[1]+ss[13]+ss[14]
    unit = Quad(F(89, 18), F(109, 54), 6)
    target = Quad(F(74, 5), F(29, 5), 6)
    require(ss[1] == Quad(F(8324, 5), F(3396, 5), 6)
            and ss[13] == Quad(F(2654, 5), F(1091, 5), 6)
            and ss[14] == Quad(F(3278, 5), F(1327, 5), 6), 'participating source coordinates')
    require(gamma == Quad(F(14256, 5), F(5814, 5), 6), 'forcing-based fold coefficients')
    require(gamma.norm() == F(83592, 5) and jnorm(gamma) == F(43, 5) > 1,
            'reconstruction fold has no strict norm certificate')
    require(unit6(unit) and unit.norm() == F(1, 972) and unit.inv() == Quad(4806, -1962, 6),
            'full localized unit including bad-prime valuations')
    require(unit*gamma.conj() == target, 'literal target coordinate identity')
    require(ss[14] == Quad(0, F(1, 2), 6)*ss[13]+1, 'actual mixed-tick unit forcing')
    epsilon = Quad(5, 2, 6)
    first = gamma/18
    second = first/Quad(3, 1, 6)
    third = second/epsilon
    require(first == Quad(F(792, 5), F(323, 5), 6)
            and second == Quad(F(146, 5), F(59, 5), 6)
            and third == Quad(F(22, 5), F(3, 5), 6)
            and epsilon*third.conj() == target, 'complete reduction stages')
    target_word = [1, 2, 2]
    tdat = coordinate(target_word)
    require(tdat['xs'] == [F(23, 5), F(37, 5), F(29, 5)]
            and tdat['S'][1] == target and len(set(tdat['xs'])) == 3
            and min(tdat['xs']) > 3, 'literal positive nontrivial primitive target')
    anchor = 0
    for i in range(17):
        sr = coordinate(word[i:]+word[:i])['S']
        g = sum((sr[(j-anchor) % 22] for j in (1, 13, 14)), Quad(0, 0, 6))
        require(g == gamma, 'all source rotations retain anchored fold')
        anchor += 1+word[i]
    anchor = 0
    for i in range(3):
        tr = coordinate(target_word[i:]+target_word[:i])['S']
        require(tr[(1-anchor) % 4] == target, 'all target rotations retain literal decoding')
        anchor += 1+target_word[i]
    other = ss[0]+ss[10]-ss[16]
    u1 = Quad(F(-881, 2), F(-1079, 6), 6)
    require(other == Quad(F(-696, 5), F(-284, 5), 6) and jnorm(other) == F(1, 5)
            and unit6(u1) and u1.norm() == F(1, 12)
            and u1*other.conj() == coordinate([1, 1, 3])['S'][1], 'second full reconstruction')


def cubic(word):
    k, total, _, xs = cycle(word)
    t, a = k//3, total//3
    prefix = [0]
    for e in word*2:
        prefix.append(prefix[-1]+e)
    rows = []
    for i in range(t+1):
        lev = [prefix[i+j*t]-prefix[i]-j*a for j in range(3)]
        weights = [2 ** (l-min(lev)) for l in lev]
        values = [weights[j]*xs[(i+j*t) % k] for j in range(3)]
        s = sum(values)
        aa, bb = values[0]-values[2], values[1]-values[2]
        require([(s+2*aa-bb)/3, (s-aa+2*bb)/3, (s-aa-bb)/3] == values,
                'cubic character data invert all three phases')
        rows.append((weights, s, (aa, bb)))
    alphas = []
    for i in range(t):
        ratio = F(2 ** word[i]*rows[i][0][0], rows[i+1][0][0])
        require(ratio.denominator == 1 and int(ratio) & (int(ratio)-1) == 0, 'dyadic trace transport')
        alpha = int(ratio).bit_length()-1
        require(2 ** alpha*rows[i+1][1] == 3*rows[i][1]+sum(rows[i][0]), 'full varying trace forcing')
        alphas.append(alpha)
    return rows[:t], alphas


def other_fixed_witnesses():
    original = coordinate([1, 1, 3])['S'][2]
    require(original == Quad(F(76, 5), F(31, 5), 6), 'state-unit reduction input')
    require(Quad(5, -2, 6)*original == Quad(F(8, 5), F(3, 5), 6), 'state-unit reduction output')
    x = F(3, 5)
    orbit = [x]
    for _ in range(3):
        value = 3*x+1
        e = (value.numerator & -value.numerator).bit_length()-1
        x = value/2 ** e
        orbit.append(x)
    require(orbit == [F(n, 5) for n in (3, 7, 13, 11)], 'reduced endpoint fails full short closure')
    pi = Quad(0, 1, 2)
    phases = [Quad(a, b, 2) for a, b in ((9, 10), (15, 7), (21, 23), (69, 32), (13, 6))]
    for j, n in enumerate((3, 1, 1, 8, 3)):
        scale = Quad(2 ** (n//2), 0, 2) if n % 2 == 0 else 2 ** (n//2)*pi
        require(3*phases[j]+1 == scale*phases[(j+1) % 5], 'unguarded quadratic five-cycle literal step')
        require(phases[(j+1) % 5].a.denominator == 1 and int(phases[(j+1) % 5].a) % 2 == 1,
                'unguarded quadratic cycle exact pi valuation')
    require(3*Quad(3, 2, 2)-1 == 2*pi*Quad(3, 2, 2), 'minus-map guarded fixed point')
    rows, alphas = cubic([2, 2, 2, 1, 2, 1, 2, 2, 1])
    require([r[0] for r in rows] == [[1, 2, 1], [1, 1, 1], [1, 1, 1]]
            and [r[1] for r in rows] == [24, 19, 15] and alphas == [2, 2, 1], 'cubic varying-mass witness')
    require([r[2] for r in rows] == [(F(a, 2617), F(b, 2617))
                                    for a, b in ((-288, -531), (-216, 256), (-162, 192))],
            'cubic character retains complementary conductor')
    rows, alphas = cubic([1, 1, 2, 1, 1, 4, 1, 1, 3])
    require([r[0] for r in rows] == [[2, 1, 2]]*3
            and [r[1] for r in rows] == [19, 31, 49] and alphas == [1, 1, 3], 'constant-five normalizer failure')
    _, _, delta, xs = cycle([1, 1, 2, 1, 1, 4, 1, 1, 3])
    require(delta == 13085 and min(xs) == F(7999, 2617), 'full normalizer source nonordinary')
    long_rows, _ = cubic([1]*12+[2, 3, 7])
    require([sum(r[0]) for r in long_rows] == [73, 73, 73, 37, 10], 'long varying masses')
    for i in range(1, 4):
        for j in range(1, 5-i):
            require(cycle([i, j, 5-i-j])[3][0].denominator == 5, 'all six literal (3,5) targets retain five')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    fixtures = json.loads((Path(__file__).parent/'assets/witnesses.json').read_text())
    construction_checks(fixtures)
    bounded_norms(fixtures)
    reconstruction(fixtures)
    other_fixed_witnesses()
    selection_checks(fixtures)
    print('Checked full arcs and rotated clocks, bounded norm failures, all shorter q|5 targets,')
    print('both conjugated literal reconstructions, quadratic and cubic control witnesses.')
    print('Checked reach, signed transport modes, phase-gap closure tests and the full conductor obstruction.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
