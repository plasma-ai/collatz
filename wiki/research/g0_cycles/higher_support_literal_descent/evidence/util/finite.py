"""Recompute the retained constructions and failed repairs from exact inputs."""

from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

from .exact import (CONTROLS, affine, binary_word, canonical, carry, compose,
                    compositions, cycle, literal_word, necklaces,
                    orbit_max_numerator, period, phases, require, source_block,
                    source_word, target_block)


def solve(matrix, rhs):
    rows = [[F(x) for x in row] + [F(y)] for row, y in zip(matrix, rhs)]
    size = len(rows)
    for column in range(size):
        pivot = next((r for r in range(column, size) if rows[r][column]), None)
        require(pivot is not None, 'nonsingular tested prefix matrix')
        rows[column], rows[pivot] = rows[pivot], rows[column]
        divisor = rows[column][column]
        rows[column] = [x / divisor for x in rows[column]]
        for r in range(size):
            if r != column:
                multiplier = rows[r][column]
                rows[r] = [x - multiplier * y for x, y in zip(rows[r], rows[column])]
    return [row[-1] for row in rows]


def matrix(word):
    return [[2 ** sum((word + word)[j:j+i]) for j in range(len(word))]
            for i in range(len(word))]


def transport(source, target, gamma, coefficients, multiplier=3, offset=1):
    determinant, _, xs = cycle(source, multiplier, offset)
    dt, _, ys = cycle(target, multiplier, offset)
    require(determinant == dt and len(source) == len(target), 'same transport cell')
    size = len(source)
    for i in range(size + 1):
        weights = [coefficients[j] * F(2 ** sum((source + source)[j:j+i]),
                                      2 ** sum(target[:i])) for j in range(size)]
        mass = 1 + F((multiplier - 2 ** target[i % size]) * gamma, offset)
        require(sum(weights) == mass, 'every transport mass row, including closure')
        require(sum(weights[j] * xs[(j+i) % size] for j in range(size)) + gamma
                == ys[i % size], 'every transported target phase')
    denominator = lcm(*(c.denominator for c in coefficients))
    return determinant, xs, ys, denominator


def transport_checks(fixtures):
    for row in fixtures['transports']:
        source, target = tuple(row['source']), tuple(row['target'])
        coefficients = tuple(map(F, row['coefficients']))
        d, xs, ys, denominator = transport(source, target, row['gamma'], coefficients)
        require(gcd(d, denominator) == 1, 'coefficient denominator prime to determinant')
        require(sum(c != 0 for c in coefficients) >= 4, 'at least four actual source phases')
        require((xs[0].denominator, ys[0].denominator, period(target))
                == (row['source_q'], row['target_q'], row['target_period']),
                'fixed conductor and primitive-period witness')
        require((period(target), max(ys)) < (period(source), max(xs)), 'original primitive rank decreases')
        # Scaling by q makes an ordinary offset-q source; use gamma*q too.
        q = row['source_q']
        _, ordinary, image, _ = transport(source, target, row['gamma'] * q,
                                          coefficients, offset=q)
        require(all(x.denominator == 1 for x in ordinary + image),
                'literal ordinary offset control for each transport')
    blocked = (1, 1, 1, 1, 2, 3, 1, 3)
    target = (1, 2, 1, 2, 2, 1, 2, 2)
    base = [2 ** sum(target[:i]) for i in range(len(target))]
    uncorrected = solve(matrix(blocked), base)
    require(lcm(*(c.denominator for c in uncorrected)) == 96761,
            'uncorrected coefficient denominator retains factor seven')
    require(gcd(96761, 1631) == 7, 'extra obstruction really removed by correction')


def transport_controls():
    for name, source, multiplier, offset in CONTROLS:
        d, _, xs = cycle(source, multiplier, offset)
        prefix_matrix = matrix(source)
        for gamma in (0, offset):
            accepted = []
            for target, target_period in necklaces(len(source), sum(source)):
                _, _, ys = cycle(target, multiplier, offset)
                if min(ys) <= 0 or (target_period, max(ys)) >= (period(source), max(xs)):
                    continue
                rhs = [2 ** sum(target[:i]) *
                       (1 + F((multiplier - 2 ** target[i]) * gamma, offset))
                       for i in range(len(target))]
                coefficients = solve(prefix_matrix, rhs)
                _, _, _, denominator = transport(source, target, gamma, coefficients,
                                                  multiplier, offset)
                if gcd(abs(d), denominator) == 1:
                    accepted.append(max(ys))
            require(accepted == ([F(43)] if name == 'five13' else []),
                    f'full-row ordinary control {name}, gamma={gamma}')


def block_checks():
    h = F(71, 32), F(-177, 32)
    h0 = F(7, 9), F(2, 9)
    for run in range(1, 102):
        source = source_block(run)
        inverse = binary_word((run,))
        require(compose(affine(source), h0) == compose(h0, affine(inverse)),
                'forward dictionary identity')
        if run == 1:
            continue
        target = target_block(run)
        require((len(source), sum(source)) == (len(target), sum(target)),
                'subclass dictionary preserves totals')
        require(compose(affine(target), h) == compose(h, affine(source)),
                'subclass affine identity')
        a = F(9, 4) * F(9, 8) ** (run - 1)
        source_peak = a, a * F(11, 3) - 7
        target_peak = compose((F(71, 72), F(-547, 72)), source_peak)
        require(source_peak in phases(source) and target_peak in phases(target, h),
                'claimed source and target peaks are attained')
        for word, initial, peak in ((source, (F(1), F(0)), source_peak),
                                    (target, h, target_peak)):
            require(all(c <= peak[0] and 3*c + d <= 3*peak[0] + peak[1]
                        for c, d in phases(word, initial)), 'exact peak envelope for x >= 3')
    source = source_word((2, 2, 3))
    target = sum((target_block(r) for r in (2, 2, 3)), ())
    _, _, xs = cycle(source)
    _, _, ys = cycle(target)
    require((len(source), sum(source), xs[0].denominator, ys[0].denominator)
            == (17, 27, 5077565, 71515), 'coprime subclass witness')
    require(max(ys) == (71*max(xs)-547)/72, 'coprime witness exact maximum')
    for initial_count in range(13):
        for run in range(2, 16):
            for resets in range(5):
                source = source_block(1) * initial_count + source_block(run) + (2,) * resets
                _, _, xs = cycle(source)
                image = literal_word(h[0]*xs[0]+h[1], len(source), sum(source))
                require((image is not None) == (initial_count == resets == 0),
                        'direct H extension fails on V1 or E insertion')


def failed_repairs():
    # The modular translation identity cannot be extended outside R_D.
    word = (1, 1, 3)
    a, b = affine(word)
    require((a-1)*F(1, 5)+b == F(9, 16), 'rational counterexample to unrestricted modular translation')
    require(F(9, 16) - F(carry(word), 32) == F(-1, 32), 'missing divisibility by five')
    require(sorted(carry(w) for w in compositions(3, 5)) == [19, 23, 29, 31, 37, 49],
            'carry image misses interior odd multiples of five')
    singleton_examples = (
        ((1, 2, 3, 2), 25), ((1, 1, 2, 2, 1, 1, 3, 3), 11),
        ((1, 1, 3, 1, 2, 1, 3, 3), 73), ((1, 1, 2, 2, 1, 2, 1, 3, 4), 29),
    )
    for witness, expected_q in singleton_examples:
        d, _, xs = cycle(witness)
        q = xs[0].denominator
        require(q == expected_q, 'displayed singleton conductor')
        same = [w for w, p in necklaces(len(witness), sum(witness))
                if p == len(witness) and d // gcd(d, carry(w)) == q]
        require(same == [canonical(witness)], 'singleton primitive conductor fiber')
    # Seven positive blocks, more than the residue modulus, still fail.
    blocks = (1, 3, 1), (2, 2, 1), (1, 2, 2)
    source = blocks[0]*5 + blocks[1] + blocks[2]
    d, rho, xs = cycle(source)
    q = xs[0].denominator
    require((d, rho, q) == (23899385165, 145022071415, 4779877033),
            'zero-sum source constants')
    _, _, ordinary = cycle(source, offset=q)
    require(period(source) == 21 and all(x > 0 and x.denominator == 1 for x in ordinary),
            'primitive ordinary zero-sum source')
    require((min(ordinary), max(ordinary)) == (17808694607, 47845721033),
            'displayed zero-sum source extrema')
    residues = [carry(w)*pow(32, -1, 5) % 5 for w in blocks]
    require(residues == [3, 1, 4], 'block translations modulo five')
    tested = zeros = 0
    zero_necklaces = set()
    for length in range(1, 7):
        for labels in product(range(3), repeat=length):
            if labels.count(0) > 5 or labels.count(1) > 1 or labels.count(2) > 1:
                continue
            target = sum((blocks[i] for i in labels), ())
            dt, rt, ys = cycle(target, offset=q)
            require(gcd(d, dt) == 5 and gcd(q, dt) == 1,
                    'proper target determinant has only the first common factor')
            require(ys[0].denominator > 1, 'no proper ordered selection is ordinary')
            tested += 1
            if sum(residues[i] for i in labels) % 5 == 0:
                zeros += 1
                zero_necklaces.add(canonical(target))
                require(rt % 5 == 0, 'residue zero sum is genuine')
    require((tested, zeros, len(zero_necklaces)) == (117, 10, 4),
            'exhaustive proper-selection scope')
    require(cycle(blocks[1]+blocks[2], offset=q)[2][0].denominator == 59,
            'two-block zero sum misses conductor 59')
    # Full same-cell enumeration: fixed slope 71/32 has no dyadic translation.
    source = source_word((1, 2))
    _, _, xs = cycle(source)
    allowed = []
    for target, _ in necklaces(8, 13):
        _, _, ys = cycle(target)
        if xs[0].denominator % ys[0].denominator == 0 and max(ys) < max(xs):
            allowed.append(target)
            require(all((y-F(71, 32)*xs[0]).denominator == 7456 for y in ys),
                    'every smaller target rooting needs an odd translation denominator')
    require(allowed == [(1, 2, 1, 2, 1, 2, 2, 2)], 'complete smaller mixed-source target cell')
    # Large-entry repair of three surviving common maps fails at an expanding block.
    seed = source_block(1)+source_block(2)
    expanding = source_block(1)+source_block(4)
    source = seed + expanding*16
    _, _, xs = cycle(source)
    require((len(source), sum(source), period(source)) == (200, 317, 200),
            'large-entry counterexample has coprime primitive totals')
    require(min(xs) > 6307 and 24882 < max(xs) < 24883, 'large-entry source bounds')
    maps = ((F(825, 1024), F(5569, 1024)), (F(275, 256), F(1771, 256)),
            (F(2475, 2048), F(17731, 2048)))
    for a, b in maps:
        target = literal_word(a*xs[0]+b, len(source), sum(source))
        require(target is not None and period(target) == 200, 'large-entry target is literal and primitive')
        _, _, ys = cycle(target)
        require(63396 < max(ys) < 63397 and max(ys) > max(xs), 'large-entry rank failure')
        for run in (2, 3, 4, 5):
            word = source_block(1)+source_block(run)
            _, _, zs = cycle(word)
            require((literal_word(a*zs[0]+b, len(word), sum(word)) is not None) == (run < 5),
                    'three common maps break at A5')


def binary_checks(fixtures):
    for length in range(1, 6):
        for total in range(length, 2*length+1):
            require({w for w, _ in necklaces(length, total)}
                    == {canonical(w) for w in compositions(length, total)},
                    'necklace generator agrees with independent small composition enumeration')
    grouped_numerators = (575582399, 521537933287, 8564274349855)
    for index, row in enumerate(fixtures['binary_witnesses']):
        source = source_word(tuple(row['source_runs']))
        target = binary_word(tuple(row['target_runs']))
        require(list(source) == row['source_word'] and list(target) == row['target_word'],
                'hard witness expansion from run data')
        d, rs, xs = cycle(source)
        dt, rt, ys = cycle(target)
        require((len(source), sum(source), d) == (row['K'], row['A'], row['D']) and dt == d,
                'hard witness totals and determinant')
        require((gcd(d, rs), gcd(d, rt), period(target))
                == (row['source_G'], row['target_G'], row['target_period']),
                'hard witness full divisibility and direct primitive period')
        require((max(xs), max(ys)) == (F(row['source_max']), F(row['target_max'])),
                'hard witness exact maxima')
        require(rt % gcd(d, rs) == 0 and (period(target), max(ys)) < (period(source), max(xs)),
                'hard witness conductor-compatible rank descent')
        grouped = (1, 2)*sum(row['source_runs']) + (2,)*len(row['source_runs'])
        if index < 3:
            require(orbit_max_numerator(grouped, d) == grouped_numerators[index],
                    'displayed grouped-target maximum numerator')
        require(orbit_max_numerator(grouped, d) > orbit_max_numerator(source, d),
                'grouped-reset repair raises the maximum')
    source = source_word((1, 1, 1, 1, 1, 7))
    d, rho, _ = cycle(source)
    require((gcd(d, rho), gcd(d, carry(binary_word((1, 1, 1, 1, 1, 7)))),
             gcd(d, carry((1, 2)*12+(2,)*6))) == (49, 7, 91),
            'grouped resets also lose the second factor seven')


def other_controls():
    for name, source, multiplier, offset in CONTROLS:
        _, _, xs = cycle(source, multiplier, offset)
        successes = []
        for x in xs:
            y = (71*x-177*offset)/32
            target = literal_word(y, len(source), sum(source), multiplier, offset)
            if target is not None:
                _, _, ys = cycle(target, multiplier, offset)
                require(set(ys) == set(xs), 'H control closes only on the same orbit')
                successes.append((x, y))
        require(bool(successes) == (name in ('minus17', 'negative17')),
                f'H tested at every phase of {name}')
        if name == 'minus17':
            require((F(25), F(61)) in successes, 'fixed H ordinary control witness')
        total, count = 2*len(source)-sum(source), 2*sum(source)-3*len(source)
        candidates = []
        if total >= 0 and count > 0:
            candidates = [binary_word(tuple(x-1 for x in runs))
                          for runs, _ in necklaces(count, total+count)]
        elif total > 0 and count == 0:
            candidates = [(1, 2)*total]
        accepted = []
        for target in candidates:
            _, _, ys = cycle(target, multiplier, offset)
            if min(ys) > 0 and all(y.denominator == 1 for y in ys):
                accepted.append((period(target), max(ys)))
        require(accepted == ([(2, F(7))] if name == 'minus5' else []),
                f'binary selector ordinary control {name}')
    retained = (1,)*12+(2, 3, 7)
    _, _, xs = cycle(retained)
    for x in xs:
        y = (71*x-177)/32
        require(y.denominator % 186793 == 0
                and literal_word(y, 15, 24) is None,
                'H retains conductor prime and fails closure on the retained source')
    source = (1, 2, 1, 2, 1, 3)
    maxima = []
    for target, _ in necklaces(6, 10):
        _, _, ys = cycle(target, offset=59)
        if all(y.denominator == 1 for y in ys):
            maxima.append(max(ys))
    require(sorted(maxima) == list(map(F, (559, 571, 751, 775, 967, 1399))),
            'offset-59 source is the least maximum in its full ordinary cell')


def run(fixtures):
    transport_checks(fixtures)
    transport_controls()
    block_checks()
    failed_repairs()
    binary_checks(fixtures)
    other_controls()
    print('Exact transport witnesses, block identities, failed repairs and controls passed.', flush=True)
