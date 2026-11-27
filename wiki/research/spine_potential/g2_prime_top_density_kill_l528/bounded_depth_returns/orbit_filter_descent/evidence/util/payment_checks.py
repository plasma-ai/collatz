"""Exact retained source operations, complete finite barriers and controls."""

from fractions import Fraction as Q

from . import cycle_payment, finite_transport, inverse_bank
from . import periodic_frontier, prefix_payment, zero_guard_payment


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def refined_words():
    incoming = '111110110'
    base = '111111101101110001011110010'
    rows = (
        (0, 139264, -270459, 177147, 32076, 1053000319),
        (1, 1114112, -3049407, 1594323, 209223, 936000283),
        (2, 8912896, -32366871, 14348907, 4992192, 832000251),
    )
    for r, num, const, den, guard, expected in rows:
        a, b = Q(num, den), Q(const, den)
        word = '110' * r + base
        po, bo = cycle_payment.affine(word)
        require((po*a, po*b+bo) == (Q(37179, 16384), Q(-677, 16384)),
                'refined original-source affine identity')
        require((num*guard+const) % den == 0,
                'refined original-source ternary guard')
        n0 = 15775+16384*((guard-15775)*pow(16384, -1, den) % den)
        for n in (n0, n0+64*16384*den, 1339440543):
            m = a*n+b
            require(n % den == guard and m.denominator == 1 and 0 < m < n,
                    'positive guarded refined source')
            cycle_payment.literal(n, incoming+'11011')
            target = Q(37179*n-677, 16384)
            require(cycle_payment.literal(int(m), word) == target,
                    'literal refined source word')
        require(a*1339440543+b == expected, 'fixed original integer witness')
        for mult, sign in ((3, -1), (5, 1)):
            pi, bi = cycle_payment.affine(incoming, mult, sign)
            pb, bb = cycle_payment.phase(mult, sign)
            po, bo = cycle_payment.affine(word, mult, sign)
            require((po*a, po*b+bo) != (pb*pi, pb*bi+bb),
                    'refined operation does not commute with control')
    return len(rows)


def local_trap():
    a, b = Q(153, 128), Q(-135, 128)
    p, c = cycle_payment.affine('1110110')
    require((p*a, p*b+c) == (Q(37179, 16384), Q(-677, 16384)),
            'terminal branch affine identity')
    require((a*15775+b).denominator == 1
            and int(a*15775+b) % 9 == 0
            and int(a*16384) % 9 == 0,
            'entire cylinder terminates at a multiple of nine')
    for n in (15775, 32159, 1339440543):
        z = a*n+b
        require(z.denominator == 1 and z > n
                and cycle_payment.literal(int(z), '1110110')
                == Q(37179*n-677, 16384),
                'literal positive terminal branch')
    return True


def run(checks):
    controls = finite_transport.transport_controls()
    search = finite_transport.finite_affine_search()
    clocks = finite_transport.finite_clock_counterexample()
    checks.check(
        'finite affine controls and genuinely variable output clocks',
        len(controls) == 18
        and [r['variable_clock_edges'] for r in controls if 'variable_clock_edges' in r]
        == [{0: 8, 1: 8, 2: 14}]*3
        and [r['initial_states'] for r in search] == [26244]*4
        and [r['closed_states'] for r in search] == [1, 2, 4, 8]
        and clocks['output_clock'] == 0 and clocks['period'] == 2,
    )
    banks = [inverse_bank.bank(a) for a in (20, 26, 32)]
    checks.check(
        'complete bounded-odd inverse banks retain expensive excursions',
        [r['even_bound'] for r in banks] == [10, 13, 17]
        and [r['visited'] for r in banks] == [527, 1859, 9584]
        and [r['paid_count'] for r in banks] == [2, 3, 3]
        and [r['source'] for r in banks[-1]['paid']]
        == [832000251, 936000283, 1053000319]
        and refined_words() == 3,
    )
    paid = cycle_payment.main()
    checks.check(
        'periodic-constant source formula, original guard, controls and four literal replays',
        paid['repetitions'] == 18 and paid['word_length'] == 70
        and paid['odd_count'] == 45 and paid['modulus'] == 3**38
        and paid['witnesses'][0] == {
            'n': 9584292936889878871455, 'm': 8691226704884678000635,
            'target': 21748927435341113681752, 'peak_price': '51/2'}
        and len(paid['witnesses']) == 4,
    )
    zero = zero_guard_payment.search(44)
    checks.check(
        'complete uniform zero-guard obstruction below exponent thirty-eight',
        zero['complete'] and zero['ending'] == 'finite empty'
        and zero['A'] == 44 and zero['Z'] == 24 and zero['nodes'] == 162915
        and Q(zero['best_price']) == Q(153122387330596864, 150094635296999121)
        and zero['best_offset'] == '-5',
    )
    front = periodic_frontier.frontier()
    alternate = periodic_frontier.alternative_a()
    checks.check(
        'complete periodic-constant frontier and alternate-filter sign obstruction',
        front['frontier_count'] == 97 and front['cycle_rows'] == 9
        and front['optimal_periodic_offset']['root'] == 10
        and front['optimal_periodic_offset']['first_paid']['zero_digits'] == 38
        and alternate['frontier_count'] == 72
        and alternate['minimum_integer'] == 3
        and not alternate['negative_cycle_reachable'],
    )
    prefix = prefix_payment.main()
    first = prefix['all_depth_comparisons'][0]
    guard = prefix['guarded_family']
    checks.check(
        'all inverse depths at a full-depth-three target and a new nonzero guard',
        first['complete'] and first['original'] == 15775
        and first['target'] == 35797 and first['source_cap'] == 15774
        and first['new_states'] == 24995 and first['hits'] == 0
        and first['full_depth']['D'] == 3
        and guard['guard'] == 1541 and guard['modulus'] == 2187
        and guard['witnesses'][0] == [32159, 31995, 72976]
        and local_trap(),
    )
