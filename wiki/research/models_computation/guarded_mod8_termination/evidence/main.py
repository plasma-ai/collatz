"""Check the finite evidence for guarded mod-8 rewriting, with exact arithmetic.

Run from the repository root using uv run --no-sync python on this path.
Checks calibration witnesses and remainders, finite CNF gates, cycle and
exit-rank controls, inverse and 110 arithmetic, all labelled block pairs,
rational digit bands, natural-value counterexamples, marker partitions,
lexicographic model inputs conditional heavy-window constructions, exact support ideals and
uniform-chain specializations, support-fiber counterexamples, balanced rational
tails, S3 Fourier identities, ordered-count chains, joint block configurations
and certified orders of 2 at reduced wall denominators.
No SAT search, DRAT replay or Lean build occurs.
Expected runtime: under three minutes; under 1 GiB resident memory. --quick has the same finite coverage.
The mathematical proofs, not these finite checks, establish asymptotic claims.
"""
from pathlib import Path
import json
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    flags = ['-O'] if sys.flags.optimize else []
    print('SCOPE: exact finite constructions and certificate replays; no asymptotic or SAT/UNSAT verification.')
    for script, clause in (
        ('calibration.py', 'all 14 calibration witnesses and their terminating remainders'),
        ('gate_check.py', 'all 1296 declared max-plus gate assignments'),
        ('controls.py', 'cyclic controls, semantic labels, exact exit removals and rejection cases'),
        ('arithmetic.py', 'guarded inverses, 110 chains, finite masks and recurrent labels'),
        ('labels.py', 'all 64 dynamic copies and all 50 target block pairs'),
        ('growth.py', 'rational floors, inverse bands and finite aligned-window bounds'),
        ('comparison_checks.py', 'natural-value diagnostics, matched integer witness and all carry-forcing patterns'),
        ('decomposition_checks.py', 'exact marker partitions for killed, transient, group and reset components'),
        ('lexicographic_checks.py', 'residue graph, all live rule incidences and four exact affine model replays'),
        ('heavy_window_checks.py', 'carry bounds, matched endpoint witnesses and prescribed pure-periodic words'),
        ('support_check.py', 'complete small support ideals, flagged corners and SCC scope'),
        ('carry_chain.py', 'six-state increasing guarded chains of one through four segments'),
        ('cyclic_support.py', 'full modulo-three carry-zero spans through twenty segments'),
        ('mod3_chain.py', 'nine-state increasing guarded chains of one through four segments'),
        ('preimage_periods.py', 'five exact rich periodic preimages and finite carry loops'),
        ('support_witness_checks.py', 'retained construction inputs and the full two-segment witness'),
        ('support_fibers.py', 'residue-mask counterexamples, exact carry intervals and all unit centers modulo 3, 9, 27'),
        ('top_zero_suffix.py', 'retained exact rational source with six leading-zero increases and constant suffix cost'),
        ('balanced_digit_counts.py', 'complete balanced carry period and three eight-segment digit-count chains'),
        ('s3_free_chains.py', 'twenty-four exact noncommuting heavy-chain examples and every shortcut guard'),
        ('subsequence_chains.py', 'exhaustive short-word discrepancy checks and three actual ordered-count chains'),
        ('s3_heavy_chains.py', 'nine fixed-carry heavy chains, designated acceptance and actual buffer fibers'),
        ('rational_tail_certificates.py', 'exact representation identities, three order certificates, adverse pattern, unit shift and cyclic controls'),
        ('s3_block_configurations.py', 'complete joint tail frequencies, 511 matrix factorizations and actual one-crossing chain'),
        ('wall_orders.py', 'certified orders of 2 at 91 wall denominators, conductors trivial on <2> and exact coset discrepancies'),
    ):
        try:
            result = subprocess.run([sys.executable, *flags, str(HERE / 'util' / script)],
                                    capture_output=True, text=True, timeout=120, check=False)
            (output / (script + '.log')).write_text(result.stdout + result.stderr)
            print(result.stdout, end='')
            if result.stderr:
                print(result.stderr, end='', file=sys.stderr)
            checker.check(clause, result.returncode == 0, f'exit={result.returncode}')
        except (OSError, subprocess.TimeoutExpired) as error:
            checker.check(clause, False, str(error))
    try:
        rebuilt = json.loads((output / 'live_labels.json').read_text())
        retained = json.loads((HERE / 'assets' / 'live_labels.json').read_text())
        checker.check('recomputed complete label table equals the retained input', rebuilt == retained)
    except (OSError, ValueError) as error:
        checker.check('recomputed complete label table equals the retained input', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
