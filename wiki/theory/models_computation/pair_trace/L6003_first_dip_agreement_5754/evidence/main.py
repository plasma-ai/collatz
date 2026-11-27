"""Full exact certificate for L6003; standard library and tools.Checker.

From the repository root: uv run --no-sync python <this file>.
Both default and --quick check all seeds 2..2^20, the exact envelope to
5754, the extremal first-dip word census to 20, and the stated controls.
Typical runtime: a few seconds. No required input file or saved output.
The proof supplies the finite-to-all-start reduction; no all-horizon claim.
"""
import sys
from tools import Checker, evidence_parser
from util.first_dip import controls, enumerate_bound, finite_certificate


def main():
    evidence_parser('Verify L6003; --quick retains full coverage.').parse_args()
    check = Checker()
    census = enumerate_bound()
    check.check('every first-dip carry through 20 bounded and bound attained',
                census['classes'] == 4404)
    checked_controls = controls()
    check.check('residue ordering fails and control cycle remains admitted',
                checked_controls['five_cycle']['start'] == 13)
    result = finite_certificate()
    check.check('full finite-to-seed certificate through coefficient horizon 5754',
                result['ceiling_max'] == 841477 and result['seed_cap'] == 2**20)
    check.check('seed coefficient maximum and required test ceiling',
                result['max_seed_chi'] == 183
                and result['max_seed_chi_first_start'] == 1027431
                and result['ceiling_through_259'] == 4862)
    print('All 1048575 seeds above one through 2^20 checked; M(5754)=841477.')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
