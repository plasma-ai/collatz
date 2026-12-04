"""Reconstruct the selected (3^53,-2^84) vertex on stair14 with its whole circuit paid,
the seed-21819 phase-stripping control, and the selection floor of every vertex."""
import json, math, sys
from pathlib import Path
sys.set_int_max_str_digits(0)
HERE = Path(__file__).parent
from lower_phase import rows, prefix, phi_multi, out, lg, OUTPUT
from ledger_checks import need
EPS = 1/64; ALPHA = math.log2(3)
rs = rows('stair14'); u0, ts, K, P, v = prefix(rs, 14)
x = 3**P*u0; t = sum(ts); z = v << K
need(x+t==z and math.gcd(x,t)==1,'complete primitive source')
phi_o, _ = phi_multi([x] + ts + [-z])
res = dict(K=K, P=P, phi_original=phi_o, deltaK=(1-3*ALPHA/5)*K)
best = None
for sgn in (1, -1):
    h = sgn * out(x) * 2**84 * 3**213
    a, b = x - h, z - h
    tri = [[x, -h, -a], [a, t, -b], [h, b, -z]]
    ph = [phi_multi(c) for c in tri]
    gs = [math.gcd(*c) for c in tri]
    norm0 = [[w//g for w in c] for c, g in zip(tri, gs)]
    D = phi_o - sum(p for p, _ in ph); S = sum(hh for _, hh in ph)
    rewards = [p - EPS*hh for p, hh in ph]
    sel = [i for i, r in enumerate(rewards) if r > 0]
    sel_price = phi_o - sum(rewards[i] for i in sel) if sel else phi_o - max(rewards)
    small = [c if max(abs(w) for w in c).bit_length() < 200 else None for c in norm0]
    rec = dict(sign=sgn, full_price=D + EPS*S, D=D, S=S, vertex_phi=[p for p, _ in ph], vertex_logH=[hh for _, hh in ph],
               vertex_rewards=rewards, selected=sel, selected_price=sel_price,
               small_vertices=[[str(w) for w in c] if c else None for c in small])
    res[f'h_sign_{sgn}'] = rec
# Pure mixed-power family: reward sup over the declared box (only a finite diagnostic ordering is claimed)
fam = []
for bb in range(1, 400):
    a2 = round(bb*ALPHA)
    for aa in (a2-1, a2, a2+1):
        if aa < 1: continue
        d = 3**bb - 2**aa
        H = max(3**bb, 2**aa)
        phi = lg(H) - lg(abs(d))  # gcd 1, out(3^b)=out(2^a)=1, d coprime to 6
        fam.append((phi - EPS*lg(H), bb, aa, phi))
fam.sort(reverse=True)
res['mixed_power_top5_box_b_lt_400'] = fam[:5]
# Seed 21819 control: same normalized phase, uncharged stripping fails
need(9*5455+1==8*6137 and 9*6137+63==2048*27,'seed rows')
need(3**4*5455+9+8*63==(2**14)*27,'seed complete prefix')
t1, t2 = 9*1, 8*63
res['seed21819'] = dict(out_t1_plus_t2=out(t1+t2), uncharged_floor=8*out(63), fails=out(t1+t2) < 8*out(63))
(OUTPUT/'mixed_family.json').write_text(json.dumps(res, indent=1, default=str))
print(json.dumps({k: (v if not isinstance(v, dict) else {kk: vv for kk, vv in v.items() if kk not in ('small_vertices',)}) for k, v in res.items()}, indent=1, default=str)[:4000])
