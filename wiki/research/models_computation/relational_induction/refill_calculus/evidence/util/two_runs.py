"""Complete existence test for at most two odd runs, for 1 < n <= y."""

from .common import V, follow, require

B = 'EO' + V * 5


def v3(x):
    k = 0
    while x and x % 3 == 0:
        x //= 3
        k += 1
    return k


def cap_exponent(top, base):
    if base > top:
        return -1
    return (top // base).bit_length() - 1


def run_suppliers(n, y, two=True):
    L = (n - 1).bit_length()
    peak1 = 3**L - 1
    J = peak1.bit_length()
    peak2 = 3**J - 1
    hits = []
    cases = 0
    max_odd = 0
    crossings = []
    for d in range(cap_exponent(peak2 if two else peak1, y) + 1):
        tail = 2**d * y + 1
        last_v = v3(tail)
        max_odd = max(max_odd, last_v)
        if last_v:
            h = 2**last_v * (tail // 3**last_v) - 1
            if 0 < h < n:
                W = 'O' * last_v + 'E' * d
                require(follow(h, W) == y, 'two_runs: follow(h, W) == y')
                hits.append({'h': str(h), 'word': W, 'runs': 1, 'a': last_v, 'd': d})
        if not two:
            continue
        for c in range(1, last_v + 1):
            x = 2**c * (tail // 3**c) - 1
            if x <= 0:
                continue
            for b in range(1, cap_exponent(peak1, x) + 1):
                front = 2**b * x + 1
                a = v3(front)
                cases += 1
                max_odd = max(max_odd, a + c)
                if not a:
                    continue
                h = 2**a * (front // 3**a) - 1
                if 0 < h < n:
                    W = 'O' * a + 'E' * b + 'O' * c + 'E' * d
                    require(follow(h, W) == y, 'two_runs: follow(h, W) == y')
                    hits.append(
                        {
                            'h': str(h),
                            'word': W,
                            'runs': 2,
                            'a': a,
                            'b': b,
                            'c': c,
                            'd': d,
                        }
                    )
    return {
        'hits': hits,
        'cases': cases,
        'max_odd_seen': max_odd,
        'L': L,
        'J': J,
        'dmax': cap_exponent(peak2 if two else peak1, y),
    }
