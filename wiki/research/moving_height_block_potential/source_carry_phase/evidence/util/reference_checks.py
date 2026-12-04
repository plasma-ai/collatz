'Exact construction checks for the residue reference bound and native controls.'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

from fractions import Fraction as F
from pathlib import Path
import json

def step(n, q=3, sign=1):
    return (q * n + sign) // 2 if n & 1 else n // 2

def native_block(x, q=3, sign=1):
    n, A, t, C, last = (x, 0, 0, 0, None)
    H = x.bit_length() - 1
    while A <= H and n != 1:
        m = q * n + sign
        v = (m & -m).bit_length() - 1
        last = A
        C = q * C + sign * (1 << A)
        n = m >> v
        A += v
        t += 1
    require(n << A == q ** t * x + C, 'n << A == q ** t * x + C')
    return (n, t, A, C, last)

def z_check(x, q=3, sign=1):
    h = x.bit_length() - 1
    s = x - (1 << h)
    a, b, k = (s, x, 0)
    for i in range(h):
        require(a % 2 == b % 2, 'a % 2 == b % 2')
        k += a & 1
        a, b = (step(a, q, sign), step(b, q, sign))
    require(b == q ** k + a and 0 <= a < q ** k, 'b == q ** k + a and 0 <= a < q ** k')
    e = b & 1
    m = q * b + sign if e else b
    v = (m & -m).bit_length() - 1
    n, t, A, _, _ = native_block(x, q, sign)
    require(n == m >> v and t == k + e and (A == h + v), 'n == m >> v and t == k + e and (A == h + v)')
    return (h, k)

def reference_check(k, sign):
    P = 3 ** k
    L = P.bit_length()
    worst = None
    for z in range(P, 2 * P):
        e = z & 1
        m = 3 * z + sign if e else z
        v = (m & -m).bit_length() - 1
        y = m >> v
        end, u, D, _, last = native_block(y, 3, sign)
        n = v + D
        require(n >= L, 'n >= L')
        if last is not None:
            require(v + last <= L + 2, 'v + last <= L + 2')
        cur, j = (z, 0)
        for _ in range(L):
            j += cur & 1
            cur = step(cur, 3, sign)
        require(0 <= e + u - j <= 3, '0 <= e + u - j <= 3')
        require(F(3 ** (e + u), 1 << n) <= F(27, 8) * F(3 ** j, 1 << L), 'F(3 ** (e + u), 1 << n) <= F(27, 8) * F(3 ** j, 1 << L)')
        if worst is None or n - (z.bit_length() - 1) > worst[0]:
            worst = (n - (z.bit_length() - 1), z, n)
    return {'k': k, 'sign': sign, 'sources': P, 'max_clock_excess': worst}

def main():
    lam = F(483, 500)
    b = F(41, 25)
    require((4 * lam * lam - 2) ** 2 > 3, '(4 * lam * lam - 2) ** 2 > 3')
    require(3 ** 12 > 2 ** 19, '3 ** 12 > 2 ** 19')
    require(3 ** 6 * lam ** 19 < b ** 12, '3 ** 6 * lam ** 19 < b ** 12')
    require(F(140, 99) ** 2 < 2, 'F(140, 99) ** 2 < 2')
    require((1 + b) / (2 * F(140, 99)) == F(3267, 3500) < F(29, 30) ** 2, '(1 + b) / (2 * F(140, 99)) == F(3267, 3500) < F(29, 30) ** 2')
    require(F(147, 80) ** 2 > F(27, 8), 'F(147, 80) ** 2 > F(27, 8)')
    require(F(147, 80) * 2 * lam * 2 * b / (1 + b) == F(970347, 220000) < F(9, 2), 'F(147, 80) * 2 * lam * 2 * b / (1 + b) == F(970347, 220000) < F(9, 2)')
    out = {'reference': [], 'originals': [], 'controls': []}
    for sign in (1, -1):
        for k in range(1, 11):
            out['reference'].append(reference_check(k, sign))
    print('PASS all reference suffix and exact rational constant checks', flush=True)
    originals = [1723519, 1224961663, 2081751768559, 6852539645233079741799, 7219136416377236271195, 2 ** 3000 - 1, 4934522710657, 493122600554790303]
    for x in originals:
        n = x
        first = None
        for j in range(1, 17):
            if n > 1:
                z_check(n)
            n = native_block(n)[0]
            if n < x and first is None:
                first = j
        out['originals'].append({'x': str(x) if x.bit_length() < 100 else '2^3000-1', 'first_boundary_descent': first})
    for q, sign, x in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27)):
        n = x
        for j in range(16):
            z_check(n, q, sign)
            n = native_block(n, q, sign)[0]
            require(n >= x, 'n >= x')
        out['controls'].append({'q': q, 'sign': sign, 'x': x, 'end': n, 'descended': False})
    require([row['first_boundary_descent'] for row in out['originals']] == [7,8,12,3,3,4,14,16], 'retained original descent boundaries')
    print('PASS original-source boundaries and native controls', flush=True)
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
if __name__ == '__main__':
    main()
