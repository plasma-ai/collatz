---
name: theory/g1_tower/L849_chronological_height_supplier
desc: |
  Every DIV* word has cofinally many integral chronological contact
  rows whose weighted global height saves at least N/400 bits.
  A limsup contact profile and a correlated deficit integral supply
  the rows. Evaluated nonvanishing is a separate, open obligation.
tags: []
sources: []
id: L849
statement: |
  Let epsilon be any infinite binary word. Put X_0=1 and
  X_(n+1)=(3X_n+1)/2 if epsilon_n=1, and X_(n+1)=X_n/2 otherwise.
  Suppose X_n tends to infinity. Write O_b=sum_(i<b)epsilon_i and
  F_N(z)=sum_(i<N)epsilon_i z^i/3^(O_(i+1)). Then there are
  arbitrarily large integers N and integers u with
  (3/5)N-2 <= u <= (24/29)N+2, and nonzero W in Z^u, such that,
  on setting Q(z)=sum_(b=1)^u 3^(O_b)W_b z^(u-b) and
  P(z)=trunc_(degree<u)[Q(z)F_N(z)], both P,Q are in Z[z],
  Q is nonzero, deg P,deg Q <= u-1, and QF_N-P is divisible
  by z^N in Q[z]. The same W satisfies
  sum_(b=1)^u |W_b|X_b <= 2^(N-u-N/400), and
  max(||P||_infinity,||Q||_infinity) <= 2^(2N).
  No nonvanishing of P(2), Q(2), or of a literal seed form is asserted.
status: proved
tier: 0
lean: Collatz.L849.claim
depends_on: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T23:28:11Z
---

# theory/g1_tower/L849_chronological_height_supplier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L849_chronological_height_supplier/_proof|_proof]]: A limsup contact profile has a positive rectangular volume surplus.
A correlated deficit integral pays both the image count and the
global orbit height, giving integral chronological rows for every
DIV* word without an evaluated nonvanishing claim.

[[theory/g1_tower/L849_chronological_height_supplier/evidence/_index|evidence/]]: Exact rational profile integrals, a mutation of the deficit bound,
the ordered integer box on a logarithmic-depth prefix, a
literal-zero signed control and the exact cost of common-root
division in the chronological weights.

***

**Area frame.** [[theory/g1_tower/_index|The tower-horn chapter]]
studies exclusion of integer realizers. This result supplies the
height part of one chronological approximation construction.

## Significance

The hypothesis is precisely the positional DIV* condition in
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601's vocabulary]].
The proof uses that definition directly and needs no result from L601.
It applies to arbitrary ordered choices and arbitrary run depths;
TENDING, a limiting parity density, finite clusters and an asymptotic
formula for run lengths are not assumed.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/rectangular_supplier|rectangular
construction]] supplies a positive volume surplus and a positive
height margin from the same global profile. It closes the height
supplier in the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|chronological
interface]]. It does not close that interface's evaluated escape.

For a hypothetical rational literal seed nu=a/c with c>0 odd, the
integer I=cP(2)+aQ(2) is divisible by 2^N and has size at most
max(|a|,c)2^(N-N/400). Hence these rows eventually have I=0.
This is a constraint on the supplied rows, not a contradiction:
neither a nonzero evaluated pair nor I!=0 follows from W!=0.
In particular this theorem does not resolve
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]].

## How to verify

Read [_proof.md](_proof.md), especially the shared deficit bound,
the selection of a profile attaining the upper growth rate, and
the transfer from continuous widths to the actual ordered matrix.
All ingredients are proved there; no external source theorem is used.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L849_chronological_height_supplier/evidence/main.py
```

The [[theory/g1_tower/L849_chronological_height_supplier/evidence/_index|exact
controls]] test the integral estimate, continuous row maxima,
an ordered finite logarithmic-depth box and a signed literal-zero
row. They do not replace the proof of cofinal existence.

## Current standing

Proved, tier 0: an author-recorded elementary argument by Plasma AI.
The exact finite checks are author evidence, not an independent
verification. The declaration named in the `lean:` field,
`Collatz.L849.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit are retained, so the tier stays as
recorded (tier 0).

## Roadmap

- [x] Supply affordable integral rows for every DIV* word.
- [ ] Supply evaluated nonvanishing at the same price on every
  DIV*/TENDING word, or prove another literal exclusion interface.
- [ ] Independently examine the whole statement before any accepted
  whole-target use.
