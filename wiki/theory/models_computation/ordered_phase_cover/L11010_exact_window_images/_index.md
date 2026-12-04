---
name: theory/models_computation/ordered_phase_cover/L11010_exact_window_images
desc: "Consecutive band windows have exactly the independent row-gcd image lattice, giving prescribed unit endpoints without a coefficient bound."
tags: []
sources: []
id: L11010
statement: |
  Let r>=2, r<A<2r, gcd(r,A)=1, t=A-r and J subset {1,...,t-1}.
  In Q[Y]/(Y^r-1/2) put P=sum_{q=0}^{r-1}(1-1_J(q)/2)Y^q and
  E_{j,p}=4[Y^(Aj mod r)](P Y^p). For any k<=r-t consecutive cyclic
  temporal rows I, let g_j be the gcd of row j. Then
  E_I Z^r equals the product of g_j Z over j in I. Thus any window
  of L<r-t times can be cancelled by an integer Q while its preceding
  endpoint equals that row's gcd, a member of {1,2,4}.
  After cancelling an additional suffix of d times with L+d<r-t,
  the next coefficient can likewise equal its row gcd. The resulting
  padded compression has 3-adic valuation exactly d. No norm bound,
  balanced-coefficient restriction or all-height image theorem is asserted.
status: proved
tier: 0
depends_on: ["L10996"]
created: 2026-10-29T04:22:44Z
updated: 2026-10-29T04:30:37Z
---

# theory/models_computation/ordered_phase_cover/L11010_exact_window_images

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11010_exact_window_images/_proof|_proof]]: Proof retaining the exact word, hypotheses and remaining consumers.

***

Let r>=2, r<A<2r, gcd(r,A)=1, t=A-r and J subset {1,...,t-1}.
In Q[Y]/(Y^r-1/2) put P=sum_{q=0}^{r-1}(1-1_J(q)/2)Y^q and
E_{j,p}=4[Y^(Aj mod r)](P Y^p). For any k<=r-t consecutive cyclic
temporal rows I, let g_j be the gcd of row j. Then
E_I Z^r equals the product of g_j Z over j in I. Thus any window
of L<r-t times can be cancelled by an integer Q while its preceding
endpoint equals that row's gcd, a member of {1,2,4}.
After cancelling an additional suffix of d times with L+d<r-t,
the next coefficient can likewise equal its row gcd. The resulting
padded compression has 3-adic valuation exactly d. No norm bound,
balanced-coefficient restriction or all-height image theorem is asserted.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel proof is claimed. Any analytic source qualification in the proof
remains part of this warrant.

**Significance:** Consecutive band windows have exactly the independent row-gcd image lattice, giving prescribed unit endpoints without a coefficient bound.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]]
identifies this precise common-J matrix for every ordinary band source.
The algebraic image proof is given in full. The
[[theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_index|nonzero consumer]] explains
why a sufficiently cheap lift would matter; it does not supply that cost.

The [proof](_proof.md) gives the complete argument and its limits. The
[[research/models_computation/ordered_phase_cover/evidence/_index|shared exact evidence]] reconstructs the
complete words, native controls and retained filters. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] retains uniform
coefficient cost, smaller periods, arbitrary heights, noncoprime inputs
and an ordinary unit-cycle descent as open obligations.
