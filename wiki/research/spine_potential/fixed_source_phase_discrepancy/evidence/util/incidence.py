"""Complete finite past-word incidence checks retaining source endpoints and odd count."""

from .checks import need
from collections import Counter
import json


def run():

    def step(x):
        return (3 * x + 1) // 2 if x & 1 else x // 2

    def actual_rows(n, u):
        out = Counter()
        for m in range(n + 1, 2 * n + 1):
            x, p, o = (m, 1, 0)
            for t in range(u):
                if x & 1:
                    p *= 3
                    o += 1
                x = step(x)
                if p < 2 ** (t + 1):
                    break
            else:
                out[o, x] += 1
        return out

    def word_rows(n, u):
        out = Counter()
        for mask in range(2**u):
            p, b, o = (1, 0, 0)
            for t in range(u):
                if mask >> t & 1:
                    p *= 3
                    b = 3 * b + 2**t
                    o += 1
                if p < 2 ** (t + 1):
                    break
            else:
                q = 2**u
                residue = b * pow(q, -1, p) % p
                lo = (p * n + b) // q + 1
                hi = (2 * p * n + b) // q
                first = lo + (residue - lo) % p
                for x in range(first, hi + 1, p):
                    m = (q * x - b) // p
                    need(n < m <= 2 * n, 'n < m <= 2 * n')
                    out[o, x] += 1
        return out

    def survives(x, o, u, h):
        p = 3**o
        for t in range(u, h):
            if x & 1:
                p *= 3
            x = step(x)
            if p < 2 ** (t + 1):
                return False
        return True

    reports = []
    for n, u, h in [(16, 6, 22), (16, 8, 55), (64, 4, 30), (64, 8, 30), (128, 12, 55)]:
        past = actual_rows(n, u)
        expanded = word_rows(n, u)
        need(past == expanded, 'past == expanded')
        direct = sum((survives(m, 0, 0, h) for m in range(n + 1, 2 * n + 1)))
        bilinear = sum((c * survives(x, o, u, h) for (o, x), c in expanded.items()))
        need(direct == bilinear, 'direct == bilinear')
        reports.append(
            {'N': n, 'u': u, 'H': h, 'past_states': len(past), 'count': direct}
        )
    print(json.dumps(reports, indent=2))
