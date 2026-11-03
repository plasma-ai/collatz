---
name: theory/g1_tower/L826_rational_reset_budget_obstruction
desc: |
  Positive dyadic rational block states satisfy the exact positive-carry
  recurrence, real depth floors, ternary valuation laws and positional H1
  while making infinitely many exponentially costly ternary resets.
  These premises alone cannot bound the total reset cost; binary
  normalization is absent, and no natural Collatz orbit is constructed.
tags: []
sources: []
id: L826
statement: |
  There exist integers d_i>=2 and g_i>=1 and positive dyadic rationals
  m_i>=1, i>=0, with d_i tending to infinity, such that
  2^(d_(i+1)+g_i)m_(i+1)=3^d_i m_i+2^g_i-1 for every i.
  Set x_i=2^d_i m_i-1. Between these block endpoints apply
  x -> (3x+1)/2 for d_i steps and x -> x/2 for g_i steps, according
  to the prescribed word w=1^d_0 0^g_0 1^d_1 0^g_1 ... .
  Write z_k for the resulting state at individual time k.
  Let runDepth(w,k) be the number of consecutive ones starting at k,
  and let the future score from k at distance j be
  3 runDepth(w,k+j)-2j, for k,j in N.
  All these rational states are positive and satisfy
  z_k+1>=2^runDepth(w,k). The word satisfies positional H1:
  for every V in N there is K in N such that every k>=K with
  3 runDepth(w,k+j)<=3 runDepth(w,k)+2j for all j>=0 has
  runDepth(w,k)>V. Put e_i=v_3(m_i), a_i=d_i+e_i and
  b_i=v_3(2^g_i-1). All e_i are nonnegative;
  e_(i+1)=min(a_i,b_i) when a_i!=b_i and e_(i+1)>=a_i when
  a_i=b_i. Infinitely many indices satisfy
  e_i=0, g_i=2*3^(d_i-1), and e_(i+1)>=d_i.
  At each such index the first following run start is the unique
  maximum of the future score measured from the first zero of this
  block, and 3d_(i+1)>2g_i. Thus even these exact recurrence, size,
  ternary-valuation and H1 conditions do not imply finitely many
  such resets or finite total gap cost. The construction has
  m_0=1,d_0=2 and m_1=5/4,d_1=2; it does not satisfy the requirement
  that every m_i be an odd integer, and is not a natural Collatz orbit.
  [map: prescribed shortcut branches on positive rationals]
status: proved
tier: 0
lean: Collatz.L826.claim
depends_on: []
created: 2026-10-20T13:12:00Z
updated: 2026-10-20T13:22:03Z
---

# theory/g1_tower/L826_rational_reset_budget_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L826_rational_reset_budget_obstruction/_proof|_proof]]: A constructive infinite rational model with positional H1 and
infinitely many expensive ternary resets, including its exact
pd inventory and the failed binary normalization.

[[theory/g1_tower/L826_rational_reset_budget_obstruction/evidence/_index|evidence/]]: Exact rational replay of two reset stages, direct positional-score
checks, binary-normalization failure, and genuine integer-orbit
controls for the block and valuation laws.

***

## Significance

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/reset_budget|reset-budget attempt]]
tries to pay for ternary replenishment using its long even gap and the
future peak required by H1. This claim constructs an infinite model of
that proposed set of premises with unboundedly many resets. It decides
against deriving a finite reset budget from those premises alone.

The missing condition is concrete: the normalized cores must be odd
integers, so the prescribed word is the actual parity word. A rational
sequence obtained by choosing branches in advance does not have that
property. The result excludes neither an argument using it nor an
H1-dependent ranking law on natural orbits.

## Proof

The
[[theory/g1_tower/L826_rational_reset_budget_obstruction/_proof|construction alternates finite growth intervals and prescribed expensive resets]].
Every interval ends after finitely many steps. Its run-start scores
strictly decrease, and an explicit formula gives the entire infinite
pd inventory. The argument is self-contained.

## Scope and sign-site

The term `2^g-1` retains the positive affine carrier. All recurrences
are exact over positive dyadic rationals, and all ternary valuations
are valuations of those same rationals. The real and ternary data
are not independently assigned. What fails is binary normalization.
Already the first proposed next odd run starts at the even state `4`.
No natural counterexample to Collatz, G1-K or the H1 exclusion is
claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L826_rational_reset_budget_obstruction/evidence/main.py
```

The
[[theory/g1_tower/L826_rational_reset_budget_obstruction/evidence/_index|evidence page separates the finite exact checks from the infinite construction]].
The first two reset stages are small enough to replay. No computation
of the enormous later stages is required by the proof.

## Current standing

Proved, tier 0: an author-recorded construction by Plasma AI. The
executable checks are author checks. The declaration named in the `lean:`
field, `Collatz.L826.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide).
No `Fidelity.lean` pins and no independent whole-statement fidelity audit
are retained, and no independent review is asserted, so the tier stays
as recorded.

## Roadmap

The stated obstruction has no remaining proof obligation in the
recorded argument. The linked research attempt retains the unresolved
binary condition and the open G1-K target.
