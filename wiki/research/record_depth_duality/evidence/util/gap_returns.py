"""Exact small first tests of critical G return loops and phase intersections."""
from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from .gap_cocycle import back, fibre, gap, trace
from .guarded_cf import factors
from .native import require


def cycle_bound(word):
    """Every positive fixed point is <= the absolute signed pole bound."""
    k, s = (len(word), sum(word))
    prefix = 0
    numerator = 0
    for i, e in enumerate(word, 1):
        prefix += e
        if e == 2:
            numerator += 3 ** (i - 1) * 2 ** (s - prefix)
    return numerator // abs(3**k - 2**s)


def fixed_points(word):
    cap = cycle_bound(word)
    candidates = [(d, d) for d in range(1, cap + 1)]
    for e in word:
        out = []
        for d0, d in candidates:
            nd = gap(d, e)
            if nd is not None:
                out.append((d0, nd))
        candidates = out
        if not candidates:
            break
    sign = 1 if 2 ** sum(word) > 3 ** len(word) else -1
    wrong_way = [(d0, d) for d0, d in candidates if sign * (d - d0) < 0]
    return (cap, [d0 for d0, d in candidates if d0 == d], wrong_way)


def primitive_period(w):
    for j in range(1, len(w) + 1):
        if len(w) % j == 0 and w == w[:j] * (len(w) // j):
            return j
    raise AssertionError


def run():
    rows, examples, wrong_way_examples = ([], [], [])
    total_starts = 0
    for k in range(1, 65):
        count = 0
        bound = 0
        for lo, hi, w in factors(3, k):
            cap, fixed, wrong_way = fixed_points(w)
            total_starts += cap
            bound = max(bound, cap)
            count += len(fixed)
            for d, end in wrong_way:
                if len(wrong_way_examples) < 20:
                    wrong_way_examples.append(
                        {'length': k, 'word': w, 'start': d, 'end': end}
                    )
            for d in fixed:
                states, ok = trace(d, w)
                require(ok and states[-1] == d, 'ok and states[-1] == d')
                examples.append(
                    {
                        'length': k,
                        'word': w,
                        'start': d,
                        'states': states,
                        'primitive_period': primitive_period(w),
                        'phase': [str(lo), str(hi)],
                    }
                )
        rows.append(
            {
                'length': k,
                'fixed_point_count': count,
                'largest_complete_input_bound': bound,
            }
        )
    pole_words_checked = 0
    for k in range(1, 11):
        for _, _, w in factors(3, k):
            denominator = 3**k - 2 ** sum(w)
            prefix, coefficients = (0, [])
            for i, e in enumerate(w, 1):
                prefix += e
                if e == 2:
                    coefficients.append(3 ** (i - 1) * 2 ** (sum(w) - prefix))
            native = set()
            for signs in product((-1, 0, 1), repeat=len(coefficients)):
                z = F(sum((c * s for c, s in zip(coefficients, signs))), denominator)
                if z > 0 and z.denominator == 1:
                    states, ok = trace(z.numerator, w)
                    if ok and states[-1] == z.numerator:
                        native.add(z.numerator)
            cap, fixed, _ = fixed_points(w)
            require(native == set(fixed), 'native == set(fixed)')
            require(all((d <= cap for d in native)), 'all((d <= cap for d in native))')
            pole_words_checked += 1
    intersections = []
    for k in range(1, 9):
        fs = [w for _, _, w in factors(3, k)]
        common = [d for d in range(3**k) if all((trace(d, w)[1] for w in fs))]
        require(common == [0], 'common == [0]')
        smax = max(map(sum, fs))
        modulus = 2**smax
        inverse_common = []
        for d in range(modulus):
            accepted = True
            for w in fs:
                z = d
                for e in reversed(w):
                    z = back(z, e)
                    if z is None:
                        accepted = False
                        break
                if not accepted:
                    break
            if accepted:
                inverse_common.append(d)
        intersections.append(
            {
                'length': k,
                'forward_modulus': 3**k,
                'forward_common': common,
                'inverse_modulus': modulus,
                'inverse_common': inverse_common,
            }
        )
    cells = []
    for lo, hi, w in factors(3, 2):
        states = fibre(3, w, 1)
        cells.append({'word': w, 'states': states, 'phase': [str(lo), str(hi)]})
    require(
        sorted((row['states'] for row in cells)) == [[1], [2], [3]],
        "sorted((row['states'] for row in cells)) == [[1], [2], [3]]",
    )
    require(
        (2, 2, 2) not in {w for _, _, w in factors(3, 3)},
        '(2, 2, 2) not in {w for _, _, w in factors(3, 3)}',
    )
    require(
        all(
            (
                w not in {v for _, _, v in factors(3, 8)}
                for w in ((1, 2) * 4, (2, 1) * 4)
            )
        ),
        'all((w not in {v for _, _, v in factors(3, 8)} for w in ((1, 2) * 4, (2, 1) * 4)))',
    )
    rational_states = [F(21, 5)]
    for e in (1, 2, 2):
        d = rational_states[-1]
        residue = d.numerator * pow(d.denominator, -1, 3) % 3
        if e == 1:
            require(residue == 0, 'residue == 0')
            z = 2 * d / 3
        else:
            delta = (0, -1, 1)[residue]
            z = (4 * d + delta) / 3
        rational_states.append(z)
    require(
        rational_states == [F(21, 5), F(14, 5), F(17, 5), F(21, 5)],
        'rational_states == [F(21, 5), F(14, 5), F(17, 5), F(21, 5)]',
    )
    require(
        (1, 2, 2) in {w for _, _, w in factors(3, 3)},
        '(1, 2, 2) in {w for _, _, w in factors(3, 3)}',
    )
    report = {
        'return_rows': rows,
        'return_witnesses': examples,
        'wrong_way_examples': wrong_way_examples,
        'candidate_inputs_examined': total_starts,
        'independent_pole_words_checked': pole_words_checked,
        'positive_rational_cycle': {
            'word': [1, 2, 2],
            'states': list(map(str, rational_states)),
            'scope': 'native rational residue extension, not real floor',
        },
        'common_phase_intersections': intersections,
        'uniform_rank_counterexample': cells,
    }
    expected = (
        {((2,), 1), ((2, 2), 1)}
        | {((1, 2) * j, 3) for j in range(1, 4)}
        | {((2, 1) * j, 2) for j in range(1, 4)}
    )
    require(
        {(tuple(r['word']), r['start']) for r in examples} == expected,
        'complete return list through length 64',
    )
    require(total_starts == 366091, 'complete return input count')
    require(
        max((r['largest_complete_input_bound'] for r in rows)) == 6062,
        'largest finite return bound',
    )
    require(
        all((r['inverse_common'] == [0] for r in intersections)),
        'binary common-domain lattice',
    )
    require(
        trace(3, (1, 2, 1, 2, 1, 2, 2)) == ([3, 2, 3, 2, 3, 2, 3, 4], True),
        'native displacement opposite pure drift',
    )
    large_fibres = [fibre(4096, w, 5) for _, _, w in factors(3, 10)]
    require(
        min(map(len, large_fibres)) >= 13,
        'nonempty phase fibres without a common state',
    )
    return report
