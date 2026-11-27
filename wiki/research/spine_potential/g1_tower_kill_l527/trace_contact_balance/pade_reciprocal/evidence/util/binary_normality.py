"""Exact retained finite checks; output is diagnostic, never a premise."""
from common import ASSETS, OUTPUT, require, load_basis
from pathlib import Path
import sys, json
from common import M
from math import gcd

def study(k, e=1):
    r = 2 * k
    T = (1 << r) - 1
    c = (T - 1) // 2
    mod = M.MODULI[r]

    def mul(x, y):
        return M.mul(x, y, mod, r)

    def pw(x, n):
        out = 1
        while n:
            if n & 1:
                out = mul(out, x)
            x = mul(x, x)
            n >>= 1
        return out

    def inv(x):
        require(x, 'x')
        return pw(x, T - 1)
    alpha = pw(2, e)

    def ap(n):
        return pw(alpha, n % T)

    def tr(x):
        z = x
        out = 0
        for _ in range(r):
            out ^= z
            z = mul(z, z)
        require(out in (0, 1), 'out in (0, 1)')
        return out
    ac = ap(c)
    S0 = mul(1 ^ ap(-(c + 1)), inv(1 ^ ap(-1)))
    s1 = mul(1 ^ ac, inv(1 ^ alpha))
    co = [0] + [inv(mul(ap(((1 << l) - 1) * (1 << r - 1)), 1 ^ ap(((1 << l) - 1) * (1 << r - 1)))) for l in range(1, r)]

    def P(x):
        out = 0
        for z in co:
            out ^= mul(z, x)
            x = mul(x, x)
        return out
    columns = [x ^ mul(ac, P(x)) | tr(mul(s1, x)) << r for x in [1 << j for j in range(r)]] + [S0]
    piv = {}
    dependencies = []
    for i, v in enumerate(columns):
        tag = 1 << i
        while v:
            j = v.bit_length() - 1
            if j in piv:
                v ^= piv[j][0]
                tag ^= piv[j][1]
            else:
                piv[j] = (v, tag)
                break
        if not v:
            dependencies.append(tag)
    cert = []
    for tag in dependencies:
        beta = tag & (1 << r) - 1
        tau = tag >> r
        q = [tau ^ tr(mul(beta, ap(c + j))) for j in range(c + 1)]
        bb = 0
        for j, x in enumerate(q):
            if x:
                bb ^= ap(-j)
        require(bb == beta and sum(q) % 2 == 0, 'bb == beta and sum(q) % 2 == 0')
        require(all((tr(mul(bb, ap(c + j))) ^ q[j] == tau for j in range(c + 1))), 'all((tr(mul(bb, ap(c + j))) ^ q[j] == tau for j in range(c + 1)))')
        cert.append({'beta': beta, 'tau': tau, 'q_weight': sum(q)})
    return {'k': k, 'exponent': e, 'rank': len(piv), 'dimension': r + 1, 'kernel': cert}
if __name__ == '__main__':
    out = [study(k) for k in range(3, 8)]
    for a in out:
        print(a, flush=True)
    bad = []
    for e in range(1, 50):
        if gcd(e, 255) == 1:
            a = study(4, e)
            if a['rank'] < a['dimension']:
                bad.append(a)
    print('primitive exponents with singular binary border at k4:', bad, flush=True)
    OUTPUT.joinpath((OUTPUT / 'binary_normality.json').name).write_text(json.dumps({'standard': out, 'k4_bad': bad}, indent=2) + '\n')
