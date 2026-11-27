---
name: theory/g0_cycles/shifted_gcd/L11915_fixed_prime_filter_control
title: "L11915: A complete word passing every fixed-offset prime filter"
desc: "One primitive positive rational word passes the full valuation tests at all five primes of C but has a nonordinary phase."
tags: []
sources: []
id: L11915
statement: "Let E=lcm_{p|C} p(p-1) and w=A^E B^E for the actual C and slopes. The word is primitive and positive-closing, and v_p(D)=v_p(S)=2 for each of the five primes p dividing C. Hence all those prime-power closure filters pass and gcd(d0,C)=1. Nevertheless its phase after the A block is less than 317C<2^422 and has prescribed input valuation at least 422, so it is not an ordinary cycle."
status: proved
tier: 0
depends_on: ["L11913"]
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:27:53Z
---

# L11915: A complete word passing every fixed-offset prime filter

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11915_fixed_prime_filter_control/_proof|_proof]]: One primitive positive rational word passes the full valuation tests at all five primes of C but has a nonordinary phase.

***

## Conventions and statement


Put \(a=3^{266}\), \(b=2^{422}\), and
\(T_x^c(z)=3^{266+x}z/2^{422+x}+c\), for x=0,1.
For a word w, initialize P=Q=1,S=0 and append x by

\[
P'=3^{266+x}P,\quad Q'=2^{422+x}Q,\quad
S'=3^{266+x}S+2^{422+x}Q.
\]

All right sides use the old values. Write D=Q-P. A positive-closing
word has D>0 and fixed phase cS/D. Put d0=D/gcd(D,S) and
q_c=D/gcd(D,cS) for integer c. The actual normalized offset is

```text
C = 310369601280422700989674066019429196920747677297323405336958853511641,
K = 5C = 1551848006402113504948370330097145984603738386486617026684794267558205.
```

The ordinary common-coast target is D not dividing CS. An ordinary-cycle application must
use one positive integer source throughout; rational fixed phases and changed
offsets are explicitly distinguished from that target.


Let E=lcm of p(p-1) over the five primes dividing C. Its exact value is

```text
74328141102086586673549942455542958054110404860692051747871831595436061262132244063954357772950237342656912392445227619758279163904748
```

The complete word w=A^E B^E has
D=2^(845E)-3^(533E)>0. At each of the five primes dividing C,
v_p(D)=v_p(S)=2. Thus all the tests v_p(D)<=v_p(CS) pass,
while its phase after the A block is less than 317C<2^422.
That phase is not an integer. This is a rational control, not an
ordinary source or a physical return at the actual K.


## Roadmap and standing

The [complete proof](_proof.md) establishes the stated result. It is
author-recorded, tier 0; it does not prove the general ordinary-cycle
target. The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|source-conditioned sketch]]
keeps the remaining selection and closure obligations explicit.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence page]] states the exact
inputs, finite coverage and limits. Successful replay is not independent
mathematical verification.
