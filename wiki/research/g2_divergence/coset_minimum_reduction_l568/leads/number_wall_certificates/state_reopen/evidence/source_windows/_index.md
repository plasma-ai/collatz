---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/source_windows
desc: |
  Exact signed physical-window quotients, bilateral covers, actual parent
  continuations and retained finite counterexamples. A large integer
  certificate checks the 179-bit floor without scanning its window.
tags: []
sources: []
created: 2026-10-21T02:00:28Z
updated: 2026-10-21T02:00:28Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/source_windows

[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/source_windows/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/evidence/source_windows/main.py`.
The parent evidence entry point also runs this leg. Only stdlib exact
integers and `tools.Checker` are used, and no files are written. All
obligations fail through explicit exceptions or Checker, including under
`python -O`. Expected full runtime is under a minute; `--quick` omits the
large certificate and reduces the two cell grids as its header states.

The first test constructs the original beta=0 right-parent anchors
from source words by binary cells and checks the prescribed 64/76
target split against the identical source bits at 83/95 for both signs.
It is followed by the actual signed transport at parents (11,7),(8,5),
target (19,12), on every inverse address 0 through 21, for both signs.
It checks the two signed anchors, the nonzero three-shift, the exact
parent-address translation, quotient integrality and recurrence,
3-adic precision, exact minima, bilateral row-zero covers, and strict
interior placement for one and two copies. Wrong sign, wrong three-shift,
omitted source translation and period relocation are negative controls.
The aggregate entry point also retains the original reciprocal-strip
64/76 versus 83/95 state test before running this leg.

The full grid checks every unimodular pair with 1<=K_i<=A_i<=12,
all inverse addresses -2 through A+2 at beta=0,K_u-1,K-1 and
both signs when the parent/conductor are nontrivial, plus every rotation
of each eligible mechanical word and repetitions 1,2,3. Quick mode
uses A_i<=8. The actual positive-orbit continuation grid uses all
unimodular pairs with A_i<=8 (quick: <=5), repetitions 1,2,3 and the
listed boundary depths. It directly iterates each constructed positive
integer, its next parent blocks and its exact periodic-prefix exit depth.
It checks both positive predecessor criteria as well. A separate grid
constructs all contexts w_i w^r with both parent choices and r=1,2,3
on the same coordinate range: 210 full-mode and 84 quick-mode cases.
Their branches, predecessor existence, 3-adic condition and signed lift
floor are checked directly.

The separate binary-cell grid uses A_i<=8 (quick: <=5), omitting
the trivial target conductor. It constructs both signed parent anchors
at beta in {-1,0,K_u-1,K-1,K+1}, with duplicates removed, and
checks addresses {-3,-1,0,1,A,A+2}. Full mode has 34 source pairs
and 3720 address checks; quick has 13 and 1392. It independently
constructs the bilateral first-rung row-zero covers, including negative
witness indices. Target modular inverses occur only in the comparison
calculation, never in the constructor.

The six retained larger positive realizers in `assets/cases.json` are
checked by direct iteration of their entire repeated prefix, exact
endpoint arithmetic, maximality, both next parent blocks and the same
unreduced signed addresses. The r=1111, y=-1 case defeats blind
renewal of the first inverse-window floor. They are finite controls;
none is asserted to be a divergent H2/NT orbit. The recentering leg
checks the exact congruence for the family r=1111+1705t, its first
two positive realizers, cropping to two copies, and 38 actual bounded
recenterings with exit length <=3, word length <=4 and copy count <=2.
The universal bounded-recentering rejection has a separate proof.

The small valuation grid distinguishes the multiplicatively independent
and power-of-two cases and rejects exact zero. The growth controls check
the stated inequalities on exact near-critical brackets through K=5000.
Neither finite grid verifies a published transcendence theorem or the
asymptotic proof. Bugeaud--Laurent Theorem 3 and L328 have their separate
declared roles on the source-window page.

The full large leg verifies the two retained Farey parents by exact
integer powers, constructs the full composite conductor, and recomputes
T=27, R=205, ceil(N/D)=99766717 and the displayed 179-bit floor.
It checks the integer rounding inequality, including a false-floor
control. It does not generate the mechanical word, scan the window,
build its wall, identify a cofinal event family, or certify a floor at
another rung. The asset contains exact exponent coordinates and the
claimed mathematical values, not cached success output or file hashes.

All conclusions remain author-recorded. The
[[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_proof|source-window proof]]
and [[theory/g2_divergence/L885_signed_lift_parent_continuation/_proof|continuation proof]]
give the logical scope of these computations and the remaining
fixed-orbit obligations.
