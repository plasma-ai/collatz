"""Exact native paired-source family and uniform full-carry drift constant.
The bit-length guard H(x)=H(x') is retained. Infinitely many parameters
meet a strict interior guard by irrational rotation; that is a written
argument, not inferred from this finite replay.
"""
from pathlib import Path
from fractions import Fraction as F
import sys, json
from common import OUT, raw_block, need
from moment_norm import q, delta, power_bounds
alpha = F(1, 32)
a2 = power_bounds(F(2), 1, 32)
a3 = power_bounds(F(3), 1, 32)
theta = (q[0] / (1 + q[0]), q[1] / (1 + q[1]))
rhi = a2[1] * (1 - theta[0] + theta[0] / a3[0])
coefficient = alpha * (F(3, 16) * delta[1] + (1 + delta[1]) / 3) + 12000 * (rhi - 1)
need(coefficient < F(-61909, 50000), 'uniform paired native full-carry drift coefficient below -1.23818')
need(5 - F(275 * 2 ** 72, 3 ** 52) > 1, 'both first-boundary R>=1 at r=6')
need(F(2 ** 80, 3 ** 53) < 1, 'forced second-state Z<=1 at r=6')
need(3 ** 8 > 2 ** 12, 'R increases and Z decreases in the family')
need(pow(3, 64, 256) == 1 and pow(3, 48, 256) == 193, 'r progression preserves terminal data')
for aa, expected in [(83, [0, 1, 1, 1, 0, 1]), (99, [0, 1, 1, 1, 1, 0])]:
    nn = (aa * 193 - 5) % 256
    word = []
    for _ in range(6):
        b = nn & 1
        word.append(b)
        nn = (3 * nn + 1) // 2 if b else nn // 2
    need(word == expected and nn % 4 == 2, 'complete terminal residue proof')
rows = []
for r in range(6, 159, 8):
    N = 12 * r
    h = N + 6
    k = 8 * r + 4
    x = 83 * (1 << N) - 5
    xx = 99 * (1 << N) - 5
    y, t, A, last = raw_block(x, h, 3, 1)
    yy, tt, AA, last2 = raw_block(xx, h, 3, 1)
    need((t, A, tt, AA) == (k, h + 1, k, h + 1), 'actual first-boundary clocks and counts')
    need(y == (83 * 3 ** k - 259) // 128 and yy == (99 * 3 ** k - 275) // 128, 'actual native endpoint formulas')
    need((x.bit_length() - 1, xx.bit_length() - 1) == (h, h), 'original source heights')
    need(3 ** k > 1 << h + 1 and 100 * k < 99 * h, 'unchanged original core power/count guards')
    C = (y << A) - 3 ** t * x
    CC = (yy << AA) - 3 ** tt * xx
    need(C == 5 * 3 ** k - 259 * (1 << N) and CC == 5 * 3 ** k - 275 * (1 << N), 'full original carries')
    H = (3 ** k * x).bit_length() - 1 - A
    HH = (3 ** k * xx).bit_length() - 1 - AA
    need(H >= h and HH >= h, 'original homogeneous height guards')
    b = (3 * y + 1) // 2 & 1
    bb = (3 * yy + 1) // 2 & 1
    need(b + bb == 1, 'opposite next native proper bits')
    R = F(C, 3 ** k) + F(1 << A, 3 ** (k + 1))
    RR = F(CC, 3 ** k) + F(1 << AA, 3 ** (k + 1))
    Z = F(1 << A + 1, 3 ** (k + 1))
    need(R > 1 and RR > 1 and (0 < Z < 1) and (R - RR == F(3, 16) * Z), 'exact forced-state pair geometry')
    g = F(83 * 3 ** k, 128)
    L = g.numerator.bit_length() - g.denominator.bit_length()
    while F(1 << max(L, 0), 1 << max(-L, 0)) > g:
        L -= 1
    while F(1 << max(L + 1, 0), 1 << max(-(L + 1), 0)) <= g:
        L += 1
    interior = F(4, 3) * (1 << L) <= g <= F(3, 2) * (1 << L)
    if interior:
        need(H == HH == L, 'strict interior guard gives common homogeneous height')
    rows.append(dict(r=r, h=h, k=k, H=H, HH=HH, common_height=H == HH, interior_guard=interior, first_next_bits=[b, bb], source_forms=['83*2^(12r)-5', '99*2^(12r)-5']))
need(any((z['interior_guard'] for z in rows)), 'finite nonempty strict-guard sample')
output = dict(alpha='1/32', uniform_coefficient_upper=str(coefficient), coefficient_upper=float(coefficient), r_alpha_upper=float(rhi), base_R_lower=str(5 - F(275 * 2 ** 72, 3 ** 52)), base_Z_upper=str(F(2 ** 80, 3 ** 53)), rows=rows, standing='Exact author proof constants and native replay; uniform cancellation requires common height. No global source cover.')
(OUT / 'paired_family.json').write_text(json.dumps(output, indent=2))
print(json.dumps({k: v for k, v in output.items() if k not in ('rows', 'uniform_coefficient_upper')}))
print('common heights', [(z['r'], z['H'], z['interior_guard']) for z in rows if z['common_height']])
