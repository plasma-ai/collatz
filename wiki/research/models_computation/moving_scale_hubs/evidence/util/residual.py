"""Exact finite-box signed residuals and their dyadic shell envelopes.

Cycles are detected, exits are immediate at the boundary, and every original
source contributes once. No horizon or probabilistic model is used.
"""

from collections import defaultdict
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(n, q=3, c=1):
    return n // 2 if n % 2 == 0 else (q * n + c) // 2


def exits(sources, ceiling, q=3, c=1):
    """Return actual exit labels (zero for an internal cycle)."""
    labels = {}
    for start in sources:
        if start in labels:
            continue
        path, seen, v = [], set(), start
        while v < ceiling and v not in labels and v not in seen:
            path.append(v)
            seen.add(v)
            v = step(v, q, c)
        end = v if v >= ceiling else labels.get(v, 0)
        for v in path:
            labels[v] = end
        labels[start] = end  # Includes a source already at or above the ceiling.
    return labels


def dense_exits(ceiling, q=3, c=1):
    """Linear-space complete functional graph; -2 marks this path only."""
    labels = [-1] * ceiling
    labels[0] = 0
    for n in range(1, ceiling):
        if labels[n] >= 0:
            continue
        path, v = [], n
        while v < ceiling and labels[v] == -1:
            labels[v] = -2
            path.append(v)
            v = step(v, q, c)
        end = v if v >= ceiling else max(0, labels[v])
        for v in path:
            labels[v] = end
    return labels


def charges(x, ceiling, q=3, c=1):
    """Integer charges: q-1 on the middle interval, -1 elsewhere."""
    a, b = x // 2, (q * x + 1) // 2
    labels = exits(range(1, b + 1), ceiling, q, c)
    result = defaultdict(int)
    for n in range(1, b + 1):
        if labels[n]:
            result[labels[n]] += q - 1 if a < n <= x else -1
    return {z: value for z, value in result.items() if value}


def positive(profile):
    return sum(max(value, 0) for value in profile.values())


def source_maximum(n, c=1):
    """Complete repeat check, used only on explicitly declared finite panels."""
    seen, maximum = set(), n
    while n not in seen:
        seen.add(n)
        maximum = max(maximum, n)
        n = step(n, c=c)
    return maximum


def minimum_ceiling(x, known_zero, c=1):
    """Finite bisection within a supplied, independently checked zero bracket."""
    lo, hi = (3 * x + 1) // 2, known_zero
    require(hi > lo and positive(charges(x, hi, c=c)) == 0, 'invalid zero bracket')
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if positive(charges(x, mid, c=c)):
            lo = mid
        else:
            hi = mid
    return hi


def psi(y, x):
    return min(Fraction(1), Fraction(5 * y, 4 * (x + 1)))


def barrier_checks():
    count = 0
    for y in (1 << k for k in range(1, 12)):
        for x in range(2, 4 * y + 1):
            a, b, g = x // 2, (3 * x + 1) // 2, x * (x + 1)
            defect = (
                psi(y, x)
                - (a * (a + 1) * psi(y, a) + Fraction(b * (b + 1), 3) * psi(y, b)) / g
            )
            require(defect >= 0, f'superharmonicity at {y},{x}')
            if y <= x < 2 * y:
                require(defect >= Fraction(1, 24), f'shell defect at {y},{x}')
            count += 1
    return count


def panel(height, start_scale, c=1):
    """All signed vectors below height from one graph and incremental histograms."""
    labels = dense_exits(height, c=c)
    last = (3 * (height - 1) + 1) // 2
    labels.extend(range(height, last + 1))
    grouped, pos, total = {}, 0, 0

    def change(n, coefficient):
        nonlocal pos, total
        z = labels[n]
        if not z:
            return
        old = grouped.get(z, 0)
        new = old + coefficient
        pos += max(new, 0) - max(old, 0)
        total += coefficient
        if new:
            grouped[z] = new
        else:
            grouped.pop(z, None)

    previous_a = previous_b = 0
    shells = defaultdict(lambda: {'positive': (0, 1), 'actual': (0, 1)})
    first = None
    for x in range(1, height):
        a, b = x // 2, (3 * x + 1) // 2
        change(x, 3)
        for n in range(previous_a + 1, a + 1):
            change(n, -3)
        for n in range(previous_b + 1, b + 1):
            change(n, -1)
        previous_a, previous_b = a, b
        if x < 2:
            continue
        denominator = 3 * x * (x + 1)
        y = 1 << (x.bit_length() - 1)
        if pos and first is None:
            first = x
        for key, numerator in [('positive', pos), ('actual', max(total, 0))]:
            old = shells[y][key]
            if numerator * old[1] > old[0] * denominator:
                shells[y][key] = (numerator, denominator)
        if height <= 32768 and x in (3, 8, 27, 86, 127, 288):
            require(
                positive(charges(x, height, c=c)) == pos, 'histogram/direct mismatch'
            )
    weights = {}
    for key in ('positive', 'actual'):
        weights[key] = start_scale * sum(
            (
                min(Fraction(1), Fraction(y, start_scale)) * Fraction(*row[key])
                for y, row in shells.items()
            ),
            Fraction(0),
        )
    return {
        'weights': weights,
        'shells': dict(shells),
        'first_positive': first,
        'climbers': sum(bool(z) for z in labels[1:start_scale]),
    }


def overlap(x, old_height, new_height, q=3, c=1):
    old = charges(x, old_height, q, c)
    new = charges(x, new_height, q, c)
    labels = exits(old, new_height, q, c)
    p, n = defaultdict(int), defaultdict(int)
    for z, value in old.items():
        end = labels[z]
        p[end] += max(value, 0)
        n[end] += max(-value, 0)
    regrouped = {z: p[z] - n[z] for z in p if z and p[z] != n[z]}
    require(regrouped == new, 'complete regrouping mismatch')
    killed = p[0]
    matched = sum(min(p[z], n[z]) for z in p if z)
    require(positive(old) - positive(new) == killed + matched, 'credit mismatch')
    return positive(old), positive(new), killed, matched


def collapse(x, q=3):
    a, b = x // 2, (q * x + 1) // 2
    direct = defaultdict(int)
    for n in range(1, b + 1):
        u = n
        while u % 2 == 0:
            u //= 2
        direct[u] += q - 1 if a < n <= x else -1
    result = {}
    for u in range(1, b + 1, 2):
        value = q * (u <= x) - (b // u).bit_length()
        require(direct[u] == value, 'halving profile mismatch')
        if value:
            result[u] = value
    return result


def push(profile, q=3, c=1):
    result = defaultdict(int)
    peak = 0
    for u, value in profile.items():
        v = q * u + c
        peak = max(peak, v // 2)
        while v % 2 == 0:
            v //= 2
        result[v] += value
    return {u: value for u, value in result.items() if value}, peak


def spine(k):
    """Complete target-fibre scan; cache only sources in the finite vector."""
    x, height = (1 << k) - 1, 3**k - 1
    b = (3 * x + 1) // 2
    # 0 unknown, 1 another exit or cycle, 2 first exit exactly height.
    labels = bytearray(b + 1)
    for start in range(1, b + 1):
        if labels[start]:
            continue
        path, seen, v = [], set(), start
        while True:
            if v >= height:
                end = 2 if v == height else 1
                break
            if v <= b and labels[v]:
                end = labels[v]
                break
            if v in seen:
                end = 1
                break
            seen.add(v)
            path.append(v)
            v = step(v)
        for u in path:
            if u <= b:
                labels[u] = end
    members = [n for n in range(1, b + 1) if labels[n] == 2]
    pos = sum(x // 2 < n <= x for n in members)
    return members, pos, len(members) - pos
