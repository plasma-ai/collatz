---
name: theory/models_computation/source_elimination/L5505_linear_negative_preludes/_application
desc: "Original-size and precision guards, repaired integer centers, and the separate small-order fallback."
tags: []
sources: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:30:00Z
---

# theory/models_computation/source_elimination/L5505_linear_negative_preludes/_application

***

Use the notation and original congruences of
[[theory/models_computation/source_elimination/L5504_negative_prelude_suppliers/_proof|L5504's denominator-clearing proof]].
Thus alpha=2^H*w(beta), w(z)=(D*z-j)/2^k, Delta=v'-beta,
M=H+v2(Delta)-k, and R>3*2^H*v'. Let q>=2 be the exact denominator
exponent of alpha in Z[1/3]. Choose c in {1,2}, let a be the fixed
residue c*2^H*w(v') modulo3, and use

    U=c*3^q*alpha modulo3^q,
    F=c*3^q*alpha-3^q*(a+1) modulo3^(q+1).

The compiler makes B=c*alpha-xi integral and B!=a+1 modulo3. Impose
the independent conditions B>=1, Delta>0, L=v2(Delta)>=k, and M>=P+1.
Then m=c*2^H*w(v')-B is native along W. Its endpoint Y has Y+1 a
positive even integer, so Y is positive odd. Reversing the native
letters proves positivity of m and its path. The residue condition
gives rho(m)=m+1<=2*2^H*v'<R.

Writing gamma=3^q/2^P, the exact endpoint identity is

    Y+1=gamma*(m+1)+1-gamma+W(0).

The native word excludes m=1 and3, so m>=5. Since gamma<1/4 and
W(0)<1/4, rho(Y)<=Y+1<(m+1)/2. This is a contraction within the
selected companion, not across arbitrary companion switches.
The source comparison holds under the same sign and even-count guards
as L5504, with e=P-q: for P<=t<=M, require sigma_t<=-1 and
E_sigma(t)>=e+4. Both terminal atoms remain in its signed boundary.

Increasing P by two preserves its required parity and eventually makes
B>=1, but consumes actual precision. A sufficient size condition is
2^P/3^q>1-c*alpha. For example q=2, alpha=-2^72*(2^100+1)/9 and
P=24 have B<0 for every word in this compiler, because
|xi|<(5/4)*2^24/9. The least word length is not a qualified depth bound.
The center beta=317/(17*3^53), H=72,L=51 has M=118 while the generic
compiler needs P>=380. Its separately retained88-letter prelude in
L5504 qualifies; this one does not.

For q=1, the words OE^t, t=3,5,7, give numerator lifts1,4,7 modulo9.
Choose c so that c*3*alpha=1 modulo3, avoid the forbidden lift, and
increase t by six for size. For an integral alpha use instead

    xi_j=-(2^(2j+1)+1)/3, j>=2, native word OE^(2j).

These are odd integers; three consecutive j give all residues modulo3.
Increasing j by three preserves a chosen residue and handles size.
Even integer preimages such as -8 do not justify an odd original label
or the equality rho(m)=m+1. All depth and positivity guards still apply.

The narrower alphabet formed by prepending OE^a, 1<=a<=5, to
OE^3, OE^5 or OE^7 has a distinct small failure. At q=2,A=2 its
only numerator lifts above2 and4 modulo9 are20 and22 modulo27.
Neither class has two available lifts. The wider compiler above does
not prove that narrower all-order assertion.

The separate exponent fallback remains useful on its own guard. If
alpha=z+2/9 with z integral, take c=1 and e=5 modulo6. Then

    xi=4*(1-2^e)/9-1, B=z+(4*2^e+7)/9,
    native word OO E^e.

At z=0, e=5,11,17 give B=15,911,58255, residues0,2,1 modulo3.
Increase e in that class until B>=1 and B!=a+1 modulo3. Require
Delta>0, L>=k and M>=e+3; comparisons also require sigma_t<=-1
and E_sigma(t)>=e+4. Insufficient depth leaves an unresolved guard.
