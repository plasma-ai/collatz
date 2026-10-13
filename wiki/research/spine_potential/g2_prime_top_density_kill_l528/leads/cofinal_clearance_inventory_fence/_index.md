---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/cofinal_clearance_inventory_fence
desc: |
  Lead: exact max-plus countermodel families fence the
  subsequence-to-density seam. Cofinal pd anchors with clearance at
  most four, or exactly zero, may have zero density while skipped
  clearance mass is quadratic, and selected-boundary slope excess
  can cross arbitrary finite thresholds. Thus H2 forces no density,
  skipped-mass, run-length, or one-sided slope law at the depth/gap
  ledger level. Escape needs the cofactor, S-unit, or
  word-arithmetic lane; any bank consumer must spend the plus sign.
tags: []
sources: []
research_state: candidate
review_status: reviewed
created: 2026-07-30T03:00:00Z
updated: 2026-10-07T21:03:37Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/cofinal_clearance_inventory_fence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/cofinal_clearance_inventory_fence/evidence/_index|evidence/]]: Exact-integer evidence for the cofinal-clearance inventory fence:
both parametric grammar families and every clearance formula, the
zero-density CARRY specialization with quadratic skipped mass, an
alternating exact slope-steering run, the two periodic predecessor
words, and the seed-63 finite genuine-map shadow. Standard library;
the driver writes structured JSON to a caller-selected directory.

***

**A standing design fence**: candidate arguments reading density, mass,
run, or slope laws aggregated from H2's cofinal inventory at ledger level
are excluded before any attempt; the fence composes with the
post_floor_counting_fence (the counting route is closed against the full
post-FLOOR hypothesis set by explicit witness).

**Lead, tier 0 (author-recorded).** The family theorem and its corollaries
are candidate proofs (tier 0) that survived the independent refutation cycle
retained under evidence/verify/; the finite replay is
**computational evidence**; the lane disposition is a **failed approach and
the obstruction it revealed**. No verification tier is asserted.

**Verification record.** This fence survived an independent fresh-context
refutation cycle run by an independent verifier as of 2026-07-30: the
refutation failed, and the cycle's structurally disjoint keeper leg is preserved
at `evidence/verify/`, its printed batch label named for the subject — it
attacks the Families P/Z inventory statements with independent exact-integer
constructions, enumerating every two-macro parameter pair in bounded boxes,
ranking anchors globally by the positional score `S = 3d − 2p`, certifying
terminal-anchor dominance before using any finite maximum, proving the
sparse/run/mass mutations by parameterized witnesses, and choosing alternating
slope witnesses by bounded linear minimization with exact power comparisons.
That is an independent survival record and strengthens this page's standing; the
page remains a lead and asserts no verification tier.

## Result

H2 supplies, by [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E),
some fixed `V` and cofinally many pd anchors `s_n` with `Q_{s_n}≤5V`. It
does not make those anchors consecutive. In the exact max-plus anchor ledger
of L577(A)–(C), this cofinal inventory implies no further law of any of the
following named forms:

- positive lower density or bounded gaps for the selected anchors;
- a uniform bound, sublinear bound, or selected-count bound on the skipped
  clearances or their total mass;
- a run-length bound on the skipped anchor blocks;
- one-sided growth, decay, or monotonicity of the slope excess
  `R=(log_2 3−1)Σd−Σg`.

The relevant surviving cross-block ledger control is the already-filed closed
cone:
from a selected exit `e_n`, every later anchor `p` obeys
`3d_p≤2(p−e_n)+Q_{s_n}`. The families below satisfy that cone exactly and
make each of the named quantities independently large or sparse.

This is a ledger-level obstruction, not a positive-orbit construction. It
does not refute a law that consumes THEOREM U's mantissas, global integrality,
or word arithmetic.

## The exact ledger

Let anchors have positions `p_i`, depths `d_i≥1`, and gaps `g_i≥1`, with

```
p_{i+1}=p_i+d_i+g_i,       e_i=p_i+d_i,
S_i=3d_i−2p_i.
```

Define the clearance by L577(B)'s closed form

```
Q_i=max(0, max_{k>i}(3d_k−2(p_k−e_i))).
```

An anchor is pd exactly when `S_i≥S_k` for every `k>i`. These definitions
imply L577(C)'s max recursion identically; they are the precise
depth/position projection of the anchor stream, with no mantissa or orbit
realization added.

## Family P: cofinal clearance at most four

Choose arbitrary integers `K_n≥1`, `G_n≥1`, and an initial selected depth
`H_0≥1`. At selected anchor `s_n` of depth `H_n`, put a gap `G_n`, then
`K_n` filler anchors of depth `2`, with every remaining gap in the macro-block
equal to `1`. Thus the next selected anchor lies

```
L_n=G_n+3K_n
```

steps after the selected exit. Set

```
H_{n+1}=floor((2L_n+4)/3),     q_n=3H_{n+1}−2L_n ∈ {2,3,4}.
```

**Family theorem P.** Every selected anchor is pd and

```
Q_{s_n}=max(0,6−2G_n,q_n) ≤ 4.
```

For the `t`-th filler, `1≤t≤K_n`,

```
Q_{n,t}=2G_n+6t+q_n−2.
```

*Proof.* Relative to the selected exit, the filler-anchor scores start at
`6−2G_n` and decrease by six; the next selected score is `q_n`. Relative to
the selected anchor itself, its own score is `5H_n≥5`, while all these future
scores are at most four, so it is pd. Moreover
`S_{s_{n+1}}+2e_{s_n}=q_n<5H_n=S_{s_n}+2e_{s_n}`, so the selected scores
strictly decrease. Induction makes the next selected anchor the maximum of
the future beyond every filler. From the `t`-th filler exit its distance is
`3(K_n−t)+1`; substituting `3H_{n+1}=2G_n+6K_n+q_n` gives the displayed
clearance. ∎

By L577(E), each selected block therefore contains a pd run point of depth
one; H2 holds at `V=1` along these blocks, regardless of the parameter
sequences. The skipped clearance mass in macro-block `n` is

```
K_n(2G_n+q_n−2)+3K_n(K_n+1),
```

quadratic in `K_n`; the selected set has anchor-density zero whenever
`N/(N+Σ_{n<N}K_n)→0`. Taking `H_0≥2`, `G_n=1`, `K_n=n+1` also lies on the CARRY
ledger face: the selected density is zero, skipped clearance mass is
quadratic per block, and `R→∞`. Indeed the macro multiplier is

```
3^{H_n+2K_n}/2^{H_n+3K_n+1}
 = (3/2)^{H_n}(9/8)^{K_n}/2
 ≥ (9/8)^{K_n+1},
```

because `H_n≥2`; the product diverges.

## Family Z: cofinal clearance exactly zero

Choose arbitrary `K_n≥1`, `G_n≥2`. After selected depth `H_n`, put gap
`G_n`, one filler of depth `1`, then `K_n` fillers of depth `2`, all remaining
gaps equal to `1`. Put

```
L_n=G_n+2+3K_n,
H_{n+1}=floor(2L_n/3),         q_n=3H_{n+1}−2L_n ∈ {−2,−1,0}.
```

**Family theorem Z.** Every selected anchor is pd with `Q_{s_n}=0`. The
depth-1 filler has clearance `q_n+2G_n+2`, and the `t`-th depth-2 filler has

```
Q_{n,t}=q_n+2G_n+6t+2.
```

The proof is the same score comparison. From the selected exit the first
filler score is `3−2G_n<0`, every depth-2 filler score is at most
`2−2G_n≤−2`, and the next selected score is `q_n≤0`; hence the clearance is
zero. From a filler exit the next selected anchor is the future maximum and
gives the displayed formulas. The skipped mass is again quadratic and the
selected density can again be zero. Here L577(E)'s H2 witness is the selected
block's pd even exit, of depth zero.

The periodic words that first exposed the seam are predecessor countermodels
with the same max-plus mechanism (they are not instances of the displayed
floor recurrence):

```
V=1: d=(9,2,2,2,2),   g=(1,1,1,1,1),   Q=(4,7,13,19,25);
V=0: d=(9,1,2,2,2,2), g=(2,1,1,1,1,1), Q=(0,4,7,13,19,25).
```

Their selected phase is cofinal and pd. The first has `3^17>2^22` and
`2^40>3^18`; the second has `3^18>2^25` and
`2·7<3(18−9)`. The seed-63 orbit gives a finite genuine-map shadow:
selected anchors `(0,16)`, source depth `6`, source clearance `0`,
`O=11`, `E=5`, so `3^11>2^16` but `2E<3(O−6)`.

## Slope freedom

Put `a=log_2 3−1` and `γ=2log_2 3−3>0`
(`3^2>2^3`). Across a Family-P macro-block,

```
ΔR_n = aH_n + γK_n − G_n.
```

For fixed current `H_n`, taking `G_n=1` and `K_n` large makes this exceed
any prescribed finite threshold; taking `K_n=1` and `G_n` large makes it
smaller than any prescribed finite threshold. The recurrence still defines a
positive next depth in both cases. Recursively, selected-boundary `R` can be
made to cross any alternating sequence of finite upper and lower targets.
Thus the cofinal bounded-clearance inventory itself forces neither CT nor NT
and no intermediate rate; the face split needs genuinely extra input.

## Why the repetition-density wall is not already a forced law

The density wall on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]
is explicitly computational evidence, not a theorem, and its search space is
the equality family `g≡1`, `d∈{1,2}` with H2 at every anchor. Family P's
zero-density CARRY specialization inserts selected depths
`H_{n+1}=2K_n+2`, outside that family; those unbounded, sparse separators are
exactly the skipped inventory the cofinal hypothesis leaves free. The
repetition law (a candidate proof on that lead) may still kill particular
members as honest infinite orbits, but doing so consumes word arithmetic
beyond the L577 ledger. It is therefore
an escape lane from this fence, not a density consequence already forced by
H2.

## Sign site and reopening conditions

The score ledger originates in the plus-lane run law
`v_2(T(x)+1)=v_2(x+1)−1`, but the families never assign `A`, `m`, or the
bank. The `+1` enters the transfer pinch only at THEOREM U's positive carry
and the even-bank factors `1+(2^g−1)/A`. On the `3x−1` twin those factors
have the opposite sign; the abstract score families survive. Therefore this
record fences exactly sign-blind depth/gap arguments, just as the
constant-stride ghost preserves word combinatorics while losing the
positive-integer run floor.

The cofinal-inventory lane reopens only when an argument names where it leaves
this family:

1. THEOREM U's **cofactor lane**, tying endpoint mantissas to the carry;
2. the **S-unit/Diophantine lane**, using unbounded-precision finiteness rather
   than a finite cylinder;
3. a proved **word-arithmetic rigidity lane** that handles sparse,
   unbounded-depth separators, not only the `{1,2}` equality corner.

The retained bank is the sign-site consumer, not a fourth lane: the
even-bank cap closes a ledger-only lower-bound injection, while any genuinely
new plus-sign Archimedean law must enter through the restrictive side of the
retained identity.

A proposed density or skipped-mass law that consumes none of these is a
rephrasing of the consecutive-tail error.

## Scope

No member is asserted to satisfy THEOREM U, to be an infinite positive orbit,
or to disprove L528. Every finite depth/gap prefix has the ordinary parity
cylinder realizations already recorded on the face-freeze route, but that
finite realizability supplies no infinite orbit. This page definitively fences
the cofinal-to-consecutive move at the L577 max-plus ledger level and no
higher.
