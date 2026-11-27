"""Replay complete integral quadratic block certificates and their controls.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/main.py

Uses Python integers/Fraction and python-flint exact HNF, determinant and LLL,
one thread. Default and --quick have identical coverage: full head fibers on
78 actual finite cases; saturation controls; the C28 captured pool and full
repair; seven complete cap images; exact m3 value and unrestricted-price
families; literal/nonliteral word controls; all 42 retained prefix-square path
stages; absent terminal images on three cycle roots; 43 fixed-axis cone witnesses;
complete m14 tail-cone infeasibility with Z3; six exact dual comparisons;
cofinal zero-window controls; primitive square comparisons; two-point coprime
captured pairs; complete image indices and source kernels; eight retained
full fiber-rounding certificates; eleven complete source-identity cases; both
clock-compatible zero-window words; eight full residue-graph certificates and
one projection comparison; complete shifted-square systems; four exact
head-balance controls; exact accumulated-clearance first tests; 37 native order-basis index and rank
cases; 33 complete selected witnesses; four exact odd-saturation identities;
six integral order-update cases; and exact tropical and native-cycle controls. Kernel
completeness and saturation are checked, with all original source values retained.
Dependencies include z3-solver; its UNSAT result has author computational
standing, not an independently checked proof object. Allow about fifteen minutes on one core for the complete replay. The infinite proofs are on the owning claim pages, not inferred
from finite checking. LLL prices are upper bounds only. No cofinal actual-H1
supplier or independent verification tier is asserted. All checks survive -O.
"""
from flint import ctx

from tools import evidence_parser
from util import (cap_lifts, certificates, cone_feasibility, cycle_caps, dual_geometry, head_lifts, literal_words, positive_cones,
                  local_obstruction, pd_density, regularity, value_fiber)
from util import fiber_retention, clearance_retention, order_retention
from util.common import CHECK, prepare_output


def main():
    evidence_parser(__doc__).parse_args()
    ctx.threads=1
    prepare_output()
    for name,module in [
        ('complete head lifts',head_lifts),
        ('small cap quotients',cap_lifts),
        ('prescribed original-value fibers',value_fiber),
        ('unrestricted local obstruction',local_obstruction),
        ('pd deposit and alignment controls',pd_density),
        ('literal arbitrary-middle controls',literal_words),
        ('nonliteral fixed-source control',regularity),
        ('retained full cap and prefix-square paths',certificates),
        ('absent selected cycle classes',cycle_caps),
        ('positive cone paths and original prices',positive_cones),
        ('complete finite tail-cone feasibility',cone_feasibility),
        ('exact evaluation-dual comparisons',dual_geometry),
        ('complete joint fibers and exact controls',fiber_retention),
        ('source plateaux, complete residue graphs and clearance',clearance_retention),
        ('native order bases, saturation and source selection',order_retention),
    ]:
        print(name,flush=True)
        module.main()
    return CHECK.finish()


if __name__=='__main__':
    raise SystemExit(main())
