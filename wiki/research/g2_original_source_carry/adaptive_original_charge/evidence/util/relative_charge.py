"""Exact tests of primitive source centers and a relative-deposit repair.

No infinite source or global minimum is inferred from a finite word. Each
fixture uses the least three-divisible positive lift of one complete binary
cylinder, not the much larger zero-padded lift, so size-charge tests are not
made artificially easy. The fixed source is (129*n-239)/256 throughout.
"""
from fractions import Fraction as F
from math import gcd
from random import Random
import json

from .core import I, P, w, cylinder, price, depth, full_depth, trace, require as need

HEAD = P+w(8)*2+w(16)+w(32)
CF = F(49653, 43)
MALL = F(21536607, 7153)


def log2_bracket(q):
    q = abs(q)
    if not q:
        return 'zero'
    e = q.numerator.bit_length()-q.denominator.bit_length()
    return [e-1, e+1]


def original(path):
    word = HEAD+''.join(w(r) for r in path)+I*6
    modulus = 1 << len(word)
    rho = cylinder(word)
    n = next(rho+j*modulus for j in range(4) if rho+j*modulus > 0 and (rho+j*modulus) % 3 == 0)
    need((129*n-239) % 256 == 0, 'source integral')
    m = (129*n-239)//256
    need(m > 0 and price(m) < price(n), 'original source payment')
    return n, m, word


def run_path(path, certify_center=False):
    n, m, word = original(path)
    length = len(word)-18
    x, y, o, ell, Ay = n, m, 0, 0, 0
    boundary_times = {len(HEAD)}
    now = len(HEAD)
    for r in path:
        now += 3*r+1
        boundary_times.add(now)
    states = {}
    record = None
    records = []
    center_even = center_odd = 0
    for t in range(length+1):
        Y = y+1
        py = F(3**ell, 1 << t)
        delta = ell-o
        if certify_center:
            rawV = 129*3**ell
            rawU = -239*3**ell+256*(Ay+(1 << t))
            g = gcd(rawU, rawV)
            need(g == gcd(rawV, Y), 'full primitive cancellation is actual source gcd')
            U, V = rawU//g, rawV//g
            h = (Y >> depth(y))//g
            need(gcd(U, V) == 1 and U > 0, 'positive primitive original center')
            need(n*V+U == (1 << (t+8+depth(y)))*h, 'exact original contact height')
            center = F(U, V)
            need(center == F(256, 129)*Y/py-n, 'primitive projective center equals source completion')
            if t:
                expected = old_center if old_bit else old_center+F(256, 129)/old_py
                need(center == expected, 'odd invariance and exact even center increment')
                if old_bit:
                    need(h == old_h, 'primitive height unchanged by actual source odd step')
                    center_odd += 1
                else:
                    center_even += 1
            old_center, old_h, old_bit, old_py = center, h, y % 2, py
        if t in boundary_times:
            states[t] = (x, y, o, ell)
        if t == len(HEAD):
            record = (t, x, y, o, ell, delta)
        elif record and delta < record[-1]:
            tj, xj, yj, oj, lj, dj = record
            need(delta == dj-1, 'unit all-step record')
            G = F(3**(ell-lj), 1 << (t-tj))
            cost = F(Y)/G-(yj+1)
            z = cost/(yj+1)
            envelope = MALL/(yj+1)
            need(0 <= cost <= MALL, 'actual first-passage source cost majorant')
            Lj, Ln = F((yj+1)*(1 << tj), 3**lj), Y/py
            need(Ln == Lj*(1+z), 'multiplicative completion law')
            need(z <= envelope, 'input-provided relative envelope')
            records.append((tj, t, G, yj+1, Y, cost, z, envelope, Lj, Ln))
            record = (t, x, y, o, ell, delta)
        if t == length:
            break
        xb, yb = x % 2, y % 2
        need(xb == int(word[t]), 'entire original input word')
        x = (3*x+1)//2 if xb else x//2
        y = (3*y+1)//2 if yb else y//2
        Ay = 3*Ay+(1 << t) if yb else Ay
        o += xb
        ell += yb

    # This finite product constructs actual nonnegative budgets; the infinite
    # version needs summability of the SAME envelope on the SAME original.
    Qnext = F(1)
    minimum_slack = None
    for tj, tn, G, Yj, Yn, cost, z, envelope, Lj, Ln in reversed(records):
        Q = (1+envelope)*Qnext
        Vj, Vn = Yj*(Q-1), Yn*(Qnext-1)
        slack = Vj-cost-Vn/G
        need(slack >= 0, 'relative-cost product budget handles every grouped transition')
        minimum_slack = slack if minimum_slack is None else min(minimum_slack, slack)
        Qnext = Q

    # Test the explicit first-F power envelope as an attempted extension to
    # later whole blocks. Fractional exponent 3/4 is checked by fourth powers.
    worst = F(0)
    worst_cut = None
    ordered = sorted(states)
    for ta, tb in zip(ordered, ordered[1:]):
        xa, ya, oa, la = states[ta]
        xb, yb, ob, lb = states[tb]
        G = F(3**(lb-la), 1 << (tb-ta))
        cost = F(yb+1)/G-(ya+1)
        z = cost/(ya+1)
        C4 = z**4*(xa+5)**3
        if C4 > worst:
            worst = C4
            worst_cut = (ta, tb, la-oa, lb-ob)
    row = dict(path=list(path), original_bits=n.bit_length(), record_count=len(records),
               worst_power_coefficient_log2_quarter=log2_bracket(worst),
               fixed_CF_fails=worst > CF**4, worst_cut=worst_cut,
               finite_product_excess_log2=log2_bracket(Qnext-1),
               center_odd_checks=center_odd, center_even_checks=center_even)
    return row


def controls():
    for p, sign, seeds in ((3, 1, (1,)), (3, -1, (1, 5, 17)),
                           (5, 1, (1, 13, 17))):
        for seed in seeds:
            x, t, odd = seed, 0, 0
            while True:
                bit = x % 2
                xn = (p*x+sign)//2 if bit else x//2
                Z, Zn = (p-2)*x+sign, (p-2)*xn+sign
                need(2*Zn == p**bit*Z+sign*(1-bit), 'native control coordinate')
                odd += bit
                t += 1
                x = xn
                if x == seed:
                    break
                need(t < 100, 'finite control closure')
            G = F(p**odd, 1 << t)
            if sign == 1:
                z = 1/G-1
                need(z > 0, 'positive cycle has nonsummable repeated relative cost')
                print('relative control', p, sign, seed, 'period', t, 'z per period', z)
            elif seed != 1:
                z = 1/G-1
                need(z < 0, 'signed cycle does not satisfy positive-deposit premise')
                print('relative control', p, sign, seed, 'period', t, 'signed z', z)
            else:
                need((p-2)*seed+sign == 0, 'signed fixed point has zero native coordinate')
                print('relative control', p, sign, seed, 'zero native coordinate; ratio not formed')


def reached_control():
    n, m, word = original((6, 20, 7))
    length = len(word)-18
    xs, px, _, iw = trace(n, length)
    ys, py, _, _ = trace(m, length)
    need(iw == word[:length], 'complete least-lift control word')
    need(all(price(x) >= price(n) for x in xs), 'whole finite original input floor')
    need(full_depth(n) == 12, 'least-lift control has complete input D twelve')
    t, end = len(HEAD)+len(w(6))+len(w(20)), length
    a, an = F(129, 256)*py[t]/px[t], F(129, 256)*py[end]/px[end]
    G = py[end]/py[t]
    cost = F(ys[end]+1)/G-(ys[t]+1)
    margin = a*a*(xs[t]+5)-an*an*(xs[end]+5)/G
    need(an == 3*a and cost > 0 and margin < 0, 'same-source rising-edge quadratic failure')
    print('least-lift reached control:', n.bit_length(),
          'input bits; full D=12; entire finite floor; slope triples;',
          'quadratic margin negative, relative product budget passed')


def main():
    paths = [(6, 20, 7), (6, 20, 7)*8, (12, 8)*12,
             (6, 7, 8, 12, 20, 32)*4, (32,)*12, (64,)*8]
    rng = Random(5284697)
    alphabet = (6, 7, 8, 12, 20, 32, 64)
    paths += [tuple(rng.choice(alphabet) for _ in range(8)) for _ in range(96)]
    rows = []
    for i, path in enumerate(paths):
        row = run_path(path, certify_center=(i < 6))
        rows.append(row)
        if i < 6 or row['fixed_CF_fails']:
            print('relative charge', json.dumps(row, sort_keys=True), flush=True)
    # An abstract sequence test, not a strictness result for actual sources:
    # z_j=1/(j+1)^2 is summable, while its tail is not O(3^-j).
    for j in (4, 8, 16, 32):
        lower_tail = F(j, (2*j+1)**2)
        need(lower_tail*3**j > 1, 'polynomial profile not forced to have geometric tail')
    controls()
    reached_control()
    print('PASS', len(rows), 'actual original paths; fixed-CF failures',
          sum(r['fixed_CF_fails'] for r in rows),
          '; finite products are not infinite completion certificates.', flush=True)
