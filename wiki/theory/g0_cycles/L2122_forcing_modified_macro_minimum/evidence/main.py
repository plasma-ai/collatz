"""Exact global macro rearrangement and primitive one-orbit controls for L2122.

Loads the shared arithmetic from the adjacent L2121 evidence by a path relative
to this script. No working-directory-dependent inputs or stored success flags.
"""
from pathlib import Path
from runpy import run_path
from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    shared = Path(__file__).resolve().parents[2] / "L2121_whole_block_transport_lattice/evidence/transport.py"
    code = run_path(str(shared))
    word, forcing = code["complete_permutation_test"]()
    code["minimum_has_no_transport"](word, forcing)
    code["universal_mod_seven_minimum"]()
    code["physical_source"]((12, 13, 14, 20))
    code["physical_source"]((0, 1, 2, 56))
    code["coprime_controls"]()
    return code["CHECKER"].finish()


if __name__ == "__main__":
    raise SystemExit(main())
