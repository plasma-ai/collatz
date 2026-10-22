---
name: theory/g2_divergence/L922_typed_coercive_word_bound
desc: |
  State-dependent terminal vectors and weak natural-matrix inequalities,
  together with binary-length coercivity, bound every guarded positive
  orbit. A scalar depth-one certificate calibrates the criterion; the
  depth-two and all-depth constructions remain open.
tags: []
sources: []
id: L922
statement: |
  Fix B>=1, M=2^(B+1), and the valid positive words and rules of L917.
  For each digit s=(q,a), let F_s(z)=A_s z+v_s on N^d, d>=1, with
  nonnegative integer entries, and choose r_q in N^d for every residue.
  A word composes maps in reverse numerical order, F_(s1)...F_(sk),
  and is read at its outgoing residue r_q. Let e select coordinate d.
  Suppose exchanges have componentwise nonnegative matrix and constant
  drops; left conversions have nonnegative drops in row d and constant
  coordinate d; and every terminal rule uR->vR with incoming residue q
  satisfies F_u(r_(out(u,q)))>=F_v(r_(out(v,q))) componentwise.
  Suppose also (A_s)_(d,d)>=1 and (v_s)_d>=1 for every binary digit s.
  For the canonical binary word w(n), omitting its leading one, put
  K(n)=e F_(w(n))(r_(n mod M)). Then every positive shortcut orbit from n
  with v_2(T^t(n)+1)<=B for all t is bounded above by
  max(2, 2^(K(n)+1)-1). In particular it cannot diverge; no exclusion of
  bounded nontrivial cycles is asserted. At B=1 the hypotheses hold in
  dimension one with F_fq(z)=F_tq(z)=z+1, F_dq(z)=z+2 for ternary d,
  and r_q=q mod 2. No certificate at B>=2 or family for all finite B is
  asserted. [map: L917 positive-word system; shortcut T]
status: proved
tier: 0
depends_on: [L917]
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# theory/g2_divergence/L922_typed_coercive_word_bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L922_typed_coercive_word_bound/_proof|_proof]]: Compatible outgoing residues make local weak inequalities survive
contexts; auxiliary normalization and binary growth bound actual
integer values without strict termination.

[[theory/g2_divergence/L922_typed_coercive_word_bound/evidence/_index|evidence/]]: Forwarding entry point for exact typed-boundary certificate checks,
binary coercivity controls and the failed depth-two scalar extension.

***

This is a conditional certificate criterion for the divergence target.
It replaces strict termination by a nonincreasing quantity whose value
on canonical binary words bounds their length. The finite inequalities
are explicit sufficient conditions; their solvability for each `B>=2`
has not been proved.

**Dependency roles.**
[[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_index|L917 supplies the exact integer simulation and terminating auxiliary normalization]].
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/typed_word_bounds|research route]]
states the construction still required and the affine-template failure.

## Proof

The [[theory/g2_divergence/L922_typed_coercive_word_bound/_proof|proof]]
uses the actual outgoing residue at the terminal boundary, monotonicity
under compatible prefix contexts, and normalization to the unique
binary representation. It never replaces the positive orbit by an
arbitrary residue path.

## How to verify

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L922_typed_coercive_word_bound/evidence/main.py
```

The shared driver checks all local inequalities of the depth-one scalar
certificate and controls the rank on valid mixed words. The unbounded
conditional implication has a written proof; finite samples do not
establish the missing depth-two or parameterized construction.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. This is a proved
implication with a depth-one instance, not a solution of the SAT branch.
No independent review or formalization is asserted.

## Roadmap

The criterion and its stated calibration have no remaining proof gap.
Constructing its hypotheses outside the excluded affine-prefix class
for every finite `B` remains an open link of the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT sketch]].
