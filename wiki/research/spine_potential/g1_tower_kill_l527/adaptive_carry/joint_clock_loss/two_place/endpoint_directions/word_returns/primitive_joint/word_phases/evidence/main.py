"""Replay complete-word, center-price and moving-form finite controls.

All twelve probes run sequentially from retained inputs. Integer and Fraction
arithmetic carry the checks; logarithms rank examples only. Universal
statements have separate algebraic proofs. No infinite supplier is checked.
"""
from pathlib import Path
import json
import os
import subprocess
import sys
import traceback

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
ROOT = next(parent for parent in HERE.parents if (parent / 'pyproject.toml').is_file())
NAMES = ('skeleton_checks', 'phase_tests', 'residue_tests', 'smooth_controls',
         'extra_places', 'moving_pencil', 'word_phase', 'sharp_tolls',
         'pd_completion', 'burst_centers', 'coupling', 'skeleton_witnesses')


def read(name):
    return json.loads((OUT / (name+'.json')).read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    verdict = Checker()
    OUT.mkdir(exist_ok=True)
    env = dict(os.environ)
    env['PYTHONPATH'] = str(ROOT) + os.pathsep + env.get('PYTHONPATH', '')
    env['PYTHONINTMAXSTRDIGITS'] = '1000000'
    flags = ['-O'] if sys.flags.optimize else []
    try:
        for name in NAMES:
            print('Checking', name, flush=True)
            # Isolate the enlarged-place probe's changes to imported helpers.
            result = subprocess.run([sys.executable, *flags, str(HERE/'util'/(name+'.py'))],
                                    cwd=ROOT, env=env, capture_output=True, text=True)
            if not verdict.check(name, result.returncode == 0,
                                 result.stderr[-6000:] or result.stdout[-6000:]):
                return verdict.finish()
        phase = read('phase_tests')
        verdict.check('complete convergent-orbit domain', len(phase['seeds']) == 2111 and
                      phase['counts'] == dict(steps=225122, pd_anchors=52202,
                                             checked_gaps=32550, exact_C2_windows=99790))
        residues = read('residue_tests')
        verdict.check('complete local word-code domain', len(residues) == 27 and
                      sum(row['codes'] for row in residues) == 116805)
        pencil = read('moving_pencil')
        verdict.check('complete original-word moving-point domain',
                      pencil['pencil_checks'] == 126 and pencil['local_bound_checks'] == 145)
        word = read('word_phase')
        deep = word['deep_normalized_toll13']
        verdict.check('normalized thirteen at global deep pd anchors',
                      word['total_words'] == 131072 and deep['A'] == 1053 and deep['C'] == 13 and
                      deep['original_integer'] == '22335902139782216563378883392638147429924863' and
                      deep['d'] == deep['dn'] == 64 and deep['minimum_pd_depth'] == 35 and
                      deep['steps_to_one'] == 1119 and deep['consecutive_pd_anchors'] and
                      deep['exit_nonpd'])
        sharp = read('sharp_tolls')
        verdict.check('compatible sharp-word prefix domain',
                      len(sharp['chain']['source_prefixes']) == 64 and
                      (sharp['chain']['N'], sharp['chain']['S']) == (7542, 7056) and
                      all(b['M'] > a['M'] for a,b in zip(sharp['chain']['source_prefixes'],
                                                       sharp['chain']['source_prefixes'][1:])))
        comp = read('pd_completion')
        verdict.check('five symbolic or explicit convergent completions', len(comp) == 5 and
                      comp[0]['M'] == 1657009 and comp[0]['k'] == '25' and
                      [int(row['k']).bit_length() for row in comp[1:]] == [80, 138, 263, 575])
        verdict.check('signed and multiplier controls',
                      28 == 27+1 and 8 == 9-1 and 32 == 25+7 and 3**3 < 2**5 < 5**3 and
                      3**306 < 2**485)
    except Exception:
        traceback.print_exc()
        verdict.check('portable evidence execution', False)
    return verdict.finish()


if __name__ == '__main__':
    sys.set_int_max_str_digits(1000000)
    raise SystemExit(main())
