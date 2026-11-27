"""An exact parameter witness against uniform emptiness of D1/D2.

This is NOT a source word or an M-integral walk. It certifies the specific
failure of the parameter-only repair, with the stronger paired normalization.
"""
from fractions import Fraction as Q
from math import gcd

def log_interval(n, N=240):
    z = Q(n - 1, n + 1)
    lo = 2 * sum((z ** (2 * j + 1) / Q(2 * j + 1) for j in range(N)), Q(0))
    err = 2 * z ** (2 * N + 1) / (Q(2 * N + 1) * (1 - z * z))
    return (lo, lo + err)
H = 37
t = 7715031296794775362837601688
a = 12228035297309831655814100160
r = 201
B = 1 << H
C = B * B - 1
gd = gcd(B + 1, pow(2, a, B + 1) - pow(3, t, B + 1))
gm = gcd(B - 1, pow(2, a, B - 1) + pow(3, t, B - 1))
G = gd * gm
F = C // G
if not (gd, gm, F) == (45812984491, 616318177, 669):
    raise RuntimeError('Failed obligation: (gd, gm, F) == (45812984491, 616318177, 669)')
if not (pow(2, a, B * B - 1) + B * pow(3, t, B * B - 1)) % G == 0:
    raise RuntimeError('Failed obligation: (pow(2, a, B * B - 1) + B * pow(3, t, B * B - 1)) % G == 0')
ln2lo, ln2hi = log_interval(2)
ln3lo, ln3hi = log_interval(3)
delta_lo = a - t * (ln3hi / ln2lo)
delta_hi = a - t * (ln3lo / ln2hi)
if not Q(34, 1000) < delta_lo < delta_hi < Q(35, 1000):
    raise RuntimeError('Failed obligation: Q(34, 1000) < delta_lo < delta_hi < Q(35, 1000)')
if not Q(79, 50) < Q(a, t) < Q(8, 5):
    raise RuntimeError('Failed obligation: Q(79, 50) < Q(a, t) < Q(8, 5)')
if not ln2hi < 1:
    raise RuntimeError('Failed obligation: ln2hi < 1')
if not (200 * t > 21 * (1 << 95) and F < 1 << 10):
    raise RuntimeError('Failed obligation: 200 * t > 21 * (1 << 95) and F < 1 << 10')
if not Q(29, 50) * 85 - Q(21, 50) * H > 33:
    raise RuntimeError('Failed obligation: Q(29, 50) * 85 - Q(21, 50) * H > 33')
if not 33 * (3 ** r - r * 2 ** r) > a * 2 ** r:
    raise RuntimeError('Failed obligation: 33 * (3 ** r - r * 2 ** r) > a * 2 ** r')
if not (a >= t + r * H and r % 2):
    raise RuntimeError('Failed obligation: a >= t + r * H and r % 2')
if not delta_hi < Q(8, 100):
    raise RuntimeError('Failed obligation: delta_hi < Q(8, 100)')
print(dict(H=H, t=t, a=a, r=r, gD=gd, gM=gm, G=G, F=F, delta_interval=('0.034', '0.035'), Omega_lower=95, normalized_D1_margin_lower=33, normalized_D2_pass=True))
print('Scope: arithmetic parameter witness only; no source or M-walk asserted.')
