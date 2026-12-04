"""Exact finite evidence for original-bank and comparison lemmas.

Run from any directory with the repository environment. Uses Python integers,
Fractions, python-flint and z3; single threaded and below 4 GiB. The bounded
suite needs several minutes on one core. --quick runs the same suite. No
uniform original-bank, source-direction, root-exclusion or renewal theorem
is inferred from the finite cases. Each child check stays active under -O.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.set_int_max_str_digits(0)


def run():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=output) as work:
        env = dict(os.environ, COMPARISON_OUTPUT=work, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
        records = {}
        for name in ('bank_checks', 'height_four', 'code_word', 'root_guard',
                     'comparison_module', 'positive_realization', 'height_profile', 'witness_checks'):
            result = subprocess.run([sys.executable, '-O', str(HERE / 'util' / (name + '.py'))],
                                    capture_output=True, text=True, env=env, check=False)
            checker.check(name, result.returncode == 0, result.stderr[-5000:])
            if result.returncode:
                return checker.finish()
            records[name] = json.loads((Path(work) / (name + '.json')).read_text())
            print('checked', name, flush=True)
        bank = records['bank_checks']
        checker.check('33 originals and 10142 joint prefixes',
                      len(bank['ledgers']) == 33 and bank['small_sweep'] == 1023
                      and sum(r['prefixes'] for r in bank['two_sided']) == 10142
                      and sum(r['center_exchanges'] for r in bank['ledgers']) == 9131
                      and bank['native_dictionary_paths'] == 512)
        checker.check('four controls exhaust one finite original bank',
                      [r['exhausted_t'] for r in bank['controls']] == [98,111,80,88])
        checker.check('height-four counterexample',
                      records['height_four']['coefficient_vectors'] == 74113)
        code = records['code_word']
        checker.check('4096-digit code obstruction and native replay',
                      code['generator_degree'] == 832 and code['source_bits'] == 28679
                      and code['odd_steps'] == 20480)
        roots = records['root_guard']
        checker.check('15212 exact root-guard cases',
                      [r['accepted'] for r in roots['screens']] == [774,1648,4074,8716]
                      and all(not r['negative'] and not r['unguarded'] for r in roots['screens']))
        checker.check('nonnegative recurrence finite domain',
                      roots['nonnegative'] == dict(tested=1554, accepted=282))
        module = records['comparison_module']
        checker.check('47 modules and 88 paid rows',
                      len(module) == 47 and sum(r['full_evaluation_rank'] == 1 for r in module) == 6
                      and sum(len(r['paid']) for r in module) == 88)
        profile = records['height_profile']
        checker.check('41 exact small minima, two structural exceptions',
                      len(profile) == 43 and sum(r['standing'] == 'exact minimum' for r in profile) == 41
                      and all(r['standing'] in ('exact minimum','no window',
                              'no failing vector in full rational kernel') for r in profile))
        pos = records['positive_realization']
        checker.check('changed-tail reuse pays no new quotient',
                      pos['changed_tail_no_refill']['old_v2'] == 581
                      and pos['changed_tail_no_refill']['new_v2'] == 588)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(run())
