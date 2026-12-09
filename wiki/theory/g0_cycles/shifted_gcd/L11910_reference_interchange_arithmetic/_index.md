---
name: theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic
title: "L11910: Exact arithmetic of compatible reference changes"
desc: "Full return divisors and endpoint valuations determine the cost of changing a compatible reference."
tags: []
sources: []
id: L11910
statement: "In the binary affine system of Conventions, let U,V be distinct equal-length equal-weight positive-closing words with common P,Q,D. If h and ell are their first and last mismatches, then v2(S_V-S_U)=422+sum_(i<h)s_i and v3(S_V-S_U)=266+sum_(i>ell)r_i. Write S_V-S_U=2^u*3^v*H with gcd(H,6)=1. If z=C*S_U/D is ordinary and a context of modulus 2^e2*3^e3 is unchanged, V has reduced denominator D/g, g=gcd(D,C*H), and integer coordinate -(C*H/g)*2^(u-e2)*3^(v-e3). One AB/BA interchange has H=+1 or -1 and hence g=gcd(D,C). Protecting two adjacent contexts retains both coordinate equations (5). The complete phase response of a single AB-to-BA change is (6). No ordinary-cycle exclusion is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:33:42Z
updated: 2026-12-09T08:08:24Z
---

# L11910: Exact arithmetic of compatible reference changes

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_proof|_proof]]: Full return divisors and endpoint valuations determine the cost of changing a compatible reference.

***

## Conventions and scope

Put \(a=3^{266}, b=2^{422}\), \(s(x)=422+x\) and
\(r(x)=266+x\) for \(x\in\{0,1\}\). Let C be a positive integer
prime to six and \(T_x(z)=3^{r(x)}z/2^{s(x)}+C\).
For a word W, start at P=Q=1, S=0 and append letters by

\[
P'=3^rP,\qquad Q'=2^sQ,\qquad S'=3^rS+2^sQ.
\]

Thus \(T_W(z)=(Pz+CS)/Q\). A positive-closing word has
\(D=Q-P>0\), with fixed phase \(CS/D\). Ordinary means that this
phase, and hence its prescribed cyclic orbit, consists of positive integers
with the exact input valuations.

A context at phase zero has p past and f future letters, including the
current input, and modulus

\[
M=2^{1+\sum_{i=0}^{f-1}s_i}
  3^{266+\sum_{i=-p}^{-1}r_i}=2^{e_2}3^{e_3}.
\]

For a compatible reference \(\zeta=p_*/q_*\) in lowest terms,
\(k=(q_*z-p_*)/M\) is its source coordinate. The
[[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|adjacent-source identity explains how these coordinates enter a same-radius edge]].
The proof below supplies the required congruence argument for the general
positive offsets used here; the actual application has C=K/5, where

```text
K = 1551848006402113504948370330097145984603738386486617026684794267558205.
```


## Standing and verification

The [complete proof](_proof.md) is author-recorded, tier 0. The conclusion
concerns the stated arithmetic construction; it is not an ordinary-cycle
exclusion or an independent verification of one.

From the repository root, run the shared exact evidence:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence page states the finite inputs, arithmetic and limits]].
The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|source-conditioned exclusion sketch uses this result while retaining its selection gap]].

## Roadmap

The stated reference-interchange arithmetic is closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-conditioned selection gap in [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|the same-radius switching sketch]] remains open.
