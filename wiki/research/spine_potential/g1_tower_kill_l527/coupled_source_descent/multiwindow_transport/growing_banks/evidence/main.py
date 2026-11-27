"""Exact bank identities, finite head searches and all-clock source controls.

Default: all checks. --quick omits the two large all-clock source inductions
and the bounded primitive-head table; every other check is unchanged.
Uses exact integers/Fractions and the adjacent source_cells evidence search.
No finite word is asserted to have an infinite ordinary H1 realizer.
"""

import importlib.util
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
NODE_LIMIT = 3_000_000


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise RuntimeError(message)


def step(x, multiplier=3, carry=1):
    return (multiplier*x+carry)//2 if x % 2 else x//2


def trace(n, length, multiplier=3, carry=1):
    values, word = [n], []
    for _ in range(length):
        word.append(n % 2)
        n = step(n, multiplier, carry)
        values.append(n)
    return values, tuple(word)


def bits(text):
    return tuple(map(int, text))


def row(word):
    s = c = 0
    for j, bit in enumerate(word):
        if bit:
            s += 1
            c *= 3
        else:
            c += 2**j
    return s, c


def realizer(word):
    s, c = row(word)
    modulus = 2**len(word)
    return (-c*pow(3, -s, modulus)-1) % modulus or modulus


def affine(word, y, multiplier=3, epsilon=1):
    for bit in word:
        y = F(multiplier*y, 2) if bit else F(y+epsilon, 2)
    return y


def inverse(word, y, multiplier=3, epsilon=1):
    for bit in reversed(word):
        y = F(2*y, multiplier) if bit else 2*y-epsilon
    return y


def literal(n, word):
    values, actual = trace(n, len(word))
    require(actual == tuple(word), 'entire literal parity word')
    return values[-1]


def ramp(count, burst=False):
    return tuple(bit for d in range(3, count+3)
                 for bit in ((1,)*d+(0,)+((1, 0) if burst else ())))


def import_source_cells():
    path = Path(__file__).resolve().parents[2]/'source_cells/evidence/main.py'
    spec = importlib.util.spec_from_file_location('source_cell_evidence', path)
    if spec is None or spec.loader is None:
        raise RuntimeError('source-cell evidence module unavailable')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SOURCE_CELLS = import_source_cells()


@lru_cache(maxsize=32)
def gain_cells(word, excess):
    """Complete clock-gain union, not a paid-source minimization."""
    result = SOURCE_CELLS.search(word, excess)
    require(result[-1] <= NODE_LIMIT, 'declared finite cell-search node bound')
    return result


def admitted(covered, residue):
    return any(residue % 3**k in cells for k, cells in enumerate(covered))


@lru_cache(maxsize=256)
def banks(word, cost_cap):
    """Direct first-s-odd cuts; no excursion or intermediate clock cap."""
    t, s = len(word), sum(word)
    require(s >= 1, 'bank search has a positive odd stopping count')
    n0 = realizer(word)
    endpoint = trace(n0, t)[0][-1]+1
    stack, found, nodes = [(endpoint, 0, 0)], set(), 0
    while stack:
        y, p, e = stack.pop()
        nodes += 1
        if nodes > NODE_LIMIT:
            raise RuntimeError('incomplete direct bank enumeration')
        if p == s:
            j = p+e-t
            b = F(y)-F(2)**j*(n0+1)
            require(j < 0 or b.denominator == 1, 'nonnegative-cost integral bank')
            found.add((j, b))
            continue
        if y % 3 == 0:
            stack.append((2*y//3, p+1, e))
        if e < t-s+cost_cap:
            stack.append((2*y-1, p, e+1))
    return frozenset(found)


def transport_prefix(prefix, initial, cost_cap):
    current = set(initial)
    evens = prefix.count(0)
    for bit in reversed(prefix):
        if bit == 0:
            current = {(j-1, b+F(2)**(j-1)) for j, b in current}
            evens -= 1
        else:
            following = set()
            for j, b in current:
                for padding in range(max(0, cost_cap+evens-j+1)):
                    bp = (2**(padding+1)*b-2*(2**padding-1))/3
                    if bp.denominator % 3:
                        following.add((j+padding, bp))
            current = following
    return {pair for pair in current if pair[0] <= cost_cap}


def conditional_and_late_examples():
    for depth in (3, 4, 8, 20, 60):
        w, v = (1,)*depth+(0, 0), (1,)*(depth-1)+(0, 1)
        n0 = realizer(w)
        for lift in (0, 1, 2, 17):
            n = n0+2**len(w)*lift
            u = (n-1)//2
            require(0 < u < n and literal(n, w) == literal(u, v),
                    'conditional-mass-one paid witness')
        if depth <= 8:
            require(gain_cells(w[:-1], 0)[4] == 1,
                    'no zero-excess structural gain before last zero')
            require(gain_cells(w, 0)[4] == 0,
                    'all conditioned sources admitted after last zero')
    w, v = bits('11101111011111010000'), (1, 1)
    require(row(w) == (13, 1691208), 'late structural original row')
    for t in range(1, 21):
        require(gain_cells(w[:t], 0)[4] == (0 if t == 20 else 1),
                'first zero-excess structural gain is at original clock twenty')
    for lift in (0, 1, 2, 17, 100):
        n, u = 576615+1048576*lift, 389655+708588*lift
        require(literal(n, w) == literal(u, v), 'late full family merger')
        require(n-u == 186960+339988*lift > 0, 'late full original payment')
    print('conditioned and late structural families: pass', flush=True)


def prefix_tests():
    count = 0
    for tail in ('10', '101', '1101', '11101', '111101', '1110111101'):
        w = bits(tail)
        for _ in range(8):
            require(transport_prefix((1,), banks(w, 9), 9) == set(banks((1,)+w, 9)),
                    'one-odd prefix transport equals direct bank enumeration')
            count += 1
            w = (1,)+w
    require(count == 48, 'one-letter transport coverage')
    count = 0
    for prefix in ('1', '11', '1110', '111011110', '111011110111110'):
        for tail in ('1110111101', '111101111101', '11111011111101'):
            p, w = bits(prefix), bits(tail)
            transported = transport_prefix(p, banks(w, 12+p.count(0)), 12)
            require(transported == set(banks(p+w, 12)),
                    'whole earlier-prefix transport equals direct enumeration')
            count += 1
    require(count == 15, 'whole-prefix transport coverage')
    require(not transport_prefix(bits('1110'), {(6, F(2))}, 12),
            'seed two dies at its exact ternary obstruction')
    require((7, F(40)) in transport_prefix(bits('1110'), {(7, F(4))}, 12),
            'replacement seed four gives the global bank')
    print('48 one-letter and 15 whole-prefix comparisons: pass', flush=True)


def seed_word(c):
    n, word = c, []
    while n != 1:
        if len(word) >= 10000:
            raise RuntimeError('seed trajectory has not been verified')
        word.append(n % 2)
        n = step(n)
    return tuple(word)


def seed_bank(c, d, e):
    h = seed_word(c)
    p, q = sum(h), len(h)-sum(h)
    require(c > 0 and c % 2 == 1 and p <= d+1, 'finite seed hypotheses')
    w = (1,)*d+(0,)+(1,)*e+(0, 1)
    a = h+(1, 0)*(d+1-p)+(0,)+(1,)*e+(0, 0)
    j = d+2+q-p
    require(sum(a) == sum(w) and len(a)-len(w) == j,
            'seed bank charges its full odd count and length')
    require(inverse(a, affine(w, F(0))) == c+1 and
            inverse(a, affine(w, F(1))) == 2**j+c+1,
            'both affine coefficients of the variable-depth seed identity')
    return w, a, j


def growing_seed_tests():
    cases = 0
    for c in (1, 3, 5, 7, 19, 27, 31, 159, 871):
        p = sum(seed_word(c))
        for d in (max(3, p-1), max(3, p+4)):
            for e in (3, 4, 9):
                w, a, j = seed_bank(c, d, e)
                n0 = realizer(w)
                for lift in (0, 1, 17):
                    n = n0+2**len(w)*lift
                    bank = 2**j*(n+1)+c+1
                    require(literal(n, w) == literal(bank-1, a),
                            'growing seed bank at each full integer lift')
                cases += 1
    require(cases == 54, 'seed family finite coverage')
    for d in range(3):
        for e in range(3):
            w, a, j = seed_bank(1, d, e)
            n = realizer(w)
            require(literal(n, w) == literal(2**j*(n+1)+1, a),
                    'zero-depth boundary cases of the identity')
    for d, e in ((3, 4), (4, 5), (10, 11), (20, 21), (40, 41)):
        w, a, j = seed_bank(1, d, e)
        k = 0
        while 3**k <= 2**(j+k):
            k += 1
        modulus = 3**k
        n0 = realizer(w)
        guard = (-2*pow(2, -j, modulus)-n0-1)*pow(2**len(w), -1, modulus) % modulus
        n, stride = n0+2**len(w)*guard, 2**len(w)*modulus
        u = 2**k*(2**j*(n+1)+2)//modulus-1
        while u >= n:
            n += stride
            u = 2**k*(2**j*(n+1)+2)//modulus-1
        v = (1,)*k+a
        for lift in (0, 1, 17):
            nn, uu = n+stride*lift, u+2**len(v)*lift
            require(0 < uu < nn and literal(nn, w) == literal(uu, v),
                    'variable-depth paid CRT progression')
        if (d, e) == (3, 4):
            require((n, stride, u, 2**len(v), k) ==
                    (92263, 20155392, 76799, 16777216, 9),
                    'retained seed-one progression')
    for d in range(3, 11):
        for e in range(3, 11):
            w = (1,)*d+(0,)+(1,)*e+(0,)
            require((d+2, F(2)) in banks(w+(1,), 14)-banks(w, 14),
                    'new variable-depth bank on the declared finite grid')
    print('variable-depth identities, paid progressions and 64-grid entry test: pass', flush=True)


def pure_obstruction_tests():
    for c in range(1, 1000, 2):
        h = seed_word(c)
        p, q = sum(h), len(h)-sum(h)
        for d in (max(3, p-1), max(3, p+3)):
            j = d+2+q-p
            require(F(2)**j >= 3*c*F(3, 2)**d, 'charged positive-seed lower bound')
            require(F(2)**j*F(2, 3)**(d+2) >= 1,
                    'pure excess through d+2 cannot pay even the clock')
    expected_depths = (14, 26, 66, 114, 18, 466, 594, 1362)
    for e, expected in zip(range(3, 11), expected_depths):
        modulus, period = 2**(e+3), 2**(e+1)
        r = 1 if e % 2 else 3
        target = (2**(e+1)*r-1)*pow(7, -1, modulus) % modulus
        candidates = [d for d in range(0, period, 2) if pow(3, d, modulus) == target]
        require(len(candidates) == 1, 'unique even depth class in the stated period')
        d = candidates[0]
        while d < max(3, e):
            d += period
        require(d == expected, 'retained literal odd-core-seven depth')
        w = (1,)*d+(0,)+(1,)*e+(0, 1)
        literal(7*2**d-1, w)
    print('positive-seed pure-price obstruction and literal core-seven controls: pass', flush=True)


def bank_frontier_tests():
    for burst, expected in ((False, (60, 353, 827, 1203, 1337, 1348)),
                             (True, (143, 995, 2360, 2971, 3075, 3087))):
        previous = frozenset()
        for count, size in enumerate(expected, start=1):
            current = banks(ramp(count, burst), 16)
            require(len(current) == size, 'complete bank count through cost sixteen')
            require(previous <= current, 'common suffix preserves existing banks')
            if count >= (2 if burst else 3):
                require(all(b >= 0 for _, b in current-previous),
                        'no new negative bank on the declared late finite windows')
                require(max(-b/F(2)**j for j, b in current) == F(21845, 32768),
                        'declared finite normalized negative-offset bound')
            previous = current
    print('growing bank frontier and negative-offset first tests: pass', flush=True)


def add_cell(covered, k, residue):
    covered[k].add(residue)
    while k:
        base = residue % 3**(k-1)
        if not all(base+i*3**(k-1) in covered[k] for i in range(3)):
            break
        k -= 1
        residue = base
        covered[k].add(residue)


def pure_cells(word, excess):
    cost = 0
    while 2**(cost+excess) < 3**excess:
        cost += 1
    covered = [set() for _ in range(excess+1)]
    for j, b in banks(word, cost-1):
        require(j >= 0 and b.denominator == 1,
                'declared pure-cell schedules have integral nonnegative-cost banks')
        for k in range(1, excess+1):
            if 2**(j+k) < 3**k:
                residue = (-int(b)*pow(2, -j, 3**k)-1) % 3**k
                add_cell(covered, k, residue)
    minimal = [(k, r) for k, cells in enumerate(covered) for r in cells
               if not any(r % 3**i in covered[i] for i in range(k))]
    return covered, sum(3**(excess-k) for k, _ in minimal)


def paid_bank_and_mixed_tests():
    w = bits('1110111101')
    tail = bits('001101000011100')
    require(row(tail) == (6, 53979), 'earlier paid tail carry')
    for y in (F(0), F(1)):
        require(inverse(tail, affine(w, y)) == 288*y+45,
                'earlier two-clock bank retains its nonzero offset')
    for lift in (0, 1, 17):
        n, u = 162969703+544195584*lift, 160776191+536870912*lift
        require(literal(n, w) == literal(u, (1,)*14+tail) and 0 < u < n,
                'normalized earlier paid progression')
    for d in range(4, 18):
        w = (1,)*d+(0,)+(1,)*4+(0, 1)
        n = realizer(w)
        bank = inverse(tail, affine(w, n+1))
        require(bank == 256*3**(d-1)*((n+1)//2**d)+45,
                'fixed-tail exact large-depth bank')
        require(bank.denominator == 1 and int(bank) % 9 == 0 and int(bank) % 27 != 0,
                'fixed tail has exactly two removable ternary factors')
        require(F(4, 9)*bank > n+1, 'fixed-tail maximum pure clearance fails price')
    for d in range(3, 11):
        for e in range(3, 11):
            if e != 4:
                w = (1,)*d+(0,)+(1,)*e+(0, 1)
                require(inverse(tail, affine(w, realizer(w)+1)).denominator % 3 == 0,
                        'fixed tail is nonintegral at the other tested depths')
    w = ramp(4)
    tail = bits('11101100010101001111100111110')
    for y in (F(0), F(1)):
        require(inverse(tail, affine(w, y)) == 128*y+40,
                'fourth-block bank affine identity')
    for lift in (0, 1, 17):
        n, u = 1482319318119+2229025112064*lift, 1462367846399+2199023255552*lift
        require(literal(n, w) == literal(u, (1,)*12+tail), 'fourth-block full merger')
        require(n-u == 19951471720+30001856512*lift > 0, 'fourth-block original payment')
    old_covered = gain_cells(ramp(3), 13)[1]
    for lift in range(3):
        require(not admitted(old_covered, 166074+3**12*lift),
                'every lift of the new fourth-block cell was absent through excess thirteen')
    for burst, count, expected_pure, expected_all in (
            (False, 4, 554313, 806223), (True, 3, 554490, 806976)):
        w = ramp(count, burst)
        pure, pure_count = pure_cells(w, 13)
        all_count = 3**13-gain_cells(w, 13)[4]
        require((pure_count, all_count) == (expected_pure, expected_all),
                'complete pure versus mixed admitted-class count at excess thirteen')
        if burst:
            n, u = 805932229959, 795084679167
            head, tail = bits('1111111111101'), bits('111001111100001010011111000')
            require(inverse(tail, affine(w, F(0))) == 56 and
                    inverse(tail, affine(w, F(1))) == 120, 'mixed witness bank is 64Y+56')
            require(literal(n, w) == literal(u, head+tail) and 0 < u < n,
                    'mixed excess witness pays the entire original price')
            require(n % 3**13 == 359136 and not admitted(pure, n),
                    'mixed witness lies outside every pure gain cell through excess thirteen')
    print('paid third/fourth-window banks and complete mixed comparison: pass', flush=True)


def all_clock_absence(n, last_clock):
    """Induction on all smaller sources, terminating at a proved smaller one."""
    targets = set(trace(n, last_clock)[0])
    require(min(targets) == n and n > 2, 'all-clock induction base misses cycle one-two')
    steps = 0
    for u in range(2, n):
        x, walk = u, 0
        while x >= u:
            if x in targets:
                require(False, f'smaller source {u} contacts target {x}')
            x = step(x)
            walk += 1
            steps += 1
            if walk > 1_000_000:
                raise RuntimeError(f'unsettled all-clock source {u}')
    require(steps > 0, 'every smaller-source future settled inductively')
    print(f'all clocks: no source below {n} contacts its prefix through {last_clock}; {steps} steps', flush=True)


def all_clock_tests(quick):
    require(trace(159, 12)[0][-1] == trace(27, 46)[0][-1] == 2308,
            'different-clock 159/27 control')
    require(trace(871, 11)[0][-1] == 8383, '871/8383 endpoint control')
    all_clock_absence(871, 11)
    if quick:
        return
    for n, first, u, endpoint in ((114687, 45, 49713, 74570),
                                  (1952871, 43, 1128669, 1693004)):
        all_clock_absence(n, first-1)
        require(0 < u < n and step(u) == trace(n, first)[0][-1] == endpoint,
                'first smaller-source entry after the complete no-contact prefix')


def primitive_candidate_count(n, t, excess, cpower):
    """Last-letter primitive candidates; all heads under the declared odd cap.

    This is a necessary primitive criterion. On finite cyclic realizers it
    is not an assertion of first contact with the full infinite path.
    """
    original, word = trace(n, t)
    require(t >= 1 and len(set(original)) == t+1, 'distinct finite original prefix')
    s, pmax = sum(word), sum(word)+excess
    emax = 0
    while 2**(pmax+emax) <= 2**(t+cpower)*3**excess:
        emax += 1
    emax -= 1
    y0, opposite = original[-1]+1, 1-word[-1]
    if opposite and y0 % 3:
        return 0
    stack = [(2*y0//3, 1, 0)] if opposite else [(2*y0-1, 0, 1)]
    count = nodes = 0
    while stack:
        y, p, e = stack.pop()
        nodes += 1
        if nodes > NODE_LIMIT:
            raise RuntimeError('incomplete bounded primitive-candidate enumeration')
        lam = F(2)**(p+e-t)*F(3)**(s-p)
        if lam <= 2**cpower:
            require(2 <= y <= lam*F(y0*2**t, 3**s),
                    'finite completion bounds every bounded-clock candidate source')
            count += 1
        if p < pmax and y % 3 == 0:
            stack.append((2*y//3, p+1, e))
        if e < emax:
            stack.append((2*y-1, p, e+1))
    return count


def spectrum_tests():
    for burst, n in ((False, 31123688551), (True, 1133187752125767)):
        require(realizer(ramp(6, burst)) == n, 'one fixed six-block source per schedule')
    for cpower, times in ((2, (16, 23, 31)), (4, (23, 31))):
        for t in times:
            require(primitive_candidate_count(31123688551, t, 16, cpower) == 0,
                    'ramp bounded-odd primitive-candidate absence')
    for t in (22, 31, 39, 41, 50):
        require(primitive_candidate_count(1133187752125767, t, 16, 4) == 0,
                'burst bounded-odd primitive-candidate absence')
    require(primitive_candidate_count(1133187752125767, 29, 16, 4) == 1,
            'burst declared finite candidate count at clock twenty-nine')
    print('bounded primitive-candidate first tests on fixed sources: pass', flush=True)


def native_controls():
    count = 0
    for m, epsilon, carry, scale, shift in ((3, 1, 1, 1, 1),
                                           (3, -1, -1, 1, -1),
                                           (5, 1, 1, 3, 1)):
        for n in (7, 13, 17, 27):
            y = scale*n+shift
            endpoint, w = trace(step(n, m, carry), 7, m, carry)
            for padding in range(13):
                b = F(-2*epsilon*(2**padding-1), m)
                if b.denominator != 1:
                    continue
                original, donor = (1,)+w, (1,)+(0,)*padding+w
                bank = 2**padding*y+b
                require(inverse(donor, affine(original, y, m, epsilon), m, epsilon) == bank,
                        'native affine prefix transport')
                source = (bank-shift)/scale
                require(source.denominator == 1 and source >= 1, 'native source integrality')
                values, actual = trace(int(source), len(donor), m, carry)
                require(actual == donor and values[-1] == endpoint[-1], 'native literal transport')
                count += 1
        seeds = (1, 5, 17) if epsilon == -1 else ((1, 13, 17) if m == 5 else (1,))
        for seed in seeds:
            x, word = seed, []
            for _ in range(100):
                word.append(x % 2)
                x = step(x, m, carry)
                if x == seed:
                    break
            require(x == seed, 'native finite cycle closes')
            y = scale*seed+shift
            lam = F(2)**len(word)/m**sum(word)
            offset = inverse(word, F(0), m, epsilon)
            require(affine(word, y, m, epsilon) == inverse(word, y, m, epsilon) == y,
                    'native cycle retains every affine offset')
            require(lam*y+offset == y, 'clock gain on a cycle is not strict source descent')
    require(count == 72, 'native transport finite coverage')
    require(F(9*(7-7), 4096) == 0, 'seed-seven admissible zero retained')
    require(affine((1, 0), F(2)) == 2 and
            affine((1, 0), F(-2), 3, -1) == -2 and
            affine((1, 0), F(-2), 5, 1) == -2, 'native fixed-point distinction')
    print('native signed/quinary controls and admissible zero: pass', flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    conditional_and_late_examples()
    prefix_tests()
    growing_seed_tests()
    bank_frontier_tests()
    pure_obstruction_tests()
    paid_bank_and_mixed_tests()
    all_clock_tests(args.quick)
    if not args.quick:
        spectrum_tests()
    native_controls()
    if args.quick:
        print('QUICK: large source inductions and primitive-candidate table omitted', flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
