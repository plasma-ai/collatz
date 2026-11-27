"""Check mechanical barriers and complete inverse word constructors.

Run from the repository root:
    uv run --no-sync python wiki/research/models_computation/native_offset_descent/inverse_covers/evidence/main.py

Exact integers and Fraction only; dependencies are the standard library and
the repository Checker/evidence_parser. All inputs are explicit below. No
scratch file or cached result is read. Expected runtime: under one minute.
Checks remain active with python -O. Finite parameter checks supplement the
all-parameter proofs of L9691--L9694; they do not prove ordinary-source
coverage or a universal resonant-integrality condition.
"""

from fractions import Fraction as F
from itertools import accumulate
from math import gcd

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
A = (1, 2)
B = (1, 2, 2)
H = A + B
STATE = ((F(62377, 69984), F(-43027, 69984)),
         (F(62377, 52488), F(-48859, 52488)))
LONG = {
    (0, 2): (1, 1, 2, 2, 1, 2, 2),
    (1, 2): (1, 2, 1, 2, 2, 1, 2, 2),
    (0, 3): (1, 1, 2, 1, 2, 2, 2, 1, 2),
    (1, 3): (1, 2, 1, 2, 1, 2, 2, 2, 1, 2),
    (0, 4): (1, 1, 2, 1, 2, 1, 3, 1, 2, 1, 2),
    (1, 4): (1, 2, 1, 2, 1, 2, 1, 3, 1, 2, 1, 2),
}


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def v2(value):
    value = F(value)
    if not value:
        raise ValueError('valuation of zero')
    n, d = abs(value.numerator), value.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def numerator(word, coefficient=3):
    total, power = 0, 1
    for exponent in word:
        total = coefficient * total + power
        power <<= exponent
    return total


def affine(word):
    return F(3**len(word), 2**sum(word)), F(numerator(word), 2**sum(word))


def compose(left, right):
    return left[0] * right[0], left[0] * right[1] + left[1]


def inverse(row):
    return 1 / row[0], -row[1] / row[0]


def at(row, value):
    return row[0] * value + row[1]


def productions(word, initial=(F(1), F(0))):
    rows, x = [], initial
    for exponent in word:
        raw = (3 * x[0], 3 * x[1] + 1)
        rows.append(raw)
        x = (raw[0] / 2**exponent, raw[1] / 2**exponent)
    return rows


def cycle(word, coefficient=3, offset=1):
    d = 2**sum(word) - coefficient**len(word)
    require(d != 0, 'nonzero cycle conductor')
    start = F(offset * numerator(word, coefficient), d)
    x, labels = start, []
    for exponent in word:
        require(x > 0 and v2(x) == 0, 'positive odd rational phase')
        raw = coefficient * x + offset
        require(v2(raw) == exponent, 'exact native cyclic valuation')
        labels.append(x)
        x = raw / 2**exponent
    require(x == start, 'native rational closure')
    return labels


def height(word):
    return max(3 * x + 1 for x in cycle(word))


def native_path(word, start, coefficient=3, offset=1):
    x, labels = start, [start]
    for exponent in word:
        require(isinstance(x, int) and x > 0 and x % 2 == 1,
                'ordinary positive odd path label')
        raw = coefficient * x + offset
        require(v2(raw) == exponent, 'exact native integer valuation')
        x = raw // 2**exponent
        labels.append(x)
    return labels


def cylinder(word):
    total = sum(word)
    modulus = 2**(total + 1)
    residue = ((2**total - numerator(word)) *
               pow(3**len(word), -1, modulus)) % modulus
    return residue, modulus


def compositions(n, total):
    if n == 1:
        yield (total,)
    else:
        for first in range(1, total - n + 2):
            for tail in compositions(n - 1, total - first):
                yield (first,) + tail


def ceil_ratio(n, d):
    return -((-n) // d)


def upper(n, total):
    return tuple(ceil_ratio((j + 1) * total, n) - ceil_ratio(j * total, n)
                 for j in range(n))


def canonical(word):
    return min(word[j:] + word[:j] for j in range(len(word)))


def minimax_checks():
    count = 0
    for n in range(1, 10):
        for total in range(n, 2 * n + 1):
            d = 2**total - 3**n
            if d <= 0:
                continue
            mechanical = upper(n, total)
            bound = F(numerator(mechanical), d)
            require(max(cycle(mechanical)) == bound, 'mechanical maximum')
            for word in compositions(n, total):
                prefixes = (0,) + tuple(accumulate(word))
                i = min(range(n), key=lambda j: n * prefixes[j] - j * total)
                rotated = word[i:] + word[:i]
                rp = (0,) + tuple(accumulate(rotated))
                require(all(rp[j] >= ceil_ratio(j * total, n)
                            for j in range(n + 1)), 'minimum-prefix rotation')
                maximum = max(cycle(word))
                require(maximum >= bound, 'whole-height minimax bound')
                require((maximum == bound) ==
                        (canonical(word) == canonical(mechanical)),
                        'exact minimax equality case')
                count += 1
            for multiplier in (2, 3, 7):
                require(upper(multiplier * n, multiplier * total) ==
                        mechanical * multiplier, 'mechanical repetition')
                require(max(cycle(mechanical * multiplier)) == bound,
                        'multiplied-type minimum unchanged')
    require(count == 63241, 'full declared minimax window')


def local_and_shadow_checks():
    word = (2, 1, 2, 1, 2, 2, 1, 2)
    expected = [2553, 1915, 2873, 2155, 3233, 2425, 1819, 2729, 2047]
    require(native_path(word, expected[0]) == expected, 'small balanced peak witness')
    require(3 * max(expected) + 1 == 9700, 'whole peak witness')
    p, q = 1584962500721157, 10**15
    for radius in (4, 8, 16, 32, 64):
        require(all(2**(k * p // q) < 3**k < 2**ceil_ratio(k * p, q)
                    for k in range(1, radius + 1)), 'exact mechanical slope window')
        word = tuple(ceil_ratio((j + 1) * p, q) - ceil_ratio(j * p, q)
                     for j in range(-radius, radius))
        lines = [(F(1), F(0))]
        for exponent in word:
            slope, offset = lines[-1]
            lines.append((3 * slope / 2**exponent, (3 * offset + 1) / 2**exponent))
        sp, bp = lines[radius]
        require(all(sp > slope for j, (slope, _) in enumerate(lines) if j != radius),
                'strict central homogeneous peak')
        bound = max([F(0)] + [(offset - bp) / (sp - slope)
                             for j, (slope, offset) in enumerate(lines) if j != radius])
        residue, modulus = cylinder(word)
        start = residue + max(0, (bound - residue) // modulus + 1) * modulus
        path = native_path(word, start)
        require(all(path[radius] > x for j, x in enumerate(path) if j != radius),
                'ordinary interior peak at declared radius')
        template = upper(306, 485)
        if tuple(template[j % len(template)] for j in range(-radius, radius)) == word:
            fixed = cycle(template)[0]
            discrepancy = fixed.denominator * path[radius] - fixed.numerator
            modulus = 2**(sum(word[radius:]) + 1) * 3**radius
            require(discrepancy != 0 and discrepancy % modulus == 0,
                    'two-sided mixed-modulus discrepancy')
    for template in ((1, 2, 2), (1, 2, 1, 2, 2), (2, 1, 2)):
        fixed = cycle(template)[0]
        n, total = len(template), sum(template)
        for laps in (1, 2, 4, 8):
            modulus = 2**(laps * total + 1)
            start = fixed.numerator * pow(fixed.denominator, -1, modulus) % modulus
            path = native_path(template * laps, start)
            discrepancy = fixed.denominator * start - fixed.numerator
            require(discrepancy != 0 and discrepancy % modulus == 0,
                    'repeated-template sharp congruence')
            if modulus > fixed.numerator:
                require(discrepancy > 0 and
                        all(path[j * n] > path[(j + 1) * n] for j in range(laps)),
                        'positive repeated-template path decreases')


def family_maps(a_word, b_word, r):
    a, b = affine(a_word)
    c, d = affine(b_word)
    s = sum(a**i for i in range(r - 1))
    kappa = a*a*c*c*s - a*c + 1
    maps = ((kappa/(a*a*c*s), b*((c-1)/a-1/(a*a*s))+d*(1/a-1/(a*a*c*s))),
            (kappa/(a*c*c*s), b*(1-1/(a*c*s))-d/(a*c*c*s)))
    return maps, kappa


def family_checks():
    parameters = []
    # The second pair is a noncanonical source-factor example.
    for p, q, k in (((1,), (2,), 0), ((1,), (2,), 1),
                    ((1, 2, 2, 1), (2, 1, 2), 1)):
        for r in range(2, 13):
            parameters.append((p, q, k, r))
    # Exercise k=0 separately, and arbitrary positive letters through other pairs.
    parameters += [((1,), (3,), 0, 2)]
    for p, q, k, r in parameters:
        a_word, b_word = p + q, (p + q) * k + q
        a, b = affine(a_word)
        c, d = affine(b_word)
        if not (a > 1 and a*c < 1):
            # The deliberately ineligible 1/3 pair diagnoses the multiplier guard.
            require((p, q, k) == ((1,), (3,), 0), 'only named guard control omitted')
            continue
        states, kappa = family_maps(a_word, b_word, r)
        long, short = a_word*r + b_word, a_word + b_word
        rules = ((0, long, p+a_word*(r-1)+q+b_word, 0),
                 (0, short, a_word*2, 1),
                 (1, long, a_word*(r-1)+b_word*2, 0),
                 (1, short, b_word+a_word, 1))
        for state, source, target, dest in rules:
            require(compose(affine(target), states[state]) ==
                    compose(states[dest], affine(source)), 'parametric word identity')
        s = sum(a**i for i in range(r - 1))
        c_int = (sum(3**((i+2)*len(a_word)+2*len(b_word)) *
                     2**((r-i-2)*sum(a_word)) for i in range(r-1))
                 - 3**(len(a_word)+len(b_word)) *
                 2**((r-1)*sum(a_word)+sum(b_word))
                 + 2**(r*sum(a_word)+2*sum(b_word)))
        require(kappa.numerator == c_int and gcd(c_int, 6) == 1,
                'explicit inverse conductor')
        for state in states:
            require(all((value*c_int).denominator == 1 for value in inverse(state)),
                    'inverse coefficients integral after clearing C')
        f = affine(short)[1] / (1-affine(short)[0])
        floor = at(affine(long), f)
        v_map = compose(inverse(affine(b_word)), states[0])
        coefficient = (1-a*c)/(a*a*c*c*s)
        require((v_map[0]-1, v_map[1]) == (coefficient, -coefficient*floor),
                'all-U height endpoint identity')
        if a_word == A and b_word == B and r == 2:
            require(states == STATE and c_int == 62377, 'base state constants')


def peel(n, total, value):
    value = F(value)
    if value.denominator != 1:
        return None, None
    value, used, word = int(value), 0, []
    for length in range(n, 1, -1):
        difference = value - 3**(length-1)
        if difference <= 0:
            return None, (length, value)
        exponent = v2(difference)
        if exponent < 1 or used + exponent >= total:
            return None, (length, value)
        used += exponent
        word.append(exponent)
        value = difference >> exponent
    if value != 1 or total <= used:
        return None, (1, value)
    return tuple(word + [total-used]), None


def transform(blocks):
    state = int(blocks[-1] == 1)
    pre, image = (), ()
    for j in blocks:
        pre += A*j + B
        image += (A+A if state == 0 else B+A) if j == 1 else LONG[state, j]
        state = int(j == 1)
    require(state == int(blocks[-1] == 1), 'closed cyclic state path')
    require((len(pre), sum(pre)) == (len(image), sum(image)), 'closed type preservation')
    require(at(STATE[state], cycle(pre)[0]) == cycle(image)[0], 'closed cut identity')
    return pre, image


def mixed_run_checks():
    f, gap = F(319, 13), F(53248, 177147)
    require(at(affine(H), f) == f, 'short-block fixed point')
    for state in (0, 1):
        out = A+A if state == 0 else B+A
        require(compose(affine(out), STATE[state]) == compose(STATE[1], affine(H)),
                'short transition identity')
    failures = {5: (5, 1), 6: (7, 275), 7: (9, 4387), 8: (11, 54779),
                9: (12, 41969), 10: (14, 867193)}
    for j in list(range(2, 65)) + [100]:
        long = A*j+B
        n0 = 3697*3**(2*j-3) - 239*2**(3*j-1)
        for state in (0, 1):
            target = compose(STATE[0], compose(affine(long), inverse(STATE[state])))
            length, total = len(long)+state, sum(long)+2*state
            n = n0 if state == 0 else 4*n0+3**(2*j+2)
            require(target == (F(3**length, 2**total), F(n, 2**total)),
                    'fixed-state target numerator formula')
            word, failed = peel(length, total, n)
            require((word is not None) == (j in (2, 3, 4)), 'declared finite peeling test')
            if word is not None:
                require(word == LONG[state, j], 'explicit positive decoder word')
                initial = compose(STATE[state], inverse(affine(long)))
                charged = productions(word, initial)[2*j-2+state]
                floor = at(affine(long), f)
                require(charged == (F(16, 3)+gap, F(-4, 3)-gap*floor),
                        'exact charged unhalved production')
            if state == 0 and j in failures:
                require(failed == failures[j], 'finite residual rejection certificate')
    for j in (11, 12, 20, 64, 100):
        m, e = 2*j-4, 3*j-14
        value = 3**m-239*2**e
        while m > 1 and value > 3**(m-1):
            require(e >= 2 and v2(value-3**(m-1)) == 1, 'forced tail valuation')
            value = (value-3**(m-1)) // 2
            m, e = m-1, e-1
            require(value == 3**m-239*2**e, 'forced residual recurrence')
        require(value <= 3**(m-1), 'positive decoder fails before negative terminal')
    cases = (
        ((2, 1, 3, 1, 1, 1, 1, 1), 46, 73, 581794846086789331463,
         651842050833686334259004, 683029837850455526576540),
        ((2, 1, 4, 1, 1, 1, 1, 1, 1, 1, 1), 63, 100,
         123089326797391906610753508949,
         126685265894640682360328384992948, 132486918261188604592333736673976),
    )
    for blocks, n, total, d, pre_m, image_m in cases:
        pre, image = transform(blocks)
        require((len(pre), sum(pre), 2**total-3**n) == (n, total, d), 'mixed witness type')
        require(gcd(d, 62377) == 1, 'mixed witness coprime certificate')
        require(height(pre) == F(pre_m, d) < F(image_m, d) == height(image),
                'both complete witness maxima')
        require(3 in image or any(image[i:i+3] == (2, 2, 2)
                                  for i in range(len(image))), 'strict image-language extension')


def strict_envelopes(lhs, rhs, floor):
    points = {floor}
    for rows in (lhs, rhs):
        for slope, offset in rows:
            for other_slope, other_offset in rows:
                if slope != other_slope:
                    point = (other_offset-offset)/(slope-other_slope)
                    if point > floor:
                        points.add(point)
    points = sorted(points)
    def difference(value):
        return max(at(row, value) for row in lhs) - max(at(row, value) for row in rhs)
    if difference(floor) < 0 or any(difference(x) <= 0 for x in points[1:]):
        return False
    if any(difference((x+y)/2) <= 0 for x, y in zip(points, points[1:])):
        return False
    last = points[-1]+1
    left = max(lhs, key=lambda row: at(row, last))
    right = max(rhs, key=lambda row: at(row, last))
    return difference(last) > 0 and left[0] >= right[0]


def extension_boundary_checks():
    f, admissible, passed = F(319, 13), 0, []
    for u in range(1, 9):
        for v in range(1, 6):
            word = A*u+B*v
            if at(affine(word), f) <= f:
                continue
            admissible += 1
            results = []
            for state in (0, 1):
                target = compose(STATE[0], compose(affine(word), inverse(STATE[state])))
                length, total = len(word)+state, sum(word)+2*state
                out, _ = peel(length, total, target[1]*2**total)
                if out is None:
                    results.append(False)
                else:
                    require(affine(out) == target, 'multiple-B exact decoded map')
                    results.append(strict_envelopes(productions(out, STATE[state]),
                                                    productions(word), f))
            if all(results):
                passed.append((u, v))
    require(admissible == 25 and passed == [(2, 1), (3, 1), (4, 1)],
            'bounded multiple-B extension has no new certified edge')
    r3 = family_maps(A, B, 3)[0]
    ratio = r3[0][0]/STATE[0][0]
    require(ratio == F(1030457, 1060409), 'independent-state slope mismatch')
    numerator_value, denominator_value = ratio.numerator, ratio.denominator
    for prime in (2, 3):
        while numerator_value % prime == 0:
            numerator_value //= prime
        while denominator_value % prime == 0:
            denominator_value //= prime
    require((numerator_value, denominator_value) != (1, 1),
            'state slope ratio is not supported on two and three')


def controls():
    pre, image = transform((2, 1, 2, 1, 2, 1, 1))
    q = cycle(image)[0].denominator
    require(q == 22131145802542991, 'resonant image denominator')
    ys = [q*x for x in cycle(image)]
    xs = [q*x for x in cycle(pre)]
    require(all(y.denominator == 1 for y in ys), 'ordinary additive-control source')
    require(all(x.denominator == 19 for x in xs), 'nonordinary inverse at every phase')
    require(ys[0] == 22785830751654908597 and
            xs[0] == F(364625035073295549935, 19), 'resonant control cut values')
    require(native_path(image, int(ys[0]), 3, q)[-1] == ys[0], 'native control closes')
    require(q*height(image) == 119444969575286714204 and
            q*height(pre) == F(2151697705832850830036, 19), 'resonant whole maxima')
    for coefficient, offset, word, start, maximum in (
        (3, -1, (1, 2), 5, 20),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), 17, 272),
        (5, 1, (1, 1, 5), 13, 416),
        (5, 1, (1, 3, 3), 17, 216),
        (5, 1, (1, 5, 1), 33, 416),
    ):
        path = native_path(word, start, coefficient, offset)
        require(path[-1] == start and
                max(coefficient*x+offset for x in path[:-1]) == maximum,
                'native signed or coefficient-five whole cycle')
    for word, target, d, source_n, target_n in (
        ((1, 2, 1, 2, 3, 2), (1, 1, 1, 1, 2, 5), 1319, 14444, 27980),
        ((1, 2, 1, 1, 1, 5, 2), (1, 1, 2, 1, 1, 2, 5), 6005, 141728, 107492),
    ):
        require(height(word) == F(source_n, d) and height(target) == F(target_n, d),
                'matched-width complete height control')
    for n in (1, 2, 7):
        require(cycle((2,)*n) == [F(1)]*n and height((2,)*n) == 4,
                'terminal repetition has equal whole height')
    for prime, order, log_three in ((7, 3, None), (19, 18, 13), (67, 66, 39)):
        require(pow(2, order, prime) == 1, 'binary order divides claimed exponent')
        if log_three is not None:
            require(pow(2, log_three, prime) == 3, 'conductor discrete logarithm')
            require(all(pow(2, j, prime) != 1 for j in range(1, order)),
                    'exact binary order for conductor prime')
    require(pow(3, 2, 7) == 2 and all(pow(3, j, 7) != 1 for j in range(1, 6)),
            'factor-seven resonance equivalence')
    require(62377 == 7**2*19*67, 'base inverse conductor factorization')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    minimax_checks()
    local_and_shadow_checks()
    family_checks()
    mixed_run_checks()
    extension_boundary_checks()
    controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
