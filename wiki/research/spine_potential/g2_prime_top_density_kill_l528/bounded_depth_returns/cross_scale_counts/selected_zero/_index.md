---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero
title: "Selected-zero matchings and signed ternary blocks"
desc: |
  An exact selected-phase polynomial and a coarse-cut consumer preserve
  zero triples; a uniform signed block bound and the H2 bridge remain open.
tags: []
sources: []
created: 2026-10-27T14:40:00Z
updated: 2026-12-04T02:12:50Z
---

# Selected-zero matchings and signed ternary blocks

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/_index|band_selection/]]: Geometric labels permit a weaker pair contraction while preserving
every occupied zero band; the uniform carry bound and H2 bridge are open.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/evidence/_index|evidence/]]: Complete CRT reconstruction, literal triples, fixed phase assignments
and native controls check the finite scope of the selected-zero route.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/finite_guards|finite_guards]]: Literal matching witnesses separate actual signed blocks from phase
averaging, altered past labels and an invalid inverse-transport closure.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/scope_limits|scope_limits]]: Endpoint qualifications and explicit counterexamples delimit norm and
affine shortcuts without exhausting signed selected-phase estimates.

***

**Result.** Selecting translation residue zero before refining gives a
smaller matching count that still contains every triple of actual
intersections. Its signed polynomial is exact. Two or three ternary digits
can be treated as one block, preserving compensation between their
discrepancies. A uniform quadratic allowance would exclude infinite P5;
that arithmetic estimate and the unrestricted-H2 connection remain open.

All closed arguments below are author-recorded, tier 0. The finite tests
are not an independent review, a uniform theorem, or a proof of L528.

## End-to-end sketch

1. Use the original complete ordinary sets F_b,P_b, with future cost
   L_b=b+1 and positive past cost K_b=min{k:3^k>2^(b+1)}. Keep every
   affine deposit, literal band interval and endpoint depth. Deduplicate
   integers before constructing edges (b,a,p). Put S_B=sum_b|F_b intersect P_b|.
2. Let nu_B(m) count ordered triples with distinct future coordinates and
   distinct past coordinates, each satisfying tau=(a-p)/4=0 mod m.
   Cross-role equality is allowed. Then (S_B)_3<=nu_B(m) at every modulus.
   The exact weighted rook polynomial G_q satisfies
   G_q(0)=nu_B(m) and G_q(1)=q^3 nu_B(qm).
   [[theory/g2_divergence/L4962_p5_selected_zero_consumer/_index|L4962 proves these identities and the conditional consumer]].
3. For a path m_0=4, m_(j+1)=q_j m_j, q_j in {2,3,9,27}, to
   m_T>=Q_B=2^ceil(9B/10), put
   e_j=[nu_B(q_j m_j)-q_j^(-2)nu_B(m_j)]_+ and
   E_B=sum_j e_j product_(s>j)q_s^(-2). The full-word mass bound gives
   (S_B)_3<=C 2^(-B/10)+E_B. **[GAP 1]** Supply E_B=o(B^3).
   L1016 then excludes an infinite P5 orbit from one fixed positive source.
4. A concrete sufficient input is **[GAP 1a]** the
   [[theory/g2_divergence/L4963_p5_selected_block_bound/_index|open uniform block estimate L4963]]:
   at every m=4*3^ell<Q_B, some h in {2,3} satisfies
   nu_B(3^h m)<=3^(-2h)nu_B(m)+A B^2, with A independent of B,ell.
   Choosing such blocks gives E_B<=(81/80)A B^2 and S_B=O(B^(2/3)).
   This supplier uses the original windows. Stronger-window tests are
   comparisons, not additional quantifiers or a proof of the supplier.
5. The actual six-history carry phases must supply GAP 1 or GAP 1a.
   [[theory/g2_divergence/L4964_p5_selected_inverse_transport/_index|L4964 transports selected edges integrally without changing their normalized phases]].
   It changes their intervals and history budgets, and does not close
   on the original family. The [finite guards](finite_guards.md) exhibit
   that failure and show why arbitrary past phases cannot replace them.
6. **[GAP 2]** P5 exclusion has no held implication to unrestricted H2.
   The [rooted replacement](../rooted_h2.md) instead counts distinct
   shallow-pd values from a fixed finite set of positive sources. Its
   uniform bound in both band and time horizons remains open.

Unlike the [all-residue matching count](../modular_matching/_index.md),
nu keeps only the designated phase. At m>=2^(B-2) it equals (S_B)_3;
the consumer need not reach that terminal equality. The all-residue
supplier L4959 and the factorial and separated-band alternatives remain
open. The [scope limits](scope_limits.md) explain why telescoping and
phase-blind norm obstructions do not refute signed arithmetic suppliers.

## Next arithmetic step

Bound the actual block expression

```text
min_(h in {2,3}) [G_(3^h)(1)-3^h G_(3^h)(0)]_+/3^(3h).
```

Keep its signs until after the block is combined. The first test is to
derive a bound from the complete affine lifts that explains both the
34-edge one-digit failure repaired by a two-digit block and the
phase-permutation failure. An induction using inverse transport must
track its affine intervals, past deficits and future surpluses explicitly;
normalizing them to the original dyadic windows is false. The exact
transport preserves m divided by interval width, so that invariant alone
supplies no contraction. A weighted exceptional-level estimate may suffice
without the stronger uniform local assertion.

The [re-runnable evidence](evidence/_index.md) reconstructs complete CRT
cylinders, checks literal triples and preserves native controls. It
neither enlarges an orbit census nor treats residues as independent.

## An occupied-band consumer and a guarded repair

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/_index|geometric-band construction]]
retains the original full windows but counts occupied separated labels.
L4967 proves conditional pair and triple consumers. The pair rate cancels
a growing mixed-zero charge of the triple rate, while the geometric labels
pay for its weaker contraction. The new allowance A J concerns the number
of labels, not the largest band B. L4968 states that open arithmetic input;
it does not follow from L4963 or from restricting its count.

Native surviving phases refute automatic smallest-band death. Restricted
word switches also lose real-interval or current-depth compensation.
Restoring every legal current state repairs the tested two- and three-digit
blocks, but summing over every guarded history family with one block choice
remains open. The new evidence preserves complete words and regenerates
the finite families.

L4965 gives precise implications between all-band counts and ordinary
run lengths, with different constants. L4966 rules out only a specified
bounded exact streaming carry model. Neither supplies a frame-exhaustion
argument. The original all-band suppliers remain open, as does the separate
unrestricted-H2 obligation.
