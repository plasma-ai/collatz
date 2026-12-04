---
name: research/spine_potential/record_incidence/affine_constraints
title: "Affine identities and ordinary-source limits"
desc: "Sharp pairwise families, simultaneous series and source-priced repetitions at their exact scope."
tags: []
sources: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Affine identities and ordinary-source limits

***

These identities are author derivations. They are useful restrictions on
finite words and do not imply ordinary positive realization of an infinite
formal code.

## Dimension alone does not control the ordinary diagonal

Let M={8,10,12,14,16,19,22,25,29,34,40} and
S={m*6^j:m in M,j>=0}. In both Z_2 and Z_3 its closure is S union {0}:
there are finitely many m and 6^j tends to zero in either metric. These
compact countable closures have Hausdorff dimension zero. Listed in
increasing real order, S has successive ratios strictly above 9/8 and at most 3/2,
including 40*6^j to 8*6^(j+1). Thus dimensions and the permitted real
growth band alone allow an infinite ordinary integer sequence. It is not
an F orbit; the countermodel removes only that branch-free inference.

## Sharp pairwise CRT family

For j>=0 put u=2j, v=2j+1, T=2j+2, s=4j+1,
M=2^u 3^v=3*36^j. Let m be 93,141,45 according to j modulo three,
and set k=mM, k'=(m+1)M. The common forward prefix A^u ends at
3^s m and 3^s(m+1). Since 3^s=3 modulo 16 and m=13 modulo 16,
these states are 7 and 10 modulo 16, precisely the legal domains of BA
and AB. Thus both points have T forward steps, disagreeing after A^u.

Their common backward prefix A^v ends at 2^s m and 2^s(m+1).
The three values of m give respectively 0 modulo 3 and 8 modulo 9,
so their next inverse letters differ and both points have T inverse steps.
Nevertheless k'-k=M=2^u 3^v, exactly the generic common-code divisor.
No uniform extra pairwise factor is available from this swap.

The normalized larger point is

$$(k')/(9/4)^T=\frac{16(m+1)}{27}(64/9)^j,$$

which is unbounded. Pulling back T steps gives, with n=2T,

$$y_1=(m/12)2^n,\qquad y_2=((m+1)2^n-1)/9.$$

The full n-step words have one and two B letters. The first value need not
be the least positive residue of its word. Both sources escape every fixed
K rho^n window with rho<2, consistently with fixed-count clearance.
The congruence proof is all-depth; the retained replay checks j=0 through 7.

## Simultaneous series and its limitation

For a word W, set c_W=b_W/a_W and mu_W=a_W/d_W. Composition gives
$c_{WV}=c_W+\mu_W^{-1}c_V$ and $0\le c_W\le1$. If m_i counts A
letters before the i-th B, an infinite realized positive path has

$$-9k_0=\sum_{i\ge1}(8/9)^{i-1}(2/3)^{m_i}\quad\text{in }\mathbb Z_2.$$

The i-th B adds $d_W/(9a_W)$ to c_W for its preceding prefix W.
Binary divisibility of every finite prefix gives $k_0=-\lim c_W$ in
$\mathbb Z_2$, proving the identity. Conversely that congruence limit for
a formal infinite word puts its integer source in every finite literal
cylinder. Positivity must be imposed on the ordinary source separately.
The same rational summands converge over the reals to a value in [0,9].
There is no contradiction between these two completions alone.

An infinite positive path has infinitely many A and B letters. A final
all-A run requires divisibility by every power of two. A final all-B run,
using $F_B^b(k)+1=9^b(k+1)/8^b$, would require the positive integer k+1
to be divisible by every power of eight. Thus unbounded nondecreasing
m_i is the relevant code case. B forever has the negative fixed source -1,
which illustrates why a rational or prime-adic realization is insufficient.

## Source-priced repetition

Suppose one unchanged positive integer k follows U V^r, with r>=1 and V
nonempty. At x=F_U(k), put Delta=(a_V-d_V)x+b_V. The repeated affine
formula shows $d_V^r$ divides Delta: indeed

$$(a_V-d_V)F_V^r(x)=a_V^r\Delta/d_V^r-b_V,$$

and a_V is odd. Delta is a positive integer because a_V>d_V, x>0 and
b_V>=0. The bound b_V<=a_V-d_V gives

$$d_V^r d_U\le(k+1)a_U(a_V-d_V).$$

In particular initial squares V^2 of unbounded length are impossible on
one positive source: $d_V^2/a_V\ge(4/3)^{|V|}$, so the displayed price
eventually exceeds k+1. This only excludes codes for which suitable
repetitions have actually been forced. Formal A/B words need not have
that forcing; a separate occurrence theorem is missing. No alphabet-only
exclusion is used in the counting sketch.

## Controls

For native minus the B branch is (9k-1)/8 on k=1 modulo 8 and has fixed
point 1. Its displacement can vanish, so the positivity step in the
repetition price fails. Its homogeneous shifted coordinate is k-1,
zero at that fixed point, whereas the plus fixed-A proof needs k+1>=2.
For native five the normalized branches are (5k-1)/2 on odd k and 5k/4
on k=0 modulo 4. Its record alphabet and valuations are different;
none of the plus sparse identities is obtained by erasing the sign.
