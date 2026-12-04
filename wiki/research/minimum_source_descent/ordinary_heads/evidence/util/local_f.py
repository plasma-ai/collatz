"""Two complete short entrances into the universal F companion."""
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from .words import info, source, follow

def native_info(bits, m, c):
    carry = odds = 0
    for i, b in enumerate(bits):
        if b == '1':
            carry = m * carry + c * 2 ** i
            odds += 1
    return (len(bits), odds, carry)

def family(W, H, p, q, profitable_through):
    bits = ''.join(('110' if b == 'A' else '101' for b in W))
    N, O, C = info(bits)
    s, j, ch = info(H)
    if not F(3 ** j, 2 ** s) * p == F(5 * 3 ** O, 2 ** (N + 1)):
        raise ValueError('Exact obligation: F(3 ** j, 2 ** s) * p == F(5 * 3 ** O, 2 ** (N + 1))')
    if not F(3 ** j, 2 ** s) * q + F(ch, 2 ** s) == F(5 * C + 15 * 2 ** N, 2 ** (N + 1)):
        raise ValueError('Exact obligation: F(3 ** j, 2 ** s) * q + F(ch, 2 ** s) == F(5 * C + 15 * 2 ** N, 2 ** (N + 1))')
    if not p * F(9, 8) ** profitable_through < 1:
        raise ValueError('Exact obligation: p * F(9, 8) ** profitable_through < 1')
    if not p * F(9, 8) ** (profitable_through + 1) > 1:
        raise ValueError('Exact obligation: p * F(9, 8) ** (profitable_through + 1) > 1')
    checks = 0
    for k in range(8):
        for pre in product('AB', repeat=k):
            prebits = ''.join(('110' if c == 'A' else '101' for c in pre))
            for look in ('110', '101'):
                full = prebits + bits + look
                for lift in (0, 1, 7):
                    n = source(full) + lift * 2 ** len(full)
                    x = follow(n, prebits)
                    b = p * x + q
                    if not (b.denominator == 1 and b > 0):
                        raise ValueError('Exact obligation: b.denominator == 1 and b > 0')
                    target = F(5 * (follow(x, bits) + 3), 2)
                    if not (target.denominator == 1 and follow(int(b), H) == target):
                        raise ValueError('Exact obligation: target.denominator == 1 and follow(int(b), H) == target')
                    if not F(5, 2) * F(9, 8) ** (k + len(W)) / F(3 ** j, 2 ** s) == p * F(9, 8) ** k:
                        raise ValueError('Exact obligation: F(5, 2) * F(9, 8) ** (k + len(W)) / F(3 ** j, 2 ** s) == p * F(9, 8) ** k')
                    checks += 1
    controls = []
    for m, c in ((3, -1), (5, 1)):
        nn, oo, cc = native_info(bits, m, c)
        ss, jj, chh = native_info(H, m, c)
        fp = F(m + 2, 2)
        fq = F(c * m * (m + 2), 2 * (m * m - 8))
        pp = fp * F(m ** oo, 2 ** nn) / F(m ** jj, 2 ** ss)
        qq = (fp * F(cc, 2 ** nn) + fq - F(chh, 2 ** ss)) / F(m ** jj, 2 ** ss)
        controls.append(dict(multiplier=m, constant=c, companion_slope=str(fp), companion_offset=str(fq), head_price=str(pp), donor_offset=str(qq)))
    return dict(source=W, source_bits=bits, head=H, price=str(p), offset=str(q), original_anchor_max=profitable_through, ordinary_histories=checks, controls=controls)

def main():
    rows = [family('BAB', '1110111', F(5, 8), F(11, 8), 3), family('ABAB', '11110111', F(15, 32), F(27, 32), 6)]
    Path(__file__).resolve().parents[1].joinpath('output', 'local_f.json').write_text(json.dumps(rows, indent=2) + '\n')
    print(json.dumps(rows))
if __name__ == '__main__':
    main()
