---
name: theory/g0_cycles/shifted_gcd/L11913_actual_offset_divisor_split
title: "L11913: The exact fixed-offset divisor split"
desc: "The actual offset has five certified prime factors, and ordinary closure splits over its 32 divisors."
tags: []
sources: []
id: L11913
statement: "For every positive-closing binary word, D divides C*S if and only if d0 divides C, equivalently d0 divides gcd(D,C). The displayed C is squarefree with the five prime factors in the statement. Thus excluding ordinary closure is exactly excluding d0=d for each of its 32 positive divisors; on gcd(D,C)=1 the condition reduces to D dividing S."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:27:53Z
---

# L11913: The exact fixed-offset divisor split

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11913_actual_offset_divisor_split/_proof|_proof]]: The actual offset has five certified prime factors, and ordinary closure splits over its 32 divisors.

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


The actual C is squarefree, with prime factors

```text
6216499
31742239
524456430503
6408421865359068799
467988568282604820990373
```

For every positive-closing word,

\[
D\mid CS\quad\Longleftrightarrow\quad d_0\mid C
\quad\Longleftrightarrow\quad d_0\mid\gcd(D,C).
\]

There are 32 positive divisors of C. Excluding d0=d for all of them is
exactly the target, without a stronger uniform denominator floor.
On the subset gcd(D,C)=1, closure reduces to D dividing S.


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
