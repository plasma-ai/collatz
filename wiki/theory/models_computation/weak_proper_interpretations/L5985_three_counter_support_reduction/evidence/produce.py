"""Optional unbounded-real necessary search; UNKNOWN is not infeasibility."""

from pathlib import Path
import argparse
import json
import sys
import z3

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--timeout-ms', type=int, default=30000)
parser.add_argument('--outdir', type=Path, default=HERE / 'output')
args = parser.parse_args()
if args.timeout_ms < 1:
    parser.error('timeout must be positive')
source = HERE.parent.parent / 'L5346_counter_joint_state_criterion/evidence/util'
sys.path.insert(0, str(source))
from sparse_formula import build

data = json.loads((HERE / 'assets/necessary_formula.json').read_text())
cfg = data['config']
s, syms = build(cfg)
w, use, region, v = (syms[k] for k in ('weights', 'support', 'region', 'potential'))
for i in range(3):
    good = [
        z3.And(region[j], w[1][i][j] + v[j] >= v[i] + z3.RealVal('7/12'))
        for j in range(3)
    ]
    needed = (
        z3.And(*[z3.Implies(use[1][i][j], good[j]) for j in range(3)])
        if i == 0
        else z3.Or(*[z3.And(use[1][i][j], good[j]) for j in range(3)])
    )
    s.add(z3.Implies(region[i], needed))
s.add(
    z3.Implies(
        z3.And(use[0][0][0], z3.Not(use[0][0][1]), z3.Not(use[0][0][2]), use[1][0][0]),
        w[0][0][0] + w[1][0][0] >= z3.RealVal('4/9'),
    )
)

s.add(
    z3.Or(
        *[
            z3.And(
                *[
                    use[b][i][j] == bool(q[b][i] >> j & 1)
                    for b in (0, 1)
                    for i in range(3)
                    for j in range(3)
                ]
            )
            for q in data['profiles']
        ]
    )
)
s.set(timeout=args.timeout_ms, random_seed=8538)
status = s.check()
result = {
    'status': str(status),
    'comparison_count': len(cfg['comparisons']),
    'profile_count': len(data['profiles']),
    'scope': 'Finite necessary problem only.',
}
if status == z3.unknown:
    result['reason'] = s.reason_unknown()
elif status == z3.sat:
    m = s.model()
    result['initial'] = [str(m.eval(x, model_completion=True)) for x in syms['initial']]
    result['weights'] = [
        [[str(m.eval(x, model_completion=True)) for x in row] for row in mat]
        for mat in w
    ]
    result['supports'] = [
        [
            [
                j
                for j, x in enumerate(row)
                if z3.is_true(m.eval(x, model_completion=True))
            ]
            for row in mat
        ]
        for mat in use
    ]
    result['warning'] = 'Proposed fit only; independently replay before use.'
args.outdir.mkdir(parents=True, exist_ok=True)
(args.outdir / 'necessary_search.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
