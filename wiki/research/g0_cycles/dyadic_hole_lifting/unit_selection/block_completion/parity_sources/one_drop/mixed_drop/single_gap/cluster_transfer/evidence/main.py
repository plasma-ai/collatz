"""Replay finite cluster transfer, failed reductions, unit expansions and reset.

Full deterministic domain; no quick mode. Expected runtime: several minutes.
Exact integer/rational arithmetic through gmpy2; no source theorem is verified.
"""
from pathlib import Path
import json
import subprocess
import sys
from tools import Checker, evidence_parser

EVIDENCE = Path(__file__).resolve().parent
OUTPUT = EVIDENCE / 'output'
CHECKER = Checker()

def require(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)

def run(mode):
    dest = OUTPUT / (mode + '.json')
    dest.unlink(missing_ok=True)
    print('Rebuilding ' + mode, flush=True)
    with (OUTPUT / (mode + '.log')).open('w') as log:
        result = subprocess.run([sys.executable, '-O', str(EVIDENCE / 'util' / (mode + '.py'))],
            stdout=log, stderr=subprocess.STDOUT, check=False)
    require(result.returncode == 0, mode + ': exact obligations pass under optimized Python')
    require(dest.is_file(), mode + ': fresh output exists')
    return json.loads(dest.read_text())

def main():
    evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    witness = json.loads((EVIDENCE / 'assets/witnesses.json').read_text())
    carriers = run('carrier')
    require(len(carriers['controls']) == 4, 'four native integer control cycles retained')
    rows = carriers['sources']
    require([r['seed'] for r in rows] == [10,27,2473], 'three complete declared literal sources')
    for key,total in [('forms',75762), ('connector_prime_tests',593532), ('predicted',477541)]:
        require(sum(r['stats'][key] for r in rows) == total, 'full carrier domain: ' + key)
    require([r['stats']['old_mismatches'] for r in rows] == [55,12,35],
            'all old automatic-transfer failures retained')
    require(all(r['stats']['old_mismatches'] == r['stats']['old_mismatches_predicted_exempt'] for r in rows),
            'every old mismatch is outside its old separation hypotheses')
    require(all(r['wide_scale_stats']['predicted'] > 0 for r in rows),
            'wider-scale transfer predictions checked on every source')
    projection = run('projection')
    require(projection == witness['projection'], 'complete distinct-fixed-point counterexample rebuilt')
    repairs = run('repairs')
    require(repairs['stats'] == dict(projected_pairs=2000, wrap_forms=17864, large_nonzero_post=122),
            'complete affine-repair and post-closing failure domains')
    require(repairs['large_nonzero_post_witness'] == witness['large_nonzero_post'],
            'complete span-one large-binary-content counterexample rebuilt')
    units = run('unit_expansion')
    require([units['stats'][key] for key in ('clusters','terms','zero_groups_removed')] == [1123,4410,87],
            'complete pure-unit interface and exact zero-subsum deletion domain')
    reset = run('reset')
    require(reset['stats'] == dict(forms=3480, reset_verified=3480, ternary_transfer_and_expansion_verified=3480),
            'complete zero-lower-cluster affine reset domain')
    return CHECKER.finish()

if __name__ == '__main__':
    sys.exit(main())
