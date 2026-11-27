"""Certify the entire retained finite profile along one negative test point."""
import json
from fractions import Fraction as F
from pathlib import Path
from util.steering_core import expand, p3, profile_step, ti, T, ZERO, retained_profile
HERE = globals().get('WORK', Path(__file__).resolve().parent.parent / 'output')
raw = retained_profile()
profile = tuple(sorted(set(raw.values())))
cycle_sets = {'minus1': {-1}, 'minus5': {-5, -7, -10}, 'minus17': {-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34}, 'plus1': {1, 2}}

def which(y):
    if y.denominator != 1:
        return None
    return next((name for name, c in cycle_sets.items() if y in c), None)
x0 = -50425
vals = [p3(e) * x0 + d for e, d in map(expand, profile)]
st = profile
x = x0
hit = None
all_cycles = False
for t in range(10000):
    if t in (0, 128, 5007):
        if not all((p3(e) * x + d == y for (e, d), y in zip(map(expand, st), vals))):
            raise ArithmeticError('all((p3(e) * x + d == y for (e, d), y in zip(map(expand, st), vals)))')
    if ZERO in st:
        hit = t
        break
    if all((which(y) is not None for y in vals)) and x in cycle_sets['minus5']:
        all_cycles = True
        break
    p = x & 1
    st = profile_step(st, p)
    vals = [T(y) for y in vals]
    x = ti(x)
    if t % 1000 == 999:
        print('clock', t + 1, 'remaining', sum((which(y) is None for y in vals)), flush=True)
out = {'x0': x0, 'distinct_states': len(profile), 'offset_count': len(raw), 'hit': hit, 'clock': t, 'all_cycles': all_cycles}
if all_cycles:
    from collections import Counter
    out['basins'] = dict(Counter((which(y) for y in vals)))
    before = st
    x_before = x
    ys_before = vals[:]
    for k in range(66):
        if not ZERO not in st:
            raise ArithmeticError('ZERO not in st')
        st = profile_step(st, x & 1)
        vals = [T(y) for y in vals]
        x = ti(x)
    if not (x == x_before and vals == ys_before):
        raise ArithmeticError('x == x_before and vals == ys_before')
    out['defect_drifts'] = dict(Counter((ns[0] - s[0] for ns, s in zip(st, before))))
    out['certified_no_later_merge'] = True
    if not all((ns[0] == s[0] for ns, s, y in zip(st, before, vals) if which(y) == 'minus5')):
        raise ArithmeticError("all((ns[0] == s[0] for ns, s, y in zip(st, before, vals) if which(y) == 'minus5'))")
    out['cycle_entry_states'] = [dict(state=s, y=str(y), basin=which(y)) for s, y in zip(before, ys_before)]
print(json.dumps({k: v for k, v in out.items() if k != 'cycle_entry_states'}), flush=True)
(HERE / 'full_shadow.json').write_text(json.dumps(out, indent=2) + '\n')
