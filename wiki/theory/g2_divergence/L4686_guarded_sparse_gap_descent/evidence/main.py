"""Exact evidence for sparse-gap descent and its positive-excess obstruction.

Reconstruct the eleven base tiles, eight extension tiles, four reference
certificates, and both positive three-divisible originals from their words.
Check full input D by the exact ternary growth cutoff, every literal pair
coordinate, original prices, the F-state deposit bound, the selected fixed
bank, the repeated-W5 cycle and uniform floor inequality, and the mixed
V/U repair. Also replay native controls and the finite adjacent-completion
identities described in the linked research account. Finite traces certify
neither divergence nor eventual nonintersection. The infinite-language
conclusions use the written proofs, not an extrapolation of these checks.

No private inputs, network, Lean, or quick mode. From the repository root:
uv run --no-sync python -O wiki/theory/g2_divergence/L4686_guarded_sparse_gap_descent/evidence/main.py
"""

from fractions import Fraction as F
from math import gcd, lcm
from tools import Checker, evidence_parser


I = '110'
P = '11110110111011011110'
A0 = F(129, 256)
STATES = {
    'A': (A0, F(129, 64)),
    'B': (F(1161, 256), F(585, 64)),
    'C': (F(31347, 256), F(11955, 64)),
    'D': (F(387, 256), F(131, 64)),
    'E': (F(2539107, 256), F(952803, 64)),
}
C6 = F(1339332, 7153)
FSTATE = (F(43, 6912), F(569, 576))


def require(condition, message):
    """A prerequisite failure must remain a failure under python -O."""
    if not condition:
        raise ValueError(message)


def step(x, multiplier=3, sign=1):
    return (multiplier*x+sign)//2 if x % 2 else x//2


def rational_run(x, length):
    x = F(x)
    out = []
    for _ in range(length):
        require(x.denominator % 2 == 1, 'reference denominator is odd')
        bit = x.numerator % 2
        out.append(str(bit))
        x = (3*x+1)/2 if bit else x/2
    return x, ''.join(out)


def word_run(x, length, multiplier=3, sign=1):
    out = []
    for _ in range(length):
        out.append(str(x % 2))
        x = step(x, multiplier, sign)
    return x, ''.join(out)


def w(r):
    return I*r+'0'


Q = P+w(8)*2


def deposit(word, multiplier=3, sign=1):
    value = 0
    for j, bit in enumerate(word):
        value = multiplier*value if bit == '1' else value+sign*(1 << j)
    return value


def seed(word):
    modulus = 1 << len(word)
    return (-deposit(word)*pow(3**word.count('1'), -1, modulus)-1) % modulus


def depth(x):
    z = x+1
    return (z & -z).bit_length()-1


def price(x):
    d = depth(x)
    return ((x+1) >> d)**9 << d


def full_depth(x):
    """27<32 makes 3 log2(z_t)-2t a valid bound on the entire tail."""
    best, t = 0, 0
    while True:
        best = max(best, 3*depth(x)-2*t)
        if (x+1)**3 <= 1 << (2*t+best):
            return best
        x = step(x)
        t += 1


def completed_original(word):
    padded = word+'0'*(2*len(word))
    residue, jump = seed(padded), 1 << len(padded)
    lift = next(k for k in (1, 2, 3) if (residue+k*jump) % 3 == 0)
    return residue+lift*jump


def affine_tile(state, inp, out, multiplier=3, sign=1):
    require(len(inp) == len(out), 'tile words have equal length')
    a, b = state
    an = a*F(multiplier)**(out.count('1')-inp.count('1'))
    bn = (multiplier**out.count('1')*b+deposit(out, multiplier, sign)
          -an*deposit(inp, multiplier, sign))/(1 << len(inp))
    return an, bn


def state_from_reference(delta, q):
    a = A0*F(3)**delta
    return a, q+1+4*a


def reset(delta, q, size):
    require(size >= 3, 'reset size at least three')
    qk, head = rational_run(q, 3*size-8)
    exponent = delta+head.count('1')-2*size
    qn, tail = rational_run(qk-645*F(3)**exponent, 9)
    return exponent+tail.count('1'), qn, head+tail


def local_positive_replay(state, size):
    """Solve the complete binary/odd-denominator guard, then run integers."""
    a, b = state
    inp = w(size)
    future = inp+I*3
    jump = 1 << len(future)
    x = seed(future)+jump
    y = a*(x+1)+b-1
    dy = a*jump
    den = lcm(y.denominator, dy.denominator)
    coefficient, constant = int(dy*den), int(y*den)
    divisor = gcd(coefficient, den)
    require(constant % divisor == 0, 'full ternary guard is soluble')
    modulus = den//divisor
    lift = (-constant//divisor)*pow(coefficient//divisor, -1, modulus) % modulus
    x += lift*jump
    y = a*(x+1)+b-1
    if y <= 0:
        x += (int((-y)//(dy*modulus))+1)*modulus*jump
        y = a*(x+1)+b-1
    require(y.denominator == 1 and y > 0, 'local witness is positive integral')
    xx, input_word = word_run(x, len(inp))
    yy, output_word = word_run(int(y), len(inp))
    an, bn = affine_tile(state, inp, output_word)
    require(input_word == inp and xx % 512 == 507, 'complete binary cylinder')
    require(yy+1 == an*(xx+1)+bn, 'literal local endpoint')
    return an, bn, output_word


def base_tiles():
    return [
        ('A', 'B', w(6), '1'*10+'010100011'),
        ('A', 'B', w(7), '1'*13+'000100011'),
        ('A', 'C', w(8), '1'*16+'010011101'),
        ('A', 'C', w(9), '1'*19+'000011101'),
        ('B', 'B', I, '011'),
        ('B', 'A', I*3+'0', '0011000101'),
        ('C', 'D', I*3, '000010010'),
        ('D', 'D', I, '110'),
        ('D', 'A', I*3+'0', '1001010101'),
        ('A', 'E', w(10), '1'*22+'010111111'),
        ('E', 'B', w(18), '1001010001000110100101100100000011111111111111010100011'),
    ]


def check_tiles(checker):
    for first, last, inp, out in base_tiles():
        checker.check(f'base tile {first} to {last}, length {len(inp)}',
                      affine_tile(STATES[first], inp, out) == STATES[last])
    checker.check('binary entrance and endpoint guards',
                  seed(P[:8]) == 111 and seed(I*3) == 507
                  and all((b-4*a).denominator == 1 for a, b in STATES.values()))
    checker.check('original J9 payment and input growth inequalities',
                  129**9 < 2*128**9 and 3**12 > 2**19)
    entrance = '1111100111011101100111111111111111110001000110110110110110110011000101'
    checker.check('seventy-step entrance uses the original pair',
                  len(Q) == 70 and Q.count('1') == entrance.count('1') == 47
                  and affine_tile((A0, F(-7, 16)), Q, entrance) == STATES['A'])

    expected = [
        ((16, 17, 15), ((12, -669490, 40), (6, -4319, 5), (2, -10, 17))),
        ((20, 70), ((16, -54228778, 52), (2, -10, 29))),
        ((24, 17, 15), ((21, -13177593388, 64), (8, -38870, 4), (2, -10, 17))),
    ]
    for macro, rows in expected:
        delta, q = 0, F(-1)
        for size, (dn, qn, runmax) in zip(macro, rows):
            old = state_from_reference(delta, q)
            delta, q, out = reset(delta, q, size)
            new = state_from_reference(delta, q)
            checker.check(f'extension tile {macro}, W{size}',
                          (delta, q) == (dn, qn)
                          and max(map(len, out.split('0'))) == runmax
                          and affine_tile(old, w(size), out) == new
                          and local_positive_replay(old, size) == (*new, out))

    for q, length, odd, end in ((-669490, 91, 47, -7),
                               (-54228778, 173, 93, -1),
                               (-4319, 20, 5, -1), (-38870, 20, 3, -1)):
        value, out = rational_run(q, length)
        checker.check(f'reference certificate {q}', value == end and out.count('1') == odd)

    # These twenty independent positive realizations distinguish negative
    # count defects and nontrivial powers of three in the denominator.
    valid = True
    for first in (6, 10, 16, 20, 24):
        delta, q, _ = reset(0, F(-1), first)
        for second in (6, 24, 32, 70):
            dn, qn, out = reset(delta, q, second)
            state = state_from_reference(delta, q)
            valid &= local_positive_replay(state, second) == (*state_from_reference(dn, qn), out)
    checker.check('twenty full-guard positive checks of the reset recurrence', valid)

    # The variable exits are repetitions of 011 or 110, whose internal
    # runs and junctions are bounded by two. These base macros verify all
    # fixed head/exit junctions and all eight possible macro boundaries.
    words = []
    for sizes in ((6, 6), (7, 6), (8, 6), (9, 6), (10, 18, 6),
                  (16, 17, 15, 6), (20, 70, 6), (24, 17, 15, 6)):
        delta, q, out = 0, F(-1), ''
        for size in sizes:
            delta, q, tile_word = reset(delta, q, size)
            out += tile_word
        require((delta, q) == (0, F(-1)), 'each macro ends at A')
        words.append(out)
    checker.check('fixed macro words and every macro boundary have runs at most 65',
                  max(len(run) for first in words for second in words
                      for run in (first+second).split('0')) == 65
                  and all(len(out)-len(out.rstrip('1')) == 1 for out in words))


def check_original(checker):
    sizes = (16, 17, 15, 100, 20, 70, 500, 24, 17, 15, 31, 6, 8, 9, 100)
    word = Q+''.join(w(size) for size in sizes)+I*3
    n = completed_original(word)
    m = F(129*n-239, 256)
    checker.check('8816-bit three-divisible paid original, full D=12',
                  n.bit_length() == 8816 and n % 3 == 0 and m.denominator == 1
                  and m > 0 and price(int(m)) < price(n)
                  and depth(n) == 4 and depth(int(m)) >= 3 and full_depth(n) == 12)
    require(m.denominator == 1, 'original source integral')
    cuts = {70: STATES['A']}
    delta, q, at = 0, F(-1), 70
    for size in sizes:
        delta, q, _ = reset(delta, q, size)
        at += len(w(size))
        cuts[at] = state_from_reference(delta, q)
    x, y, a, b, out = n, int(m), A0, F(-7, 16), []
    valid = True
    for t in range(at+1):
        if t in cuts:
            valid &= (a, b) == cuts[t]
        valid &= y+1 == a*(x+1)+b
        if t == at:
            break
        ex, ey = x % 2, y % 2
        valid &= str(ex) == word[t]
        out.append(str(ey))
        an = a*F(3)**(ey-ex)
        b = (3**ey*b+1-ey-an*(1-ex))/2
        a, x, y = an, step(x), step(y)
    checker.check('one original pair at every clock and all sixteen macro cuts',
                  valid and len(cuts) == 16)
    checker.check('literal finite output reaches odd-run length sixty-five',
                  max(map(len, ''.join(out[70:]).split('0'))) == 65)


def check_excess(checker):
    af, bf = FSTATE
    gamma = bf+F(2, 3)-af*C6
    checker.check('exact input budget and strengthened positive carry excess',
                  C6 == (4-3*F(8, 9)**6)/(1-2*F(8, 9)**6)
                  and gamma == F(10508, 21459)
                  and gamma/af == F(24210432, 307579) and gamma/af > 4)
    delta, q, _ = reset(0, F(-1), 16)
    checker.check('F entrance at S=32 and cycle representatives',
                  all(reset(delta, q, size)[:2] == (-4, F(-1, 27))
                      for size in (32, 33, 34, 100, 500)))
    value, out = rational_run(F(-5318, 729), 9)
    cycle, cycle_word = rational_run(-7, 3)
    checker.check('finite certificates for the proof for every S>=33',
                  value == F(-1, 27) and out.count('1') == 3
                  and cycle == -7 and cycle_word.count('1') == 2)
    checker.check('F output starts 10 and its complete ternary guard is x=11 mod27',
                  rational_run(F(-1, 27), 2)[1] == '10'
                  and (43*11-41) % 27 == 0
                  and all(b/a <= 4 for a, b in STATES.values()))

    prefix = Q+w(16)+w(32)
    look = prefix+I*3
    n = completed_original(look)
    checker.check('677-bit three-divisible original with whole input D=12',
                  n.bit_length() == 677 and n % 3 == 0 and full_depth(n) == 12)
    x = n
    floor = True
    for _ in range(len(look)+1):
        floor &= price(x) >= price(n)
        x = step(x)
    checker.check('actual forward J9 floor through clock 225', len(look) == 225 and floor)
    definitions = (
        ('phase4', A0, F(-7, 16), F(6828, 43)),
        ('depth3', F(43, 64), F(-1325, 4), F(2926845388291482924, 43)),
        ('half', F(1, 2), F(0), F(675425858836496046)),
        ('translate32', F(1), F(-32), F(4431469059826250547966)),
        ('translate64', F(1), F(-64), F(4431469059826250547966)),
    )
    for name, a0, b0, expected in definitions:
        m = a0*(n+1)+b0-1
        require(m.denominator == 1 and m > 0, f'{name} is positive integral')
        x, y, a, b = n, int(m), a0, b0
        valid = price(y) < price(n)
        for bit in prefix:
            ex, ey = x % 2, y % 2
            valid &= str(ex) == bit and y+1 == a*(x+1)+b
            an = a*F(3)**(ey-ex)
            b = (3**ey*b+1-ey-an*(1-ex))/2
            a, x, y = an, step(x), step(y)
        checker.check(f'fixed paid source {name} at clock 216',
                      valid and y+1 == a*(x+1)+b and b/a == expected
                      and ((a, b) == FSTATE if name == 'phase4' else b/a > C6))

    delta, q, states = -4, F(-1, 27), []
    for _ in range(40):
        delta, q, _ = reset(delta, q, 5)
        states.append((delta, q))
    expected_cycle = [
        (-83, F(1013524482517839949002218526383459776025630, 3**82)),
        (-83, F(920404919986802017313086103953438298537000, 3**82)),
        (-87, F(907102125339510884214638615034863801752910, 3**86)),
    ]
    checker.check('repeated W5 enters the exact period-three state at cut 37',
                  states[36:39] == expected_cycle and states[36] == states[39]
                  and (0, F(-1)) not in states)
    minimum = seed(Q)
    breaks = []
    for length in (82, 83):
        word = prefix+w(5)*length
        numerator = 3**word.count('1')*(minimum+1)+deposit(word)
        denominator = (1 << len(word))*(minimum+1)
        breaks.append((1 << 16)*numerator**9 < denominator**9)
    checker.check('uniform original-price inequality fails at 83 W5 blocks', breaks == [False, True])

    choices = ((5,)+(6,)*8, (6,)*9)
    budgets, reached = [], []
    for sizes in choices:
        word = ''.join(w(size) for size in sizes)
        require(3**word.count('1') > 1 << len(word), 'mixed macro expands')
        budgets.append(F(deposit(word), 3**word.count('1')-(1 << len(word))))
        delta, q = -4, F(-1, 27)
        for size in sizes:
            delta, q, _ = reset(delta, q, size)
        a, b = state_from_reference(delta, q)
        reached.append(b/a)
    expected_budget = F(8898850624474848412102211155951733008129439184468132,
                        1565793456925113265436846423769454767917652536873)
    checker.check('mixed positive-growth V/U repair enters positive excess',
                  budgets == [expected_budget, C6]
                  and reached == [F(64710116268, 43), F(714852412957356, 43)]
                  and min(reached) > max(budgets))


def check_controls(checker):
    for multiplier, sign, initials, expected in (
        (3, -1, (1, 5, 17), (F(3, 2), F(9, 8), F(2187, 2048))),
        (5, 1, (1, 13, 17), (F(25, 32), F(125, 128), F(125, 128))),
    ):
        for n, target in zip(initials, expected):
            x, values, seen = n, [], set()
            while x not in seen and len(values) < 1000:
                seen.add(x)
                values.append(x)
                x = step(x, multiplier, sign)
            checker.check(f'native ({multiplier},{sign}) cycle through {n}',
                          x == n and F(multiplier**sum(v % 2 for v in values),
                                       1 << len(values)) == target)
        checker.check(f'ternary base table is not a ({multiplier},{sign}) table',
                      any(affine_tile(STATES[s], inp, out, multiplier, sign) != STATES[t]
                          for s, t, inp, out in base_tiles()))
    checker.check('quinary x+1 normalization fails already at clock one',
                  F(step(7, 5)+1)/F(5, 2) == F(38, 5) != 8)
    valid, x, product, total = True, 7, F(1), F(0)
    for _ in range(41):
        valid &= F(3*x+1)/product == 22+total
        if not x % 2:
            total += 1/product
        product *= F(5**(x % 2), 2)
        x = step(x, 5)
    checker.check('quinary natural coordinate has the positive even deposit', valid)

    valid, count = True, 0
    for n in range(3, 200, 2):
        h = (n-1)//2
        x, y, z = step(n), h, step(n-1)
        pn, ph, pz, defect = F(3, 2), F(1), F(1, 2), 1
        for _ in range(60):
            p, q = 3**max(defect, 0), 3**max(-defect, 0)
            kn, kh = F(x+1)/pn, F(y+1)/ph
            difference = F(x)/pn-2*F(y)/ph
            valid &= F(3)**defect == 2*(x+1)*kh/((y+1)*kn)
            valid &= q*(x+1)-p*(y+1) == p*(y+1)*(kn/(2*kh)-1)
            valid &= F(q*x-p*y, 3**abs(defect)) == min(pn, ph/2)*difference
            valid &= F(z+1)/pz == 2*kh
            ex, ey, ez = x % 2, y % 2, z % 2
            next_difference = difference+ex/(3*pn)-2*ey/(3*ph)
            x, y, z = step(x), step(y), step(z)
            pn, ph, pz = pn*F(3**ex, 2), ph*F(3**ey, 2), pz*F(3**ez, 2)
            defect += ex-ey
            valid &= next_difference == F(x)/pn-2*F(y)/ph
            count += 1
    checker.check('5940 exact finite half-source and independent adjacent identities', valid and count == 5940)
    checker.check('adjacent 8u+5 cylinder has the stated balanced join',
                  all(word_run(8*u+5, 3) == (3*u+2, '100')
                      and word_run(8*u+4, 3) == (3*u+2, '001') for u in range(100)))
    end, word = word_run(11, 6, 5)
    checker.check('quinary 11 joins 23 with multiplier 125/64',
                  end == 23 and word.count('1') == 3)
    for n, h in ((37, 18), (45, 22), (85, 42), (91, 45), (95, 47)):
        traces = []
        for start in (n, h):
            x, values = start, []
            for _ in range(5001):
                values.append(x)
                x = step(x, 5)
            traces.append(set(values))
        checker.check(f'quinary pair {n},{h}: no repeat or intersection through 5000',
                      len(traces[0]) == len(traces[1]) == 5001 and traces[0].isdisjoint(traces[1]))


def check_limitations(checker):
    # These checks support the explicit geometric model, not its realization
    # by an ordinary positive orbit. Its infinite properties are proved in
    # the research page by the displayed asymptotic formulas.
    lengths = [3**j//2**j for j in range(120)]
    starts, total = [], 0
    for length in lengths:
        starts.append(total)
        total += length
    valid = True
    for colour in range(3):
        own = list(range(colour, 120, 3))
        for j, k in zip(own, own[1:]):
            if j >= 15:
                coverage = 3*lengths[k]-2*(starts[k]-starts[j])
                valid &= 2*coverage >= lengths[j]
            if j >= 99:
                occupation = sum(lengths[h] for h in own if h < k)
                valid &= F(occupation, starts[k]) < F(2, 5)
    checker.check('three disjoint growing-depth schedules defeat the proposed density bound', valid)

    valid = True
    for delta in range(-10, 11):
        a = F(43, 64)*F(3)**delta
        reference = 1/a-1
        for _ in range(200):
            valid &= reference.denominator % 43 == 0 and reference != 0
            reference, _ = rational_run(reference, 1)
    checker.check('zero-output reference paths retain the prime 43', valid)

    word, j = P, 0
    while len(word) < 2000:
        j += 1
        word += I+('0' if j % 4 == 0 else '')
    padding = ((5*3**word.count('1')+1)**3).bit_length()//2+2
    padded = word+'0'*padding
    residue, jump = seed(padded), 1 << len(padded)
    n = next(residue+k*jump for k in (1, 2, 3) if (residue+k*jump) % 3 == 0)
    x, first_failure = n, None
    for t in range(len(word)+1):
        if price(x) < price(n) and first_failure is None:
            first_failure = t
        x = step(x)
    checker.check('the constant-depth-two four-return gap is contracting and breaks the finite floor',
                  3**8 < 2**13 and first_failure == 254 and full_depth(n) == 12)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for suite in (check_tiles, check_original, check_excess, check_controls, check_limitations):
        try:
            suite(checker)
        except Exception as exc:
            checker.check(suite.__name__+' prerequisites', False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
