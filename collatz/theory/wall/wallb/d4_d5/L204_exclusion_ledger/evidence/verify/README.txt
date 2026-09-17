# L204 verification harness

Independent attack and verification harness for the whole-row verification
of L204 (`math/wall/wallb/d4_d5/L204_exclusion_ledger/` at pinned commit
`9c3fef71fe7d43a7af769ad3548a15c6e2575d9d`, branch `presail.collatz.wallb`).

## Rerun

```sh
bash run_all.sh   # exit 0 iff every leg passes
```

Runs from any clean state with `tar`, Python 3.11+ and the original
shared-package dependencies installed (see the snapshot README). Legs
A-D are pure standard library. Total runtime ~15 s. Leg E uses the
claim-local `../assets/frozen_author_rerun/` snapshot; its manifest lists
the original paths and Git blobs, so the historical Git object is not needed.

## Exact-arithmetic discipline

Every verdict-bearing computation uses Python ints and
`fractions.Fraction` only; no floats appear anywhere in any leg. Density
claims are converted to exact window-count equalities: windows are dyadic,
chosen as multiples of every residue-class modulus involved, so a class
mod M has exactly N/M members in [1, N] and "density d" becomes the
integer equality `count == d * N`, checked as a Fraction identity with
zero tolerance. All searches are bounded on their command line (fail-loud
caps); no unbounded grinds.

## Legs

- `leg_a_ledger_enum.py` — clause (i), the exclusion ledger, plus the
  EVEN3X1 refutation (checks A7a-A7d assert the corrected constants AND
  the falsity of the displayed ones; they fail if the displayed statement
  were right).
- `leg_b_jumpx_modular.py` — the JUMP_X layer parametrization z_t, r_t,
  re-derived by a CRT route and checked to depth t = 200.
- `leg_c_robustness_frontier.py` — theorem (ii) mechanics on two no-AP-tail
  exceptional sets (a density-0 growing-threshold variant and the
  density-1/2 odious set), the deep-tail schedule costs, the (C3)/(C4)
  escape floor, AP-tail positivity instances.
- `leg_d_anchors_densities.py` — the SIGMA/K1 fences: full-residue
  characterization of the all-ones anchor class at q in {3, 5, 9} for both
  signs, twin layer transport, climb log-gain by integer power comparison,
  logarithmic/Banach density mechanisms on residue classes.
- `leg_e_verbatim_rerun.sh` — the author-route reproducibility check: the
  frozen `evidence/main.py` rerun verbatim from committed bytes (both
  modes), regenerated `output/ledger_summary.md` diffed against the
  comparison fixture preserved at its original path inside the snapshot.
  This leg is deliberately the author's own route and
  is NOT the structurally disjoint leg.

## The structurally disjoint reproduction leg

Leg A is the disjoint reproduction required by the verify charter. The
author's evidence derives residue-class identities algebraically
(congruence solving), computes union densities as closed-form Fraction
sums, and spot-replays individual members at ~2^186. Leg A instead scans
full dyadic windows integer by integer, deciding membership from each
family's DEFINING nu2 property, generates members parametrically as a
third route, and converts every density claim into an exact finite count
equality. Different enumeration direction (pointwise definitional scan vs
class algebra), different generation method (window enumeration vs
congruence representatives), different verdict primitive (exact finite
counting vs symbolic summation): a bug in congruence manipulation cannot
reproduce as the same bug in a pointwise nu2 scan, and vice versa. Leg B
additionally rebuilds z_t by CRT + branch selection instead of the
author's closed form.

## Findings encoded in the legs

Checks A7a-A7d demonstrate the refutation of the displayed EVEN3X1
parenthetical: the depth-t slice of {2z : 3z + 1 = 2^(t+1) w, w odd} is
one residue class mod 2^(t+3) (density 2^-(t+3)), strictly contained in —
never equal to — a class mod 2^(t+2), and the union over t >= t_min has
exact density 2^-(t_min+2), not the displayed 2^-(t_min+1); the displayed
figure is exactly the density of the z-PARAMETER set (A7d), which is what
the author's own evidence leg (`even3x1_compound_ok`) actually checks.
