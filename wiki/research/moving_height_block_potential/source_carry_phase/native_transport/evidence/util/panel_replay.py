from pathlib import Path
import sys, json
from fractions import Fraction as F
from common import OUT, need
from carry_reveal import census, original_control_checks
from native_phase_controls import panel
from moment_norm import uniform_constants
originals = [1723519, 1224961663, 2081751768559, 6852539645233079741799, 7219136416377236271195, (1 << 3000) - 1, 4934522710657]
rows = [panel(x) for x in originals]
if [r['first_boundary_descent'] for r in rows] != [7, 8, 12, 3, 3, 4, 14]:
    raise AssertionError('original panel')
controls = [panel(x, a, sgn) for a, sgn, x in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (5, 1, 27)]]
if any((r['first_boundary_descent'] is not None for r in controls)):
    raise AssertionError('native cycle controls')
carried = [census(4)]
for h, m, r in [(75, 73, 3558041424740990114919), (90, 88, 8261535110399321114279479)]:
    carried.append(census(h, [r + (1 << m) * q for q in range(4, 8)], 'retained conditional cell'))
constants = uniform_constants()
terminal = original_control_checks()
ell = F(158497, 100000)
J = 32
if not (ell ** J - 1) / (ell - 1) * F(11, 4) < 12000000:
    raise AssertionError('fixed 32 horizon constant')
(OUT / 'panel_replay.json').write_text(json.dumps(dict(originals=rows, controls=controls, carry_local=carried, constants=constants, terminal=terminal, fixed32_odd_step_coefficient=12000000), indent=2))
print('PASS retained originals, native controls, exact x27/high-cell debt failures and corrected 32-horizon constant')
