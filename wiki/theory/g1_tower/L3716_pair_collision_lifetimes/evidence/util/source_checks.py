"""Exact pair lifetimes and full source-forcing norms; author evidence."""

from collections import Counter, defaultdict

from tools import Checker

checker = Checker(quiet=True)


def require(condition, description):
    if not checker.check(description, bool(condition)):
        raise ValueError(description)


def orbit(n, count, a=3, c=1):
    xs = []
    for _ in range(count):
        xs.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return xs


def norm(p):
    return sum(value * value for value in p.values())


def T(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def flux(xs, a=3, c=1):
    b = a - 2
    odd, even = (Counter(), Counter())
    timed = Counter()
    for t, (x, y) in enumerate(zip(xs, xs[1:])):
        d = y - x
        if x % 2:
            require(2 * d == b * x + c and d >= 0, '2 * d == b * x + c and d >= 0')
            odd[d] += 1
            timed[t, 2 * d] += 1
            timed[t, a * d] -= 1
        else:
            require(d == -x // 2, 'd == -x // 2')
            even[-d] += 1
            timed[t, -2 * b * d + c] += 1
            timed[t, -b * d + c] -= 1
    timed = {k: v for k, v in timed.items() if v}
    expected = Counter()
    for t, (x, y) in enumerate(zip(xs, xs[1:])):
        expected[t, b * x + c] += 1
        expected[t, b * y + c] -= 1
    require(
        timed == {k: v for k, v in expected.items() if v},
        'timed == {k: v for k, v in expected.items() if v}',
    )
    space = Counter()
    for (t, d), v in timed.items():
        space[d] += v
    rhs = Counter()
    rhs[b * xs[0] + c] += 1
    rhs[b * xs[-1] + c] -= 1
    require(
        {d: v for d, v in space.items() if v} == {d: v for d, v in rhs.items() if v},
        '{d: v for d, v in space.items() if v} == {d: v for d, v in rhs.items() if v}',
    )
    expected_norm = 2 * sum((x != y for x, y in zip(xs, xs[1:])))
    require(norm(timed) == expected_norm, 'norm(timed) == expected_norm')
    if len(set(xs)) == len(xs):
        ds = [y - x for x, y in zip(xs, xs[1:])]
        require(len(set(ds)) == len(ds), 'len(set(ds)) == len(ds)')
        for x, d in zip(xs, ds):
            require(
                (2 * d - c) // b == x if d > 0 else -2 * d == x,
                '(2 * d - c) // b == x if d > 0 else -2 * d == x',
            )
    return dict(
        transitions=len(xs) - 1,
        untimed_norm=sum((v * v for v in space.values())),
        timed_norm=norm(timed),
        odd_count=sum(odd.values()),
        even_count=sum(even.values()),
        endpoint=xs[-1],
    )


def collision_persistence(a, c):
    cases = 0
    for d in range(-40, 41):
        if not d:
            continue
        pairs = [(x + d, x) for x in range(1, 81) if 1 <= x + d <= 80]
        for j, (y, x) in enumerate(pairs):
            for v, z in pairs[:j]:
                same_next = T(y, a, c) - T(x, a, c) == T(v, a, c) - T(z, a, c)
                homogeneous = len({y % 2, x % 2, v % 2, z % 2}) == 1
                require(same_next == homogeneous, 'same_next == homogeneous')
                cases += 1
    return cases


def v2(x):
    x = abs(x)
    require(x, 'x')
    return (x & -x).bit_length() - 1


def collision_lifetimes(n, a=3, c=1, maximum=100):
    extended = orbit(n, 2 * maximum + 2, a, c)
    end = 0
    seen = set()
    while end < maximum and extended[end] not in seen:
        seen.add(extended[end])
        end += 1
    counts = Counter()
    examples = {}
    for p in range(1, end):
        groups = defaultdict(list)
        for i in range(end - p):
            groups[extended[i + p] - extended[i]].append(i)
        for d, inds in groups.items():
            require(d, 'd')
            for k, j in enumerate(inds):
                for i in inds[:k]:
                    delta = extended[j] - extended[i]
                    r = min(v2(d), v2(delta))
                    require(r < p, 'r < p')
                    for shift in range(r + 1):
                        require(
                            extended[i + p + shift] - extended[i + shift]
                            == extended[j + p + shift] - extended[j + shift],
                            'extended[i + p + shift] - extended[i + shift] == extended[j + p + shift] - extended[j + shift]',
                        )
                    require(
                        extended[i + p + r + 1] - extended[i + r + 1]
                        != extended[j + p + r + 1] - extended[j + r + 1],
                        'extended[i + p + r + 1] - extended[i + r + 1] != extended[j + p + r + 1] - extended[j + r + 1]',
                    )
                    counts[r] += 1
                    examples.setdefault(
                        r,
                        dict(
                            lag=p, starts=[i, j], difference=d, start_separation=delta
                        ),
                    )
    return dict(
        distinct_length=end,
        unordered_collisions=sum(counts.values()),
        remaining_lifetimes=dict(counts),
        examples=examples,
    )


def run():
    count = 0
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        for n in range(1, 161):
            xs = orbit(n, 65, a, c)
            for length in [2, 5, 17, 33, 65]:
                flux(xs[:length], a, c)
                count += 1
    xs = orbit(27, 60)
    p, i, j = (2, 2, 56)
    require((xs[i + p], xs[i]) == (47, 62), '(xs[i + p], xs[i]) == (47, 62)')
    require((xs[j + p], xs[j]) == (46, 61), '(xs[j + p], xs[j]) == (46, 61)')
    require(
        xs[i + p] - xs[i] == xs[j + p] - xs[j] == -15,
        'xs[i + p] - xs[i] == xs[j + p] - xs[j] == -15',
    )
    require(
        (xs[i + p + 1] - xs[i + 1], xs[j + p + 1] - xs[j + 1]) == (40, -69),
        '(xs[i + p + 1] - xs[i + 1], xs[j + p + 1] - xs[j + 1]) == (40, -69)',
    )
    result = dict(
        prefix_checks=count,
        flux_27_cut60=flux(xs),
        signed_closed_cycle=flux(orbit(5, 19, c=-1), c=-1),
        quinary_closed_cycle=flux(orbit(13, 22, a=5), a=5),
        diagonal_collision=dict(
            source=27,
            lag=p,
            starts=[i, j],
            pairs=[[47, 62], [46, 61]],
            common_difference=-15,
            next_differences=[40, -69],
        ),
        persistence_checks={
            f'{a},{c}': collision_persistence(a, c)
            for a, c in [(3, 1), (3, -1), (5, 1)]
        },
        lifetime_checks={
            f'{a},{c},{n}': collision_lifetimes(n, a, c)
            for a, c, n in [
                (3, 1, 27),
                (3, 1, 703),
                (3, 1, 65535),
                (3, -1, 27),
                (5, 1, 7),
            ]
        },
    )
    return result
