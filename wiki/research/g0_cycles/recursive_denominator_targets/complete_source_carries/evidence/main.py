"""Check complete-source descents, determinant exclusions, and carry obstructions.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/evidence/main.py

Exact integers and Fractions; all finite obligations, with no quick mode.
All intermediate data are regenerated in output/. Required source words are
in assets/binary_sources.json; canonical arithmetic and the 206 representatives
are read from their declared corpus owners. Expected runtime: a few minutes.
Infinite conclusions require the proofs, including the qualified L328 premise.
Author evidence only; no universal ordinary-source selection is checked.
"""
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from source_intervals import data, exact_targets, require, values
from math import gcd


def source_cells():
    inputs = json.loads((HERE/'assets'/'binary_sources.json').read_text())['sources']
    require(len(inputs) == len({tuple(w) for w in inputs}) == 22, '22 distinct exact inputs')
    rows, cells = [], {}
    for word in inputs:
        w = tuple(word)
        k,a,n,d = data(w)
        require(d > 0 and 1 in w and max(w) == 2, 'positive binary calibration domain')
        delta = d//gcd(n,d)
        key = (k,a,delta)
        if key not in cells:
            limit, targets = exact_targets(k,a,delta)
            cells[key] = dict(K=k,A=a,c=delta,limit=limit,targets=targets)
        targets = cells[key]['targets']
        require(any(tuple(t['word']) == w for t in targets), 'whole source reappears')
        minimum = min(values(w))*delta
        require(minimum.denominator == 1, 'native integral source')
        require(any(t['nonbinary'] and t['reduced_denominator'] == delta for t in targets),
                'exact full-gcd nonbinary target')
        require(any(t['minimum_numerator'] < minimum for t in targets), 'smaller minimum target')
        rows.append(dict(word=w,K=k,A=a,c=delta,minimum_numerator=int(minimum)))
    require(len(cells) == 13 and max(c['limit'] for c in cells.values()) == 21845,
            'complete retained target intervals')
    (HERE/'output'/'source_intervals.json').write_text(json.dumps(
        dict(sources=rows,complete_cells=list(cells.values())),indent=2)+'\n')


def check_results():
    def load(name):
        return json.loads((HERE/'output'/f'{name}.json').read_text())
    finite = load('finite_models')
    require(243**106 > 256**105 and 243**107 < 256**106,
            'exact bounded-cluster exponential margin endpoint')
    require((finite['varying_slopes']['charge_patterns'],
             finite['varying_slopes']['smooth_candidates'],
             len(finite['varying_slopes']['solutions'])) == (170,4351,108), 'complete first graph')
    require((finite['two_defect_repair']['nstar'],finite['two_defect_repair']['positive_rows']) == (17,268),
            'two-cluster remainder')
    require((finite['three_power']['nstar'],finite['three_power']['tested_parameter_rows'],
             finite['three_power']['positive_rows']) == (18,15570,15525), 'three-cluster remainder')
    charts = load('context_charged')
    require((charts['pair_base_charts'],charts['pair_variants'],len(charts['solutions'])) == (108,550,1308),
            'complete second graph enumeration')
    require(charts['classification'] == {'source_cut_dictionaries':412,
            'conditional_mod_five_dictionaries':896,'strict_conditional_dictionaries':552},
            'complete second graph classification')
    seeds = load('return_dictionaries')['solutions']
    require((len(seeds),sum(r['smooth'] for r in seeds),
             sum(r['smooth'] and bool(r['strict_types']) for r in seeds)) == (363,108,92),
            'exhaustive return scalar list')
    extensions = load('return_extensions')
    require([r['depth'] for r in extensions] == [2,3,4] and
            all((r['survivors'],r['strict_survivors']) == (11,0) for r in extensions),
            'specified finite prefix extensions')
    tails = load('return_tails')
    require([r['closing_blocks'] for r in tails] == list(range(1,9)) and
            all(not r['strict_survivors'] for r in tails), 'specified finite closing powers')
    mirror = load('mirror_return_first_test')
    require(len(mirror) == 11 and all(not r['has_strict'] for r in mirror), 'mirror first test')
    pairs = load('paired_returns')['solutions']
    require(len(pairs) == 15 and sum(r['smooth'] for r in pairs) == 5 and
            not any(r['smooth'] and r['strict_types'] for r in pairs), 'paired scalar first test')
    atlas = load('finite_atlases')
    require((len(atlas['charts']),len(atlas['tests']),sum(r['accepted'] for r in atlas['tests'])) ==
            (21,47,23), 'one-seed atlas scope')
    merged = load('atlas_merged')
    require((len(merged['atlas_sizes']),sum(merged['atlas_sizes'].values()),
             len(merged['tests']),sum(bool(r['hits']) for r in merged['tests'])) == (39,922,15,12),
            'merged atlas finite scope')
    certs = load('return_certificates')
    uniform = certs['uniform_dictionary']
    require(len(uniform['base_cases']) == 6 and uniform['return_exponents_checked'] == list(range(34)) and
            (uniform['complete_concatenations_checked'],uniform['positive_concatenations']) == (584,72),
            'uniform dictionary finite scope')
    require((certs['retained']['classes'],certs['retained']['repeated_presentations'],
             certs['retained']['admitted_classes'],certs['retained']['exact_gcd_classes']) == (206,38,3,3),
            'all chosen retained representatives and their admitted cases')
    nonbinary = load('nonbinary_rank')
    require((nonbinary['all_compositions'],nonbinary['admitted_presentations'],
             nonbinary['admitted_cycles'],nonbinary['lower_rank_targets']) == (3003,504,56,0),
            'nonbinary rational rank obstruction')
    prefix = load('prefix_exclusions')
    require(prefix['positive_prefixes_checked'] == 15352 and prefix['integer_boundary_cap'] == 57,
            'complete prefix and positive-block remainders')
    carries = load('cyclic_carries')
    rows = carries['complete_sources']
    require(sum(r['seeds_checked'] for r in rows) == 65538 and
            all(any(c['exact_gcd'] for c in r['carries']) for r in rows), '22 full-gcd carry successes')
    bad, good = carries['previous_pulse_controls']
    require((bad['seeds_checked'],len(bad['carries'])) == (75842,0), 'complete rational carry failure')
    require((good['seeds_checked'],len(good['carries'])) == (572162,13) and
            all(c['exact_gcd'] for c in good['carries']), 'weak-size carry control')
    require(carries['strong_sparse_carry']['exact_gcd'], 'complete strong-source carry repair')
    repairs = load('atlas_repair')['results']
    require([r['total_states'] for r in repairs] == [1289,1686] and
            all(not r['hits'] for r in repairs), 'specified enlarged atlas failures')


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    (HERE/'output').mkdir(exist_ok=True)
    checker = Checker()
    commands = [('finite_models.py',),('joint_digits.py',),('nonbinary_rank.py',),
                ('boundary_charts.py',),('boundary_charts.py','--charged'),
                ('return_dictionaries.py',),('return_dictionaries.py','--pairs'),
                ('finite_atlases.py',),('finite_atlases.py','--merged'),
                ('prefix_exclusions.py',),('return_certificates.py',),
                ('strong_source.py',),('finite_atlases.py','--repair'),('cyclic_carries.py',)]
    try:
        source_cells()
        checker.check('exact complete target intervals',True)
        for number,cmd in enumerate(commands):
            print('Checking:', ' '.join(cmd),flush=True)
            with (HERE/'output'/f'leg_{number}.txt').open('w') as out:
                subprocess.run([sys.executable,'-O',str(HERE/'util'/cmd[0]),*cmd[1:]],
                               stdout=out,stderr=subprocess.STDOUT,check=True)
            checker.check(' '.join(cmd),True)
        check_results()
        checker.check('finite scope and counterexample obligations',True)
    except Exception as exc:
        checker.check('complete replay',False,repr(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
