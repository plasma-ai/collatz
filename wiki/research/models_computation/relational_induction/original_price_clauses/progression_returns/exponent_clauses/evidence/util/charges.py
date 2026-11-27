"""Exact finite checks; infinite scope is supplied by the owning proof."""


def stats(N):
    x = 3**N - 1
    t = k = 0
    while x != 1:
        if t > 100000:
            raise RuntimeError('cap')
        odd = x & 1
        k += odd
        x = (3 * x + 1) // 2 if odd else x // 2
        t += 1
    return (t, k, 2 * N + 2 * k - t)


def run():
    rows = []
    by_charge = {}
    targets = {N for N in range(2, 3001) if N % 486 in (41, 279)}
    for N in range(1, 3001):
        t, k, q = stats(N)
        if N in targets:
            rows.append(
                {
                    'N': N,
                    'time': t,
                    'odd': k,
                    'charge': q,
                    'smaller_with_charge': by_charge.get(q, [])[:],
                }
            )
        by_charge.setdefault(q, []).append(N)
    return rows
