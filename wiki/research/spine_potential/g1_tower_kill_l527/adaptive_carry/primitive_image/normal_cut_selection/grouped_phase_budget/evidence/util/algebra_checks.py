"""Independent integer checks of the guard and the endpoint-bank repair."""
from local_checks import require
from selector_test import *
import itertools

def orbit(M, p=3, eta=1, cap=400):
    xs, word = ([M], [])
    for _ in range(cap):
        b = M & 1
        word.append(b)
        M = (p * M + eta) // 2 if b else M // 2
        xs.append(M)
    return (xs, word)

def controls():
    out = []
    for M, p, eta in [(7, 3, 1), (27, 3, 1), (703, 3, 1), (63728127, 3, 1), (5, 3, -1), (17, 3, -1), (13, 5, 1), (1, 5, 1)]:
        xs, word = orbit(M, p, eta)
        O = 0
        B = eta
        anchors = []
        for t, bit in enumerate(word[:-1]):
            if bit and (t == 0 or not word[t - 1]):
                d = 0
                while t + d < len(word) and word[t + d]:
                    d += 1
                if t + d == len(word):
                    break
                y = (p - 2) * xs[t] + eta
                if y:
                    require(val(y, 2) == d, 'val(y, 2) == d')
                    require((p - 2) * p ** O * M + B == (1 << t) * y, '(p - 2) * p ** O * M + B == (1 << t) * y')
                    anchors.append(dict(c=t, e=t + d, d=d, J=O, B=B, m=y // (1 << d)))
            if bit:
                O += 1
                B *= p
            else:
                B += eta * (1 << t)
        total = good = 0
        max_depth = 0
        for x, y in zip(anchors, anchors[1:]):
            D = y['J'] - x['J']
            K = y['e'] - x['e']
            A, rem = divmod(y['B'] - p ** D * x['B'], 1 << x['e'])
            require(rem == 0 and A & 1, 'rem == 0 and A & 1')
            require((1 << K) * y['m'] == p ** D * x['m'] + A, "(1 << K) * y['m'] == p ** D * x['m'] + A")
            nu = val(A, p)
            total += 1
            max_depth = max(max_depth, x['d'], y['d'])
            if 32 * (D - nu) > x['d']:
                common = gcd((p - 2) * p ** y['J'], y['B'])
                require(common == p ** nu, 'common == p ** nu')
                a, b = ((p - 2) * p ** y['J'] // common, y['B'] // common)
                require(a % p == 0 and b % p != 0 and a & 1, 'a % p == 0 and b % p != 0 and a & 1')
                require(a * M + b != 0, 'a * M + b != 0')
                require(val(a * M + b, 2) == y['e'], "val(a * M + b, 2) == y['e']")
                if p == 3:
                    for r in (1, 2):
                        scaled = F(3 ** y['J'] * M - (3**r - 1) * y['B'],
                                   3 ** (y['J'] + r))
                        require(scaled.denominator == 3 ** (y['J'] + r - nu),
                                'exact unchanged-prefix scaling denominator')
                good += 1
        out.append(dict(M=M, multiplier=p, offset=eta, resets=total, good=good, max_depth=max_depth))
    require(F(9 * (7 - 7), 4096) == 0, 'F(9 * (7 - 7), 4096) == 0')
    require(gcd(9, -63) == 9 and (9 // 9, -63 // 9) == (1, -7), 'gcd(9, -63) == 9 and (9 // 9, -63 // 9) == (1, -7)')
    require(1 % 3 != 0, '1 % 3 != 0')
    old_bank = F(25, 81)
    new_bank = (27 * old_bank + 1) / 4
    require(new_bank == F(7, 3), 'seed-seven scaled reset bank')
    require(3 * new_bank - 1 == 6, 'scaled late exit is an integer')
    require(8 * old_bank - 1 == F(119, 81), 'original seed is not an integer')
    require(20 // 2 // 2 == (3 * (6 // 2) + 1) // 2 == 5,
            'distinct local two-step words have the same endpoint')
    (HERE / 'algebra_controls.json').write_text(json.dumps(out, indent=2) + '\n')
    print('actual-orbit controls', out, flush=True)

def endpoint_bank():
    word, ats = word_data('tm', 80)
    marks = {a['t']: a for a in ats[:21]}
    a, b = (1, 1)
    rows = []
    for t, bit in enumerate(word):
        if t in marks:
            rows.append((a, b))
            if len(rows) == 21:
                break
        if bit:
            a *= 3
            b *= 3
        else:
            b += 1 << t
    us = [F(b, a) for a, b in rows]
    require(all((u < v for u, v in zip(us, us[1:]))), 'all((u < v for u, v in zip(us, us[1:])))')
    checked = 0
    for k in (2, 4, 8, 20):
        lo, hi = (us[0], us[k])

        def h(a, b):
            return (abs(hi * a - b) + abs(b - lo * a)) / (hi - lo)
        for u in us[:k + 1]:
            t = (hi - u) / (hi - lo)
            require(0 <= t <= 1 and t * lo + (1 - t) * hi == u, '0 <= t <= 1 and t * lo + (1 - t) * hi == u')
            require(h(1, u) == 1, 'h(1, u) == 1')
        for z in itertools.product(range(-9, 10), repeat=2):
            if z == (0, 0):
                continue
            A, B = z
            x = (hi * A - B) / (hi - lo)
            y = (B - lo * A) / (hi - lo)
            require(x + y == A and lo * x + hi * y == B, 'x + y == A and lo * x + hi * y == B')
            require(h(A, B) == abs(x) + abs(y), 'h(A, B) == abs(x) + abs(y)')
            if gcd(A, B) == 1:
                q0 = x / rows[0][0]
                qk = y / rows[k][0]
                L = __import__('math').lcm(q0.denominator, qk.denominator)
                Q0, Qk = (int(L * q0), int(L * qk))
                image = (Q0 * rows[0][0] + Qk * rows[k][0], Q0 * rows[0][1] + Qk * rows[k][1])
                require(image == (L * A, L * B) and gcd(*image) == L, 'image == (L * A, L * B) and gcd(*image) == L')
                cost = F(abs(Q0) * rows[0][0] + abs(Qk) * rows[k][0], L)
                require(cost == h(A, B), 'cost == h(A, B)')
            checked += 1
    print('endpoint quotient checks', checked, flush=True)
if __name__ == '__main__':
    controls()
    endpoint_bank()
    print('all exact algebra checks passed', flush=True)
