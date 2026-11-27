"""Check exact sourced transport and its scoped merger obstructions.

From the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

Checks L5150-L5158 on the finite domains documented in evidence/_index.md:
incoming parametrization, merger identities, rational collision vectors,
core clocks, sparse layers, full bounded-rank distances, CRT balls, endpoint
inverse trees, moving centers and literal coefficient controls. Integers and
Fraction arithmetic only; standard library plus tools.Checker. No network,
PDF, solver, cached output or global convergence assumption. Expected runtime
is about a minute or less. Infinite statements rest on the retained proofs.
"""

from fractions import Fraction

from tools import Checker, evidence_parser
from util.head_checks import check_head_families
from util.core import (
    ABSORBER, add, burst, center_prefix, core_return, corner, incoming_upper,
    parent_and_cochain, pi, prefix, push, q_hitting_time, quotient, rank,
    reduce_source, region, scale, shortcut_hitting_time, smaller_in_ball,
    states_below, step, valuation, word,
)


def check_incoming(check):
    targets = {(h, u) for h in range(1, 7) for u in range(1, 42, 2)
               if u % 3 and (h, u) != ABSORBER}
    incoming = {target: set() for target in targets}
    rows = 0
    for target in targets:
        h, u = target
        for i in range(1, h+1):
            m = 2**i*3**(h-i)*u-1
            for ell in range(1, 60):
                value = 2**ell*m+1
                j = valuation(value, 3)
                if not j:
                    continue
                source = j, value//3**j
                check.check('incoming edge and uniqueness',
                            quotient(source) == target and source not in incoming[target])
                incoming[target].add(source)
                rows += 1
    check.check('incoming grid coverage', len(targets) == 83 and rows == 7320)
    for j in range(1, 13):
        for v in range(1, 400, 2):
            source = j, v
            if v % 3 == 0 or source == ABSORBER:
                continue
            target = quotient(source)
            if target in incoming:
                check.check('direct edge occurs in incoming parametrization',
                            source in incoming[target])


def check_reduction(check):
    counts = {3: 0, 7: 0}
    for j in range(2, 101):
        for v in range(1, 1001, 2):
            state = j, v
            if v % 3 == 0 or region(state) != 'B':
                continue
            parent, h = parent_and_cochain(state)
            difference = {state: Fraction(1)}
            if parent is not None:
                difference = add(difference, {parent: Fraction(-1)})
                check.check('B parent rank and region',
                            rank(parent) < rank(state) and region(parent) != 'B')
            check.check('B merger coboundary', difference == add(h, scale(push(h), -1)))
            counts[pow(3, j-1, 8)*v % 8] += 1
    check.check('both B residue grids covered', counts == {3: 8217, 7: 8267})

    maxima = {'A': Fraction(), 'other': Fraction()}
    for h in range(1, 13):
        for u in range(1, 301, 2):
            if u % 3 == 0 or (h, u) == ABSORBER:
                continue
            ratio = incoming_upper(h, u)*2**h*u*u
            group = 'A' if h == 1 else 'other'
            maxima[group] = max(maxima[group], ratio)
            check.check('full-tail envelope expression on target grid',
                        ratio <= (Fraction(7, 10) if h == 1 else Fraction(2, 5)))
    check.check('envelope boundary witnesses', maxima == {
        'A': Fraction(588, 845), 'other': Fraction(111750, 303601)})

    source = {(j, v): Fraction(1, 2**j*v*v)
              for j in range(1, 11) for v in range(1, 202, 2)
              if v % 3 and (j, v) != ABSORBER}
    images = {}
    for state in source:
        if region(state) == 'A':
            parent, _ = parent_and_cochain(state)
            check.check('A decreases rank', parent is None or rank(parent) < rank(state))
        if region(state) != 'D':
            continue
        target = quotient(state)
        check.check('core image is injective and nonabsorbing',
                    target != ABSORBER and target not in images)
        images[target] = state
        value = 2**(target[0]+1)*target[1]-1
        exponent = valuation(value, 3)
        check.check('core inverse formula and exact weight',
                    (exponent, value//3**exponent) == state
                    and Fraction(9, 2)**exponent/value**2 == source[state])
    core, h, generations = reduce_source(source)
    check.check('finite reduction dimensions',
                (len(source), len(core), len(images), generations) == (669, 301, 301, 8))
    check.check('positive core envelope', all(
        region(x) == 'D' and 0 < mass <= Fraction(27, rank(x))
        for x, mass in core.items()))
    check.check('exact total source coboundary',
                add(source, scale(core, -1)) == add(h, scale(push(h), -1)))
    wa, wb, la, lb, lh = {}, {}, source, core, h
    for n in range(1, 51):
        wa, wb = add(wa, la), add(wb, lb)
        la, lb, lh = push(la), push(lb), push(lh)
        difference = add(wa, scale(wb, -1))
        check.check(f'all occupation collisions at N={n}',
                    difference == add(h, scale(lh, -1)))
        check.check(f'bounded occupation error at N={n}',
                    sum(map(abs, difference.values())) <= 2*sum(map(abs, h.values())))


def check_returns(check):
    starts = [state for _, state in states_below(2**22) if region(state) == 'D']
    transitions, zero_edges, maximum_steps = {}, 0, 0
    for start in starts:
        current, seen, previous_lag = start, set(), 1
        for depth in range(1000):
            if current is None:
                maximum_steps = max(maximum_steps, depth)
                break
            if current in seen:
                raise RuntimeError('induced cycle encountered in finite terminating panel')
            seen.add(current)
            if current not in transitions:
                target, lag = core_return(current)
                transitions[current] = target, lag
                check.check('nonnegative induced lag', lag >= 0)
                if lag == 0:
                    zero_edges += 1
                    check.check('zero lag ends in core', target is not None)
                    if target is None:
                        raise RuntimeError('zero lag into absorber')
                    check.check('zero-lag merger and next clock tick',
                                quotient(quotient(current)) == quotient(quotient(target))
                                and pow(3, target[0], 8)*target[1] % 8 == 3
                                and core_return(target)[1] >= 1)
            target, lag = transitions[current]
            check.check('no consecutive zero lags', previous_lag+lag >= 1)
            previous_lag, current = lag, target
        else:
            raise RuntimeError('induced orbit cap exhausted')
    check.check('induced finite coverage',
                (len(starts), len(transitions), zero_edges, maximum_steps) == (583, 1122, 76, 25))
    times = {ABSORBER: 0, None: 0}
    for source, (target, lag) in transitions.items():
        check.check('lag versus independently iterated Q hitting time',
                    q_hitting_time(source, times) == lag+q_hitting_time(target, times))

    for level, modulus in [(1, 32), (2, 512), (3, 16384)]:
        for multiple in range(4):
            r = 5+modulus*multiple
            state, lags = (r, 1), []
            for _ in range(level):
                state, lag = core_return(state)
                lags.append(lag)
            exponent, offset, denominator = {
                1: (1, 7, 32), 2: (3, 95, 512), 3: (6, 3077, 16384)}[level]
            numerator = 3**(r+exponent)+offset
            check.check(f'sparse level {level} at parameter {r}',
                        numerator % denominator == 0
                        and state == (level+1, numerator//denominator)
                        and lags == [2]+[1]*(level-1))
    check.check('induced rank expansion witness',
                core_return((5, 1)) == ((2, 23), 2)
                and rank((5, 1)) == 32 and rank((2, 23)) == 2116)


def check_rank_distances(check):
    states, incoming, cache = states_below(2**26), {}, {}
    maximum, witness = 0, None
    for source_rank, source in states:
        path = prefix(source, 80, cache)
        best = None
        for s, endpoint in enumerate(path):
            if endpoint in incoming:
                t, partner = incoming[endpoint]
                if s+t <= 80 and (best is None or s+t < best[0]):
                    best = s+t, partner, endpoint, s, t
        if source != ABSORBER:
            check.check('complete bounded-rank source has a merger certificate', best is not None)
            if best is None:
                raise RuntimeError('unresolved source in declared complete panel')
            check.check('certificate partner has smaller rank', rank(best[1]) < source_rank)
            maximum = max(maximum, best[0])
        if source == (23, 1):
            witness = best
        for t, endpoint in enumerate(path):
            if endpoint not in incoming or t < incoming[endpoint][0]:
                incoming[endpoint] = t, source
    check.check('rank-distance panel and sharp finite witness',
                len(states) == 6593 and maximum == 44
                and witness == (44, (4, 695), (4, 695), 44, 0)
                and rank((4, 695)) == 7728400)


def check_merger_barriers(check):
    for epsilon in (0, 1):
        for depth in range(1, 19):
            source = corner(depth, epsilon)
            check.check('least CRT representative',
                        source > 0 and source % 2**depth == 2**depth-1
                        and source % 3**depth == epsilon)
            check.check(f'full radius-{depth} ball at epsilon={epsilon}',
                        smaller_in_ball(source, depth) is None)
    for r in range(3, 16):
        for v in [1, 5, 7, 11, 13, 17]:
            if (3**r*v-1) % 4 != 2:
                continue
            source, endpoint = 2**r*v-1, (3**r*v-1)//2
            active = {(endpoint, 0)}
            for length in range(r+2):
                following = set()
                for n, odd in active:
                    check.check('endpoint inverse tree respects odd-count barrier',
                                n >= source or odd > r)
                    if length < r+1:
                        following.add((2*n, odd))
                        if n % 3 == 2 and odd < r:
                            following.add(((2*n-1)//3, odd+1))
                active = following
    chain = [27, 41, 62, 31, 47, 71, 107, 161, 242, 121]
    check.check('seven-odd-letter escape outside the endpoint barrier',
                all(step(x) == y for x, y in zip(chain, chain[1:]))
                and sum(n % 2 for n in chain[:-1]) == 7)
    check.check('different synchronous first hitting times',
                shortcut_hitting_time(13) == 7 and shortcut_hitting_time(121) == 61)
    check.check('unrestricted meeting after earlier absorption',
                word(13, 61)[3] == word(121, 61)[3] == 1)
    for m in range(1, 300, 2):
        n = 4*m+1
        _, q, carry, endpoint = word(n, 3)
        _, qp, cp, ep = word(m, 1)
        partner = Fraction(2*3**q*n+2*carry-8*cp, 8*3**qp)
        check.check('unequal-time affine merger including intercept', endpoint == ep and partner == m)
    for n in range(13, 20000, 18):
        m = (8*n-5)//9
        check.check('smaller predecessor progression',
                    (8*n-5) % 9 == 0 and 0 < m < n and word(m, 3)[3] == n)
    for length in range(2, 17):
        matches = []
        for bits in range(2**length):
            q, carry = 0, 0
            for position in range(length):
                if bits >> position & 1:
                    q += 1
                    carry = 3*carry+2**position
            if 2*carry-3**q == -1:
                matches.append((bits, q))
        check.check('all free words with negative shadow', matches == [(0, 0), (1, 1)])


def check_families_and_controls(check):
    for r in range(3, 401, 2):
        first = (3**r-1)//2
        e = valuation(r+1, 2)
        second = (3**(r+1)-1)//2**(e+2)
        check.check('literal first and second sparse bursts',
                    burst(2**r-1) == first and burst(first) == second
                    and quotient((r, 1)) == (1, (3**r+1)//4))
    centers = {e: center_prefix(e, 80) for e in range(1, 9)}
    for r in range(3, 3000, 2):
        e = valuation(r+1, 2)
        if e > 8:
            continue
        m = (r+1)//2**e
        second = (3**(r+1)-1)//2**(e+2)
        check.check('third-layer fixed binary center',
                    valuation(second+1, 2) == valuation(m-centers[e], 2))
        s = valuation(2**(e+2)-1, 3)
        if r+1 > s:
            check.check('third-layer exact ternary valuation', valuation(second+1, 3) == s)
    for k in range(2, 16):
        modulus = 2**(k+4)
        small = (pow(3, 3, modulus)-1)//2
        large = (pow(3, 3+2**k, modulus)-1)//2
        w, wp = word(small, k+2)[0], word(large, k+2)[0]
        check.check('unbounded precision at a fixed least exponent',
                    w[:k+1] == wp[:k+1] and w[k+1] != wp[k+1])
    for k in range(6, 21):
        constant = 27-2**(k+2)
        check.check('moving negative center retains the positive residue',
                    constant < 0 and constant % 8 == 3
                    and valuation(27-constant, 2) == k+2)

    controls = [(3, -1, [5]), (3, -1, [17, 41]),
                (5, 1, [13]), (5, 1, [17, 27])]
    for multiplier, sign, cycle in controls:
        check.check('literal complete-burst control cycle', all(
            burst(x, multiplier, sign) == cycle[(i+1) % len(cycle)]
            for i, x in enumerate(cycle)))
    values = [(burst(63, p, sign), burst(burst(31, p, sign), p, sign))
              for p, sign in [(3, 1), (3, -1), (5, 1)]]
    check.check('merger distinguishes the coefficient controls',
                values == [(91, 91), (47, 17), (79, 49)])
    starts = [(3, 1, n) for n in [1, 3, 7, 19, 27, 55, 1215]]
    starts += [(p, sign, cycle[0]) for p, sign, cycle in controls]
    for multiplier, sign, source in starts:
        n, q, carry, theta = source, 0, 0, Fraction()
        for t in range(200):
            check.check('literal center affine identity and binary precision',
                        2**t*n == multiplier**q*source+sign*carry
                        and source-theta == Fraction(2**t*n, multiplier**q)
                        and valuation(multiplier**q*source+sign*carry, 2) == t+valuation(n, 2))
            previous = theta
            if n % 2:
                carry = multiplier*carry+2**t
                q += 1
                theta -= Fraction(sign*2**t, multiplier**q)
            n = step(n, multiplier, sign)
            check.check('actual moving-center recurrence and reduced denominator',
                        theta == -Fraction(sign*carry, multiplier**q)
                        and theta.denominator == multiplier**q
                        and (sign == -1 or theta <= previous))
    n = 27
    for _ in range(4):
        n = word(n, n.bit_length())[3]
    check.check('four bitlength blocks can grow a source', n.bit_length() == 10)
    for n in range(1, 4096):
        length = n.bit_length()
        _, q, carry, out = word(n, length)
        check.check('bitlength block exact arithmetic',
                    2**length*out == 3**q*n+carry
                    and out % 3**q == carry*pow(2**length, -1, 3**q) % 3**q
                    and 0 < out < 3**q+Fraction(3, 2)**q)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    check_incoming(check)
    check_reduction(check)
    check_returns(check)
    check_rank_distances(check)
    check_merger_barriers(check)
    check_families_and_controls(check)
    check_head_families(check)
    print('Exact source reduction, clocks, sparse layers, merger barriers and controls checked.')
    print('Scope: finite arithmetic checks; no all-depth core occupation estimate.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
