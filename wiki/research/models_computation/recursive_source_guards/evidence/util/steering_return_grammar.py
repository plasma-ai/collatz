"""Reconstruct the supplied return grammar and exhibit an original exit guard."""
from pathlib import Path
import json
from util.steering_guard_steering import require, lift_odd_power, steer
from util.steering_words import wm, play, A
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')
Hs = ['EEOOOOOOOOOOEEEOOOEOEE', 'EEOOOOOOOOOEEOOEOOEOEE']
Ds = ['OOOOOOOOOOOOEOEEEEEEEO', 'OOOOOOOOOOOEOOEEEEEEEO']
Bs = [6867833, 6886265]
guards = [2469887, 4007935]
for H, D, B, m in zip(Hs, Ds, Bs, guards):
    a, c, h = wm(H)
    b, d, j = wm(D)
    require(h == j == 2 ** 22 and a == b == 4782969 and (d == B), 'return maps')
    require(c - a == 3 * d - h, 'known upper return identity')
    for q in (0, 1, 7):
        mm = m + 2 ** 22 * q
        driver = play(D, mm)[-1]
        known = play(H, 3 * mm - 1)[-1]
        require(known == 3 * driver - 1, 'native return')
F, G = ('OEEOEEEEOEO', 'EOEEOEOOOEE')
a, c, h = wm(F)
b, d, j = wm(G)
require(h == j == 2048 and 3 * a == b == 243 and (c - a == d == 1810), 'absorber map')
for m in (1754, 1754 + 2048):
    require(play(F, 3 * m - 1)[-1] == play(G, m)[-1], 'native absorber')
z0, zmod = (38910, 2 ** 17)
aa, cc, hh = wm(A)
m0 = (aa * (27 * z0 - 10) + cc) // hh
increment = 27 * aa
lift = (4 - m0) * pow(increment, -1, 8) % 8
z = z0 + zmod * lift
mm = (aa * (27 * z - 10) + cc) // hh
require(mm % 8 == 4, 'uncovered driver residue')
require(all((mm % 2 ** 22 != r for r in guards)) and mm % 2048 != 1754, 'supplied grammar misses exit')
U = (32 * z - 13) % 2 ** 25
k = lift_odd_power(U, 25)
require(k % 8 == 5, 'original five-letter entry retained')
classes = sorted((k + 2 ** 23 * j for j in range(9) if (k + 2 ** 23 * j) % 18 in (5, 11)))
require(len(classes) == 2 and min(classes) > 3 * 24, 'large native ordinary originals')
v = mm // 4
require(play('EE', mm)[-1] == v and play('OO', 3 * mm - 1)[-1] == 27 * v - 1, 'literal uncovered departure')
require(v != 27 * v - 1, 'no merger on the two-letter departure')
out = dict(H=Hs, D=Ds, B=Bs, return_guards=guards, F=F, G=G, absorber_guard=1754, uncovered_driver_class=[4, 8], entry_z_class=[z, 2 ** 20], U_guard=[U, 2 ** 25], k_classes=classes, k_modulus=9 * 2 ** 23, uncovered_successor_pair='(known,target)=(27v-1,v), v odd', generic_curve_steering=steer((1, -1)))
(HERE / 'return_grammar.json').write_text(json.dumps(out, indent=2) + '\n')
print('Supplied return and absorber words verified. Actual original exit classes:', classes, 'mod', 9 * 2 ** 23)
print('m=4 mod8 is not in the supplied grammar; after EE/OO, known=27*target-1.')
