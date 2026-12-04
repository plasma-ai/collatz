---
name: theory/g0_cycles/L2847_unit_inverse_digit_coding
desc: "Unit inverse digits encode canonical endpoints exactly and give a positive half-displacement energy on every primitive ordinary full source."
tags: []
sources: []
id: L2847
statement: |
  Let m>=3 be odd, d in {-1,1}, and w a positive word of length n
  and total K. Starting from r=1,L=2, read its letters backwards.
  At each letter b choose j in {0,...,m-1} with
  raw=(2^b(r+Lj)-d)/m integral, and replace r by raw and L by 2^b L.
  Every raw lies strictly between zero and the new L. If j_k is the
  digit inserted after k letters, the canonical endpoint is
  R=1+2*sum_(k=0)^(n-1) m^k j_k. Every positive ordinary path in
  this word class has x=r+2^(K+1)kappa, X=R+2m^n kappa,
  and (X-1)/2=sum m^k j_k+m^n kappa, with kappa=floor(X/(2m^n)).
  For an ordinary 3x+1 cycle word w of length 2t and total 2a,
  2^a>3^t, let j_(i,k) be these digits for the full word rotated
  by i, and set W=sum_(i,k)(j_(i,k)-j_(i+t,k))^2, indices i mod 2t.
  Then W=0 iff w=vv for a t-letter word v. Thus W>0 for a
  primitive 2t-word. W is even and invariant under rotation.
status: proved
tier: 0
depends_on: [L2843]
created: 2026-10-27T18:17:12Z
updated: 2026-10-27T18:17:12Z
---

# theory/g0_cycles/L2847_unit_inverse_digit_coding

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2847_unit_inverse_digit_coding/_proof|_proof]]: Unit inverse digits encode canonical endpoints exactly and give a positive half-displacement energy on every primitive ordinary full source.

***

Unit inverse digits encode canonical endpoints exactly and give a positive half-displacement energy on every primitive ordinary full source.

**Standing.** Complete author-recorded proof, tier 0.
No independent review or formal verification is claimed. The
[argument](_proof.md) supplies the exact statement's warrant.
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/_index|The inverse-digit sketch]] explains the role and
retains the open ordinary-source-to-target implication. Its
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence/_index|exact executable evidence]] reconstructs the
witnesses, complete control cells and explicitly bounded tests.

## Roadmap

The coding and nonzero source-weight statements are proved. A further arithmetic identity forcing a nonzero legal half-target contribution is open; half-swap parity does not provide it.

**Dependency role.** [[theory/g0_cycles/L2843_even_even_zero_full_carries/_index|L2843 identifies each ordinary full source value with its canonical residue]], which is needed for the cyclic weight conclusion.
