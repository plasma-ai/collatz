"""Check terminal transport, original prices and finite merger corridors.

Exact integers and fractions; Python standard library and tools.Checker.
Default: all twelve components, sequentially, normally under two minutes.
Run from the repository root with uv run --no-sync python <this path>.
Every retained guard is replayed; cached success is never a premise.
The all-parameter conclusions use the separate written proofs. Finite null
panels are not all-word exclusions and no fixed-input occurrence is certified.
"""

from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
CASES = [
    ('terminal_panel', 'first-hit equations and the prescribed 961-row panel'),
    ('terminal_repairs', 'complete smaller-source union and power guard lifts'),
    ('terminal_transport', 'literal terminal failures, direct repair and variable valuation transport'),
    ('power_curve', 'power-constrained negative-offset return and complete immediate split'),
    ('packet_clause', 'fifteen-letter native merger and complete elementary price table'),
    ('power_companions', 'specified 24 rational comparison pairs and cycle exclusions'),
    ('terminal_profiles', 'actual companion deadlines and sign-invariant failures'),
    ('terminal_branches', 'pure-even proof base, full-reserve one-odd decoder and controls'),
    ('chart_splice', 'swapped-role native splice and finite return-code absorption'),
    ('power_chain', 'all retained bounded waypoint guards and exact merger witnesses'),
    ('chain_certificates', 'gap-four and gap-six direct merger certificates with original prices'),
    ('compact_steering', 'compact-state rules, fixed-prefix corridors and prescribed-bit counterexample'),
]

def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--only', choices=[s for s, _ in CASES])
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    flags = ['-O'] if sys.flags.optimize else []
    for stem, description in CASES:
        if args.only and stem != args.only:
            continue
        log = OUT / (stem + '.log')
        with log.open('w') as stream:
            result = subprocess.run([sys.executable, *flags, str(HERE/'util'/(stem+'.py'))],
                                    stdout=stream, stderr=subprocess.STDOUT)
        checker.check(description, result.returncode == 0,
                      '' if result.returncode == 0 else f'exit {result.returncode}: {log.relative_to(HERE)}')
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
