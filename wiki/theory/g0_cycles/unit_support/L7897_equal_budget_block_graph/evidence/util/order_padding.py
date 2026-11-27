"""First tests of order-based padding, with complete stated q=47 coverage.

The finite control classification follows from a proved minimum bound;
it is not an extrapolation of a word census. No target-unit cycle is assumed.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from math import comb, gcd

from .transfer_checks import canonical, data, literal, orbit, require, states


def distributions(total, slots):
    if slots == 1:
        yield (total,)
        return
    for b in range(total + 1):
        for rest in distributions(total - b, slots - 1):
            yield ((b,) + rest)


def q47_classification():
    require((3 * 129 + 47) ** 4 >= 128 * 129**4)
    require((3 * 130 + 47) ** 4 < 128 * 130**4)
    records = []
    cycles = {}
    for start in range(1, 130, 2):
        path, word, j = orbit(start, 47)
        require(literal(tuple(word[j:]), 47) == path[j:])
        records.append(dict(start=start, path=path, word=word, loop_start=j))
        w = canonical(tuple(word[j:]))
        cycles[w] = literal(w, 47)
    summary, matches = ([], [])
    for w, xs in sorted(cycles.items()):
        mean = Fraction(sum(w), len(w))
        counts = Counter(w)
        if mean > Fraction(7, 4):
            is_multiset_target = (
                set(counts) <= {1, 2, 4}
                and counts[4] > 0
                and (counts[1] == 3 * counts[4])
                and (counts[2] > 0)
            )
            if is_multiset_target:
                matches.append(w)
        summary.append(dict(word=w, states=xs, mean=str(mean), counts=dict(counts)))
    require(not matches)
    candidates = [
        (Fraction(sum(w), len(w)), w)
        for w in cycles
        if Fraction(7, 4) <= Fraction(sum(w), len(w)) < 2
    ]
    return dict(
        minimum_bound=129,
        paths=records,
        cycles=summary,
        maximal_mean_below_two=str(max(candidates)[0]),
        maximal_word_below_two=max(candidates)[1],
        all_repetition_padding_matches=matches,
    )


def distributed_order_first_test():
    w = (1, 1, 1, 4)
    q, b = (47, 23)
    total, integral = (0, [])
    old_factor, residual_examples = (0, [])
    for bs in distributions(b, len(w)):
        padded = sum(((a,) + (2,) * bi for a, bi in zip(w, bs)), ())
        c, d = data(padded)
        require(d % 47 == 0)
        if q * c % 47 == 0:
            old_factor += 1
        if q * c % d == 0:
            integral.append(dict(padding=bs, states=literal(padded, q)))
        if len(residual_examples) < 3:
            residual_examples.append(
                dict(padding=bs, D=d, C=c, reduced_denominator=d // gcd(d, q * c))
            )
        total += 1
    require(total == comb(b + len(w) - 1, len(w) - 1))
    require(not integral)
    return dict(
        word=w,
        q=q,
        B=b,
        patterns=total,
        old47_cancelled=old_factor,
        integral=integral,
        residual_examples=residual_examples,
    )


def block_identity_checks():
    controls = [
        (3, 1, (2,)),
        (3, 47, (1, 1, 1, 4)),
        (3, 59, (1, 2, 2, 2, 2, 1)),
        (3, 115, (3,)),
    ]
    records = []
    for m, q, w in controls:
        n = literal(w, q)[0]
        x = 1 << sum(w)
        for t in (1, 2, 5):
            for b in (1, 2, 4, 23):
                padded = w * t + (2,) * b
                c, d = data(padded)
                rr = 4**b - 3**b
                require(
                    Fraction(n) - states(padded, q)[0]
                    == Fraction(x**t * rr * (n - q), d)
                )
                require((q * c % d == 0) == (rr * (n - q) % d == 0))
                if n > q and n - q < x:
                    require(q * c % d != 0)
                records.append(
                    dict(
                        q=q,
                        word=w,
                        t=t,
                        B=b,
                        D=d,
                        rhs=rr * (n - q),
                        integral=q * c % d == 0,
                    )
                )
    return records


def run():
    results = dict(
        q47_complete=q47_classification(),
        distributed_order=distributed_order_first_test(),
        block_identities=block_identity_checks(),
    )
    return results
