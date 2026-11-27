---
name: theory/g0_cycles/shifted_gcd/L11916_minimum_reference_continuation_control
title: "L11916: Global minimum reference cost need not continue"
desc: "A universal binary cost floor is attained by changed-offset ordinary sources whose every minimum fails the next full future."
tags: []
sources: []
id: L11916
statement: "For an ordinary positive-closing m-word at any positive integer offset c prime to six, a nonzero reference coordinate k protecting both adjacent radius-(m-1) contexts satisfies v2(k)>=843+w_i. Protecting the next pair also requires v2(k)>=843+w_i+422+w_(i+1). At offset c=d0(00101), phase zero and reference 0010101 attain k=-2^843 with both least sources in the lowest fifth. Thus every global nonzero minimum over all compatible periodic references fails continuation. The two stated controls at offset d0(001011) also attain the floor. No actual-C countercycle is asserted."
status: proved
tier: 0
depends_on: ["L11910"]
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:27:53Z
---

# L11916: Global minimum reference cost need not continue

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11916_minimum_reference_continuation_control/_proof|_proof]]: A universal binary cost floor is attained by changed-offset ordinary sources whose every minimum fails the next full future.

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


At phase i of an ordinary m-word w, take radius j=m-1 and the full modulus

\[
M_i=2^{1+\sum_{t=0}^{m-1}(422+w_{i+t})}
    3^{266+\sum_{t=-m+1}^{-1}(266+w_{i+t})}.
\]

A reference is a complete positive-closing rational A/B phase p/q,
in lowest terms, at the same offset c, retaining both full contexts
at i and i+1. Its coordinate k=(q*z_i-p)/M_i is integral.
For k!=0,

\[
v_2(k)\ge843+w_i.                                  \tag{1}
\]

If it also retains the next context at i+2, then

\[
v_2(k)\ge843+w_i+422+w_{i+1}.                       \tag{2}
\]

Here are complete witnesses attaining (1), with their changed offsets
defined exactly as c=d0(w):

| w | Phase i | Reference word beginning at i | k |
|---|---:|---|---|
| 00101 | 0 | 0010101 | -2^843 |
| 001011 | 2 | 1011001100 | 2^844 |
| 001011 | 2 | 1011001101001100 | 2^844 |

Both ordinary sources are their least CRT residues and satisfy 5*z<M.
Every global minimum at the indicated phase fails (2), independently
of any bound on reference length or counts. At the actual C these
source words have denominator d0(w)>1; the offsets here are changed.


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
