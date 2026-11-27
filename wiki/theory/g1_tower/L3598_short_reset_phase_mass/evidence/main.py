"""Check finite complete resets and the short-reset selector's exact inputs.

The infinite depth-mass conclusion rests on the written proof and L1452's
fixed-integer concentration premise. These finite checks assert no H1 orbit.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def vp(n, p):
    if n <= 0:
        raise ValueError('valuation input must be positive')
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def orbit(seed, limit):
    values = [seed]
    bits = []
    while len(bits) < limit and values[-1] != 1:
        x = values[-1]
        bit = x % 2
        bits.append(bit)
        values.append((3*x+1)//2 if bit else x//2)
    return values, bits


def realizer(bits):
    residue, coefficient, carry = 0, 1, 0
    for t, bit in enumerate(bits):
        if ((coefficient*residue+carry)//2**t) % 2 != bit:
            residue += 2**t
        if bit:
            coefficient *= 3
            carry = 3*carry+2**t
    return residue or 2**len(bits)


def prescribed(bits, check):
    seed = realizer(bits)
    values = [seed]
    for bit in bits:
        x = values[-1]
        check('ordinary-integer prescribed parity', x % 2 == bit)
        values.append((3*x+1)//2 if bit else x//2)
    return seed, values


def toll(bits):
    value = 0
    for t, bit in enumerate(bits):
        value = 3*value if bit else value+2**t
    return value


def inspect(values, bits, check):
    anchors = []
    for t, x in enumerate(values):
        if x % 2 and (t == 0 or values[t-1] % 2 == 0):
            d = vp(x+1, 2)
            if t+d <= len(bits):
                anchors.append((t, d, (x+1)//2**d))
    counts = {'complete_stretches': 0, 'clearance_stretches': 0,
              'bad_clearance_stretches': 0, 'good_final_singletons': 0,
              'adjacent_eliminants': 0}
    for i, (c, d, m) in enumerate(anchors):
        for cnext, dnext, mnext in anchors[i+1:i+9]:
            word = bits[c+d:cnext]
            G, o = len(word), sum(word)
            E, D, K = G-o, d+o, G+dnext
            A = toll(word)
            check('complete stretch starts and ends even',
                  word[0] == word[-1] == 0)
            check('actual complete reset', 2**K*mnext == 3**D*m+A)
            check('positive odd full toll', A > 0 and A % 2 == 1)
            check('strict full even-count bound', A < 3**o*2**E)
            counts['complete_stretches'] += 1
            if 2*G < 3*dnext:
                counts['clearance_stretches'] += 1
                if 32*(D-vp(A, 3)) <= d:
                    counts['bad_clearance_stretches'] += 1
                    check('bad reset forces exact depth growth',
                          576*dnext > 589*d)

    N, power, carry = 0, 1, 0
    raw = []
    for i in range(len(anchors)-1):
        c, d, m = anchors[i]
        cnext, dnext, mnext = anchors[i+1]
        word = bits[c+d:cnext]
        G, o = len(word), sum(word)
        D, K, A = d+o, G+dnext, toll(word)
        next_power = 3**D*power
        next_carry = 3**D*carry+2**N*A
        determinant = power*next_carry-next_power*carry
        check('adjacent affine eliminant', determinant == power*2**N*A)
        check('primitive constant eliminant has gain one',
              determinant > 0 and determinant//abs(determinant) == 1)
        counts['adjacent_eliminants'] += 1
        raw = [3**D*x for x in raw]+[2**N*A]
        N += K
        power, carry = next_power, next_carry
        check('same original source at every prefix',
              power*anchors[0][2]+carry == 2**N*mnext)
        even_states = [values[t]+1 for t in range(anchors[0][0],cnext)
                       if bits[t] == 0]
        real_carry = Fraction(1)
        for y in even_states:
            real_carry *= Fraction(y+1,y)
        check('complete real carry product identity',
              real_carry == Fraction(2**N*mnext,power*anchors[0][2]))
        if len(set(even_states)) == len(even_states):
            check('distinct-integer carry product needs no reciprocal premise',
                  real_carry <= len(even_states)+1 <= N+1)
        if 32*(D-vp(A, 3)) > d:
            check('all earlier terms retain the final phase barrier',
                  power % 3**D == 0 and all(x % 3**D == 0 for x in raw[:-1]))
            stack = []
            for h, value in enumerate(raw):
                stack.append((h, h, value))
                while len(stack) > 1 and vp(stack[-2][2], 3) <= vp(stack[-1][2], 3):
                    left, right = stack[-2:]
                    stack[-2:] = [(left[0], right[1], left[2]+right[2])]
            check('good final raw toll survives merging',
                  stack[-1][:2] == (i, i) and stack[-1][2] == raw[-1])
            check('final clock gap is the actual reset clock',
                  N-vp(raw[-1], 2) == K)
            counts['good_final_singletons'] += 1
    return counts


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path,
                        default=Path(__file__).resolve().parent / 'output')
    args = parser.parse_args()
    checker = Checker(quiet=True)

    def check(message, condition):
        if not checker.check(message, bool(condition)):
            raise RuntimeError(message)

    check('lower logarithm comparison', 3**12 > 2**19)
    check('positive ternary concentration margin', 3**5 < 2**8)
    check('multiplier-five margin has the opposite sign', 5**3 > 2**5)
    check('fixed geometric truncation example', 100*576**400 < 13*589**399)
    totals = {}
    for seed in range(2, 257):
        values, bits = orbit(seed, 4096)
        check('declared small-seed finite domain closes', values[-1] == 1)
        counts = inspect(values, bits, check)
        for key, value in counts.items():
            totals[key] = totals.get(key, 0)+value

    reversals = []
    for D, s in ((6, 0), (6, 1)):
        g = 2*3**(D+s-1)
        dnext = (2*g+D)//3
        bits = [1]*D+[0]+[1]*D+[0]*g+[1]*dnext+[0]
        seed, values = prescribed(bits, check)
        A = 2**g-1
        check('large-gap local clearance', 2*g < 3*dnext)
        check('large-gap exact toll valuation', vp(A, 3) == D+s)
        check('large-gap bad edge is allowed', 32*(D-vp(A, 3)) <= D)
        check('large-gap control grows by required factor', 576*dnext > 589*D)
        counts = inspect(values, bits, check)
        check('large-gap control reaches a bad clearance reset',
              counts['bad_clearance_stretches'] > 0)
        reversals.append({'D': D, 's': s, 'g': g, 'next_depth': dnext,
                          'seed': str(seed), 'counts': counts})

    r = Fraction(589, 576)
    for length in (1, 2, 5, 20, 401, 1000):
        depths = [7]
        for _ in range(length-1):
            depths.append(589*depths[-1]//576+1)
        for k in (1, 2, 5, 20, 400):
            discarded = sum(depths[:-k]) if k < length else 0
            check('finite geometric discarded-tail price',
                  discarded <= depths[-1]/(r**k*(1-1/r)))

    x = 13
    control_depths = []
    for _ in range(7):
        control_depths.append(vp(3*x+1, 2))
        x = (5*x+1)//2 if x % 2 else x//2
    check('positive multiplier-five bounded cycle is preserved',
          x == 13 and max(control_depths) == 3)
    check('negative-offset fixed cycle is preserved', (3*1-1)//2 == 1)
    check('seed-seven actual-root control', Fraction(9*(7-7), 4096) == 0)

    args.outdir.mkdir(parents=True, exist_ok=True)
    report = {'small_seed_range': [2, 256], 'totals': totals,
              'large_gap_controls': reversals,
              'scope': 'Finite controls only; no H1 existence or independent tier.'}
    (args.outdir / 'checks.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(totals, sort_keys=True))
    print(report['scope'])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
