"""Certify the rounded constant and replay the charged selection witnesses."""
from paths import ROOT, OUT, ASSETS
from checks import require
import json
import sys
from fractions import Fraction as F
from pathlib import Path
from return_cf import mod
from endpoint_centers import JOINT, H, build, price
ln2, ln3 = mod.ln_brackets(100)
lo, hi = (ln3[0] / ln2[1], ln3[1] / ln2[0])
scale = 10 ** 20

def down(x):
    return F((x * scale).numerator // (x * scale).denominator, scale)

def up(x):
    return -down(-x)
require((F(720) / down(ln2[0])) ** 100 < 2 ** 119 * down(lo) ** 1330, '(F(720) / down(ln2[0])) ** 100 < 2 ** 119 * down(lo) ** 1330')
require((F(720) / up(ln2[1])) ** 100 > 2 ** 118 * up(hi) ** 1330, '(F(720) / up(ln2[1])) ** 100 > 2 ** 118 * up(hi) ** 1330')
data = json.loads((JOINT / 'separated_loss/pointwise_paths/evidence/assets/slow_clock_path.json').read_text())
M = int(data['source'])
es = [tuple((int(e[k]) for k in ('D', 'K', 'C'))) for e in data['sequence']]
controls = json.loads((ASSETS / 'alignment_witnesses.json').read_text())
for ctl in controls:
    j = ctl['j']
    ms, ns, ss, us, ts = build(M, es[:j])
    x = ctl['best_before_alignment']
    e, s, w = (x['e'], x['s'], x['w'])
    b, r, Q = (int(x['b']), int(x['r']), int(x['Q']))
    d = (1 << s) * r
    u = ms[e] * 3 ** w * b - ms[j] * d
    q0, qj = (us[e] - M, F(u, d))
    got = price(M, ms[j], ns[j], ss[j], q0, qj)
    W = int(got['paid'])
    pre = (M + 1) * H(q0) * d * abs(Q)
    require(int(got['Q']) == Q and W == int(x['W']) and (pre == int(x['pre_W'])), "int(got['Q']) == Q and W == int(x['W']) and (pre == int(x['pre_W']))")
    require(pre ** 100 < 1 << 99 * ns[j], 'pre ** 100 < 1 << 99 * ns[j]')
    require(W > 1 << ns[j], 'W > 1 << ns[j]')
print('certified 1.18 < c* < 1.19; all three omission witnesses replayed from the unchanged integer source')
