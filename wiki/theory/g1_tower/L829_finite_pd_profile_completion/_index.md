---
name: theory/g1_tower/L829_finite_pd_profile_completion
desc: |
  A positive-carry congruence and 3O appended zero steps realize a
  prescribed finite parity word by a positive natural seed with at
  most four times the word's bit length. Every pd decision through
  the word's end is fixed by its finite depth profile.
tags: []
sources: []
id: L829
statement: |
  Let T(n)=(3n+1)/2 for positive odd integers n and T(n)=n/2
  for positive even integers n, and let d(n)=v_2(n+1). A time p
  on an orbit is pd if 3d(T^(p+j)n)<=3d(T^p n)+2j for every j>=0.
  Let v be a Boolean word of length L, beginning with 1, with
  one-count O>=3. Define C_0=0, C_(i+1)=3^(v_i)C_i+v_i*2^i,
  C=C_L, H=3O, M=L+H, and
  n=[-C*(3^O)^(-1)]_(2^M), using the least nonnegative residue.
  Then 0<n<2^M, the actual parity word of n begins v 0^H, and
  q=T^M(n)=(3^O*n+C)/2^M satisfies 1<=q<=3^O. For every k>=0,
  2^(3d(T^k q)-2(H+k)) <=
  8*(27/64)^O*(27/32)^k < 1.
  Write r_i for the number of consecutive ones beginning at i
  in v followed by a zero, for 0<=i<=L, so r_L=0. For every
  p in [0,L], p is pd on the full infinite orbit of n if and
  only if 3r_k-2k<=3r_p-2p for all k in [p,L].
  In particular L is pd of depth zero, and n has at most
  M<=4L binary digits. No convergence assertion is made.
  [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L829.claim
depends_on: []
created: 2026-10-20T17:10:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/g1_tower/L829_finite_pd_profile_completion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L829_finite_pd_profile_completion/_proof|_proof]]: Positive integer realization of a finite pd profile, with a
uniform endpoint bound controlling all later scores.

[[theory/g1_tower/L829_finite_pd_profile_completion/evidence/_index|evidence/]]: Exact finite-word realizations and whole-tail pd checks for the
positive pd-profile completion, including the padding boundary.

***

## Significance

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/goodstein_descent/_index|Goodstein comparison for G1-K]]
needs actual natural controls with a proved infinite-future pd
inventory. This construction supplies them using one binary congruence
and a linear amount of zero padding. It also permits long prescribed
intervals with a high pd-depth floor.

L825's terminal construction prescribes convergence to the trivial
cycle. Here convergence is not required: an upper bound on the
post-padding endpoint controls every later score. Neither construction
produces a natural H1 witness.

## Proof

The
[[theory/g1_tower/L829_finite_pd_profile_completion/_proof|proof checks every parity guard and bounds the entire unknown future]].
It uses only positive integer arithmetic and includes both estimates
needed for the finite-to-infinite transfer.

## Scope and sign-site

The carry contains the literal positive term `v_i*2^i`.
Positivity of actual integer states and the upper bound
`T(n)+1<=(3/2)(n+1)` are both used. The assertion fixes pd
decisions only through time `L`; it does not decide H1, assert
termination, or fix later pd decisions. The bound `3O` is sufficient;
no optimal padding length is claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L829_finite_pd_profile_completion/evidence/main.py
```

The
[[theory/g1_tower/L829_finite_pd_profile_completion/evidence/_index|evidence compares literal trajectories with finite score profiles]]
and checks the infinite-tail inequality at its endpoint. The
universal quantifiers are justified by the written proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named
in the `lean:` field, `Collatz.L829.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and
no other independent verification record is retained, so the card
stays author-recorded (tier 0).

## Roadmap

The stated completion operation is proved. Its use in the linked
G1-K attack rejects specified local ordinal comparisons and a
linear-depth exit bound; the H1 exclusion remains open.
