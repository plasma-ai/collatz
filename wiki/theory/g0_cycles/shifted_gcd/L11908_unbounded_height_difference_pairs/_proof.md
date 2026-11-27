---
name: theory/g0_cycles/shifted_gcd/L11908_unbounded_height_difference_pairs/_proof
title: "Proof of difference pairs at arbitrarily large relative height"
desc: "A prescribed mechanical block and a complete contracting closure give a paid difference far above its context modulus."
tags: []
sources: []
created: 2026-10-29T07:59:09Z
updated: 2026-10-29T07:59:09Z
---

# Proof of difference pairs at arbitrarily large relative height

***

Put

\[
a=3^{266},\quad b=2^{422},\quad
\alpha=a/b,\quad\beta=3a/(2b),\quad K_0=K/5,
\]

where

```text
K = 1551848006402113504948370330097145984603738386486617026684794267558205.
```

For \(C\in\{K,K_0\}\), write
\(T_x^C(z)=3^{266+x}z/2^{422+x}+C\), with letters
\(x=0\) (A) and \(x=1\) (B). Put \(s(x)=422+x\),
\(r(x)=266+x\). For a nonempty binary word, start at
\(P=Q=1,S=0\) and append letters by

\[
P\leftarrow3^{r(x)}P,\qquad
S\leftarrow3^{r(x)}S+2^{s(x)}Q,\qquad
Q\leftarrow2^{s(x)}Q,
\]

where the right sides use the old values. Then
\(T_w^C(z)=(Pz+CS)/Q\). Put \(D=Q-P\). A positive-closing
word means \(D>0\); its unique positive rational closed phase is
\(z=CS/D\). A primitive word has no smaller cyclic period.


## Full contexts and ordinary points

A context has \(p\ge0\) past letters and \(f\ge1\) future letters,
including the input letter at the current phase. Its modulus is

\[
M(c)=2^{1+\sum_{h=0}^{f-1}s(w_h)}
     3^{266+\sum_{h=-p}^{-1}r(w_h)}.
\]

The dyadic residue is obtained from the exact valuation at the last
future input, then inverting the previous future rows. The triadic residue
starts at \(C\pmod a\) before the prescribed past, then passes those
past rows forward. The least simultaneous residue is \(\rho_C(c)\).
This defines one residue modulo the full product, not separate choices
of future and past inputs. A symmetric radius \(j\) means \(p=j,f=j+1\).

Every rational closed phase has denominator prime to six. Its numerator
has the exact dyadic valuation of its input letter: in the formula for
\(S\), its first summand has strictly smaller dyadic valuation than all
later summands. Also \(CS/D\equiv C\pmod a\), since
\(S\equiv Q\pmod a\) and \(D\equiv Q\pmod a\).
Rotation and iteration give both full-context residues at every phase.
The maps preserve the common reduced denominator, since it is prime to six.
Thus one ordinary phase forces every rotated phase to be ordinary, with
its exact prescribed valuation. This proves

\[
\text{ordinary closure at offset }C\quad\Longleftrightarrow\quad D\mid CS.
\]

Two ordinary phases with the same complete context differ by a multiple
of \(M(c)\). In a primitive closed word the phases are distinct: equal
values would have equal exact valuations and equal deterministic futures,
forcing a smaller cyclic word period. These facts also explain why local
rational compatibility alone cannot substitute for an ordinary source.

## Difference payment and a complete control

A height-only witness test does not decide the sharper criterion

    0<|Y_i-Y_j|<M(c),                               (14.1)

for two phases with the same full context. In the original normalization
the condition is 0<|Z_i-Z_j|<5M(c). Ordinary Y phases differ by a multiple
of M(c); ordinary actual-K phases in the accepted branch differ by a
multiple of 5M(c). Thus (14.1) is a proved sufficient exclusion, with
the same full-source integrality as before. It can apply high in an
excursion, where neither value is below the modulus.

The first test establishes this distinction on a complete actual-K
closed word, and also on its K0 scaling. Use w=B^6000 A^6000 and any
C in {K,K0}. Let

    c_A=C/(1-alpha)<5C, d_B=C/(beta-1)<8C,
    R=(alpha*beta)^6000<1/100.

At the start of the B-run the complete fixed point is exactly

    z0=[c_A+R*d_B-alpha^6000*(c_A+d_B)]/(1-R).

It satisfies c_A<z0<6C. After the B-run the value exceeds C*2^1000:
beta>9/8 and (9/8)^6>2. Put M=2ab, the full modulus for the single
future A letter and the base past congruence. Exact comparisons give

    6C<M/4,  C*2^1000>M.

The A-run decreases strictly from above M to z0 below M/4. At its
first crossing there are consecutive A phases z,z' with

    z>=M>z'=alpha*z+C>M/2>z0.

Both have future A; the crossing is before the last A input because
z'>z0. Also z<M/alpha, so

    0<z-z'<(1-alpha)*M/alpha<M.

This pair is excluded by (14.1), even though the maximum-height
criterion M>max(z,z') does not apply to that pair. All comparisons
are certified with small exact powers and inequalities; the complete
word and complete fixed-point formula, rather than a finite unclosed
path, supply the phases. The small minimum also independently proves
nonordinarity. This control does not meet the near-critical hypotheses
of the geometric counterfamily and is not claimed to be an expanded member of that family.

## Arbitrarily large height relative to the modulus

The preceding test only improves a constant factor. The following stronger
construction meets the quantitative issue exposed by the 2^45049 slack:
for every integer H1>=2 there is a complete actual-K rational word,
also valid after scaling to K0, with a pair sharing a complete future V and

    z>=H1*M>z'>H1*M/2,  0<z-z'<M/4.                 (14.2)

Thus no fixed multiplicative version of the maximum-height test captures
all instances of the difference payment. This does not assert that these
pairs occur in the high-complexity counterfamily of the geometric counterfamily.

Choose a positive-closing binary count pair (t,n) with t>=H1 and

    1/(16H1) <= epsilon_V
       =(422t+n)-(266t+n)*log2(3) <= 1/(8H1).

For existence, first take an upper convergent with initial t0>=H1 and
0<epsilon_0<1/(32H1), using t0=p-q and n0=422q-266p, with 0<n0<t0. Such
convergents exist by the critical density lying strictly between zero and one. Multiply
both counts by floor((1/(8H1))/epsilon_0). The resulting error lies in
the displayed interval and the density remains binary. This is a finite
choice; epsilon_0>0 is certified and never rounded to zero.

Prescribe V by its entire mechanical word

    V_i=floor((i+1)n/t)-floor(i*n/t),  0<=i<t.

Let lambda=2^-epsilon_V, delta=1-lambda, and let its affine map at
offset C in {K,K0} be T_V(z)=lambda*z+C*F. Every prefix multiplier
lies between (2/3)*lambda and one: its B-count differs from i*n/t by
less than one. Hence 1<=F<3t and

    1/(64H1)<delta<1/(8H1),
    zeta=C*F/delta < 192*C*t*H1 < M/8,
    M=2a*2^(422t+n).

The first bound uses ln2>1/2 and 1-exp(-x)>x/2 for 0<x<1.
For the final comparison, C<a, H1<=t and
768*t^2<2^(422t) for t>=2 suffice; the latter follows already at t=2
and persists because its right side grows by 2^422 per step while the
left grows by less than a factor four.

Write E_V=422t+n and let bitlength be the ordinary integer bit length.
The following integers specify the rest of the complete word:

    J=6*(E_V+bitlength(2a)+bitlength(H1)+4),
    r=16H1*(J+6),
    w=B^J V^r.

Here J>2t, beta^6>2, and beta<2. Consequently

    beta^J*zeta>4H1*M,
    beta^J*lambda^r<1/64.

Its full fixed point at the start of B^J is

    z0=zeta + lambda^r*(beta^J-1)*(zeta+d_B)
                    /(1-beta^J*lambda^r),
    d_B=C/(beta-1)<8C<=8*zeta.

Thus zeta<z0<2*zeta<M/4. The full period is positive-closing.
The B-run then reaches above 4H1*M, and the V-run decreases to z0.
At its first crossing of H1*M,

    H1*M<=z,  z'=lambda*z+delta*zeta<H1*M,
    z<H1*M/lambda,  z'>H1*M/2>z0.

There is at least one further V copy after this crossing, so both phases
share the entire future V. Their difference is

    delta*(z-zeta) < delta*H1*M/lambda < M/4,

proving (14.2). The B-run longer than 2t is the unique maximal B-run,
so the complete word is primitive. No independent ordinary lifts or
unclosed input prefixes supplied the pair. The positive difference proves
nonordinarity by the full context modulus, including for the ordinary branch at offset K0.

## Exact compressed example

 with H1=2^64, exact 512-bit directed logarithm bounds select
upper convergent index 45 and a count scaling of 75. The retained data give

    t=1366660804280086177591875,
    n=934469974322871534366450,
    J=3465991976283115430868829152,
    r=1022980271168406661634706139812377512753389109248.

The exact error interval, mechanical recipe, whole-word length, and every
bound needed above are in the retained `word_witnesses.json` input. The check does not expand
V or w, or claim a cached floating approximation is a closure certificate.
It uses the stated complete fixed-point formula and exact inequalities.
The argument is parametric in H1, including factors above 2^45049; the
computed first test is H1=2^64. This is not claimed as a new excluded
cycle class: the construction has strong repetition structure. Its
consequence is that the repaired payment can use unbounded relative
closeness, the input that a height-only repair cannot access.


**Verification record.** Author-recorded proof, tier 0. The complete
compressed example at H1=2^64 is replayed with directed rational logarithm
bounds. No universal near-return selection theorem is asserted. In
particular, no pair with these properties has been proved to occur in
every hypothetical ordinary cycle or in every geometric counterfamily word.
