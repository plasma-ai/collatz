---
name: theory/g0_cycles/shifted_gcd/L11917_localized_repetition_changes
title: "L11917: Full denominators after a localized change of a tripled word"
desc: "A nontrivial equal-count edit in one period-sized window of w cubed has actual-offset denominator greater than 2^1460."
tags: []
sources: []
id: L11917
statement: "Let w be any positive-closing binary word of length m>=2 in the stated slopes. Let V differ from w^3 only in one contiguous cyclic window of at most m letters, replaced by a distinct word of the same length and B count. With the complete divisor D(V), d0(V)>b^4 and q_C(V)>b^4/C>2^1460. Counts need not be coprime. The unchanged w^3 is excluded from the hypothesis; no conclusion about its q=1 closure is asserted."
status: proved
tier: 0
depends_on: ["L11910"]
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:27:53Z
---

# L11917: Full denominators after a localized change of a tripled word

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11917_localized_repetition_changes/_proof|_proof]]: A nontrivial equal-count edit in one period-sized window of w cubed has actual-offset denominator greater than 2^1460.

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


Let w be any positive-closing word of length m>=2. In U=w^3 replace
one contiguous cyclic window of at most m letters by a different word
with the same length and number of B letters, obtaining V. Then

\[
d_0(V)>b^4,\qquad q_C(V)>b^4/C>2^{1460}.
\]

The complete return divisor is used, including when gcd(m,n)>1.
The statement requires V!=U. It excludes this specific class of
edited words at the actual C; it gives no exclusion for the unmodified
source word w or its repetition U.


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
