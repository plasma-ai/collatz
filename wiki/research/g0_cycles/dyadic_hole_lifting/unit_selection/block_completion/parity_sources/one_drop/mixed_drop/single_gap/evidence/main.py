"""Rebuild exact gap, shift, wrap and endpoint obligations on literal sources.

Expected runtime: several minutes. --quick omits the large diagnostic census;
both modes replay the complete declared polynomial and endpoint domains.
Finite identities and counterexamples only, not asymptotic probability bounds.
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
        result = subprocess.run([sys.executable, '-O', str(EVIDENCE / 'util/replay.py'),
                                 mode, str(dest)], stdout=log, stderr=subprocess.STDOUT, check=False)
    require(result.returncode == 0, mode + ': optimized exact obligations pass')
    require(dest.is_file(), mode + ': fresh output exists')
    return json.loads(dest.read_text())

def main():
    args = evidence_parser(__doc__, quick=True).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    sys.path.insert(0, str(EVIDENCE / 'util'))
    import gap_source
    import closing_entropy
    words = json.loads((EVIDENCE / 'assets/literal_words.json').read_text())
    for seed, word in words.items():
        require(gap_source.mixed_word(int(seed))[0] == word ==
                closing_entropy.mixed_word(int(seed))[0],
                'literal word ' + seed + ': both retained constructors match the input')
    gaps = run('gaps')
    require(gaps['invariants']['independent_identity_checks'] == 3280,
            'gap constants independently reconstructed from the complementary arc')
    require(gaps['invariants']['corrected_checks'] == 2334,
            'complete declared corrected-invariance domain')
    require(gaps['invariants']['counterexamples']['binary']['vals'] == [11,10,9,8] and
            gaps['invariants']['counterexamples']['ternary']['vals'] == [2,3,3,3],
            'both proposed stronger invariance cutoffs are false')
    witnesses = json.loads((EVIDENCE / 'assets/invariance_witnesses.json').read_text())
    require(all(all(gaps['invariants']['counterexamples'][name][key] == value
                    for key, value in witness.items())
                for name, witness in witnesses.items()),
            'both complete retained counterexample inputs rebuilt exactly')
    require((gaps['recipes']['completions'], gaps['recipes']['joint_residue_thresholds']) ==
            (256, 558), 'complete joint gap decoder fiber')
    shifts = run('shifts')
    require(shifts['structural']['stats'] == dict(exact_pullback_denominators=387,
            binary_reset_certificates=810, nonaligned_shift_checks=810, theorem_geometry_checks=300),
            'complete local shift and reset domain')
    require((shifts['fiber']['completions'], shifts['fiber']['joint_thresholds']) == (256, 775),
            'complete conditioned-word joint residue fiber')
    wraps = run('wraps')
    require(sum(sum(v for k,v in row['counts'].items() if k.startswith('degree_'))
                for row in wraps) == 26214, 'complete 26214-presentation polynomial domain')
    require([sum(row['counts'].get('degree_' + str(d), 0) for row in wraps)
             for d in range(3)] == [24883, 1232, 99],
            'all primitive polynomial gcd degrees retained')
    require(sum(row['counts']['nonzero_reset_constant_decided'] for row in wraps) == 1255 and
            sum(row['counts']['zero_reset_constant'] for row in wraps) == 24959,
            'both complete polynomial reset branches retained')
    endpoints = run('endpoints')
    require(sum(r['stats']['original_inactive_anchor_pairs'] for r in endpoints['pairs']) == 1165,
            'complete inactive-anchor pair domain')
    require([sum(r['stats'][key] for r in endpoints['separated']) for key in
             ('forms','endpoint_congruences','separated_presentations','no_single_joint_unit_gap')] ==
            [5874, 40984, 3993, 296], 'complete endpoint and distinct-payer domains')
    clusters = run('clusters')
    require([clusters['stats'][key] for key in ('forms','vanished_cluster','actual_local_mismatch')] ==
            [6996, 31, 55], 'complete cluster-transfer failure domain')
    aligned = run('alignment')
    require(len(aligned['controls']) == 4, 'all four native control cycles retained')
    if not args.quick:
        diagnostics = run('diagnostics')
        require(len(diagnostics['samples']) == 3, 'all three declared diagnostic sources rebuilt')
        require([sum(row['stats'][key] for row in diagnostics['samples'])
                 for key in ('forms','strict','all_weak')] == [120725, 324, 678],
                'complete corrected diagnostic counts')
        require(all(len(row['weakest']) == row['stats']['all_weak']
                    for row in diagnostics['samples']), 'no weak diagnostic record is truncated')
        require(sum(r['Lam'] > 60 for row in diagnostics['samples'] for r in row['weakest']) == 318,
                'complete large weak-score domain')
    return CHECKER.finish()

if __name__ == '__main__':
    sys.exit(main())
