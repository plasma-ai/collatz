"""Replay literal block responses and endpoint cancellation witnesses.

Full deterministic check, exact integer/Fraction arithmetic, repository Python
environment. Expected runtime: approximately one minute. No reduced mode.
Finite identities and declared source domains only; no asymptotic theorem,
SU3 source proof, rarity onset or integer-cycle exclusion is checked.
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
        result = subprocess.run(
            [sys.executable, '-O', str(EVIDENCE / 'util' / (mode + '.py'))],
            stdout=log, stderr=subprocess.STDOUT, check=False)
    require(result.returncode == 0, mode + ': obligations pass under optimized Python')
    require(dest.is_file(), mode + ': fresh output exists')
    return json.loads(dest.read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    fixture = json.loads((EVIDENCE / 'assets/literal_inputs.json').read_text())
    sys.path.insert(0, str(EVIDENCE / 'util'))
    from literal_sources import check
    cases = [check(seed) for seed in range(40)]
    require(sum(r[0] for r in cases) == 861 and all(r[1:] == (0, 0) for r in cases),
            '861 block-response predictions and all joint changes on 40 literal sources')
    response = run('block_response')
    cylinder = response['planar_cylinder']
    require(all(cylinder[k] == v for k, v in fixture['retained_word'].items()),
            'exact literal planar-cylinder word, coefficients and selected blocks')
    require(cylinder['completions'] == 64 and cylinder['distinct_P'] == 64
            and cylinder['distinct_Z'] == 1 and cylinder['Z'] == '1',
            '64 distinct planar values with one scalar gap')
    require(len(response['native_controls']) == 4, 'all four native control cycles rebuilt')

    local = run('local_aliases')
    require(local['aliases']['forms'] == 3654 and local['aliases']['equal_slope_checks'] == 1841,
            'complete local alias domain')
    require(local['exterior_types']['mean_decoder_mass'] == '390625/16777216',
            'eight exterior types give the exact mean (5/8)^8')
    wrap = run('closing_polynomial')
    require(wrap['original_forms'] == 2024 and wrap['actual_gap_identities'] == 2000,
            'complete retained endpoint-form and actual-gap identity domains')
    require(len(wrap['all_endpoint_residuals']) == 32,
            'all retained nonzero endpoint residuals with surviving upper labels')
    projection = run('pair_projection')
    require(projection['residuals'] == projection['pair_paid'] == 32,
            'all retained endpoint residuals project to original pairs')
    sync = run('synchronization')
    require([{'label':r['label'],'radius':r['radius'],'data':r['data']} for r in sync]
            == fixture['synchronization_sources'], 'exact synchronization source words')
    require(all(set(r['stats']) <= {'synchronized'} for r in sync)
            and sum(r['stats'].get('synchronized', 0) for r in sync) == 1276,
            'all 1276 declared residuals satisfy literal synchronization and scalar projection')
    periodic = run('periodic_endpoints')
    require([{'case':r['case'],'data':r['data']} for r in periodic] == fixture['periodic_sources'],
            'exact periodic-endpoint source words')
    require([r['stats'] for r in periodic] == [{'synchronized':n} for n in (907,226,264,185)],
            'all 1582 periodic-endpoint residuals satisfy literal synchronization')
    long = run('long_returns')
    require(long['data'] == fixture['long_source']
            and long['synchronized_long_example'] == fixture['long_pair_witness'],
            'exact long-return source and nonshared-top pair witness')
    require(long['upper_coeff_ratio_recipes'] == 114352
            and long['ratio_collisions'] == 439103 and long['long_ratio_collisions'] == 23202
            and long['short_mixed_length_groups'] == long['long_length_mismatches'] == 0,
            'complete long-return collision domain has equal return lengths')
    arithmetic = run('return_arithmetic')
    require(arithmetic['ratio_recipes'] == 35728 and not arithmetic['different_return_collisions'],
            'complete return-height arithmetic domain has no unequal-return collision')
    bary = run('barycenter_transport')
    require([{'radius':r['radius'],'data':r['data']} for r in bary] == fixture['barycenter_sources'],
            'exact lower-barycenter source words')
    require(sum(r['stats']['ratio_comparisons'] for r in bary) == 93419
            and sum(r['stats']['equal_actual_norm'] for r in bary) == 66223,
            'complete higher-ratio and actual-amplitude transport domains')
    require(all(not r['stats'].get('nonzero_actual_EA', 0)
                and not r['different_lower_length_groups'] for r in bary),
            'no nonzero actual endpoint remainder or unequal lower return in tested domains')
    small = run('small_witnesses')
    require(small == fixture['small_witnesses'],
            'extra binary digit, nonliteral barycenters and four mixed-type exceptions rebuilt')
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
