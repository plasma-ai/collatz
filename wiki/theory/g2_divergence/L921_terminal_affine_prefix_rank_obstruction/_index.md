---
name: theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction
desc: |
  At depth two, nonnegative affine prefix charges plus a nonnegative
  residue-selected affine terminal charge cannot decrease at a left
  conversion or be coercive on binary words. An exact rational dual
  also covers signed charges with an affine storage certificate.
tags: []
sources: []
id: L921
statement: |
  Use the positive labeled words and rules of L917 at B=2, M=8. Give each
  digit s=(q,a) cost c_s(p)=A_s p+C_s at its exact positive incoming
  prefix p congruent to q modulo 8, and give a word of value x and final
  residue r the terminal charge H_r(x)=alpha_r x+beta_r. Suppose every
  c_s(p) and every H_r(x) is nonnegative on its entire positive residue
  class. Let F(w) be the sum of all digit costs and the terminal charge,
  and suppose F weakly decreases on every valid local rewrite. Then all
  binary-digit cost functions are identically zero, every alpha_r is zero,
  and every left conversion has zero drop. In particular
  F(binary(n))=beta_(n mod 8), so F is bounded on all positive binary
  representations and cannot certify divergence exclusion by coercivity.
  Coefficients are arbitrary real numbers, without coefficient bounds.
  The same conclusions about left drops and boundedness on binary words
  hold for signed affine digit and terminal charges if there are
  residue-selected affine functions phi_q(p) such that
  c_s(p)+phi_r(a*p+b)-phi_q(p)>=0 and H_q(p)-phi_q(p)>=0 on every
  positive prefix, where p->a*p+b is the digit action and r its output
  residue. This last assertion is about that specified positivity
  certificate, not arbitrary globally nonnegative signed sums.
  [map: L917 positive-word system at B=2]
status: proved
tier: 0
depends_on: [L917]
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction/_proof|_proof]]: Reconstruct 223 exact weak inequalities and replay a rational identity
killing the binary charges, terminal slopes and left drops; affine
storage reduces to the same cone by telescoping.

[[theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction/evidence/_index|evidence/]]: Exact rational dual for the terminal-affine rank obstruction, with a
forwarding entry point to the shared deterministic row reconstruction.

***

The result closes the affine-terminal repair tested in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/typed_word_bounds|typed word-bound route]].
Its 223 homogeneous inequalities have 96 real variables. The retained
rational identity forces 43 specified nonnegative rows to vanish.
It does not force every rule drop to vanish: the indicator of a value
outside the forbidden residue is a nonconstant admissible example.

**Dependency roles.**
[[theory/g2_divergence/L917_positive_residue_rewrite_simulation/_index|L917 supplies the exact valid positive words and local rules]].
The argument is an extension of the class considered in L919, rather
than an application of its conclusion: adding a terminal charge changes
the dynamic inequalities.

## Proof

The [[theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction/_proof|proof]]
reduces the entire coefficient domain to the exact dual identity and
explains the affine-storage consequence. General coupled word matrices,
nonlinear storage and interpretations restricted by proved whole-future
hypotheses remain outside the result.

## How to verify

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction/evidence/main.py
```

The entry point runs the shared exact checks, including reconstruction
of the 223 rows and rational replay of the retained multipliers. No
solver or discovery log is needed.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. No independent review or
formalization is asserted. This is an obstruction to a specified rank
class, not a bounded-depth divergent orbit or a SAT exclusion.

## Roadmap

Nothing in this statement remains open. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT sketch]]
retains the construction outside this class and its all-depth obligation.
