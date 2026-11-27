---
name: theory/g0_cycles/shifted_gcd/L11907_geometric_matching_counterfamily/_proof
title: "Proof of the geometric matching counterfamily"
desc: "A complete finite block-word construction with a height envelope, overlap-safe matching bound and surviving denominator seven."
tags: []
sources: []
created: 2026-10-29T07:59:09Z
updated: 2026-10-29T07:59:09Z
---

# Proof of the geometric matching counterfamily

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

The full context modulus and closed-word valuation properties are those in
[[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906, which supplies the complete context residues]].
For a pair with the same context call the maximum-height test affordable
when \(M(c)>\max(z_i,z_j)\). Define
\(Q_{\min}(j)=2^{422(j+1)+1}3^{266(j+1)}\).
Here \(p_w(L)\) is cyclic binary factor complexity, and \(N_C(h)\)
counts the phases of the offset-C closed word below \(2^h\).

The proof actually yields a stronger failure: every matching pair satisfies
\(\max(z_i,z_j)/M(c)>2^{45049}\), for both offsets with the same word.
In the proof below all inequalities apply simultaneously to \(z=Z\) at K
and \(z=Y\) at K/5. The letter V used for a block count is unrelated to
a short periodic reference.

## Statement and scope of the counterfamily

There exist complete primitive positive-closing binary words with all
of the following properties simultaneously for offset K and offset K0=K/5:

* their counts m,n are multiples of the specified integer L_*, and
  their positive logarithmic error is below B0/(5*2^40);
* every phase exceeds 2^(262144-6);
* p_w(80)>=266721>3334*80;
* their reciprocal sum is below R0=256/((ab)^3*(ab-4));
* no two distinct phases have an affordable matching context,
  for any length or any past/future split;
* seven divides their common reduced denominator, both for Z and for Y=Z/5.

They therefore pass the common-height packing inequalities for phases below a common
height, N(h)<=p_w(2j+1) whenever 2^h<=Qmin(j),
while being provably nonordinary. They also evade the all-phase short-square
payment. This disproves a universal geometric witness supplier from the
listed count, height and complexity conditions. It does not refute ordinary-cycle exclusion, the ordinary-source version of witness selection, or a numerical
residue argument using the actual two adjacent integer coordinates.
In particular the full least-source condition Z_i=rho(c_i) has not been
discarded and is not claimed for these rational controls.

The proof below is an existence construction with a finite, decidable word
selection rule. No gigantic expanded word is claimed to have been computed.

## Counts and one complete prescribed word

Put H=2^18 and retain the exact integer

    L_* = 239482670968572754134904361577396882254381533957896782229409626828,
    G=60*L_*.

For an upper continued-fraction convergent p/q of log2(3), set

    m=G*(p-q), n=G*(422q-266p),
    E=422m+n=156G*p, T=266m+n=156G*q,
    epsilon=E-T*log2(3)>0.

Choose the first such convergent with

    m>2^H,  2/3<n/m<7/10,
    epsilon<min(2^-H, B0/(5*2^40)),

where B0=(3Kb/(2a))*R0 and R0=256/((ab)^3*(ab-4)).
Such convergents exist: p-q*log2(3) tends to zero on upper convergents,
m tends to infinity, and the limiting n/m lies strictly between 2/3 and
7/10, as the exact block multiplier inequalities below also certify.
Counts m,n are divisible by 60 and by L_*. Thus E,T are multiples of six, so seven divides D=2^E-3^T.

Let J=m/10, U=n-6J and V=7J-n. These are positive integers with U+V=J.
Use U consecutive blocks of length ten and weight seven, followed by V
consecutive blocks of length ten and weight six. Initially choose each
block independently and uniformly among its 120 or 210 permutations.
This fixes the complete counts for every choice and never uses separate
lifts of individual phases. The eventual retained word is the
lexicographically first block choice passing the finite conditions below.
The probability argument proves that this selection set is nonempty.

## Uniform phase-height geometry

The two block multipliers are

    lambda_7=alpha^3*beta^7, lambda_6=alpha^4*beta^6,
    lambda_7^16>2, lambda_6^16<1/2, alpha^10>1/32,
    alpha*beta^2<1.

These inequalities are checked as integer comparisons. The total
multiplier R=2^-epsilon is between 1/2 and one. Every block choice has
one unique positive rational closing value Z_0=K*S/D. Since S/Q>=1 and
1-2^-epsilon<epsilon,

    Z_0>K/epsilon>2^H.

The same inequality holds for Y_0=K0*S/D, since K0>1. The height
argument that follows applies to both scaled cycles, using the same
word and the same comparison events. Thus it also rules out a
height-based payment with 5M in the original Z normalization, not
just with M.

At the beginning of block k, an expanding-prefix product is lambda_7^k.
In the contracting region it is R*lambda_6^(-(J-k)). Therefore, if

    d_i=min(floor(i/10), J-floor(i/10)),

the prefix product to every phase i is greater than 2^(-6+d_i/16).
All affine intercepts are positive. Uniformly over all block choices,

    Z_i>2^(H-6+d_i/16).                              (13.2)

There are at most 20(D+1) phases with d_i<=D. This statement counts
positions in one complete word, not residue classes or densities.
Moreover (31/32)^16>1/2, so the geometric sum gives

    sum_i 1/Z_i < 20*2^(6-H)*sum_(d>=0)2^(-d/16)
                 < 2^(16-H) < 256/((ab)^3*(ab-4)).

Thus the retained reciprocal estimate is satisfied by the actual rational
values, not merely by their total exponent counts.

## A finite matching-event estimate, including overlaps

For any two distinct cyclic starting positions and 1<=ell<=m/2,
the probability that their length-ell factors are equal is at most

    2^(40-ell/4).                                    (13.3)

Here is a direct proof; no independence of overlapping factors is assumed.
For ell<=160 the claimed bound is at least one and is automatic. For
larger ell the complete-block lower estimates used below are positive.
Use the shorter circular distance t between starts. If t>=ell, condition
on the first factor. At least ell/10-2 complete blocks inside the second
factor are independent of it, and each forced block has probability at most
1/120. If t<ell, the union is an arc of length ell+t<=m and its equality
condition makes that whole arc t-periodic. There are at most 2^t possible
binary patterns on the arc. At least (ell+t)/10-2 complete independent
blocks lie within it, so its probability is at most

    2^t*120^(-((ell+t)/10-2)).

Since 120^3>2^20, the overlap bound is at most 2^(14-ell/3).
The disjoint bound is no larger than 2^(14-2ell/3). Both imply (13.3).
Negative lower estimates for the number of complete blocks merely give
a bound greater than one and cause no issue. Block types are prescribed,
so a forced pattern of the wrong weight has probability zero, which only
improves these bounds.

## Simultaneous exclusion of every affordable matching context

From a<2^422 and 3a<2^424, every length-L context obeys

    M(c)<2^(425+424L).                               (13.4)

For a pair of distinct phases set D_ij=max(d_i,d_j) and

    ell(D_ij)=512+floor(D_ij/8192).

The exact inequalities

    425+424*512 < H-6,  424/8192 < 1/16

show that any affordable matching context must have length greater than
ell(D_ij), by (13.2)-(13.4). It therefore contains one of the ell(D_ij)
contexts of that shorter length, with a common past/future split at both
phases. This comparison length is below m/2, since m>2^H and d_i<=J/2.

Group pairs by r=floor(D_ij/8192). At most

    (20*(8192*(r+1)+1))^2 < 2^36*(r+1)^2

ordered pairs occur in that group. There are ell=512+r<=2^9*(r+1)
splits to test. By the union bound and (13.3), the probability of any
of these matching events, over every pair, is less than

    2^-43 * sum_(r>=0) (r+1)^3*2^(-r/4)
       <= 2^-43 * 256 * sum_(k>=0) (k+1)^3/2^k
       = 13/8589934592 < 2^-29.                     (13.5)

The middle sum equals 52, by its elementary generating function.
The estimate uses an infinite sum only to dominate a finite collection
of events in the one selected finite period. In particular it is not
a density argument substituted for an ordinary source.

## Nonordinarity is certified by one retained prime

Modulo seven the actual slopes are alpha=4, beta=6 and K=6. At offset
one, a ten-letter block's affine intercept c evolves as c<-lambda*c+1.
The exact counts of c=0,...,6 over all block permutations are

    weight 6 (210 choices): 20,65,20,45,20,20,20;
    weight 7 (120 choices): 10,40,10,10,10,20,20.

Condition on every block except any one weight-seven block. Its slope is
fixed, its random intercept contributes to the complete affine intercept
through a nonzero scalar, and the remaining contribution is fixed. Thus
the conditional probability of S=0 mod7 is at most 1/3. Counts guarantee
D=0 mod7, while 7 does not divide K or K0. Therefore S!=0 mod7 guarantees
that seven survives in both complete reduced denominators. This uses the
whole closing divisor; it does not construct a prime-by-prime lift and
call it an ordinary cycle.

## High complexity can be imposed at the same time

Inside the long weight-seven region, take the first 266721 disjoint
eight-block windows, each of physical length 80. There is room because
U is a fixed positive fraction of m>2^H. These windows are independent
and uniform on 120^8 possibilities. The probability that any two agree
is at most

    binom(266721,2)/120^8
       = 148207969/179159040000000 < 2^-20.

If none agree, p_w(80)>=266721. Adding this failure probability, (13.5),
and 1/3 still gives a number below one. Some complete block choice
therefore has no tested matching event, has this complexity, and has
S!=0 mod7. Choose the lexicographically first such choice. This is the
promised complete finite word with its entire future prescribed.
It is primitive: a smaller period would make the comparison factors of
two corresponding distinct phases equal, one of the excluded events.

For every context length, at most one phase below its modulus has that
context. Consequently the common-height phase-count bounds for phases below a
common height hold for this nonordinary word. No claim about packing in
every translated interval is made. For every square VV with proper root, the short-square height test fails to exclude it, because its violation
would produce an affordable pair, as shown below. No published logarithm estimate is used in
this construction, its high complexity, or its nonordinarity certificate.

## Finite evidence and scope

The executable evidence checks the displayed constants, the two exact
intercept distributions, the union-bound sums, the complexity bound, 15
small periodic-pattern counts, and 396 overlapping or disjoint equality
events among the 216 three-block words of block length four and weight two.
The retained 1020-letter control has 84 weight-seven blocks and 18
weight-six blocks. Its full closure, exact valuations, phase geometry and
surviving denominator seven are checked. It does not meet H=262144;
it is a control for the formulas, not an expanded instance of this theorem.

The large word is specified by a finite decidable selection rule whose
nonemptiness is proved above. No expanded word of that size is claimed.
The result defeats a height-only witness supplier. It does not supply
actual integer adjacent coordinates, least-source equality, or any
counterexample to the ordinary-cycle target. The difference criterion
can still use two large, close phase values.

**Verification record.** Author-recorded proof and exact finite checks,
tier 0; no independent review or formal verification is claimed.


## Slack and the short-square consequence

For the selected word every matching context has length
\(L<\ell(D_{ij})\); otherwise it contains one of the forbidden shorter
contexts. Hence

\[
\log_2\frac{\max(z_i,z_j)}{M(c)}
>H-6+D_{ij}/16-425-424(511+D_{ij}/8192)>45049.
\]

A violation of the height bound in
[[theory/g0_cycles/shifted_gcd/L11909_short_square_payment/_index|L11909 for a proper square VV]]
would give a matching pair at its two starts: with \(t=|V|\),
\(\max(z_i,z_{i+t})\le\beta^t(z_i+Ct)\) and its full future-only
modulus is \(2aQ_V\ge2ab^t\). Therefore the constructed words also
evade that sufficient test at every phase. This is a consequence of the
counterfamily, not a premise of its existence proof.
