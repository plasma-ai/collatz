"""Price the binary conductor of two-tail shadow selection.

All long preloads remain symbolic. Modular powers, the 33-clock base return,
and exponent inequalities suffice; no enormous parity word is materialized.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from common import ASSETS, OUTPUT, require
from model import A, B0
from core import E, seed, depthword, word, T, d, D, Jless
from families import inverse_word, tq, lift

def log3_dyadic(target, bits):
    """Least j in [0,2^(bits-2)) with 3^j=target modulo 2^bits."""
    require(bits >= 3 and target % 8 in (1, 3), 'preload.py: obligation 20')
    j = 0 if target % 8 == 1 else 1
    for precision in range(4, bits + 1):
        jump = 2 ** (precision - 3)
        mod = 2 ** precision
        if pow(3, j, mod) != target % mod:
            j += jump
        require(pow(3, j, mod) == target % mod, 'preload.py: obligation 27')
    require(0 <= j < 2 ** (bits - 2), 'preload.py: obligation 28')
    return j

def main():
    P = depthword([(x, 1) for x in (4, 2, 3, 2, 4)])
    ns = inverse_word(F(-5), P)
    x, y, de = (ns, A * (ns + 1) + B0 - 1, 0)
    rows = []
    for t in range(61):
        a = A * F(3) ** de
        b = y + 1 - a * (x + 1)
        rows.append((x, y, de, a, b))
        ex, ey = (x.numerator % 2, y.numerator % 2)
        x, y, de = (tq(x), tq(y), de + ey - ex)
    xx, yy, dd, aa, bb = rows[27]
    require(xx == -7 and yy == -34, 'preload.py: obligation 44')
    require(rows[60][0:2] == rows[27][0:2] and rows[60][2] == dd - 1, 'preload.py: obligation 45')
    h = -dd
    require(h >= 0, 'preload.py: obligation 47')
    q0 = -bb / aa - 1
    require(q0 == -7 + F(2112, 43) * 3 ** h, 'preload.py: obligation 50')
    prefix, q = ([], q0)
    for _ in range(9):
        prefix.append(q.numerator % 2)
        q = tq(q)
    out = []
    for R in range(1, 7):
        w = prefix + ([1] * 8 + [0]) * R
        K = len(w)
        residue = seed(w)
        require((residue + 7) % 64 == 0, 'preload.py: obligation 60')
        bits = K - 6
        modulus = 2 ** bits
        target = (residue + 7) // 64 * 43 * pow(33 * pow(3, h, modulus), -1, modulus) % modulus
        require(target % 8 == 1, 'preload.py: obligation 64')
        j = log3_dyadic(target, bits)
        period = 2 ** (bits - 2)
        chosen = j
        if chosen < 4 * K + 10:
            chosen += (4 * K + 10 - chosen + period - 1) // period * period
        qmod = (-7 + 2112 * pow(3, h + chosen, 2 ** K) * pow(43, -1, 2 ** K)) % 2 ** K
        require(qmod == residue, 'preload.py: obligation 72')
        require(word(qmod, K) == w, 'preload.py: obligation 73')
        require(3 ** 22 > 2 ** 34, 'preload.py: obligation 74')
        require(chosen >= 4 * K + 10, 'preload.py: obligation 75')
        gap = 33 * chosen
        cover_margin = 3 * K - 2 * gap
        require(cover_margin < 0, 'preload.py: obligation 78')
        H = h + chosen
        mod = 2 ** (2 * K + 6)
        qmod_long = (-7 + 2112 * pow(3, H, mod) * pow(43, -1, mod)) % mod
        xmod = (qmod_long + 2 ** (K + 6) * pow(3, H - K, mod) * pow(43, -1, mod)) % mod
        post = word(xmod, 2 * K + 6)
        require(post[:K] == w, 'preload.py: obligation 89')
        C, coeff, delta = (F(33), F(-6), 0)
        a_bound = A / F(3) ** (h + 4 * K + 10)
        reset = None
        ret = None
        for s in range(2 * K):
            eps, eta = (post[s], 1 if s < K else 0)
            delta += eta - eps
            C = (3 ** eta * C - (1 - eta)) / 2
            coeff = (3 ** eta * coeff + F(3) ** delta * (1 - eps)) / 2
            if s >= K:
                lo = C + min(F(0), coeff) * a_bound
                hi = C + max(F(0), coeff) * a_bound
                if hi <= 400 and reset is None:
                    reset = s + 1 - K
                    require(lo >= F(399, 2), 'preload.py: obligation 107')
                    ret = dict(reset=reset, C=str(C), coefficient=str(coeff), local_delta=delta, lower=str(lo), upper=str(hi))
        require(reset is not None and reset <= K, 'preload.py: obligation 110')
        row = dict(R=R, burst_length=K, first_nine_bits=''.join(map(str, prefix)), least_j=j, period=period, chosen_j=chosen, preload_clocks=gap, burst_clock=27 + gap, covering_margin_from_phase27=cover_margin, shadow_exponent=h + chosen, input_odds=sum(w), input_multiplier_expands=3 ** sum(w) > 2 ** K, post_bits=''.join(map(str, post)), return_certificate=ret)
        if R == 1:
            pre = P + [1, 1, 0] * ((gap + 7 + 2) // 3)
            pre = pre[:27 + gap]
            require(len(pre) == 27 + gap, 'preload.py: obligation 121')
            literal = []
            for mod3 in (0, 1):
                n = lift(pre + post, mod3)
                m = A * (n + 1) + B0 - 1
                require(m.denominator == 1 and m > 0 and Jless(int(m), n), 'preload.py: obligation 126')
                x, y = (n, int(m))
                return_x = return_y = None
                for t in range(len(pre) + len(post) + 1):
                    if 20 <= t < len(pre):
                        require(d(x) <= 2 and x >= n, 'preload.py: obligation 131')
                    else:
                        require(not Jless(x, n), 'preload.py: obligation 133')
                    if t == len(pre):
                        ast = A / F(3) ** H
                        require(y + 1 == ast * (x + 1) - 33 + 6 * ast, 'preload.py: obligation 136')
                        require(d(y) == K, 'preload.py: obligation 137')
                    if t == len(pre) + K + reset:
                        return_x, return_y = (x, y)
                    if t < len(pre) + len(post):
                        require(x % 2 == (pre + post)[t], 'preload.py: obligation 141')
                        if len(pre) <= t < len(pre) + 2 * K:
                            require(y % 2 == (1 if t - len(pre) < K else 0), 'preload.py: obligation 143')
                        x, y = (T(x), T(y))
                require(D(n) == 12, 'preload.py: obligation 145')
                literal.append(dict(mod3=mod3, n_hex=format(n, 'x'), source_hex=format(int(m), 'x'), n_bits=n.bit_length(), Dn=12, Dm=D(int(m)), floor_through=len(pre) + len(post), return_clock=len(pre) + K + reset, Dx_return=D(return_x), Dy_return=D(return_y)))
            row['literal_fixtures'] = literal
        out.append(row)
        print({k: v for k, v in row.items() if k not in ('literal_fixtures', 'post_bits', 'return_certificate')}, flush=True)
        print('reset', reset, 'delta', ret['local_delta'], 'literal', [(v['mod3'], v['n_bits'], v['Dn'], v['Dy_return']) for v in row.get('literal_fixtures', [])], flush=True)
    require([r['least_j'] for r in out] == [148, 457876, 256310420, 50185305236,
            9396034141332, 11057288870034580], 'six exact exponent classes')
    require([r['return_certificate']['reset'] for r in out] == [7, 13, 18, 23, 28, 34],
            'six certified reset lengths')
    for f in out[0]['literal_fixtures']:
        require((f['n_bits'], f['Dn'], f['Dm'], f['floor_through'], f['return_clock'],
                 f['Dx_return'], f['Dy_return']) == (12806, 12, 15, 4953, 4936, 0, 0),
                'literal preload full-depth exits')
    result = dict(base_clock=27, base_x=str(xx), base_y=str(yy), base_delta=dd, base_b=str(bb), base_q=str(q0), rows=out)
    (OUTPUT / 'preload.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
