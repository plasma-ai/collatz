"""Exact witnesses against history-uniform finite absorption hazards."""
from paths import OUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import json
from heads import heads
rows = []
for t in (2, 3, 8, 32, 128):
    z = F(4 ** t - 7, 3 * 4 ** t)
    minimum = F(4 ** t - 1, 3 * 4 ** t)
    if not (0 < z < minimum and (not heads(z, 0))):
        raise RuntimeError('0 < z < minimum and (not heads(z, 0))')
    rows.append(dict(t=t, z=str(z), omega_minimum=str(minimum)))
negative = []
for D, K in ((4, 8), (8, 16), (12, 24), (32, 64), (64, 128)):
    M = 2 * F(3, 2) ** K
    if not M > F(2 ** D - 1, 3):
        raise RuntimeError('M > F(2 ** D - 1, 3)')
    negative.append(dict(D=D, K=K, M=str(M), offset_bound=str(F(2 ** D - 1, 3))))
out = dict(positive_unabsorbed_p_rays=rows, zero_conditional_hazard=negative)
(OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
print('Exact positive and negative companion fixtures pass.')
