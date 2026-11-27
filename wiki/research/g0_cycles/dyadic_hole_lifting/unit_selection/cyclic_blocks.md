---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/cyclic_blocks
desc: "Exact cyclic increment coordinates, boundary gcds, and the failure of adjacent-increment and pair-only close-norm suppliers."
tags: []
sources: []
created: 2026-10-27T03:35:00Z
updated: 2026-10-27T03:35:00Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/cyclic_blocks

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|whole-target sketch]]
needs an actual nonzero value of norm below one, supplied uniformly from
one literal closed source. A proposed way to obtain the needed distinct
norms is to compress constant-exponent blocks and compare their increments.
The exact compression is available, but one-step aligned-unit selection
from those increments is false. Even replacing adjacent increments by all
ordinary pairs does not make the close-gap rule true. The failed links and
the precise larger family still needed are separated below.

## Exact cyclic coordinates

Let the maximal constant-exponent blocks, in cyclic order, have exponent
$a_s$, length $r_s$, start $X_s$, and first increment
$\Delta_s=x_{i_s+1}-x_{i_s}$. Indices of the blocks are taken modulo their
number $m$. Put

$$
\rho_s=3/2^{a_s},\qquad
B_{s,j}=\sum_{0\le k<j}\rho_s^k,\qquad B_{s,0}=0.
$$

The [[theory/g0_cycles/L2295_all_exponent_block_compression/_index|constant-block identity]]
gives

$$
x_{i_s+j}=X_s+B_{s,j}\Delta_s,\qquad
X_{s+1}-X_s=B_{s,r_s}\Delta_s,\qquad
\sum_s B_{s,r_s}\Delta_s=0.
$$

Every increment inside block $s$ equals $\rho_s^j\Delta_s$. For $q=3$
these are signed two-prime-unit multiples, so the adjacent increments
have at most one norm class per block. The closing sum is an exact zero;
it is not a strict certificate.

All ordinary zero-sum values are generated over $R=\mathbb Z[1/6]$ by
the $m$ increments $\Delta_s$. Indeed, every pair difference is a sum
of consecutive step increments, and each step increment is an $R$-unit
times one $\Delta_s$. Conversely every $\Delta_s$ is an ordinary pair
difference. This is equality of value modules, not a bound on the number
of increments or coefficient sizes needed for a certificate.

The coefficients can be kept exactly. Choose a cyclic cut before block
zero, let $b_{s,j}$ be an integer ordinary coefficient vector of total sum zero,
and put $M_s=\sum_{j<r_s}b_{s,j}$. Then its value is

$$
\sum_s\Gamma_s\Delta_s,\qquad
\Gamma_s=B_{s,r_s}\sum_{t>s}M_t+
             \sum_{j<r_s}b_{s,j}B_{s,j}.
$$

To prove this, substitute
$X_s=X_0+\sum_{t<s}B_{t,r_t}\Delta_t$ in the block identity and cancel
the coefficient of $X_0$. The terms $\sum_{t>s}M_t$ are essential:
discarding them discards the displacement between different blocks.
Clearing a power of two makes every coefficient integral without changing
the nonzero norm. The second annular equation is a separate constraint;
this formula does not claim to preserve bounded coefficients or canonical
support after compression. For a canonical annular vector $c_i$, use
$b_i=c_i l_i$ and keep the literal $l_i$ when checking that separate
constraint. The replay checks the held W1 through W4 certificates and the
P certificate below at two cyclic cuts using the full displayed formula.

For example, on W1 with the cut before index zero, its held annular
four-point certificate becomes
$3\cdot2^{125}(-3\Delta_0+2\Delta_2+5\Delta_3)$, where the subscripts
here name the three temporal block starts. The common factor is a
two-prime unit, so this actual three-block value has the same strict norm.
It lies outside the failed two-increment aligned-unit family below.
There is no uniform three-block support bound in this identity.

## The affine boundary forcing

For the general literal rows $2^a x'=qx+c$, one has

$$
\Delta_s=\frac{(q-2^{a_s})X_s+c}{2^{a_s}}.
$$

Writing $a=a_s$, $b=a_{s+1}$ and $\rho=q/2^a$, eliminating the common
boundary state gives the exact equation

$$
(q-2^a)2^b\Delta_{s+1}
 -(q-2^b)2^a\rho^{r_s}\Delta_s=c(2^b-2^a).
$$

This follows by substituting
$X_{s+1}=(2^a\rho^{r_s}\Delta_s-c)/(q-2^a)$ in the next block's
first-row equation. For the maps here $q$ is odd and $q-2^a\ne0$.
The displayed undivided equation avoids treating its possibly nonunit
odd factors as admissible divisions of actual coefficients. In particular,
the factors $3-2^a$ for $a\ge3$ cannot be dropped.

For $q=3,c=1$ and all $X_s>1$, increments are positive in exponent-one
blocks and negative in blocks with exponent at least two. The cyclic sum
allows both signs to cancel. Neither that sign information nor the boundary
equations alone give a strict norm. The actual source states, all literal
divisibilities, binades and guards remain required; these identities do not
license a relaxation to freely chosen increments.

## Exact adjacent gcd and its limitation

For $q=3,c\in\{1,-1\}$, write $x_i=n_i/d$ with the common reduced
denominator $d$ prime to six, and put
$v=n_{i+1}-n_i$, $w=n_{i+2}-n_{i+1}$. Let $a=a_i$, $b=a_{i+1}$ and
$\delta=|a-b|$. Reduced adjacent numerators are coprime: any common
divisor of $n_i,n_{i+1}$ divides $d$ by the literal row, hence is one.
Consequently $\gcd(v,n_{i+1})=1$. Subtracting consecutive rows yields

$$
2^b w=qv+(2^a-2^b)n_{i+1}.
$$

Taking odd gcds, then removing factors of three, proves

$$
\operatorname{strip}_{2,3}(\gcd(v,w))
=\operatorname{strip}_{2,3}\bigl(\gcd(v,2^\delta-1)\bigr).
$$

The convention $\gcd(v,0)=|v|$ includes equal exponents. At a jump of
size one or two, the two stripped increment numerators are coprime.
Thus their two-member ideal has minimum $1/d$. There are respectively
78, 80, 79 and 61 such boundaries on W1 through W4.

This does not give a strict integer exclusion. It is strict when $d>1$;
for a hypothetical integer cycle $d=1$, its exact conclusion is threshold
one. The same gcd proof works for both affine control signs. It explains
why successful ideal arithmetic on the proper rational tests cannot be
used as evidence that the missing integer-specific strict inequality has
been proved.

## Two tested selection failures

First consider just the adjacent increments. For two nonzero increment
values $v/d,w/d$, put $A=\operatorname{strip}_{2,3}(v)$,
$B=\operatorname{strip}_{2,3}(w)$ and align their positive unit factors.
The two actual aligned sums/differences have norms
$N((A+B)/d)$ and $N((A-B)/d)$ when nonzero. This tests both signs, including
the sign selected by the two-register lemma.

W1 has 83 maximal constant-exponent blocks and 83 distinct increment norm
classes. Every increment is nonstrict, and all $2\binom{83}{2}=6806$
aligned sums/differences of distinct classes are nonzero and nonstrict.
Their actual coefficient gcds are two-prime units, so primitive reduction
cannot rescue them. Two distinct pair supports have an unshared coefficient
equal to a signed unit; coincident supports reduce to the same increment.
Equal classes yield zero or the unchanged norm and
cannot help. Hence the global one-step supplier restricted to block
increments is false, even though many boundary pairs generate $1/d$ after
iterated arithmetic. This is not a counterexample to arbitrary unit
multipliers or to two computed registers.

The repair that admits every ordinary pair, but asks only for a norm gap
below two, also fails.
[[theory/g0_cycles/L2301_pair_norm_gap_supplier/_index|L2301]] holds a
primitive literal rational word P on which every pair norm exceeds 6.438
and every distinct pair-norm gap exceeds 2.739. Thus a class-packing
argument that uses only ordinary pairs cannot establish the broader
supplier by silently omitting canonical triangles.

On P every canonical triangle also has nonzero norm at least one, with
the smallest norm in $(1.519,1.520)$. Nevertheless the canonical triangles
in increasing annular order $(8,3,14)$ with coefficients $(5,-1,-4)$ and
$(302,299,12)$ with coefficients $(-31,-32,63)$ have norms near 3648.1724
and 3648.1757, differing by less than $1/250$. Their signed aligned-unit
difference is a strict actual certificate. This is a specified gap witness,
not a claim that these are the two smallest norms.

The bounded enlargement also survives P. Its literal equal-height pair
$P_0=e_0-e_1$ and canonical triangle
$R=-8e_{10}+15e_5-7e_0$ give

$$
P_0+R=-6e_0-e_1+15e_5-8e_{10},\qquad
N((P_0+R)\mathbin{\cdot}u)<941/1000.
$$

The vector is primitive, obeys both annular equations, and has nonzero
value. These two explicit repairs retain the tested larger families after
the pair-only failure.

These are failures of two concrete proposed suppliers. They do not refute
the original bounded pair-plus-triangle enlargement, the close-gap family
with canonical triangles, or the actual two-member arithmetic successor.

## The next open link

Keep the entire source family, including the canonical annular values and
their exact block coefficients $\Gamma_s$. A successful proof must force
a nonzero strict bounded combination, or force enough *distinct* original
norms into an interval of length less than twice one less than their number.
Block multiplicity gives neither condition. The boundary gcd gives ideal
generation, but no strictness at $d=1$. The missing estimate must control
the normalized values of the coupled prefix sums, not merely the separate
increment classes.

The real product identity by itself points in the wrong direction for a
lower class count. With
$\epsilon=E\log2-K\log3=\sum_i\log(1+1/(3x_i))$, the number $r$ of
states at most $X$ satisfies
$r\log(1+1/(3X))\le\epsilon$. This is an upper bound on $r$, not the
lower bound on distinct norm classes needed for packing. No such lower
bound, or useful occupied-width estimate, is proved here. The full-source
selection remains open, not a keystone classification or an integer proof.

## Integrality and evidence

Every proposed certificate is an actual integer-coefficient value on one
literal source. Its exclusion power uses that a nonzero ordinary integer
has norm at least one. The rational obstructions have proper denominators
and do not contradict the integer target.

The boundary equation retains $q=3,c=1$ explicitly. With $c=-1$ its right
side changes sign; with $q=5$ the block multipliers are not units for the
two-prime norm used here. All four controls are reconstructed and retained.
The current arguments use no $3x+1$-specific estimate that forces strictness.

The exact replay is
`wiki/theory/g0_cycles/L2301_pair_norm_gap_supplier/evidence/main.py`.
It checks the finite failures, every block and boundary of W1 through W4,
and the literal controls. The formulas above supply their uniform algebraic
scope; finite experiments supply no uniform selection theorem. All standing
is author-recorded.
