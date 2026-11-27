"""Replay exact affine congruence and half-boundary repair claims.

Run uv run --no-sync python
wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/affine_repairs/evidence/main.py
as one command. Exact integers and rationals, standard Python, gmpy2 and tools.
Full finite check, below one minute and four GiB. No infinite supplier checked.
"""
import json
from pathlib import Path
import subprocess
import sys
from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
OUT = BASE/'output'
CHECKER = Checker(quiet=True)


def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


def run(name):
    result = subprocess.run(
        [sys.executable, *(['-O'] if sys.flags.optimize else []),
         str(BASE/'util'/(name+'.py'))], capture_output=True, text=True,
        check=False)
    (OUT/(name+'.log')).write_text(result.stdout+result.stderr)
    if result.returncode:
        print(result.stderr, file=sys.stderr)
    need(result.returncode == 0, name+': all exact obligations')
    print(name+': passed', flush=True)
    path = OUT/(name+'.json')
    return json.loads(path.read_text()) if path.exists() else None


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUT.mkdir(exist_ok=True)
    row = run('matching_gap')
    need([(row[k]['cuts'], row[k]['old_mod'], row[k]['actual_mod'],
           row[k]['actual_residue']) for k in ('simple','actual_61')]
         == [([0,3,5,8],1,5,3),([0,21,417,438],1,5,0)],
         'both exact mismatched-modulus counterexamples')
    row = run('repairs')
    need([(row['congruences'][k]['constraints'],row['congruences'][k]['empty'])
          for k in ('actual_61','actual_179')] == [(5408,0),(15896,497)],
         'selected actual content constraints have their exact scopes')
    need(all(r['rotations']==r['failed_rotations'] and r['residual']=='7'
             and r['forcing_one_repair_decodes'] for r in row['barycentre'].values()),
         'all canonical barycentre cuts have the forcing-seven boundary')
    need([row['barycentre'][k]['source_min_floor'] for k in ('actual_61','actual_179')]
         == [160,1024], 'exact minimum intervals of both retained sources')
    row = run('two_transfer_complete')
    names = ('coprime_contents_61','sparse_certificates_179')
    for name, counts, queries in zip(names, ((417,661),(1224,1940)), (364963,3154523)):
        result = row[name]
        need((result['k'],result['e'])==counts and len(result['patterns'])==16
             and result['repairs']==0
             and sum(p['queries'] for p in result['patterns'])==queries,
             name+': complete two-transfer exclusion')
    row = run('tail_rigidity')
    need([(row[k]['first_excluded_prefix'],row[k]['largest_excluded_tail'],
           row[k]['first_tail_sum']) for k in names]
         == [(116,301,481),(330,894,1409)], 'all-tail exclusion thresholds')
    row = run('count_resonance')
    need([row[k]['pairs'] for k in names] == [[[417,661]],[[1224,1940]]],
         'all shorter denominator-retaining count pairs')
    need([row[k]['q_bits'] for k in names] == [652,1927],
         'exact reduced denominators distinguish the two calibrations')
    run('controls')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
