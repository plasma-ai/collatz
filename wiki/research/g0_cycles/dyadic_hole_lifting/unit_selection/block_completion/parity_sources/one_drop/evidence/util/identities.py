"""Focused exact regressions for the equal-top and local-tail repairs."""
from obligations import require
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json
import math
import time
from source import canonical, g, literal, mpz, strip, uod_word, val

def main():
    start = time.monotonic()
    w, mc, k = uod_word(1)
    src = literal(w)
    n, D, h = (src['n'], src['D'], src['h'])
    K = len(w)
    A = [0]
    for e in w:
        A.append(A[-1] + e)

    def P(t):
        return g.mpq(mpz(3) ** t, mpz(1) << A[t])
    constants = []
    for bp in range(K - 4):
        if w[bp:bp + 3] != [3, 1, 1]:
            continue
        c, b = (bp + 1, bp + 3)
        if not (h[bp] == h[b] and h[c] == h[b] - 2):
            continue
        require(3 * P(bp) + P(c) - 4 * P(b) == 0, 'exact obligation: 3 * P(bp) + P(c) - 4 * P(b) == 0')
        require(3 * n[bp] + n[c] - 4 * n[b] == -6 * D, 'exact obligation: 3 * n[bp] + n[c] - 4 * n[b] == -6 * D')
        if len(constants) < 5:
            constants.append(dict(labels=[bp, c, b], heights=[h[t] for t in (bp, c, b)], Fd=-2))
    require(constants, 'exact obligation: constants')
    B = min(h) + 100
    b, bp = src['byh'][B][:2]
    if b > bp:
        b, bp = (bp, b)
    R = P(bp) - P(b)
    rho = P(K)
    require(R, 'exact obligation: R')
    response = []
    for j in (2, 20, 100):
        lo = 4 * j
        end = lo + 4
        require(end < b, 'exact obligation: end < b')
        alt = w[:]
        old = alt[lo:end]
        choices = [[3, 1, 1, 1], [1, 3, 1, 1], [1, 1, 3, 1], [1, 1, 1, 3]]
        new = next((v for v in choices if v != old))

        def off(v):
            z, aa = (mpz(0), 0)
            for e in v:
                z = 3 * z + (mpz(1) << aa)
                aa += e
            return g.mpq(z, mpz(1) << aa)
        delta = (off(new) - off(old)) * R / ((1 - rho) * P(end))
        alt[lo:end] = new
        other = literal(alt)
        actual = g.mpq(other['n'][bp] - other['n'][b] - (n[bp] - n[b]), D)
        require(actual == delta, 'exact obligation: actual == delta')
        response.append(dict(block=j, log2_abs=float(g.log2(abs(delta))), exact=True))
    al = g.mpq(-1, 3)
    mx = abs(al)
    mismatch = 0
    top_alpha = {K - 1: al}
    for t in range(K - 2, -1, -1):
        al = ((mpz(1) << w[t]) * al - 1) / 3
        mx = max(mx, abs(al))
        if t >= K - 30:
            top_alpha[t] = al
    require(mx < 64, 'exact obligation: mx < 64')
    for labs in combinations(range(K - 30, K), 3):
        cs = canonical(src, labs)
        beta = sum((cc * top_alpha[t] for t, cc in cs.items()), g.mpq(0))
        zz = sum((cc * n[t] for t, cc in cs.items()), mpz(0))
        if not zz or not beta:
            continue
        z = max(labs)
        threshold = k + A[K - 1] - A[z]
        vb = val(beta.numerator, 2)
        if vb < threshold:
            require(val(zz, 2) == vb, 'exact obligation: val(zz, 2) == vb')
        low = min(labs)
        width = max((h[t] for t in labs)) - min((h[t] for t in labs))
        scaled = beta * mpz(3) ** (K - low)
        require(scaled.denominator == 1, 'exact obligation: scaled.denominator == 1')
        require(abs(scaled) < 192 * (mpz(1) << width) * mpz(3) ** (K - low), 'exact obligation: abs(scaled) < 192 * (mpz(1) << width) * mpz(3) ** (K - low)')
        mismatch += 1
    controls = []
    for q, c, x0 in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        cyc = []
        x = x0
        while x not in cyc:
            cyc.append(x)
            y = q * x + c
            require(y > 0, 'exact obligation: y > 0')
            x = y // (y & -y)
        require(x == x0, 'exact obligation: x == x0')
        hh = [x.bit_length() - 1 for x in cyc]
        sx = {'n': list(map(mpz, cyc)), 'h': hh}
        norms = set()
        for a, b in combinations(range(len(cyc)), 2):
            norms.add(int(strip(cyc[a] - cyc[b])))
        for labs in combinations(range(len(cyc)), 3):
            cs = canonical(sx, labs)
            z = sum((int(cc) * cyc[t] for t, cc in cs.items()))
            if z:
                norms.add(int(strip(z)))
        nn = sorted(norms)
        require(all((v >= 1 and math.gcd(v, 6) == 1 for v in nn)), 'exact obligation: all((v >= 1 and math.gcd(v, 6) == 1 for v in nn))')
        require(all((b - a >= 2 for a, b in zip(nn, nn[1:]))), 'exact obligation: all((b - a >= 2 for a, b in zip(nn, nn[1:])))')
        controls.append(dict(q=q, c=c, cycle=cyc, norm_count=len(nn)))
    out = dict(constants=constants, response=response, virtual_max=float(mx), virtual_checks=mismatch, controls=controls, seconds=time.monotonic() - start)
    (Path(__file__).resolve().parents[1] / 'output' / 'identities.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out), flush=True)
if __name__ == '__main__':
    main()
