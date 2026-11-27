"""Complete two-center search for the stronger full-content charged price.

W_star = (M+1)H(q0)H(qj)out(primitive residual)/out(k),
k=gcd of the two denominator-cleared centered banks. All k are covered,
not truncated: the proof supplies a finite cap from the paid threshold.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import contextlib
import io
import json
import math
import sys
HERE = Path(__file__).resolve().parents[1] / 'output'
BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'packet_trees/evidence/util'))
sys.path.insert(0, str(BASE / 'complete_centers/evidence/util'))
from complete_grid import continuous_penalty, divs
from center_grid import canonical, convergents, records, hist
from common import out, require

def h(q):
    return max(abs(q.numerator), q.denominator)

def exact_check(M, m, N, S, q0, qj):
    L = math.lcm(q0.denominator, qj.denominator)
    A0 = int(L * (M + q0))
    Aj = int(L * (m + qj))
    if min(A0, Aj) <= 0:
        return None
    y0 = 3 ** S * A0
    yj = Aj << N
    raw = yj - y0
    if raw == 0:
        return None
    g = math.gcd(y0, yj)
    k = math.gcd(A0, Aj)
    require(math.gcd(k, L) == 1, 'exact obligation: math.gcd(k, L) == 1')
    require(out(g) == out(k), 'exact obligation: out(g) == out(k)')
    require((M + 1) * h(q0) >= k and (m + 1) * h(qj) >= k, 'exact obligation: (M + 1) * h(q0) >= k and (m + 1) * h(qj) >= k')
    Q = raw // g
    W = F((M + 1) * h(q0) * h(qj) * out(Q), out(k))
    yp = [y0 // g, raw // g, -yj // g]
    H = max(map(abs, yp))
    O = math.prod((out(y) for y in yp))
    require(H * W >= (1 << N) * O, 'exact obligation: H * W >= (1 << N) * O')
    require(W >= h(qj) and W * (m + 1) >= (M + 1) * h(q0), 'exact obligation: W >= h(qj) and W * (m + 1) >= (M + 1) * h(q0)')
    return dict(W=str(W), k=k, Q=Q, q0=str(q0), qj=str(qj), H=H, outside=O, L=L)

def cover(M, m, N, S, T):
    require(2 * T <= 1 << N, 'exact obligation: 2 * T <= 1 << N')
    require(T * (m + 1) <= (M + 1) * 3 ** S, 'exact obligation: T * (m + 1) <= (M + 1) * 3 ** S')
    stats = dict(rays=0, divisor_cells=0, k_checked=0, cheap=0)
    best = None
    best_price = None
    for s in range(N):
        for z in range(S):
            for b, r in list(convergents(3 ** (S - z), 1 << N - s))[:-1]:
                if b <= 0 or r % 2 == 0 or b % 3 == 0:
                    continue
                if s and b % 2 == 0 or (z and r % 3 == 0):
                    continue
                r0, b0 = (r << s, b * 3 ** z)
                Q = (b << N - s) - 3 ** (S - z) * r
                require(Q and math.gcd(Q, 6) == 1 and (math.gcd(r0, b0) == 1), 'exact obligation: Q and math.gcd(Q, 6) == 1 and (math.gcd(r0, b0) == 1)')
                Z, _ = continuous_penalty(M, m, F(b0, r0))
                tau_cap = F(T, r0 * abs(Q)) / Z
                tau_cap = tau_cap.numerator // tau_cap.denominator
                if tau_cap < 1:
                    continue
                stats['rays'] += 1
                for e, d in product(divs(r0), divs(b0)):
                    f, c = (r0 // e, b0 // d)
                    for tau in range(1, tau_cap + 1):
                        if math.gcd(tau, e * c) != 1:
                            continue
                        stats['divisor_cells'] += 1
                        cap = max(F(2 * M * d * tau, e), F(2 * m * f * tau, c), F(4 * T, (M + 1) * e * c * abs(Q)))
                        kcap = cap.numerator // cap.denominator
                        for k in range(1, kcap + 1):
                            if math.gcd(k, f * d * tau) != 1:
                                continue
                            stats['k_checked'] += 1
                            H0 = max(abs(e * k - M * d * tau), d * tau)
                            Hj = max(abs(c * k - m * f * tau), f * tau)
                            price = F((M + 1) * H0 * Hj * abs(Q), out(k))
                            if price >= T:
                                continue
                            stats['cheap'] += 1
                            q0 = F(e * k - M * d * tau, d * tau)
                            qj = F(c * k - m * f * tau, f * tau)
                            row = exact_check(M, m, N, S, q0, qj)
                            require(row is not None and F(row['W']) == price, "exact obligation: row is not None and F(row['W']) == price")
                            require(row['k'] == k and row['Q'] == Q, "exact obligation: row['k'] == k and row['Q'] == Q")
                            require(row['H'] <= (1 << N) * 3 ** S, "exact obligation: row['H'] <= (1 << N) * 3 ** S")
                            if best_price is None or price < best_price:
                                best_price = price
                                best = dict(**row, s=s, z=z, r=r, b=b, e=e, d=d, tau=tau)
    require(best is not None, 'exact obligation: best is not None')
    return dict(M=M, m=m, N=N, S=S, threshold=T, stats=stats, best=best)

def main():
    rows = []
    selected = {'content_27': [(2, 145), (3, 681), (4, 11530)], 'chronology_379': [(3, 7681)], 'prefix_first_4099': [(2, 1700)]}
    for name, original, es in records():
        if name not in selected:
            continue
        ms, ns, ss = hist(es)
        for j, T in selected[name]:
            z = cover(ms[0], ms[j], ns[j], ss[j], T)
            z.update(word=name, j=j)
            rows.append(z)
            print(json.dumps(z), flush=True)
    count = 0
    qs = sorted({F(p, d) for d in range(1, 8) for p in range(-8, 9)})
    for q0, qj in product(qs, repeat=2):
        row = exact_check(7, 13, 15, 10, q0, qj)
        count += row is not None
    (HERE / 'content_price.json').write_text(json.dumps(dict(rows=rows, box_checks=count), indent=2) + '\n')
    print('Independent direct checks', count, flush=True)
if __name__ == '__main__':
    main()
