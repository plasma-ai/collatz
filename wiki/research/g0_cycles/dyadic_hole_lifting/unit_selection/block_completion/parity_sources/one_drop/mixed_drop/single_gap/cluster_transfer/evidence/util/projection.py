"""Original bounded zero-slope cluster with distinct fixed points."""
import sys, json
from pathlib import Path
from fractions import Fraction as Q
HERE = Path(__file__).resolve().parent
import source as sgr
word, tau = sgr.mixed_word(10)
src = sgr.literal(word)
h = src['h']
n = src['n']
D = src['D']
K = src['K']
bot = next((i for i in range(40) if word[i] == 1 and h[i + 1] == h[i]))
top = next((i for i in range(K // 3, 2 * K // 3) if word[i] == 3 and h[i] - h[i + 1] == 1))
mid = top + 1
d = h[mid] - h[bot]
A = (1 << d + 1) - 2
tri = {top: A, mid: -A - 1, bot: 1}
canonical = sgr.canonical(src, [top, mid, bot])
sgn = 1 if canonical[top] > 0 else -1
if not all((sgn * canonical[z] == c for z, c in tri.items())):
    raise ArithmeticError('all((sgn * canonical[z] == c for z, c in tri.items()))')
T = sgr.bounded(tri, (bot + 1, bot), -2, 1)
if not (T[bot] == 3 and T[bot + 1] == -2):
    raise ArithmeticError('T[bot] == 3 and T[bot + 1] == -2')
if not 3 * n[bot] - 2 * n[bot + 1] == -D:
    raise ArithmeticError('3 * n[bot] - 2 * n[bot + 1] == -D')
DT = sum((c * n[i] for i, c in T.items()))
if not 3 * DT == (5 * A - 3) * n[mid] - (A + 3) * D:
    raise ArithmeticError('3 * DT == (5 * A - 3) * n[mid] - (A + 3) * D')
phi = Q(A + 3, 5 * A - 3)
if not (phi != Q(1, 5) and phi != -1):
    raise ArithmeticError('phi != Q(1, 5) and phi != -1')
out = dict(seed=10, triangle=[top, mid, bot], pair=[bot + 1, bot], p=-2, q=1, canonical_orientation=sgn, heights=[h[z] for z in [top, mid, bot, bot + 1]], m=1, d=d, A_formula='2^(d+1)-2', lower_slope=0, lower_constant=-1, lower_fixed_point='-1', upper_fixed_point='1/5', projection='T=((5*A-3)/3)*x_mid-(A+3)/3', shift='(A+3)/(5*A-3)', strict=bool(sgr.strip(DT) < D), actual_norm_numerator_bits=sgr.strip(DT).bit_length(), denominator_bits=D.bit_length())
(HERE.parent / 'output/projection.json').write_text(json.dumps(out, indent=2))
print(json.dumps(out))
