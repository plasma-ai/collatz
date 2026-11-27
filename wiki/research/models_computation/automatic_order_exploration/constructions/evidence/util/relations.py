"""Exact synchronous relation checks and explicit candidate constructors.

Author checks only. No finite numerical bound enters the
O1/O2/O3 searches: each is reachability in a finite automaton. L5451 supplies
O4 and is invoked only after O1 and O2 pass. Inputs use canonical positive
LSB-first binary words and fresh right padding, as in the retained evidence.
Run through the owning evidence/main.py entry point.
"""

from collections import deque
from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import sys

CALIBRATION = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
sys.path.insert(0, str(CALIBRATION))
from orders import (  # noqa: E402
    ALPHABET,
    PAD,
    accepts,
    accepts_word,
    convolution,
    digit_domain,
    finite_relation_dfa,
    infinite_clique,
    order_dfa,
)


def require(ok, detail):
    """Fail explicitly even when Python optimization removes assert statements."""
    if not ok:
        raise ValueError(detail)


DIGITS = ('0', '1')
VALID_END = ('1', 'end')
CYCLES = (
    (3, -1, (5, 7, 10)),
    (3, -1, (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)),
    (5, 1, (13, 33, 83, 208, 104, 52, 26)),
    (5, 1, (17, 43, 108, 54, 27, 68, 34)),
)


def v2(n):
    require(n, 'n')
    return (abs(n) & -abs(n)).bit_length() - 1


def shortcut(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2


def compile_dfa(initial, step, final):
    states, ids, delta = [initial], {initial: 0}, {}
    for state in states:
        for symbol in ALPHABET:
            if symbol == (PAD, PAD):
                continue
            target = step(state, symbol)
            if target is None:
                continue
            if target not in ids:
                ids[target] = len(states)
                states.append(target)
            delta[ids[state], symbol] = ids[target]
    return 0, {ids[s] for s in states if final(s)}, delta, len(states)


def minimized(dfa):
    """Complete, refine by right-language, then omit the dead class."""
    initial, finals, delta, size = dfa
    states = list(range(size)) + [-1]
    part = {q: int(q in finals) for q in states}
    while True:
        ids, refined = {}, {}
        for q in states:
            signature = (
                q in finals,
                tuple(part[delta.get((q, a), -1)] for a in ALPHABET),
            )
            if signature not in ids:
                ids[signature] = len(ids)
            refined[q] = ids[signature]
        if all(refined[q] == part[q] for q in states):
            break
        # Equality of partitions, not necessarily of their class names.
        if len(set(refined.values())) == len(set(part.values())):
            part = refined
            break
        part = refined
    dead = part[-1]
    live = sorted(set(part.values()) - {dead})
    remap = {q: i for i, q in enumerate(live)}
    if part[initial] == dead:
        return 0, set(), {}, 1
    out = {}
    for (q, a), r in delta.items():
        if part[q] != dead and part[r] != dead:
            out[remap[part[q]], a] = remap[part[r]]
    return remap[part[initial]], {remap[part[q]] for q in finals}, out, len(live)


def canonicalized(dfa):
    """Intersect an arbitrary input DFA with the intended positive domain."""
    initial, finals, delta, _ = dfa

    def step(state, symbol):
        q, dx, dy = state
        dx, dy = digit_domain(dx, symbol[0]), digit_domain(dy, symbol[1])
        q = delta.get((q, symbol))
        if q is None or dx is None or dy is None:
            return None
        return q, dx, dy

    def final(state):
        q, dx, dy = state
        return q in finals and dx in VALID_END and dy in VALID_END

    return compile_dfa((initial, 'start', 'start'), step, final)


def domain_cmp(dx, dy, numeric, symbol):
    a, b = symbol
    dx, dy = digit_domain(dx, a), digit_domain(dy, b)
    if dx is None or dy is None:
        return None
    av, bv = int(a == '1'), int(b == '1')
    if av != bv:
        numeric = 1 if av > bv else -1
    return dx, dy, numeric, av, bv


def bounded_offset_key(n, d):
    m = n >> min(v2(n), d)
    return v2(m + 1) if m % 2 else 0


def bounded_offset_dfa(d):
    # Unary status is number of leading LSB zeros seen, or A=ones, Z=done.
    def unary(status, bit):
        if status == 'Z':
            return status, 0
        if status == 'A':
            return ('A', 1) if bit else ('Z', 0)
        if bit:
            return 'A', 1
        return (status + 1, 0) if status < d else ('Z', 0)

    def step(state, symbol):
        dx, dy, numeric, ux, uy, balance = state
        common = domain_cmp(dx, dy, numeric, symbol)
        if common is None:
            return None
        dx, dy, numeric, av, bv = common
        ux, ax = unary(ux, av)
        uy, ay = unary(uy, bv)
        balance = max(-d - 1, min(d + 1, balance + ax - ay))
        return dx, dy, numeric, ux, uy, balance

    def final(state):
        dx, dy, numeric, _, _, balance = state
        return (
            dx in VALID_END
            and dy in VALID_END
            and (balance > 0 or (balance == 0 and numeric > 0))
        )

    return compile_dfa(('start', 'start', 0, 0, 0, 0), step, final)


def center_key(n):
    return max(v2(n + 1), v2(n + 10))


def centers_dfa():
    # -1: 111111..., -10: 01101111..., both LSB first.
    patterns = ((1, 1, 1, 1), (0, 1, 1, 0))

    def progress(vstate, av, bv):
        index, mx, my, comparison = vstate
        if comparison:
            return vstate

        def advance(mask, bit):
            return sum(
                1 << k
                for k in range(2)
                if (mask >> k) & 1 and bit == (patterns[k][index] if index < 4 else 1)
            )

        mx, my = advance(mx, av), advance(my, bv)
        if bool(mx) != bool(my):
            return 4, 0, 0, (1 if mx else -1)
        if not mx:
            return 4, 0, 0, 2  # exact equality of depths
        return min(4, index + 1), mx, my, 0

    def step(state, symbol):
        dx, dy, numeric, vstate = state
        common = domain_cmp(dx, dy, numeric, symbol)
        if common is None:
            return None
        dx, dy, numeric, av, bv = common
        return dx, dy, numeric, progress(vstate, av, bv)

    def final(state):
        dx, dy, numeric, vstate = state
        if dx not in VALID_END or dy not in VALID_END:
            return False
        # A finite positive numeral continues with zeros; a matching negative
        # centre need not already have diverged by the canonical word's end.
        for _ in range(5):
            vstate = progress(vstate, 0, 0)
        require(vstate[-1], 'vstate[-1]')
        return vstate[-1] == 1 or (vstate[-1] == 2 and numeric > 0)

    return compile_dfa(('start', 'start', 0, (0, 3, 3, 0)), step, final)


def rational_centers_dfa(centers):
    """Compare maximum agreement with a finite set of rational 2-adic centres.

    At positive integer centres the agreement is omega, above every finite
    depth. Repeated zero-tail states decide that case without an arbitrary
    numerical cutoff.
    """
    centers = tuple(Fraction(r) for r in centers)
    denoms = tuple(r.denominator for r in centers)
    require(all((q % 2 for q in denoms)), 'all((q % 2 for q in denoms))')
    initial_nums = tuple(r.numerator for r in centers)
    all_live = (1 << len(centers)) - 1

    def progress(vstate, av, bv):
        nums, mx, my, comparison = vstate
        if comparison:
            return vstate
        bits = tuple(p % 2 for p in nums)
        mx = sum(1 << k for k, bit in enumerate(bits) if (mx >> k) & 1 and bit == av)
        my = sum(1 << k for k, bit in enumerate(bits) if (my >> k) & 1 and bit == bv)
        if bool(mx) != bool(my):
            return (), 0, 0, (1 if mx else -1)
        if not mx:
            return (), 0, 0, 2
        nums = tuple((p - q * bit) // 2 for p, q, bit in zip(nums, denoms, bits))
        return nums, mx, my, 0

    def step(state, symbol):
        dx, dy, numeric, vstate = state
        common = domain_cmp(dx, dy, numeric, symbol)
        if common is None:
            return None
        dx, dy, numeric, av, bv = common
        return dx, dy, numeric, progress(vstate, av, bv)

    def final(state):
        dx, dy, numeric, vstate = state
        if dx not in VALID_END or dy not in VALID_END:
            return False
        seen = set()
        while not vstate[-1] and vstate not in seen:
            seen.add(vstate)
            vstate = progress(vstate, 0, 0)
        comparison = vstate[-1] or 2
        return comparison == 1 or (comparison == 2 and numeric > 0)

    return compile_dfa(
        ('start', 'start', 0, (initial_nums, all_live, all_live, 0)), step, final
    )


def diagonal_middle_dfa():
    # The open interval between first and last zero-padded unequal bits is
    # diagonal iff the pair has at most two unequal bit positions.
    def step(state, symbol):
        dx, dy, numeric, first, differences = state
        common = domain_cmp(dx, dy, numeric, symbol)
        if common is None:
            return None
        dx, dy, numeric, av, bv = common
        if av != bv:
            first = first or (1 if av > bv else -1)
            differences = min(3, differences + 1)
        return dx, dy, numeric, first, differences

    def final(state):
        dx, dy, numeric, first, differences = state
        return (
            dx in VALID_END
            and dy in VALID_END
            and (first if differences <= 2 else numeric) > 0
        )

    return compile_dfa(('start', 'start', 0, 0, 0), step, final)


def length_parity_dfa():
    """A non-arithmetic example outside every bounded endpoint-window class."""

    def step(state, symbol):
        dx, dy, numeric, px, py = state
        common = domain_cmp(dx, dy, numeric, symbol)
        if common is None:
            return None
        dx, dy, numeric, _, _ = common
        return dx, dy, numeric, px ^ int(symbol[0] != PAD), py ^ int(symbol[1] != PAD)

    def final(state):
        dx, dy, numeric, px, py = state
        return (
            dx in VALID_END
            and dy in VALID_END
            and (px > py or (px == py and numeric > 0))
        )

    return compile_dfa(('start', 'start', 0, 0, 0), step, final)


def affine_dfa(alpha, beta, gamma, source_parity=None):
    """Positive x,y with x>1, alpha*x+beta*y+gamma=0 and optional parity."""

    def step(state, symbol):
        dx, dy, carry, first, large = state
        common = domain_cmp(dx, dy, 0, symbol)
        if common is None:
            return None
        dx, dy, _, av, bv = common
        if first and source_parity is not None and av != source_parity:
            return None
        new = carry + alpha * av + beta * bv
        if new % 2:
            return None
        return dx, dy, new // 2, False, large or (not first and av == 1)

    def final(state):
        dx, dy, carry, _, large = state
        return dx in VALID_END and dy in VALID_END and carry == 0 and large

    return compile_dfa(('start', 'start', gamma, True, False), step, final)


def search(initial, letters, step, final):
    """BFS of a finite graph, retaining a shortest accepting word if one exists."""
    prev = {initial: None}
    queue = deque([initial])
    while queue:
        q = queue.popleft()
        if final(q):
            out = []
            while prev[q] is not None:
                q, a = prev[q]
                out.append(a)
            return list(reversed(out)), len(prev)
        for a in letters:
            r = step(q, a)
            if r is not None and r not in prev:
                prev[r] = (q, a)
                queue.append(r)
    return None, len(prev)


def decode(word, arity):
    return tuple(
        sum((1 << i) for i, a in enumerate(word) if a[j] == '1') for j in range(arity)
    )


def reflexivity(dfa):
    initial, finals, delta, _ = dfa

    def step(state, a):
        q = delta.get((state[0], (a, a)))
        return None if q is None else (q, a)

    word, count = search(
        (initial, 'start'), ('0', '1'), step, lambda q: q[0] in finals and q[1] == '1'
    )
    return None if word is None else decode([(a,) for a in word], 1), count


def transitivity(dfa):
    initial, finals, delta, _ = dfa
    letters = [s for s in product((*DIGITS, PAD), repeat=3) if s != (PAD,) * 3]

    def step(q, a):
        domains = tuple(digit_domain(d, b) for d, b in zip(q[3:], a))
        if None in domains:
            return None
        pairs = ((a[0], a[1]), (a[1], a[2]), (a[0], a[2]))
        # In a triple convolution, a pair can finish before the third word.
        # Freeze that pair on (PAD,PAD); never send that symbol to the DFA.
        r = tuple(
            s if p == (PAD, PAD) else delta.get((s, p), -1)
            for s, p in zip(q[:3], pairs)
        )
        return r + domains if r[0] >= 0 and r[1] >= 0 else None

    word, count = search(
        (initial,) * 3 + ('start',) * 3,
        letters,
        step,
        lambda q: (
            all(d in VALID_END for d in q[3:])
            and q[0] in finals
            and q[1] in finals
            and q[2] not in finals
        ),
    )
    witness = None if word is None else decode(word, 3)
    if witness is not None:
        x, y, z = witness
        require(
            accepts(dfa, x, y) and accepts(dfa, y, z) and (not accepts(dfa, x, z)),
            'accepts(dfa, x, y) and accepts(dfa, y, z) and (not accepts(dfa, x, z))',
        )
    return witness, count


def missing_inclusion(dfa, edge):
    ri, rf, rd, _ = dfa
    ei, ef, ed, _ = edge

    def step(q, a):
        e = ed.get((q[0], a))
        return None if e is None else (e, rd.get((q[1], a), -1))

    word, count = search(
        (ei, ri), ALPHABET, step, lambda q: q[0] in ef and q[1] not in rf
    )
    witness = None if word is None else decode(word, 2)
    if witness is not None:
        require(
            accepts(edge, *witness) and (not accepts(dfa, *witness)),
            'accepts(edge, *witness) and (not accepts(dfa, *witness))',
        )
    return witness, count


def edge_inclusion(dfa, a=3, b=1):
    ev = missing_inclusion(dfa, minimized(affine_dfa(1, -2, 0, 0)))
    odd = missing_inclusion(dfa, minimized(affine_dfa(a, -2, b, 1)))
    for witness, _ in (ev, odd):
        if witness:
            x, y = witness
            require(
                x > 1 and shortcut(x, a, b) == y, 'x > 1 and shortcut(x, a, b) == y'
            )
    return {'even': ev, 'odd': odd}


def check_relation(name, dfa, target=(3, 1)):
    size_before = dfa[-1]
    dfa = minimized(canonicalized(dfa))
    o1, o2 = reflexivity(dfa), transitivity(dfa)
    o3 = edge_inclusion(dfa, *target)
    o4 = (
        infinite_clique(dfa)
        if o1[0] is None and o2[0] is None
        else 'not counted: algebraic guard fails'
    )
    controls = []
    for a, b, cycle in CYCLES:
        edges = list(zip(cycle, cycle[1:] + cycle[:1]))
        require(
            all((shortcut(x, a, b) == y for x, y in edges)),
            'all((shortcut(x, a, b) == y for x, y in edges))',
        )
        rejected = [(x, y) for x, y in edges if not accepts(dfa, x, y)]
        require(
            rejected or o1[0] is not None or o2[0] is not None,
            'rejected or o1[0] is not None or o2[0] is not None',
        )
        controls.append(
            {
                'map': (a, b),
                'cycle_start': cycle[0],
                'rejected': rejected,
                'O3': edge_inclusion(dfa, a, b),
            }
        )
    result = {
        'name': name,
        'target': target,
        'states': (size_before, dfa[-1]),
        'O1_counterexample': o1,
        'O2_counterexample': o2,
        'O3': o3,
        'O4_clique_cycle_graph': o4,
        '2_to_1': accepts(dfa, 2, 1),
        '6_to_3': accepts(dfa, 6, 3),
        'controls': controls,
    }
    print(json.dumps(result), flush=True)
    return result


def validation():
    # This validates semantic definitions, including PAD and short words;
    # it is not the universal mathematical warrant of the automaton searches.
    for d in range(3):
        dfa = bounded_offset_dfa(d)
        mini = minimized(dfa)
        for x, y in product(range(1, 80), repeat=2):
            expected = (bounded_offset_key(x, d), x) > (bounded_offset_key(y, d), y)
            require(
                accepts(dfa, x, y) == expected == accepts(mini, x, y),
                'accepts(dfa, x, y) == expected == accepts(mini, x, y)',
            )
    dfa = centers_dfa()
    for x, y in product(range(1, 150), repeat=2):
        require(
            accepts(dfa, x, y) == ((center_key(x), x) > (center_key(y), y)),
            'accepts(dfa, x, y) == ((center_key(x), x) > (center_key(y), y))',
        )
    middle, parity = diagonal_middle_dfa(), length_parity_dfa()
    tight = affine_dfa(9, -8, 10)
    for x, y in product(range(1, 120), repeat=2):
        difference = x ^ y
        above2 = bool(difference and x & (difference & -difference))
        expected = above2 if difference.bit_count() <= 2 else x > y
        require(accepts(middle, x, y) == expected, 'accepts(middle, x, y) == expected')
        require(
            accepts(parity, x, y)
            == ((x.bit_length() % 2, x) > (y.bit_length() % 2, y)),
            'accepts(parity, x, y) == ((x.bit_length() % 2, x) > (y.bit_length() % 2, y))',
        )
        require(
            accepts(tight, x, y) == (x > 1 and 8 * y == 9 * x + 10),
            'accepts(tight, x, y) == (x > 1 and 8 * y == 9 * x + 10)',
        )
    for a, b in ((3, 1), (3, -1), (5, 1)):
        centres = (Fraction(-b, a - 2), Fraction(-2 * b * (a + 2), a * a - 8))
        dfa = rational_centers_dfa(centres)

        def key(n):
            values = [r.denominator * n - r.numerator for r in centres]
            return max(float('inf') if v == 0 else v2(v) for v in values)

        for x, y in product(range(1, 120), repeat=2):
            require(
                accepts(dfa, x, y) == ((key(x), x) > (key(y), y)),
                'accepts(dfa, x, y) == ((key(x), x) > (key(y), y))',
            )
    for a, b in ((3, 1), (3, -1), (5, 1)):
        ev, odd = affine_dfa(1, -2, 0, 0), affine_dfa(a, -2, b, 1)
        for x, y in product(range(1, 120), repeat=2):
            require(
                (accepts(ev, x, y) or accepts(odd, x, y))
                == (x > 1 and shortcut(x, a, b) == y),
                '(accepts(ev, x, y) or accepts(odd, x, y)) == (x > 1 and shortcut(x, a, b) == y)',
            )
    # Guard controls: loops are visible to O1 and omitted (PAD,PAD) must
    # preserve the finished pair when the third word is longer.
    require(
        reflexivity(finite_relation_dfa({(1, 1)}))[0] == (1,),
        'reflexivity(finite_relation_dfa({(1, 1)}))[0] == (1,)',
    )
    require(
        transitivity(finite_relation_dfa({(1, 2), (2, 256)}))[0] == (1, 2, 256),
        'transitivity(finite_relation_dfa({(1, 2), (2, 256)}))[0] == (1, 2, 256)',
    )
    require(
        transitivity(finite_relation_dfa({(256, 1), (1, 2)}))[0] == (256, 1, 2),
        'transitivity(finite_relation_dfa({(256, 1), (1, 2)}))[0] == (256, 1, 2)',
    )
    require(
        transitivity(finite_relation_dfa({(1, 256), (256, 2)}))[0] == (1, 256, 2),
        'transitivity(finite_relation_dfa({(1, 256), (256, 2)}))[0] == (1, 256, 2)',
    )
    require(
        transitivity(minimized(order_dfa('valuation_gt')))[0] is None,
        "transitivity(minimized(order_dfa('valuation_gt')))[0] is None",
    )
    raw_all = (0, {0}, {(0, a): 0 for a in ALPHABET}, 1)
    guarded_all = canonicalized(raw_all)
    require(reflexivity(raw_all)[0] == (1,), 'reflexivity(raw_all)[0] == (1,)')
    require(
        transitivity(guarded_all)[0] is None, 'transitivity(guarded_all)[0] is None'
    )
    for invalid in (
        (),
        (('0', '1'),),
        ((PAD, '1'),),
        (('1', '1'), (PAD, PAD)),
        (('1', '1'), (PAD, '1'), ('1', '1')),
    ):
        require(
            not accepts_word(guarded_all, invalid),
            'not accepts_word(guarded_all, invalid)',
        )
    # Exact triple witness is small, but these finite relations require the
    # unequal-length lifting; a naive common-word-length cutoff misses them.
    for _, _, cycle in CYCLES:
        dfa = finite_relation_dfa(set(zip(cycle, cycle[1:] + cycle[:1])))
        require(reflexivity(dfa)[0] is None, 'reflexivity(dfa)[0] is None')
        require(transitivity(dfa)[0] is not None, 'transitivity(dfa)[0] is not None')
    print('semantic and padding mutation controls passed', flush=True)


def run_checks():
    validation()
    candidates = [
        ('numeric_gt', order_dfa('numeric_gt')),
        ('numeric_lt', order_dfa('numeric_lt')),
        ('valuation', order_dfa('valuation_gt')),
    ]
    candidates += [(f'R_{d}', bounded_offset_dfa(d)) for d in range(1, 3)]
    candidates += [
        ('M1_two_centres', centers_dfa()),
        ('M3_diagonal_middle', diagonal_middle_dfa()),
        ('M2_affine_011', affine_dfa(9, -8, 10)),
        ('length_parity', length_parity_dfa()),
    ]
    results = [check_relation(name, dfa) for name, dfa in candidates]
    for a, b in ((3, -1), (5, 1)):
        centres = (Fraction(-b, a - 2), Fraction(-2 * b * (a + 2), a * a - 8))
        results.append(
            check_relation(
                f'M1_reconstructed_{a}_{b}', rational_centers_dfa(centres), (a, b)
            )
        )
        results.append(
            check_relation(
                f'M2_reconstructed_{a}_{b}',
                affine_dfa(a * a, -8, 2 * b * (a + 2)),
                (a, b),
            )
        )
    # Fail closed if a recorded verdict changes. These explicit guards are a
    # regression contract, not a replacement for the reachability searches.
    for result in results:
        name = result['name']
        require(
            (result['O1_counterexample'][0] is None)
            == (name != 'M2_reconstructed_3_-1'),
            "(result['O1_counterexample'][0] is None) == (name != 'M2_reconstructed_3_-1')",
        )
        strict = not name.startswith(('M2_', 'M3_'))
        require(
            (result['O2_counterexample'][0] is None) == strict,
            "(result['O2_counterexample'][0] is None) == strict",
        )
        if strict:
            require(
                result['O4_clique_cycle_graph'][0] == (name == 'numeric_lt'),
                "result['O4_clique_cycle_graph'][0] == (name == 'numeric_lt')",
            )
        else:
            require(
                result['O4_clique_cycle_graph'] == 'not counted: algebraic guard fails',
                "result['O4_clique_cycle_graph'] == 'not counted: algebraic guard fails'",
            )
        require(
            (result['O3']['even'][0] is None) == (name == 'numeric_gt'),
            "(result['O3']['even'][0] is None) == (name == 'numeric_gt')",
        )
        require(
            (result['O3']['odd'][0] is None) == (name in ('numeric_lt', 'valuation')),
            "(result['O3']['odd'][0] is None) == (name in ('numeric_lt', 'valuation'))",
        )
    return results
