"""Exact first tests of periodic-family inverse lifts and rational periods.

The executable checks finite instances. The accompanying argument supplies
the all-height identities and the conditional periodic-exponent theorem.
"""
import json, math
from pathlib import Path
from collections import Counter
D = Path(__file__).resolve().parents[1] / 'output'
D.mkdir(exist_ok=True)

def odd(n):
    return n // (n & -n)

def S(n):
    return odd(3 * n + 1)

def v3(n):
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return e

def discrete2(modulus):
    out = {}
    a = 1
    while a not in out:
        out[a] = len(out)
        a = 2 * a % modulus
    return out

def lift(y, e):
    if not (y > 1 and y % 2 and y % 3 and (e >= 2)):
        raise ValueError('Exact obligation failed: y > 1 and y % 2 and y % 3 and (e >= 2)')
    logs = discrete2(3 ** e)
    k = 1 + logs[-pow(y, -1, 3 ** e) % 3 ** e]
    u, rem = divmod(2 ** (k - 1) * y + 1, 3 ** e)
    if not (rem == 0 and u > 0):
        raise ValueError('Exact obligation failed: rem == 0 and u > 0')
    n = 2 ** e * u - 1
    if not n > 1:
        raise ValueError('Exact obligation failed: n > 1')
    path = [n]
    for i in range(e - 1):
        if not path[-1] == 3 ** i * 2 ** (e - i) * u - 1:
            raise ValueError('Exact obligation failed: path[-1] == 3 ** i * 2 ** (e - i) * u - 1')
        if not (3 * path[-1] + 1) % 4 == 2:
            raise ValueError('Exact obligation failed: (3 * path[-1] + 1) % 4 == 2')
        path.append(S(path[-1]))
    if not 3 * path[-1] + 1 == 2 ** k * y:
        raise ValueError('Exact obligation failed: 3 * path[-1] + 1 == 2 ** k * y')
    path.append(S(path[-1]))
    if not path[-1] == y:
        raise ValueError('Exact obligation failed: path[-1] == y')
    if path[0] % 3 == 0:
        path = path[1:]
    if not all((n > 1 and n % 2 and n % 3 for n in path)):
        raise ValueError('Exact obligation failed: all((n > 1 and n % 2 and n % 3 for n in path))')
    if not len(path) - 1 in (e - 1, e):
        raise ValueError('Exact obligation failed: len(path) - 1 in (e - 1, e)')
    return (k, path)

def repeat_family(a, l, m):
    return 1 + 2 * a * ((2 ** (l * m) - 1) // (2 ** l - 1)) + 6 * 2 ** (l * m)

def rare(n, v):
    if n == 1:
        return 0
    w = bin(n)[2:][::-1]
    if not w.startswith('1') or not w.endswith('11'):
        return 1
    middle = w[1:-2]
    if not middle or len(middle) % len(v):
        return 1
    m = len(middle) // len(v)
    return 1 + 2 ** m if middle == v * m else 1

def period(q, a):
    r = a % q
    start = r
    bits = []
    while True:
        digit, r = divmod(2 * r, q)
        bits.append(digit)
        if r == start:
            return bits

def order2(q):
    if q == 1:
        return 1
    return len(discrete2(q))

def steer(j, s):
    low = '11' + s
    high = s + '1'
    k = len(low)
    h = len(high)
    P = sum((int(b) * 2 ** i for i, b in enumerate(low)))
    H = sum((int(b) * 2 ** i for i, b in enumerate(high)))
    B = 2 ** (k + h + 2)
    a = 3 ** (j + 1)
    ell = max(0, (B * a // H).bit_length() - 1)
    while H * 2 ** ell + 1 < B * a:
        ell += 1
    if not B * a <= H * 2 ** ell + 1 < 2 * B * a:
        raise ValueError('Exact obligation failed: B * a <= H * 2 ** ell + 1 < 2 * B * a')
    lower = (H * 2 ** ell + 1 + a - 1) // a
    upper = ((H + 1) * 2 ** ell + 1 + a - 1) // a
    residue = (P + 1) * pow(a, -1, 2 ** k) % 2 ** k
    theta = lower + (residue - lower) % 2 ** k
    if not (lower <= theta < upper and B <= theta < 4 * B and (theta % 2 == 0)):
        raise ValueError('Exact obligation failed: lower <= theta < upper and B <= theta < 4 * B and (theta % 2 == 0)')
    n = 3 * 2 ** j * theta - 1
    y = a * theta - 1
    if not (y % 2 ** k == P and y >> y.bit_length() - h == H):
        raise ValueError('Exact obligation failed: y % 2 ** k == P and y >> y.bit_length() - h == H')
    x = n
    for _ in range(j):
        if not (x > 1 and x % 2 and x % 3 and ((3 * x + 1) % 4 == 2)):
            raise ValueError('Exact obligation failed: x > 1 and x % 2 and x % 3 and ((3 * x + 1) % 4 == 2)')
        x = S(x)
    if not x == y:
        raise ValueError('Exact obligation failed: x == y')
    return (theta, B, n.bit_length(), y.bit_length())

def main():
    literal = 0
    maxbits = 0
    families = 0
    for l in range(1, 5):
        den = 2 ** l - 1
        for a in range(2 ** l):
            families += 1
            for e in range(2, 7):
                step = 2 * 3 ** (e + v3(den))
                yy = [repeat_family(a, l, 6 + t * step) for t in range(2)]
                if not yy[0] % 3 == yy[1] % 3 == 1:
                    raise ValueError('Exact obligation failed: yy[0] % 3 == yy[1] % 3 == 1')
                if not (yy[1] - yy[0]) % 3 ** (e + 1) == 0:
                    raise ValueError('Exact obligation failed: (yy[1] - yy[0]) % 3 ** (e + 1) == 0')
                kk = []
                unitstarts = []
                for y in yy:
                    k, path = lift(y, e)
                    literal += 1
                    kk.append(k)
                    unitstarts.append(len(path))
                    maxbits = max(maxbits, path[0].bit_length(), y.bit_length())
                if not (kk[0] == kk[1] and unitstarts[0] == unitstarts[1]):
                    raise ValueError('Exact obligation failed: kk[0] == kk[1] and unitstarts[0] == unitstarts[1]')
    normal = 0
    maximum_normalized_error = 0
    for d in (1, 5, 7, 11, 13):
        M = math.lcm(2, order2(d))
        h = v3(2 ** M - 1)
        for e in range(h, h + 5):
            q = d * 3 ** e
            expected_period = M * 3 ** (e - h)
            for a in (1, 2, 7):
                if math.gcd(a, q) > 1:
                    continue
                bits = period(q, a)
                if not len(bits) == expected_period:
                    raise ValueError('Exact obligation failed: len(bits) == expected_period')
                for b in range(1, 6):
                    counts = Counter((sum((bits[(i + j) % len(bits)] << j for j in range(b))) for i in range(len(bits))))
                    error = max((abs(counts[w] * 2 ** b - len(bits)) for w in range(2 ** b)))
                    if not error <= M * 2 ** b:
                        raise ValueError('Exact obligation failed: error <= M * 2 ** b')
                    maximum_normalized_error = max(maximum_normalized_error, error / (M * 2 ** b))
                    normal += 1
    escapes = []
    for v in ('0', '1', '10', '001', '1011'):
        l = len(v)
        a = sum((int(b) * 2 ** i for i, b in enumerate(v)))
        y = repeat_family(a, l, 6)
        k, path = lift(y, 3)
        values = [rare(n, v) for n in path]
        if not values[-1] == 65:
            raise ValueError('Exact obligation failed: values[-1] == 65')
        if not values[0] < values[-1]:
            raise ValueError('Exact obligation failed: values[0] < values[-1]')
        escapes.append({'word': v, 'y': str(y), 'exit_valuation': k, 'path': [str(n) for n in path], 'values': values, 'negative_edges': [i for i in range(len(path) - 1) if values[i] < values[i + 1]]})
    steering = 0
    largest_length_gap = 0
    for s in ('0', '1', '01', '10', '001', '1011'):
        for j in list(range(1, 101)) + [300, 1000, 10000]:
            theta, B, ls, lt = steer(j, s)
            steering += 1
            largest_length_gap = max(largest_length_gap, lt - ls)

    def sparse_core(n):
        if n == 1:
            return 0
        x, y = (1, 0)
        for b in bin(n)[2:][::-1]:
            x, y = (x, x + 2 * y) if b == '0' else (2 * x + y, y)
        return 1 + x
    if not (sparse_core(7), sparse_core(11)) == (9, 13):
        raise ValueError('Exact obligation failed: (sparse_core(7), sparse_core(11)) == (9, 13)')
    out = {'literal_paths': literal, 'families': families, 'maximum_endpoint_bits': maxbits, 'rational_period_window_tests': normal, 'maximum_error_divided_by_M': maximum_normalized_error, 'rare_periodic_reader_failures': escapes, 'fixed_tail_steering_paths': steering, 'largest_steered_length_gain': largest_length_gap, 'sparse_constant_radius_failure': {'edge': [7, 11], 'values': [9, 13]}, 'scope': 'finite identity and counterexample checks; no universal rank or ordinary-survivor exclusion'}
    (D / 'periodic_lift.json').write_text(json.dumps(out, indent=2) + '\n')
    print({k: v for k, v in out.items() if k != 'rare_periodic_reader_failures'}, flush=True)
    print('rare periodic readers:', [(r['word'], r['negative_edges']) for r in escapes], flush=True)
if __name__ == '__main__':
    main()
