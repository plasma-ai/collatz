"""Rebuild literal blocks and finite-source carries for controls and calibrations."""
import json
from pathlib import Path

def v2(x):
    if not x:
        raise ValueError('x')
    return (abs(x) & -abs(x)).bit_length() - 1

def native_affine(bits, m=3, e=1):
    a, d, c = (1, 1, 0)
    for b in bits:
        if b == '1':
            a, c = (m * a, m * c + e * d)
        d *= 2
    return (a, d, c)

def path(x, bits, m=3, e=1):
    out = [x]
    for bit in bits:
        if not (x > 1 and x % 2 == int(bit)):
            raise ValueError('x > 1 and x % 2 == int(bit)')
        x = x // 2 if bit == '0' else (m * x + e) // 2
        if not x > 0:
            raise ValueError('x > 0')
        out.append(x)
    return out

def top_affine(word, m, e):
    aa = m ** 4
    cc = e * (m ** 3 + 2 * m * m + 4 * m + 8)
    a, d, c = (1, 1, 0)
    for ch in word:
        if ch == 'g':
            a, c, d = (aa * a, aa * c + cc * d, 64 * d)
        else:
            d *= 2
    return (a, d, c)

def source(word, m, e):
    a, d, c = top_affine(word, m, e)
    b0 = c * pow(d, -1, a) % a
    b = b0 + a * ((1 - b0) * pow(a, -1, 64) % 64 + 64)
    A = (d * b - c) // a
    if not (A > 0 and b % 64 == 1):
        raise ValueError('A > 0 and b % 64 == 1')
    return (A, b)

def verify():
    maps = []
    K = 'ggghggggh'
    for m, e in ((3, 1), (3, -1), (5, 1)):
        aa = m ** 4
        cc = e * (m ** 3 + 2 * m * m + 4 * m + 8)
        residue = -cc * pow(aa, -1, 64) % 64
        checks = 0
        for A in range(1, 16385):
            n = 4 * A
            got = ''
            for _ in range(6):
                got += str(n % 2)
                n = n // 2 if n % 2 == 0 else (m * n + e) // 2
            legal = got == '001111' and n % 4 == 0
            if not legal == (A % 64 == residue):
                raise ValueError('legal == (A % 64 == residue)')
            if legal:
                if not n // 4 == (aa * A + cc) // 64:
                    raise ValueError('n // 4 == (aa * A + cc) // 64')
            checks += 1
        a, d, c = top_affine(K, m, e)
        if not (a > d and c != 0):
            raise ValueError('a > d and c != 0')
        if not (c > 0 or -c % (a - d) != 0):
            raise ValueError('c > 0 or -c % (a - d) != 0')
        witnesses = []
        for j in (1, 2, 8):
            A, b = source(K * j, m, e)
            bits = ''.join(('001111' if ch == 'g' else '0' for ch in K * j))
            states = path(4 * A, bits, m, e)
            if not states[-1] == 4 * b:
                raise ValueError('states[-1] == 4 * b')
            beta = v2((a - d) * A + c)
            L = d.bit_length() - 1
            if not beta >= L * j:
                raise ValueError('beta >= L * j')
            if not v2((a - d) * b + c) == beta - L * j:
                raise ValueError('v2((a - d) * b + c) == beta - L * j')
            witnesses.append(dict(j=j, A=A, b=b, budget=beta, native_clock=len(bits)))
        maps.append(dict(m=m, e=e, g_multiplier=aa, g_offset=cc, residue=residue, literal_checks=checks, witnesses=witnesses))
    cycles = []
    for m, e, values in ((3, -1, [5, 7, 10]), (5, 1, [13, 33, 83, 208, 104, 52, 26])):
        bits = ''.join((str(x % 2) for x in values))
        states = path(values[0], bits, m, e)
        if not states == values + [values[0]]:
            raise ValueError('states == values + [values[0]]')
        a, d, c = native_affine(bits, m, e)
        if not (a - d) * values[0] + c == 0:
            raise ValueError('(a - d) * values[0] + c == 0')
        cycles.append(dict(m=m, e=e, states=states, word=bits, a=a, d=d, c=c, budget_numerator=(a - d) * values[0] + c))
    families = [(1317690363, 103079215104, 950880807, 74384733888, 'OOEOOEOOEOEOOEOOEOOEOOEOOEOEOOOOEE', 'OOOEO'), (48127, 25165824, 48125, 25165824, 'OOOOOOOOOOEOOEEEOEEEO', 'OEEOOOOOOOEOOOEOEOOEE')]
    cal = []
    for n0, dn, p0, dp, wn, wp in families:
        wn = wn.replace('O', '1').replace('E', '0')
        wp = wp.replace('O', '1').replace('E', '0')
        a, d, c = native_affine(wn)
        ap, dd, cp = native_affine(wp)
        if not dd * (a * n0 + c) == d * (ap * p0 + cp):
            raise ValueError('dd * (a * n0 + c) == d * (ap * p0 + cp)')
        if not dd * a * dn == d * ap * dp:
            raise ValueError('dd * a * dn == d * ap * dp')
        if not (dn % 2 ** len(wn) == 0 and dp % 2 ** len(wp) == 0):
            raise ValueError('dn % 2 ** len(wn) == 0 and dp % 2 ** len(wp) == 0')
        rows = []
        for j in (0, 1, 17):
            n = n0 + dn * j
            p = p0 + dp * j
            np = path(n, wn)
            pp = path(p, wp)
            if not np[-1] == pp[-1]:
                raise ValueError('np[-1] == pp[-1]')
            z = np[-1]
            b = v2(z)
            B = z >> b
            for x, bits in ((n, wn), (p, wp)):
                k = bits.count('1')
                a0, d0, c0 = native_affine(bits)
                price = c0
                clock = len(bits) + b
                if not 3 ** k * x + price == 2 ** clock * B:
                    raise ValueError('3 ** k * x + price == 2 ** clock * B')
                for bit in bits:
                    if bit == '1':
                        price = (price - 3 ** (k - 1)) // 2
                        k -= 1
                        x = (3 * x + 1) // 2
                    else:
                        price //= 2
                        x //= 2
                    clock -= 1
                    if not 3 ** k * x + price == 2 ** clock * B:
                        raise ValueError('3 ** k * x + price == 2 ** clock * B')
                if not (k == 0 and price == 0 and (clock == b)):
                    raise ValueError('k == 0 and price == 0 and (clock == b)')
            rows.append(dict(j=j, n=n, p=p, meeting=z))
        cal.append(dict(clocks=[len(wn), len(wp)], rows=rows))
    precision = []
    for M in range(1, 5):
        P = 2 * 3 ** M
        s = 2 * P + M + 2
        mod = 3 ** (s + 3)
        z = (3 ** (s + 2) - 1) * pow(2, -(P + 3), mod) % mod
        if z % 2 == 0:
            z += mod
        x = (4 * z - 1) // 3
        y = (2 ** (P + 2) * z - 1) // 3
        xx = (4 * x - 1) // 3
        yy = (4 * y - 1) // 3

        def v3(n):
            k = 0
            while n % 3 == 0:
                n //= 3
                k += 1
            return k
        if not (v3(y - x) == M and v3(xx + 1) == M - 1 and (v3(yy + 1) == s)):
            raise ValueError('v3(y - x) == M and v3(xx + 1) == M - 1 and (v3(yy + 1) == s)')
        p = 2 ** s * ((yy + 1) // 3 ** s) - 1
        if not p < x:
            raise ValueError('p < x')
        precision.append(dict(M=M, source_bits=z.bit_length(), tail=s, smaller_final_head=p))
    report = dict(controls=maps, cycles=cycles, mergers=cal, precision=precision)
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(report, indent=2) + '\n')
    print('literal guards', sum((x['literal_checks'] for x in maps)), 'control periodic families', 9, 'literal cycles', len(cycles), 'merger progressions', len(cal), 'precision traps', len(precision))
if __name__ == '__main__':
    verify()
