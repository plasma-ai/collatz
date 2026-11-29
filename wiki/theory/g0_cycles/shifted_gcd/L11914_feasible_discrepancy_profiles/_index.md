---
name: theory/g0_cycles/shifted_gcd/L11914_feasible_discrepancy_profiles
title: "L11914: Feasible discrepancy profiles with few jumps"
desc: "Binary feasibility classifies profiles with at most three jumps and bounds the selected-root gcd in the three-jump case."
tags: []
sources: []
id: L11914
statement: "For a positive-closing binary word of length m with n B letters and gcd(m,n)=1, normalized discrepancy levels satisfy (1) exactly. With the closing extension k(m)=-1, one jump means k=0 and gcd(D,S)=1; two jumps are impossible; three jumps occur exactly for k=1 on [h,l) and zero elsewhere, where 1<=h<l<=min(n,m-n). In the last case gcd(D,S) divides the nonzero resultant Res(2X^m-3,1-X^h+X^l), whose absolute value is less than 5^m."
status: proved
tier: 0
lean: Collatz.L11914.claim
depends_on: []
created: 2026-10-29T13:25:00Z
updated: 2026-11-25T01:24:40Z
---

# L11914: Feasible discrepancy profiles with few jumps

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11914_feasible_discrepancy_profiles/_proof|_proof]]: Binary feasibility classifies profiles with at most three jumps and bounds the selected-root gcd in the three-jump case.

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


Assume 0<n<m and gcd(m,n)=1. At chronological boundary i let b_i
count its preceding B letters and f_i=n*i-m*b_i, for i=1,...,m.
Subtract min(f_i). The resulting exponents have distinct residues modulo
m; write the exponent of residue rho as rho+m*k(rho), 0<=rho<m.
Then k>=0 and k(0)=0. Its exact feasibility condition is

\[
k((\rho+n)\bmod m)-k(\rho)\in
\begin{cases}\{0,-1\},&\rho+n<m,\\
\{0,1\},&\rho+n\ge m.
\end{cases}                                      \tag{1}
\]

Extend k(m)=-1, and count a jump whenever k(rho-1)!=k(rho),
for rho=1,...,m. If the number J of jumps is one, gcd(D,S)=1.
J=2 is impossible. J=3 occurs exactly when

\[
k(\rho)=\mathbf1_{[h,\ell)}(\rho),\qquad
1\le h<\ell\le\min(n,m-n).
\]

For J=3, the nonzero integer R=Res(2X^m-3,1-X^h+X^ell)
is divisible by gcd(D,S) and satisfies abs(R)<5^m. In particular,
the additional hypothesis D>C*5^m would exclude ordinary closure
in that class. No estimate of D is a premise of the gcd conclusion.


## Roadmap and standing

The [complete proof](_proof.md) establishes the stated result. It is
author-recorded, tier 0; it does not prove the general ordinary-cycle
target. The declaration named in the `lean:` field,
`Collatz.L11914.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); no `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|source-conditioned sketch]]
keeps the remaining selection and closure obligations explicit.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence page]] states the exact
inputs, finite coverage and limits. Successful replay is not independent
mathematical verification.
