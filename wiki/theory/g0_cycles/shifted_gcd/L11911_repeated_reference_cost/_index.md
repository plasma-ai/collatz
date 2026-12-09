---
name: theory/g0_cycles/shifted_gcd/L11911_repeated_reference_cost
title: "L11911: Integer cost of repeated reference completions"
desc: "A complete reference can approach an ordinary source in real value while its integer coordinate grows."
tags: []
sources: []
id: L11911
statement: "In the binary affine system of Conventions, let w have P<Q and integer fixed phase z at positive offset C prime to six. For a word V put Delta=(P_V-Q_V)z+C*S_V, assumed nonzero. For l>=2,t>=1, assume D_(l,t)=Q^(l+t)*Q_V-P^(l+t)*P_V>0. The reference w^l V w^t then has zeta-z=P^t*Q^l*Delta/D_(l,t) and reduced denominator D_(l,t)/gcd(D_(l,t),Delta). Hence q_zeta*abs(zeta-z)>=P^t*Q^l. If V differs from w by one AB/BA interchange and C<min(P,Q), adding any prefix or suffix copy of w strictly increases the nonzero integer coordinate at either fixed protected neighboring period-radius context, although adding suffix copies strictly decreases the real error."
status: proved
tier: 0
depends_on: [L11910]
created: 2026-10-29T10:33:42Z
updated: 2026-12-09T08:08:24Z
---

# L11911: Integer cost of repeated reference completions

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11911_repeated_reference_cost/_proof|_proof]]: A complete reference can approach an ordinary source in real value while its integer coordinate grows.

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


**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_index|L11910 supplies the pure two-and-three interchange numerator and full-context integer coordinates]].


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

The stated repeated-reference coordinate growth construction is closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-conditioned selection gap in [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|the same-radius switching sketch]] remains open.
