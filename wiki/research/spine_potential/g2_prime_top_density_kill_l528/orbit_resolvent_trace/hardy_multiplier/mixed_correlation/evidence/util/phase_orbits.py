"""Exact completed-orbit helpers for source-phase evidence.

No floating-point quadrature decides a mathematical inequality here.
The cycle-curvature and local-window refutations have written proofs.
"""


def step(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def orbit(n, count, a=3, c=1):
    xs = [n]
    while len(xs) < count:
        xs.append(step(xs[-1], a, c))
    return xs


def depth(x):
    return (x + 1 & -(x + 1)).bit_length() - 1


def complete(n, a=3, c=1):
    xs, seen = ([], {})
    while n not in seen:
        seen[n] = len(xs)
        xs.append(n)
        n = step(n, a, c)
        if len(xs) > 10000:
            raise RuntimeError('This test needs a completed basin')
    return (xs, seen[n], len(xs) - seen[n])


def full_pd(xs, K, p, V=2):
    """Exact full-tail pd test for the supplied eventually periodic sequence."""
    d = [depth(x) for x in xs]
    maximum = max(d)

    def at(t):
        return d[t] if t < len(d) else d[K + (t - K) % p]

    H = (3 * maximum + 1) // 2 + 1
    return [
        k
        for k in range(len(xs))
        if d[k] <= V and all((at(k + h) <= d[k] + 2 * h // 3 for h in range(H)))
    ]
