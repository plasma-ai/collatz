"""Complete rank enumeration from a certified bound on every possible minimum."""

from __future__ import annotations

from .arithmetic import literal, window_test
from .common import need


def check_rank(r):
    q, word, xs = r['forcing'], tuple(r['source']), r['values']
    K, A = len(word), sum(word)
    bound = r['minimum_bound']
    threshold = r['min_state_required']
    need(literal(word, forcing=q) == xs, 'source rows')
    need(min(xs) >= threshold, 'source threshold')
    need(len(set(xs)) == K, 'source primitive period')
    for t in range(1, K + 1):
        power = 3**t
        a = power.bit_length()
        need(1 << (a - 1) < power < 1 << a, 'minimum target exponent')
        z = bound + 1
        need((3 * z + q) ** t < (1 << a) * z**t, 'uniform minimum bound')
    observed = {}
    for start in range(1, bound + 1, 2):
        x = start
        values = []
        exponents = []
        for period in range(1, K + 1):
            values.append(x)
            n = 3 * x + q
            e = 0
            while n % 2 == 0:
                n //= 2
                e += 1
            exponents.append(e)
            x = n
            if x == start:
                j = values.index(min(values))
                key = tuple(values[j:] + values[:j])
                w = tuple(exponents[j:] + exponents[:j])
                observed[key] = w
                if key != (q,) and min(key) >= threshold:
                    need((period, max(key)) >= (K, max(xs)), 'smaller original rank')
                break
    need(
        tuple(xs) in observed or any(set(key) == set(xs) for key in observed),
        'source omitted from complete census',
    )
    window = window_test(word, forcing=q)
    need(window['nonbaseline'] == 0, 'free-closing window success')
    result = dict(
        forcing=q,
        period=K,
        total=A,
        minimum_bound=bound,
        min_state_required=threshold,
        source_min=min(xs),
        source_max=max(xs),
        complete_cycle_count=len(observed),
        cycle_types=sorted(set((len(v), sum(v)) for v in observed.values())),
        window_candidates=window['tested'],
    )
    if q in (191, 251, 277):
        p = 3 if q == 277 else 2
        t, a = K // p, A // p
        need(K == p * t and A == p * a, 'quotient counts')
        Dt = (1 << a) - 3**t
        need(Dt % q == 0, 'full complementary cancellation')
        result.update(p=p, target_period=t, target_total=a)
    return result
