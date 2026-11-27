"""Exact same-multiset ternary coupling and the surviving global domain."""

from __future__ import annotations

from itertools import permutations

from .repeated_blocks import certificate, single_seed_graph
from .smooth_spread import inspect, inspect_graph
from .transfer_checks import literal, prime_factors, require, states


def support(xs):
    return sorted({p for n in xs for p in prime_factors(n)})


def run():
    blocks = ((1, 2, 2, 1, 2, 2), (2, 1, 2, 1, 2, 2), (1, 2, 2, 2, 1, 2))
    witness = certificate(blocks, (0, 1, 2))
    require(witness['q'] == 2617 and witness['spread_test'])
    require(len({tuple(sorted(w)) for w in blocks}) == 1)
    require(witness['boundary_states'] == [13267, 12913, 13075])
    require(witness['word'] == witness['word'][:9] * 2)
    require(len(set(witness['states'])) == 9)
    witness['primitive_length'] = 9
    witness['law'] = inspect(witness)
    unit = inspect_graph(blocks, 3, 1)
    require(unit['law']['rigid'] and (not unit['cycles']))
    source = (1, 2, 1, 2, 2)
    q = 13 * 2617
    xs = literal(source, q)
    whole = sum(blocks, ())
    ys = literal(whole, q)
    for w in blocks:
        require(sorted(w) == sorted(source + (2,)))
        require(states(w, q)[0].denominator > 1)
    scaled = dict(
        q=q,
        source_word=source,
        source=xs,
        source_support=support(xs),
        target_word=whole,
        target=ys,
        target_support=support(ys),
        new_primes=sorted(set(support(ys)) - set(support(xs))),
        source_mean='8/5',
        target_mean='5/3',
        target_block_roots=[str(states(w, q)[0]) for w in blocks],
        source_rows=[
            dict(x=a, exponent=e, y=b, lhs=3 * a + q, rhs=(1 << e) * b)
            for a, e, b in zip(xs, source, xs[1:] + xs[:1])
        ],
        target_rows=[
            dict(x=a, exponent=e, y=b, lhs=3 * a + q, rhs=(1 << e) * b)
            for a, e, b in zip(ys, whole, ys[1:] + ys[:1])
        ],
    )
    full_support = set(support(xs)) | set(prime_factors(q)) | {2, 3}
    scaled['source_support_with_offset_and_multiplier'] = sorted(full_support)
    scaled['new_primes_over_full_source_support'] = sorted(
        set(support(ys)) - full_support
    )
    require(
        all(
            (
                r['lhs'] == r['rhs']
                for r in scaled['source_rows'] + scaled['target_rows']
            )
        )
    )
    scaled['all_fixed_anchor_seed_cuts'] = single_seed_graph(source, q)
    require(not scaled['all_fixed_anchor_seed_cuts']['cycles'])
    wide_source = (1, 1, 1, 4, 1)
    wide_blocks = tuple(sorted(set(permutations(wide_source + (2,)))))
    wide = {str(offset): inspect_graph(wide_blocks, 3, offset) for offset in (1, 13)}
    require(not wide['1']['law']['rigid'])
    require(not wide['1']['cycles'])
    from fractions import Fraction

    lo, hi = map(Fraction, wide['1']['fixed_interval'])
    require(hi - lo < 2 * wide['1']['X'])
    require(wide['1']['interval_candidates'] <= len(wide_blocks))
    wide_source_states = literal(wide_source, 13)
    result = dict(
        ternary=witness,
        ternary_unit=unit,
        scaled_source=scaled,
        wide_source=wide_source,
        wide_source_offset13=wide_source_states,
        wide_family=wide,
    )
    return result
