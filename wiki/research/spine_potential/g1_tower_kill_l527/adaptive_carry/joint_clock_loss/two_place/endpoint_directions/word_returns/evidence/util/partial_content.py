"""First test of the proper-source-content repair on the same integer history."""
from paths import ROOT, OUT, ASSETS
from checks import require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from endpoint_centers import JOINT, H, build, price, lg
from selection import proper_convergents

def formula_check(M, es):
    ms, ns, ss, us, ts = build(M, es[:8])
    j = 8
    count = ternary = 0
    for e in range(4):
        m = ms[e]
        q0 = us[e] - M
        L, T = (ns[j] - ns[e], ss[j] - ss[e])
        for g in sorted({1, m, math.gcd(m, 5)}):
            h = m // g
            for s in range(4):
                for z in range(3):
                    for w in range(4):
                        if z * w or T + z - w <= 0:
                            continue
                        for b in range(1, 9):
                            for r in range(1, 9):
                                if math.gcd(r, 6 * g) != 1 or math.gcd(b, 3 * h * r) != 1 or (s and b % 2 == 0):
                                    continue
                                d = (1 << s) * 3 ** z * r
                                u = g * 3 ** w * b - ms[j] * d
                                require(math.gcd(u, d) == 1, 'math.gcd(u, d) == 1')
                                P = h * 3 ** (T + z - w) * r
                                Q = (1 << L - s) * b - P
                                pp = price(M, ms[j], ns[j], ss[j], q0, F(u, d))
                                require(pp and int(pp['P']) == P and (int(pp['Q']) == Q), "pp and int(pp['P']) == P and (int(pp['Q']) == Q)")
                                require(int(pp['paid']) == (M + 1) * H(q0) * max(abs(u), d) * abs(Q), "int(pp['paid']) == (M + 1) * H(q0) * max(abs(u), d) * abs(Q)")
                                count += 1
                                ternary += z > 0
    return dict(global_pairs=count, with_ternary_denominator=ternary)

def run(j=8):
    data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
    M = int(data['source'])
    es = [tuple((int(e[k]) for k in ('D', 'K', 'C'))) for e in data['sequence'][:j]]
    ms, ns, ss, us, ts = build(M, es)
    N, S = (ns[j], ss[j])
    threshold = 1 << 99 * N // 100
    records = []
    for kind in ('full', 'unit', 'bank_gcd', 'gcd_5', 'gcd_19', 'gcd_25', 'gcd_95'):
        count = passes = cheap = checked = 0
        best = None
        cells = 0
        for e in range(j):
            m = ms[e]
            g = math.gcd(m, int(kind[4:])) if kind.startswith('gcd_') else {'full': m, 'unit': 1, 'bank_gcd': math.gcd(m, ms[j])}[kind]
            h = m // g
            L, T = (N - ns[e], S - ss[e])
            q0 = us[e] - M
            cost = (M + 1) * H(q0)
            if cost >= threshold:
                continue
            for s, w in [(s, 0) for s in range(L)] + [(0, w) for w in range(1, T)]:
                if cost * (1 << s) >= threshold:
                    continue
                A, B = (L - s, T - w)
                num, den = (h * 3 ** B, 1 << A)
                cells += 1
                for b, r, Q, an in proper_convergents(num, den):
                    count += 1
                    if b < 1 or math.gcd(r, 6 * g) != 1 or math.gcd(b, 3 * h) != 1 or (s and b % 2 == 0):
                        continue
                    require(Q and math.gcd(Q, 6) == 1 and (math.gcd(b, r) == 1), 'Q and math.gcd(Q, 6) == 1 and (math.gcd(b, r) == 1)')
                    if F(cost * (1 << L), an + 2) >= threshold:
                        continue
                    passes += 1
                    d = (1 << s) * r
                    u = g * 3 ** w * b - ms[j] * d
                    require(math.gcd(u, d) == 1, 'math.gcd(u, d) == 1')
                    W = cost * max(abs(u), d) * abs(Q)
                    if W < threshold:
                        cheap += 1
                    if best is None or W < int(best['W']):
                        pp = price(M, ms[j], N, S, q0, F(u, d))
                        require(int(pp['paid']) == W and int(pp['P']) == h * 3 ** B * r and (int(pp['Q']) == Q), "int(pp['paid']) == W and int(pp['P']) == h * 3 ** B * r and (int(pp['Q']) == Q)")
                        checked += 1
                        best = dict(e=e, s=s, w=w, g=str(g), h=str(h), b=str(b), r=str(r), Q=str(Q), W=str(W), J_over_N=lg(W) / N, a_next=an)
        records.append(dict(kind=kind, cells=cells, convergents=count, next_threshold_passes=passes, cheap=cheap, global_formula_checks=checked, best_screen_survivor=best))
    ans = dict(j=j, N=N, S=S, source=M, source_unchanged=True, records=records, formula_check=formula_check(M, es), scope='all prefixes; s-axis and w-axis; z=0; g=m_e,1,gcd(m_e,m_j),gcd(m_e,t) for t=5,19,25,95')
    (OUT / 'partial_content.json').write_text(json.dumps(ans, indent=2) + '\n')
    print(json.dumps(ans, indent=1))
if __name__ == '__main__':
    sys.set_int_max_str_digits(1000000)
    run()
