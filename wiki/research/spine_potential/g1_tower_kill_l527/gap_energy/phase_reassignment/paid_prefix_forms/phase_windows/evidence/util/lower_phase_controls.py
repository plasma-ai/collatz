"""Packing-frame operation on stair14 and the two controls, with their charts.
Source N_a = q^a u0 - 1; signed (ones or zeros) runs in the terminal window."""
import json, math
from fractions import Fraction as F
from lower_phase import rows, prefix, run_in, OUTPUT
P_PRICE = F(1, 100)
def packing(name, s, q=3, sign=1):
    rs = rows(name); res = []
    for j in range(1, len(rs)+1):
        u0, ts, K, P, v = prefix(rs, j, q, sign)
        r = rs[j-1]; Kp = K - r['k']
        lo, hi = Kp + r['C'].bit_length(), K
        lit = max(0, r['k'] - r['C'].bit_length() - s)
        best = (None, F(-10**9)); N = u0; at_lit = None
        for a in range(0, P+1):
            o, z = run_in(N - 1, lo, hi)
            if a == P: at_lit = (o, z)
            val = max(0, max(o, z) + 1 - s) - P_PRICE*a
            if val > best[1]: best = ((a, o, z), val)
            N *= q
        res.append(dict(j=j, K=K, P=P, log2u0=round(math.log2(u0), 1), literal_reward=lit,
                        literal_value=float(lit - P_PRICE*P), runs_at_literal=at_lit,
                        best=best[0], best_value=float(best[1])))
    return res
out = {'stair14': packing('stair14', 8), 'negative_stair8': packing('stair8_q3_s-1', 8, 3, -1),
       'five_stair8': packing('stair8_q5_s1', 8, 5, 1)}
(OUTPUT/'lower_phase_controls.json').write_text(json.dumps(out,indent=1,default=str)+'\n')
for k, v in out.items():
    print(k)
    for r in v: print('  ', r)
