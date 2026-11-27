"""Complete three-center search below a proved primitive price threshold.

No independent center-height cutoff: Wstar<T implies H1*H2<T and,
with h12=out(gcd(w1*m1+u1,w2*m2+u2)),
(M+1)*H0*H1*H2<T*h12. These necessary bounds cover every triple.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
from chain_checks import WORDS, history, out, rationals_by_height, relation
HERE = Path(__file__).resolve().parents[1] / 'output'
import sys
BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'packet_trees/evidence/util'))
from common import require

def cover(word, cuts, T):
    w = next((w for w in WORDS if w['name'] == word))
    ms0, ns0, ss0 = history(w['edges'])
    ms, ns, ss = ([v[i] for i in cuts] for v in (ms0, ns0, ss0))
    sourcecap = (T * (ms[2] + 1) - 1) // (ms[0] + 1)
    by = rationals_by_height(T - 1)
    pools = []
    for m in ms:
        pools.append([[(p, d, m * d + p) for p, d in row if m * d + p > 0] for row in by])
    source_rows = {}

    def source_row(H):
        if H not in source_rows:
            pairs = [(p, H) for p in range(-H, H + 1) if math.gcd(p, H) == 1]
            pairs += [(p, d) for d in range(1, H) for p in (-H, H) if math.gcd(p, d) == 1]
            source_rows[H] = [(p, d, ms[0] * d + p) for p, d in pairs if ms[0] * d + p > 0]
        return source_rows[H]
    counts = dict(endpoint_pairs=0, source_trials=0, base_passes=0, cheap=0, nondegenerate=0)
    best = best_live = best_two_active = None
    for h1 in range(1, T):
        for h2 in range(1, (T - 1) // h1 + 1):
            base = (ms[0] + 1) * h1 * h2
            for p1, d1, n1 in pools[1][h1]:
                for p2, d2, n2 in pools[2][h2]:
                    counts['endpoint_pairs'] += 1
                    h12 = out(math.gcd(n1, n2))
                    cap0 = min(sourcecap, (T * h12 - 1) // base)
                    for h0 in range(1, cap0 + 1):
                        for p0, d0, n0 in source_row(h0):
                            counts['source_trials'] += 1
                            h = math.gcd(n0, h12)
                            if base * h0 >= T * h:
                                continue
                            counts['base_passes'] += 1
                            L = math.lcm(d0, d1, d2)
                            A = [L // d * n for d, n in ((d0, n0), (d1, n1), (d2, n2))]
                            Q = [(A[i + 1] << ns[i + 1] - ns[i]) - 3 ** (ss[i + 1] - ss[i]) * A[i] for i in range(2)]
                            active = [q for q in Q if q]
                            price = F(base * h0 * math.prod((out(q) for q in active)), h ** (len(active) + 1))
                            if price >= T:
                                continue
                            counts['cheap'] += 1
                            qs = [F(p, d) for p, d in ((p0, d0), (p1, d1), (p2, d2))]
                            z = relation(ms, ns, ss, qs)
                            require(F(z['Wstar']) == price, "exact obligation: F(z['Wstar']) == price")
                            row = dict(centers=list(map(str, qs)), common_outside=h, **z)
                            if best is None or price < F(best['Wstar']):
                                best = row
                            if not z['zeros']:
                                counts['nondegenerate'] += 1
                                if best_live is None or price < F(best_live['Wstar']):
                                    best_live = row
                                if len(active) == 2 and (best_two_active is None or price < F(best_two_active['Wstar'])):
                                    best_two_active = row
    return dict(word=word, cuts=cuts, banks=ms, N=ns[-1], S=ss[-1], threshold=T, counts=counts, best=best, best_nondegenerate=best_live, best_two_active=best_two_active)

def main():
    rows = []
    for word, cuts, T in [('content_27', [0, 1, 2], 64), ('content_27', [0, 1, 3], 194), ('content_27', [0, 2, 3], 194), ('regular_ramp', [0, 1, 2], 64), ('shallow_burst', [0, 1, 2], 64)]:
        row = cover(word, cuts, T)
        rows.append(row)
        print(json.dumps(row), flush=True)
        (HERE / 'joint_cover.json').write_text(json.dumps(rows, indent=2) + '\n')
if __name__ == '__main__':
    main()
