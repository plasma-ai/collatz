"""Run the exact affine-response and separated-cluster obligations.

Deterministic fixed domains; exact arithmetic in every obligation. Floating
logarithms occur only in diagnostic output. These finite checks certify the
repunit finite remainder, identities, witnesses and inequality applications;
they do not prove a source theorem, carrier event or asymptotic coverage.
"""
import json
from pathlib import Path
import subprocess
import sys

from affine_responses import need

UTIL = Path(__file__).resolve().parent
OUTPUT = UTIL.parent / 'output'
LEGS = (
    'affine_responses', 'wrapped_responses', 'tagged_expansion',
    'binary_packets', 'response_controls', 'pair_projections',
    'upper_cluster_matches', 'three_cluster_projection', 'quiet_descent',
    'local_ratio', 'large_divisors', 'sign_relaxation', 'repunit_certificate',
)


def main():
    OUTPUT.mkdir(exist_ok=True)
    results = {}
    for name in LEGS:
        target = OUTPUT / (name + '.json')
        target.unlink(missing_ok=True)
        # Each child must produce fresh checked output; no cached success input.
        with (OUTPUT / (name + '.log')).open('w') as log:
            result = subprocess.run(
                [sys.executable, '-O', str(UTIL / (name + '.py'))],
                stdout=log, stderr=subprocess.PIPE, text=True, check=False,
            )
        if result.returncode:
            print(result.stderr, file=sys.stderr)
        need(result.returncode == 0, name + ': optimized-Python obligations')
        need(target.is_file(), name + ': fresh complete result')
        results[name] = json.loads(target.read_text())
    response = results['affine_responses']
    need(response['identities'] == 51 and response['single_forms'] == 102
         and sum(response['permutations'].values()) == 624,
         'complete response domain and all three permutation positions')
    tagged = results['tagged_expansion']
    need((tagged['examples'], tagged['unit_tags'], tagged['groups'],
          tagged['separated_cuts']) == (57, 641, 48, 168),
         'all retained adaptive tags and separated deletion cuts')
    packet = results['binary_packets']
    need((packet['examples'], packet['clusters']) == (55, 99),
         'binary packets with all retained large divisors')
    need(len(results['response_controls']) == 4, 'all native response controls')
    pairs = results['pair_projections']
    need(sum(x['two_upper_count'] for x in pairs['sources']) == 5726
         and sum(x['two_upper_nonzero'] for x in pairs['sources']) == 3277
         and sum(x['three_upper_count'] for x in pairs['sources']) == 500
         and sum(x['projection_checks'] for x in pairs['controls']) == 517,
         'actual pair projections and all four shifted native controls')
    upper = results['upper_cluster_matches']['sources']
    need(sum(x['forms'] for x in upper) == 3888
         and sum(x['full_matches'] for x in upper) == 3070
         and sum(x['nonzero_projections'] for x in upper) == 365,
         'full H/H slopes and intercepts with actual coefficients')
    descent = results['quiet_descent']['examples']
    need(len(descent) == 8 and sum(r['margin_applies'] for x in descent for r in x['rows']) == 6,
         'pinned descent witnesses include strict margins and negative controls')
    ratios = results['local_ratio']['sources']
    need(sum(x['leading_matches'] for x in ratios) == 1785,
         'complete declared local-ratio match domain')
    relaxed = results['sign_relaxation']
    need(relaxed['target'] == '3753/8192'
         and relaxed['actual_units'] == ['1/1944', '1/48']
         and relaxed['required_second_unit'] == '1/5832',
         'fixed sign counterexample rejects only the nonactual unit relaxation')
    repunit = results['repunit_certificate']
    need(repunit['limit'] == 63 and repunit['pairs'] == 42,
         'complete proof-bearing repunit remainder')
    print(json.dumps(dict(legs=len(LEGS),response_gaps=51,unit_tags=641,
                          pair_projections=6226,hh_matches=3070,
                          local_ratio_matches=1785,repunit_pairs=42)))


if __name__ == '__main__':
    main()
