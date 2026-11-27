---
name: theory/g0_cycles/L9037_fixed_one_run_admission/_proof
desc: "A fixed one-run recursion with exact full-source ordinary admission."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9037_fixed_one_run_admission/_proof

***

Geometric summation gives

    N(W_n)=B4^n+(C-2B)3^n, D(W_n)=B4^n-C3^n,
    N(T_n)=(B/2)4^n+(C-4B/3)3^n.

The target expression is valid also at n=1. Substitution gives the
identity, which extends by concatenation. There is one block saved for
n>=2 and none for n=1. Since 3^(r+1)>2^(r+2), positive D forces n>=2
somewhere in the complete source.

For an ordinary source x=N/D put Z=(9C-8B)x-(3C-2B).
The literal identity 12qN(t)=DZ and gcd(D,12)=1 imply 12|Z.
Also q is prime to six and Z=B(x-1) modulo q, with B a unit.
Therefore Z/(12q) is integral exactly when q|x-1. If gcd(q,D)=1,
the literal identity itself forces q|Z. The full-source primitive-rank
argument completes the ordinary descent.

At r=2 the formula is 60N(t)=49N-19D. For d double-one runs and
N_2 twos, D=2^(2d+2N_2)-3^(2d+N_2); modulo five this vanishes
exactly when 4|N_2. A run boundary obeys x_next-1=2^n(x-1) modulo
five. Thus all boundary states admit the construction or none does;
rotation cannot repair the bad quotient class.

Unconditional rational gcd preservation is false. Runs (1,2,4,5) give
K=20,A=32,N=11340237865,D=808182895,g=5. The target numerator
9005269673 has gcd one. If gcd(12q,D)=1, the precise formula is
g_target=g gcd(9C-8B,D/g), so even that case can gain extra factors.
