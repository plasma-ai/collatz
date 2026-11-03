---
name: theory/g1_tower/L827_positive_anchor_backtrace_bound
desc: |
  An integral inverse shortcut word applied to alpha*n+beta, with
  positive integer alpha and beta, has value at least
  (alpha/beta)*n+1 when its one-count a satisfies 3^a dividing n.
  Hence bounded-one-count inverse words cannot lower sufficiently
  3-divisible seeds through positive affine partners with alpha>=beta.
tags: []
sources: []
id: L827
statement: |
  Let T(x)=(3x+1)/2 for odd integers x and T(x)=x/2 for even
  integers x. For a finite Boolean word p of length h and one-count
  a, define C_0=0 and C_(i+1)=3^(p_i)C_i+p_i*2^i, and write
  C_p=C_h and B_p(y)=(2^h*y-C_p)/3^a.
  Let n, alpha and beta be positive integers with 3^a dividing n.
  If z=B_p(alpha*n+beta) is an integer, then B_p(beta) is a
  positive integer, z is positive and has actual parity prefix p,
  T^h(z)=alpha*n+beta, and beta*(z-1)>=alpha*n.
  In particular alpha>=beta implies z>n. Consequently, for any
  A>=0 and positive n divisible by 3^A, no integral inverse word
  with at most A ones, of any length, lowers n through any partner
  alpha*n+beta with positive integers alpha>=beta>=1. For the
  partner 2n+1 the sharper bound is z>=2n+1. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L827.claim
depends_on: []
created: 2026-10-20T15:15:00Z
updated: 2026-10-20T15:35:15Z
---

# theory/g1_tower/L827_positive_anchor_backtrace_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_proof|_proof]]: Integrality of a positive-endpoint inverse word forces all branch
guards. Transferring that integrality to beta gives an integer
floor, which the positive carry turns into the back-trace bound.

[[theory/g1_tower/L827_positive_anchor_backtrace_bound/evidence/_index|evidence/]]: Literal finite-word checks of the positive-anchor inverse bound,
branch realization, empty-word boundary, and controls for the
coefficient, ternary-depth and carrier-sign hypotheses.

***

## Significance

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/prefix_mergers|prefix-merger attempt]]
constructs smaller seeds which share an entire future word. One
construction first merges a seed with `2n+1` and then takes an inverse
word from that companion. The present bound shows exactly what a
bounded number of inverse odd steps cannot accomplish: seeds divisible
by a sufficiently large power of three escape that construction,
regardless of the allowed number of inverse even steps.

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/backtrace_height|back-tracing source comparison]]
uses this bound to separate residue access from smaller-seed access.
This is an obstruction to that transfer, not to every merger method
or to G1-K.

## Proof

The
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_proof|proof transfers integrality to the positive anchor beta]]
and uses the nonnegative literal `+1` carry. It is elementary and
consumes no external theorem.

## Scope and sign-site

The inequalities use `beta>=1`, `3^a|n`, and the positive carrier.
The conclusion `z>n` also uses `alpha>=beta`. Dropping those
hypotheses is not licensed. A construction with an unbounded number
of inverse odd steps remains possible. In the `2n+1` construction,
a smaller predecessor must use more than `v_3(n)` odd steps; this
necessary condition supplies neither the predecessor nor a height
bound for it.

The bound is not sign-blind. For the shortcut `3x-1` map, the
one-letter inverse applied to `n+1` at `n=9` is `7<9`. Its negative
carry invalidates the inequality used here.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L827_positive_anchor_backtrace_bound/evidence/main.py
```

The
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/evidence/_index|finite evidence]]
checks literal inverse words, their realized parities and the bound,
including controls for the coefficient and sign hypotheses. The
universal statement rests on the written proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The checks are author
checks. The declaration named in the `lean:` field,
`Collatz.L827.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so
the tier stays as recorded (tier 0). No independent verification or
horn exclusion is asserted.

## Roadmap

The recorded argument proves the stated bound. The linked merger
sketch still owes a smaller predecessor on every hypothetical least
positive natural H1 seed; increasing inverse odd depth alone does
not discharge that obligation.
