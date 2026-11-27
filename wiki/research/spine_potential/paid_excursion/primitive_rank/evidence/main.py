"""Exact finite evidence for primitive predecessor ranks and certificate limits.

Run from the repository root with uv run --no-sync python -O on this file.
Default: complete rank graph through 2^24 and live-cylinder cover through
20 odd steps, plus all explicit witnesses and controls. --quick reduces the
rank graph to 4096 and the cylinder cover to ten odd steps; it keeps every
explicit witness, all eleven original-source decompositions, exact mass
bounds, all finite composition tests, and the repetition-avoiding control.
Requires Python standard library, the tools harness and a C compiler with
unsigned __int128 support. Uses one process at a time and less than 1 GiB;
runtime is on the order of seconds to a minute. Integer/Fraction decisions
carry all conclusions; floating logarithms only rank discovery diagnostics.
No finite pass proves the open rank price or L529. Outputs are disposable.
"""

import importlib.util
import json
import re
import shutil
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / 'util' / f'{name}.py')
    if spec is None or spec.loader is None:
        raise RuntimeError(f'Cannot load {name}')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def command(argv):
    return subprocess.run(argv, check=True, text=True, capture_output=True).stdout


def compile_c(name):
    compiler = shutil.which('cc')
    if compiler is None:
        raise RuntimeError('The declared C compiler dependency is unavailable')
    dest = OUT / name
    command([compiler, '-O3', str(HERE/'util'/f'{name}.c'), '-lm', '-o', str(dest)])
    return dest


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    OUT.mkdir(exist_ok=True)
    inputs = json.loads((HERE/'assets/parameters.json').read_text())
    rank = load('rank_checks')
    mass = load('mass_checks')
    cert = load('certificate_checks')
    suppliers = load('supplier_checks')

    graph = compile_c('ancestry_depth')
    small = command([str(graph), '4096', str(OUT/'rank_small.csv'), str(OUT/'omin.csv')])
    # rank_small independently certifies the actual emitted C threshold table
    # by integer powers, then reconstructs every rank with arbitrary precision.
    report = {'rank': rank.run(), 'mass': mass.run(), 'certificates': cert.run()}
    check.check('complete independent rank reconstruction through 4096',
                report['rank']['independent_rank']['exact_cpp_agreement'])
    check.check('literal 16-edge chain and both stronger-price counterexamples',
                report['rank']['chain_counterexample']['refutes_D_le_2log']
                and report['rank']['chain_counterexample']['refutes_13_over_8_C1'])
    controls = report['rank']['original_controls']
    check.check('eleven unchanged-original decompositions and four selected-mass cuts',
                controls['paid'] == 11 and controls['cuts'] == 4
                and len(controls['chains']) == 11)
    check.check('native five has the finite six-edge 8/3 price failure',
                report['rank']['native_five']['N'] == 6
                and report['rank']['native_five']['q'] == '8/3'
                and report['rank']['native_five']['strict_price_failure'])
    check.check('native negative cycle loses strict order and positive terminal payment',
                report['rank']['native_negative']['source']
                == report['rank']['native_negative']['endpoint']
                and report['rank']['native_negative']['terminal_payment'] == 0)

    bounds = report['mass']['inverse_first_passage']
    check.check('exact first-passage bounds with the martingale tail retained',
                F(bounds[0]['upper']) == F(7, 12)
                and F(bounds[-1]['cylinder_sum_lower']) <= F(bounds[-1]['upper'])
                and F(bounds[-1]['upper']) < F(2, 3))
    c = report['certificates']
    check.check('all repeated primitive blocks keep terminal admission and source positivity',
                len(c['repetition_tests']) == 287
                and c['repeated_blocks']['exact_tests'] == 1020)
    check.check('all ordered four-letter-alphabet compositions through depth seven',
                [r['chains'] for r in c['finite_compositions']] == [4**j for j in range(1, 8)]
                and [r['least_endpoint']['endpoint'] for r in c['finite_compositions']]
                == [2, 8, 20, 80, 103, 155, 175])
    check.check('fourteen exact digit-feature collisions with full literal primitive guards',
                len(c['digit_feature_collisions']) == 14)
    av = c['primitive_avoider']
    check.check('retained avoiding code in actual primitive-letter coordinates',
                av['primitive_edges'] == 2048 and av['repeated_primitive_periods'] == 2178
                and av['first_copy_ends_after_cutoff'] == 1769
                and av['max_repeat_discount_fraction'] == '10/221')

    clock_free = []
    for m in inputs['clock_free_sources']:
        trace = rank.trace(m)
        check.check(f'finite clock-free price at source {m} through its coefficient dip',
                    trace[-1][2] < trace[-1][3]
                    and all(p <= q*(m+1)**2 for _, _, p, q in trace))
        u, x, p, q = max(trace, key=lambda row: F(row[2], row[3]))
        clock_free.append({'m': m, 'max_at': u, 'lambda': str(F(p, q)),
                           'dip': trace[-1][0]})
    small_suppliers = [suppliers.full_small(n) for n in range(1, 64)]
    check.check('calibrated source-core price on all live aligned times for 1<=n<64',
                all(r['dip'] is not None and (r['worst'] is None or r['worst'][0] <= 1)
                    for r in small_suppliers))
    near = inputs['exact_near_candidate']
    candidate = suppliers.verify_candidate(near['n'], near['s'])
    check.check('post-run symbolic candidate replay uses the full original admission',
                candidate.get('aligned') and candidate.get('os') == near['odd_after_run']
                and candidate.get('fails') is False)
    report['supplier_witnesses'] = {'clock_free': clock_free, 'calibrated_candidate': candidate,
                                   'small_exponents': len(small_suppliers)}

    if args.quick:
        report['rank_scan'] = small
    else:
        text = command([str(graph), str(inputs['full_rank_limit'])])
        wanted = (f"N={inputs['full_rank_limit']} edges={inputs['full_rank_edges']} "
                  f"capped=0 overflow=0 max_depth={inputs['full_rank_max_depth']}")
        check.check('complete finite primitive rank graph and exact 8/5 price',
                    text.startswith(wanted)
                    and 'exact (8/5)^D <= m+1 violations=0' in text)
        report['rank_scan'] = text

    cover = compile_c('inverse_cover')
    limit = 10 if args.quick else inputs['full_cover_odd_limit']
    text = command([str(cover), str(limit)])
    first = re.fullmatch(r'odd_limit=(\d+) covered=(\d+) modulus=(\d+) units=(\d+) nodes=(\d+) bytes=(\d+)',
                         text.splitlines()[0])
    check.check('live-word cylinder cover returns its exact declared modulus',
                first is not None and int(first[1]) == limit
                and int(first[3]) == 3**limit and int(first[4]) == 2*3**(limit-1))
    if not args.quick:
        check.check('complete endpoint-cylinder cover through twenty odd steps',
                    first is not None and int(first[2]) == inputs['full_cover_size'])
    report['cylinder_cover'] = text
    report['scope'] = 'quick rank/cylinder ranges; all witnesses' if args.quick else 'full finite ranges'
    (OUT/'results.json').write_text(json.dumps(report, indent=2)+'\n')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
