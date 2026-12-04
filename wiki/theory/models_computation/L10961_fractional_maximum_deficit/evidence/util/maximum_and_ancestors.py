"""Exact tests of ACS inputs and two repairs. Scratch, no universal payer.

The separator reader counts aba+bab in active letters, with one # at each
change. Binary coding is a=00,b=11,#=01, between fixed 1 collars. Reject
noncanonical encodings and multiples of 3. All counting and gates are finite
nonnegative integer representations. The proofs are in attack.md.
"""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json

def report_path():
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    return output / (Path(__file__).stem + '.json')


def count(word):
    a = b = ab = ba = f = 0
    for digit in word:
        if digit == 0:
            f += ab
            ba += b
            a += 1
        else:
            f += ba
            ab += a
            b += 1
    return f

def runs(word):
    out = []
    for d in word:
        if out and out[-1][0] == d:
            out[-1][1] += 1
        else:
            out.append([d, 1])
    return out

def encode(word):
    return '1' + '01'.join((('00' if d == 0 else '11') * r for d, r in runs(word))) + '1'

def value(n):
    if n <= 1 or n % 2 == 0 or n % 3 == 0:
        return 0
    w = bin(n)[3:-1]
    if len(w) % 2:
        return 0
    tokens = [w[i:i + 2] for i in range(0, len(w), 2)]
    active = []
    sep = False
    for t in tokens:
        if t == '01':
            if not active or sep:
                return 0
            sep = True
        elif t in ('00', '11'):
            d = int(t == '11')
            if active and (d != active[-1]) != sep:
                return 0
            active.append(d)
            sep = False
        else:
            return 0
    return 0 if sep or not active else count(active)

def integral_loss(word):
    d = sum((1 if c == 0 else -1 for c in word))
    s = Fraction(-d, 2)
    ans = Fraction(0)
    for c, r in runs(word):
        sign = 1 if c == 0 else -1
        end = s + sign * r
        ans += sign * (end ** 3 - s ** 3) / 3
        s = end
    return ans

def syr(n, q=3, sign=1):
    v = q * n + sign
    return v // (v & -v)

def main():
    tested = 0
    for length in range(1, 12):
        for w in product((0, 1), repeat=length):
            f = count(w)
            if not Fraction(length ** 3, 24) - integral_loss(w) / 2 == f:
                raise AssertionError('Fraction(length ** 3, 24) - integral_loss(w) / 2 == f')
            rr = len(runs(w))
            if not f <= Fraction(length ** 3, 24) * (1 - Fraction(1, rr ** 2)):
                raise AssertionError('f <= Fraction(length ** 3, 24) * (1 - Fraction(1, rr ** 2))')
            y = int(encode(w), 2)
            if not y.bit_length() == 2 * (length + rr):
                raise AssertionError('y.bit_length() == 2 * (length + rr)')
            if not y % 3 == 2 * (rr - 1) % 3:
                raise AssertionError('y % 3 == 2 * (rr - 1) % 3')
            if not value(y) == (f if y % 3 else 0):
                raise AssertionError('value(y) == (f if y % 3 else 0)')
            tested += 1
    hmax = 26
    best = [(-1, '') for _ in range(hmax + 1)]

    def visit(w, a, b, ab, ba, f, rr):
        cost = len(w) + rr
        if cost > hmax:
            return
        if rr % 3 != 1 and f > best[cost][0]:
            best[cost] = (f, ''.join(map(str, w)))
        for digit in (0, 1):
            nr = rr + (digit != w[-1])
            if digit == 0:
                visit(w + (digit,), a + 1, b, ab, ba + b, f + ab, nr)
            else:
                visit(w + (digit,), a, b + 1, ab + a, ba, f + ba, nr)
    visit((0,), 1, 0, 0, 0, 0, 1)
    visit((1,), 0, 1, 0, 0, 0, 1)
    shell = []
    current = (0, '')
    for h in range(2, hmax + 1):
        current = max(current, best[h])
        shell.append({'L': 2 * h, 'G': current[0], 'word': current[1]})
        if not Fraction(h ** 3, 24) - current[0] > 0:
            raise AssertionError('Fraction(h ** 3, 24) - current[0] > 0')
    family = []
    for rr in (3, 9, 15, 21, 27):
        r = rr ** 2
        w = tuple((d for j in range(rr) for d in [j % 2] * r))
        n_active = len(w)
        f = count(w)
        if not f == Fraction(n_active ** 3, 24) * (1 - Fraction(1, rr ** 2)):
            raise AssertionError('f == Fraction(n_active ** 3, 24) * (1 - Fraction(1, rr ** 2))')
        y = int(encode(w), 2)
        if not (y % 3 and value(y) == f):
            raise AssertionError('y % 3 and value(y) == f')
        family.append({'R': rr, 'N': n_active, 'L': y.bit_length(), 'value': f, 'deficit': str(Fraction(y.bit_length() ** 3, 192) - f)})
    steered = []
    for e in range(1, 7):
        c = 2 if e % 2 else 1
        ell = 2 * c * 3 ** e - 1
        y = 2 ** ell - 1
        m = (4 * y - 1) // 3
        if not (m + 1) % (2 * 3 ** e) == 0:
            raise AssertionError('(m + 1) % (2 * 3 ** e) == 0')
        top = 2 ** e * ((m + 1) // 3 ** e) - 1
        if not (top > 1 and top % 3):
            raise AssertionError('top > 1 and top % 3')
        z = top
        for _ in range(e):
            if not 3 * z + 1 & -(3 * z + 1) == 2:
                raise AssertionError('3 * z + 1 & -(3 * z + 1) == 2')
            z = syr(z)
        if not (z == m and syr(m) == y):
            raise AssertionError('z == m and syr(m) == y')
        if not 3 * m + 1 & -(3 * m + 1) == 4:
            raise AssertionError('3 * m + 1 & -(3 * m + 1) == 4')
        steered.append({'e': e, 'L': ell, 'source_bits': top.bit_length(), 'target_bits': y.bit_length(), 'top_mod3': top % 3})
    if not ((2 * 5 - 1) // 3 == 3 and syr(3) == 5):
        raise AssertionError('(2 * 5 - 1) // 3 == 3 and syr(3) == 5')
    if not (syr(5, 5) == 13 and 5 < 13):
        raise AssertionError('syr(5, 5) == 13 and 5 < 13')
    failure = None
    for row in shell:
        if row['G'] == 0:
            continue
        y = int(encode(tuple(map(int, row['word']))), 2)
        for v in (1, 2, 3, 4):
            if (2 ** v * y - 1) % 3:
                continue
            n = (2 ** v * y - 1) // 3
            if n <= 1 or not n % 3:
                continue
            if not syr(n) == y:
                raise AssertionError('syr(n) == y')
            if value(n) < value(y) + 1:
                failure = {'n': n, 'y': y, 'source': value(n), 'target': value(y)}
                break
        if failure:
            break
    if not failure:
        raise AssertionError('failure')
    uniform = []
    for e in range(1, 7):
        period = 2 * 3 ** e
        for ell in (2 * period + 4, 2 * period + 5):
            p, q = (ell - 1 - period, ell - 1 - 2 * period)
            y = 2 ** ell - 1 - 2 ** p - 2 ** q
            if not 1 <= q < p < ell - 1:
                raise AssertionError('1 <= q < p < ell - 1')
            if not (y.bit_length() == ell and y.bit_count() == ell - 2):
                raise AssertionError('y.bit_length() == ell and y.bit_count() == ell - 2')
            if not (y + 1) % (2 * 3 ** (e + 1)) == 0:
                raise AssertionError('(y + 1) % (2 * 3 ** (e + 1)) == 0')
            top = 2 ** e * ((y + 1) // 3 ** e) - 1
            if not (top % 3 == 2 and top > 1):
                raise AssertionError('top % 3 == 2 and top > 1')
            z = top
            for _ in range(e):
                if not 3 * z + 1 & -(3 * z + 1) == 2:
                    raise AssertionError('3 * z + 1 & -(3 * z + 1) == 2')
                z = syr(z)
            if not z == y:
                raise AssertionError('z == y')
            fy = y.bit_count() * (y.bit_count() - 1) // 2
            fn = top.bit_count() * (top.bit_count() - 1) // 2
            if not ell * (ell - 1) // 2 - fy == 2 * ell - 3:
                raise AssertionError('ell * (ell - 1) // 2 - fy == 2 * ell - 3')
            uniform.append({'e': e, 'L': ell, 'f_y': fy, 'f_source': fn, 'max_upper_deficit': 2 * ell - 3, 'source_bits': top.bit_length()})
    controls = []
    for mult, sign, start, odd_margin in ((3, -1, 5, 2), (3, -1, 17, 7), (5, 1, 13, 3), (5, 1, 17, 3)):
        path = [start]
        z = start
        while True:
            z = (mult * z + sign) // 2 if z % 2 else z // 2
            path.append(z)
            if z == start:
                break
            if not (z > 1 and len(path) < 100):
                raise AssertionError('z > 1 and len(path) < 100')
        if not len(set(path[:-1])) == len(path) - 1:
            raise AssertionError('len(set(path[:-1])) == len(path) - 1')
        if not sum((z % 2 for z in path[:-1])) == odd_margin:
            raise AssertionError('sum((z % 2 for z in path[:-1])) == odd_margin')
        controls.append({'map': [mult, sign], 'path': path, 'required_odd_margin': odd_margin, 'telescoping_drop': 0})
    out = {'identity_words': tested, 'shell_H_max': hmax, 'shells': shell, 'cubic_family': family, 'all_one_steering': steered, 'separator_not_payer': failure, 'uniform_popcount_steering': uniform, 'complete_native_controls': controls}
    report_path().write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k != 'shells'}, indent=2))
if __name__ == '__main__':
    main()
