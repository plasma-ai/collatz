---
name: theory/g2_divergence/L874_divergent_orbit_positional_sparsity
desc: |
  On any positive divergent orbit, binary logarithms of successive odd
  points are uniformly distributed modulo one, uniformly over moving
  windows. Languages with vanishing leading-prefix proportion therefore
  have zero upper Banach visitation density. This includes bounded zero
  count and bounded carry defect. A full depth ceiling gives an explicit
  Fourier bound; no bounded-depth orbit is excluded.
tags: []
sources: []
id: L874
statement: |
  Let x_0,x_1,... be successive odd points of a positive Collatz orbit:
  x_(i+1)=(3x_i+1)/2^v_i, v_i=v_2(3x_i+1). Suppose x_i tends to
  infinity. Put theta_i={log_2 x_i}, alpha=log_2 3 and
  epsilon_i=log_2(1+1/(3x_i)).
  (a) For every interval I in the unit circle,
  lim_(N->infinity) sup_(r>=0) |N^(-1) #{r<=i<r+N: theta_i in I}
  - |I||=0. More precisely, for every nonzero integer k and integers
  r>=0, N>=1,
  |N^(-1) sum_(r<=i<r+N) exp(2 pi i k theta_i)| is at most
  (2+2 pi |k| sum_(r<=i<r+N) epsilon_i)/
  (N |1-exp(2 pi i k alpha)|).
  If B>=1 is an integer and every future odd point has
  v_2(x_i+1)<=B, the numerator is at most
  2+2 pi |k| (2^(B+2)-2)/(3 ln 2).
  (b) Let A be a set of positive odd integers and let A_k be the set
  of leading k-bit words of its members of bit length at least k.
  If |A_k|/2^(k-1) tends to zero, then the visitation set
  {i>=0: x_i in A} has zero upper Banach density, meaning
  lim_(N->infinity) sup_(r>=0) N^(-1) #{r<=i<r+N: x_i in A}=0.
  (c) Put L_i=floor(log_2 x_i)+1, s_i=s_2(x_i), t_i=v_2(x_i+1),
  and let c_i be the number of binary columns producing a carry in
  2x_i+(x_i+1). Set Z_i=L_i-s_i and E_i=L_i-t_i+1-c_i.
  Both are nonnegative. For every fixed integer K>=0, each of
  {i: Z_i<=K} and {i: E_i<=K} has zero upper Banach density.
  In particular the canonical binary word of x_i is 00-free only on
  a set of odd indices of zero upper Banach density, and the same holds
  for {i: min(Z_i,E_i)<=K}. These conclusions do not forbid infinitely
  many sparse visits, do not concern parity frequencies, and do not
  assert equidistribution on the shortcut clock or on a sparse selector.
  [map: odd-point Syracuse map; positive divergent orbit]
status: proved
tier: 0
depends_on:
  - L785
created: 2026-10-21T00:13:12Z
updated: 2026-10-21T00:13:12Z
---

# theory/g2_divergence/L874_divergent_orbit_positional_sparsity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_proof|_proof]]: A uniform Fourier telescope for the perturbed irrational rotation on
odd-point binary logarithms, followed by leading-prefix covers for
bounded zero count and bounded carry defect.

[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/evidence/_index|evidence/]]: Exact finite controls for carry-defect covers, leading binary
cylinders, and the rational identity behind the odd-point phase
recurrence. These checks do not certify the infinite distribution
theorem, which rests on its written proof.

***

## Significance

This supplies an infinite-orbit consumer for the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/_index|bounded-depth
SAT sketch]]. Positive upper Banach density of visits to the 00-free
binary language, or to any fixed bound on zero count or carry defect,
would contradict divergence. No such density is established here.

The rotation is on the successive **odd points**. Division by a power
of two disappears modulo one, leaving rotation by `log_2 3` and a
positive error tending to zero. This clock choice is essential. The
[[../library/lagarias_soundararajan_2006_benford/theorem_2_1|finite-prefix
Benford estimate in the library]] concerns most seeds and the shortcut
clock; it is contextual literature, not a premise of this fixed-orbit
argument.

## Proof and dependencies

The proof in [_proof.md](_proof.md) gives the uniform Fourier telescope,
passes to interval frequencies, and covers positional languages by
leading-digit cylinders. It derives the relation between carry defect
and adjacent zeros directly.

Only the explicit depth-dependent constant in (a) consumes
[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|L785(a),
the reciprocal-mass bound for the whole forward survivor set]]. The
qualitative conclusions (a)--(c) require divergence and positivity only.
There is no general FLOOR premise, no independence assumption on digits,
and no claim about a word chosen independently of an integer orbit.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L874_divergent_orbit_positional_sparsity/evidence/main.py
```

The driver checks exact carry columns, leading-bit cylinders, the
finite language covers, and the rational identity underlying the
logarithmic recurrence. The infinite distribution assertion rests on
the written proof, not on finite trajectories or floating-point tests.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. No independent review or
formalization is asserted. The bounded-depth SAT exclusion remains open.

## Roadmap

Nothing in the statement is open. The SAT sketch still needs a forcing
argument to produce a visitation set this claim consumes, or a different
consumer for the regime in which both positional defects grow in density.
