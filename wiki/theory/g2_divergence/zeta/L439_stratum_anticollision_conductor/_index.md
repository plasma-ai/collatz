---
name: theory/g2_divergence/zeta/L439_stratum_anticollision_conductor
desc: |
  L439 (within-stratum anti-collision): for distinct branch words V,
  W of equal length A and equal weight k, v2(C(V) - C(W)) equals the
  first index where V and W differ, and is <= A - 2 -- attained in
  every stratum. So C is injective mod 2^{A-1} per stratum: the
  within-stratum conductor is t*(A) = A - 1, linear -- proved, not
  fitted. Cross-stratum the valuation-agreement equality fails
  (witness at A = 2). Proved; map: shortcut T_d on Z_2.
tags: []
sources: []
id: L439
statement: |
  Work in the shortcut frame, named in-statement: for a branch word
  V in {0,1}^A with k ones let
  C(V) = SUM_i v_i 3^{sigma_i} 2^i with sigma_i = #ones of V at
  indices > i; the (A, k)-stratum is the set of words of length A
  with exactly k ones; V^infinity is the A-periodization of V;
  ell(.,.) is the agreement length of two letter sequences (for
  distinct equal-length words, ell(V^infinity, W^infinity) is the
  first index at which V and W differ). Then for every A >= 2,
  every 1 <= k <= A - 1, and all V != W in the (A, k)-stratum:
  v2( C(V) - C(W) ) = ell( V^infinity, W^infinity ) <= A - 2,
  and the bound A - 2 is ATTAINED in every such stratum
  (constructively: V = P|01, W = P|10 for any prefix P of length
  A - 2 with k - 1 ones). Consequently V -> C(V) is injective
  modulo 2^{A-1} on every stratum and fails to be injective modulo
  2^{A-2} on every stratum with 1 <= k <= A - 1: the within-stratum
  conductor is exactly t*(A) = A - 1, linear in A. Scope: nothing
  transports across strata -- for equal-length words of different
  weights the equality v2(C(V) - C(W)) = ell(V^infinity,
  W^infinity) is FALSE (witness A = 2, words 10 vs 11: C = 1 and
  C = 5, so v2 = 2, while ell = 1). [map: shortcut T_d(n) = n/2 (n
  even), (3n + d)/2 (n odd) on Z_2, d in {+1, -1}, as the frame
  naming C; the displayed statement is sign-free -- C(V) does not
  involve d]
status: proved
tier: 0
depends_on:
  - L438
created: 2026-07-23T22:55:00Z
updated: 2026-10-07T20:18:25Z
---

# theory/g2_divergence/zeta/L439_stratum_anticollision_conductor

[[theory/g2_divergence/zeta/_index|..]]

[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/_proof|_proof]]: Proof of L439: the halo-law specialization at a branch fixed
point gives v2(C(V) - C(W)) = ell(V^inf, W^inf) within a
stratum; a weight argument caps it at A - 2; a two-letter swap
attains the cap; hence the conductor t*(A) = A - 1. Cross-stratum
witness closes the scope.

[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/_index|evidence/]]: Machine evidence for L439: exhaustive within-stratum pairwise
verification of the valuation-agreement equality, the A - 2
bound and its attainment, both conductor moduli, the
cross-stratum failure witness, and a corrupted-C probe.

***

**Significance.** The branch constants C(V) are the numerators of
the depth-A branch fixed points x_d(V) = d C(V)/Delta(V) -- the
candidate cycle realizers. Within a stratum (fixed length A and
weight k, hence fixed Delta), this claim pins their 2-adic
separation exactly: two distinct candidates collide to depth
precisely the first index where their words differ, never deeper
than A - 2, and that depth is realized in every stratum. The
consequence is the *linear conductor*: reading the candidates
modulo 2^{A-1} already separates every same-stratum pair, and no
smaller modulus does. In the truncated-explicit-formula lane this
is the "quantization conductor O(m)" leg -- here it is proved with
the explicit constant, not fitted to data. The engine is the halo
law of [[theory/g2_divergence/zeta/L438_blind_main_term/_index|L438]]
(depends_on: the equality is its specialization at a branch fixed
point), and the truncated explicit formula (L440, sibling claim of
this theme) records it as the lane's conductor leg without consuming
it in its proofs.

**Scope honesty (repaired display).** The anti-collision input this
sharpens is a *same-stratum* statement, and the sharpening A - 2
lives strictly in that scope. The agreement-length ceiling A - 1
for distinct equal-length periodized words is attained only by
unequal-weight pairs -- and there the valuation-agreement equality
itself fails (the A = 2 witness in the statement), so no part of
this claim transports across strata. An earlier display of this
material stated the cross-stratum reading carelessly; the statement
above carries the scope fence explicitly.

**External-statement note.** The bound A - 1 that this claim
sharpens to A - 2 coincides with the anti-collision input P3 of an
adelic-rigidity records lane not yet filed in this corpus; the
derivation here is complete and self-contained, so nothing on this
page inherits any external standing.

**Fence.** Proved for all (A, k) -- this is exact 2-adic
bookkeeping about *candidate* realizers; it carries no information
about which words are realized (census side,
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]])
and excludes no cycle. The machine legs below are calibration at
their stated depths, never evidence toward infinite statements.

**How to verify.** [_proof.md](_proof.md) is three short arguments on
one page. `evidence/main.py` re-checks everything exhaustively
(quick: all strata A <= 9; full: A <= 12), including per-stratum
attainment, both conductor moduli, the cross-stratum witness, and a
corrupted-C falsifiability probe; `--quick` ~0.1 s, full ~0.4 s
(documented in the script).

**Fidelity and provenance.** This claim carries a minted id: its
content was historically filed under the bare-slug
`truncated_explicit_formula` page group (lemma slug zeta1_5, the
anti-collision/conductor section), which carried no registry row of
its own. The filed statement adds the explicit "fails mod 2^(A-2)"
direction (equivalent to the source's attainment claim, no drift),
and the source's F-4 cross-stratum scope repair is declared in the
page's own prose. Nothing on this page inherits external standing
from the old record; the proof and evidence are self-contained.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L439 as the anticollision bookkeeping of its zeta lane: exact 2-adic
conductor moduli per stratum, with the cross-stratum failure fenced]].

**Standing.** Proved for all (A, k) by the self-contained argument in
[_proof.md](_proof.md); machine-checked exhaustively at the stated depths.
Author-recorded (tier 0): that proof and the machine evidence under `evidence/`
are the warrant on this page; the premise L438 reads tier 0 in the live ledger.
This card describes a fresh-context refutation review that verified fidelity to
the source's anti-collision section including the declared F-4 scope repair with
the A = 2 witness recomputed by hand; re-derived the proof (the
halo-law-at-x_d(W) evaluation trick with the sign-free cancellation, the
weight-cap argument, the P|01 vs P|10 attainment, and the degenerate-strata
parenthetical), with the consumed facts verified at L438's _proof.md; found both
evidence modes green (exhaustive pairwise over all strata at the filed depth)
with a corruption mutant dying loudly; and mounted an original two-leg attack --
an independent hash-route (bucket counting, linear not quadratic) pushed to
A <= 18, six levels past the filed depth, confirming injectivity mod 2^(A-1) and
collision mod 2^(A-2) in every nondegenerate stratum, plus exhaustive pairwise
equality at A = 13 middle strata (~4.6M pairs, v2 equal to the first-differ
index everywhere, per-stratum max exactly A - 2) -- that failed to refute the
claim. The review's band-wide finding (no on-page minting declaration) is folded
above as the fidelity-and-provenance paragraph, so the reviewed text differs
from the current page and no record fixes the revision it read; its harness is
preserved verbatim under
[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report, grade or subject revision, so it confers
no tier: no verification record of an independent review of this claim is
retained in this repository. As of 2026-09-17 the card read tier 1 on that
description alone.

## Roadmap

The mathematics is closed -- exact 2-adic bookkeeping proved in full
generality, with the cross-stratum fence stated. Open on the record
side:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming
  its subject date, paths and verdict, graded by a separate
  grader, with the premise L438 reading tier at least 1 at filing
  (it reads tier 0 in the live ledger). The review described in
  Standing left only its harness there.
