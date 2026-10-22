---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/bounded_digit_carries
title: Bounded digit sums and their exact collision carries
desc: |
  Binary and ternary sums of actual rotations give bounded-coefficient
  whole-gcd certificates. Exact branch matching makes a collision's
  carry denominator divide the original gcd, a saturation statement.
  Collision-free families admit a qualified exponential saving, but
  positive words can collide and unrestricted extraction remains open.
tags: []
sources: []
created: 2026-10-21T01:25:51Z
updated: 2026-10-21T01:25:51Z
---

# Bounded digit sums and their exact collision carries

**Standing.** Author-recorded work by Plasma AI. The bounded selector,
collision identities and counterexamples are elementary. The eventual
size comparison consumes qualified L328 width. This is an attempted
continuation of the [complete permutation comparison](permutation_carries.md),
where unrestricted subtraction can merely compute the original gcd.
The construction below bounds the coefficients before any subtraction.
It does not prove a selector on the unrestricted integral complement of
the [whole-conductor sketch](../../../whole_conductor_sketch.md).
L526 remains open.

## A bounded selector on actual rotations

Let \(w=(e_0,\ldots,e_{K-1})\) be a positive exponent word with
\(K\ge2\), total \(A\), and
\[
 \Delta=2^A-3^K,\quad D=|\Delta|>1,\quad
 \rho_i=\rho(w_i),\quad g=\gcd(D,\rho_0),\quad q=D/g,\quad E_i=\sum_{j<i}e_j.
\]
Here \(w_i\) is the actual rotation at \(i\). Choose \(b=2\) or 3
and consider the finite set of integers
\[
 \mathcal S_b=\left\{\sum_{i<K}a_i\rho_i:
                    a_i\in\{0,\ldots,b-1\}\right\},
 \quad M_b=|\mathcal S_b|,\quad W=\sum_i\rho_i.             \tag{1}
\]
Count distinct values, not digit vectors. All these values are multiples
of the original \(g\), and their span is \((b-1)W\). Therefore
\[
       \boxed{g\le\frac{(b-1)W}{M_b-1}.}                  \tag{2}
\]
If
\[
                         (M_b-1)D>(b-1)W,               \tag{3}
\]
two consecutive distinct values differ by an integer \(R\) with
\(0<R<D\). Their digit-vector difference has coefficients
\(|c_i|\le b-1\). No coefficient amplification, repeated subtraction,
or termination argument is hidden in this step. Full enumeration is
exponential in \(K\); (2) can instead consume a proved lower bound
for \(M_b\). A retained pair of vectors can be checked directly.

More generally take any such vector \(c\) with
\(R=\sum_i c_i\rho_i\ne0\). Put
\[
 u_i=3^i2^{-E_i}\pmod D,\qquad
 N=\frac{|R|}{2^a3^d},\qquad
 \mu=\operatorname{sgn}(R)2^{-a}3^{-d}\sum_i c_i u_i\pmod D,
 \quad a=v_2(R),\ d=v_3(R).
\]
Every inverse is taken in the original quotient. Since
\(\rho_i\equiv u_i\rho_0\pmod D\),
\[
 N\equiv\mu\rho_0\pmod D,\qquad
 g\mid N,\qquad
 \boxed{\gcd(D,N)=g\gcd(q,\mu).}                         \tag{4}
\]
This retains every complementary conductor component. It is not a
projection onto one factor or onto a shorter torsion cell.

At a prime \(p\mid D\), write
\(e=v_p(D)\), \(t=v_p(N)\), \(f=v_p(\mu)\). The exact local
hypothesis is \(t<e\). Then (4) forces
\[
              0\le f\le t,\qquad v_p(\rho_0)=t-f,
              \qquad p^{t-f+1}\text{ is omitted}.        \tag{5}
\]
The valuation of \(\mu\) below \(e\) is independent of its integer
representative. When \(t\ge e\), this rule supplies no numerator
valuation. A nonunit \(\mu\) cannot be canceled. Any \(N<D\)
guarantees a deficient prime; (4) accounts for the other components.

In the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/torsion_carrier/_index|exact
torsion quotient]], \(\beta_w\) maps to \(\rho_0\). Thus (5)
also says that \(\beta_w\notin(h,p^{t-f+1})\). These are
congruence ideals in the original algebra; no assertion about
powers of prime ideals in a Dedekind domain is needed.

## Same-cell selections and the boundary controls

For binary vectors, encode a subset by the integer mask
\(\sum_i a_i2^i\). In the following table \(R\) is the upper mask's numerator sum minus
the lower mask's sum. The words named in the first two rows are the
two \((17,27)\) words on the permutation page.

| Word | Lower mask | Upper mask | \(R\) | \(N\) | \(\mu\bmod D\) | Selected power |
| --- | --- | --- | --- | --- | --- | --- |
| Single-pair size obstruction | 33733 | 83986 | 1008 | 7 | 324768 | 5 |
| Same-cell \(g=5\) control | 71552 | 51202 | 320 | 5 | 329919 | 71 |
| Original \((6,10)\) control | 8 | 17 | 15 | 5 | 40 | 59 |
| Attained twin | 5 | 8 | 139 | 139 | 87 | none |

The first two words have \(D=5077565\), original gcds 1 and 5,
and \(M_2=2^{17}\). Their spans are 23400257777 and 18437693715;
both satisfy (3). The first certificate selects 5, which the second
word saturates. The second selects 71 while retaining 5. At these
selected primes, \((e,v_p(\rho),t,f)=(1,0,0,0)\). The minimal
orders of \((2,3,\mu)\) are \((4,4,4)\) modulo 5 and
\((35,35,70)\) modulo 71. These are actual word-dependent residues
in the completed quotient.

The original control \((1,1,1,2,1,4)\) has
\(D=295=5\cdot59\), \(\rho=745\), \(g=5\) and \(M_2=64\).
Its certificate retains 5 and omits 59, with the same deficient
valuation tuple and orders \((58,29,58)\) modulo 59. Thus the
factor lost by a one-component torsion projection is tested directly.

For the twin \((1,1,1,2,1,1,4)\),
\(\Delta=-139\), \(\rho=2363\), and \(g=D=N=139\).
Its 128 binary vectors give only 112 distinct values, and (3) fails.
The valuation tuple is \((1,1,1,0)\), outside (5); the orders are
\((138,138,46)\). The sign-neutral algebra excludes no attained twin.

Finally, on \((1,2,2)^5(2,1,2)^{20}\), the two singleton subsets
at positions 3 and 0 give
\[
 N=1225259441953013197982408772175,
 \quad (v_5(D),v_5(\rho),v_5(N),v_5(\mu))=(3,1,2,1).
\]
Thus the selected power is 25, not 125. Here
\(g=3841105\) and \(\gcd(D,N)=19205525=5g\).
The orders of \((2,3,u_3)\) are \((20,20,5)\) modulo 25 and
\((100,100,25)\) modulo 125. No order is assigned to the nonunit
\(\mu\). Only the stated four-vector box on these two positions is
enumerated; no \(2^{75}\)-vector census is asserted.

## What a collision means in the actual branch lattice

Define the integer matrix \(L\), with indices modulo \(K\), by
\[
                 (Lx)_i=2^{e_i}x_{i+1}-3x_i.
\]
It has determinant of absolute value \(D\),
\(L\rho=\Delta\mathbf1\), and \(Lu=0\pmod D\).
The homomorphism
\[
 \psi:\mathbb Z^K/L^{\mathsf T}\mathbb Z^K
       \longrightarrow\mathbb Z/D\mathbb Z,
 \qquad \psi(c)=\sum_i c_i u_i                         \tag{6}
\]
is an isomorphism: it is well-defined, is onto because \(u_0=1\),
and both groups have \(D\) elements. This uses all unequal branch
multipliers; replacing them by a common exponent would change (6).

For any integer \(c\), let \(\lambda=L^{-\mathsf T}c\), and let
\(r(c)\) be the least common denominator of its coordinates. Equation
(6) gives
\[
                r(c)=\frac{D}{\gcd(D,\psi(c))}.           \tag{7}
\]
If \(c\cdot\rho=0\), then
\[
 \sum_i\lambda_i=0,\qquad \rho_0\psi(c)=0\pmod D,
 \qquad \boxed{r(c)\mid g.}                             \tag{8}
\]
In particular a collision detects a divisor of the **saturated**
gcd, not an omitted component of the conductor.

There is a useful sharp bounded-coefficient statement. If
\(c\ne0\), \(|c_i|\le2\) and \(c\cdot\rho=0\), then
\[
                              r(c)>1.                   \tag{9}
\]
Suppose otherwise. All \(\lambda_i\) are integers, and the matched
branches give
\[
             3\lambda_i=2^{e_{i-1}}\lambda_{i-1}-c_i.   \tag{10}
\]
Starting from a positive \(\lambda_{i-1}\), the next value is
nonnegative, because \(2^{e_{i-1}}\ge2\) and \(|c_i|\le2\).
An integer zero forces the next value to be zero as well: its
numerator has absolute value at most 2 and is divisible by 3.
Periodicity would then make every coordinate zero. Thus a nonzero
integer solution cannot reach zero and remains positive around the
cycle. The same argument holds with every sign reversed. This
contradicts the zero sum in (8), proving (9).

Two consequences make the cost explicit:

- If \(g=1\), every binary and ternary digit sum is distinct.
- Every fiber of the digit-sum map for \(b=2,3\) has at most \(g\)
  vectors. Indeed, \(\psi\) is injective on that fiber by (9), and
  its values lie in one coset of the annihilator of \(\rho_0\)
  modulo \(D\), which has exactly \(g\) elements.

The first implication supplies no proof of distinctness when \(g\)
is unknown. The binary \(g=5\) control already has all distinct
binary sums. The fiber bound is also not an upper bound on \(g\);
a large fiber gives a lower bound.

The coefficient threshold is sharp. For \(w=(1,3,1,2)\),
\(D=47\), \(\rho=(125,211,85,151)\), and \(g=1\), take
\[
 \lambda=(1,0,-1,0),\qquad
 c=L^{\mathsf T}\lambda=(-3,2,3,-2).
\]
Then \(c\cdot\rho=0\) and \(r(c)=1\). These are differences
of base-four digit vectors. Enlarging the alphabet introduces an
integer carry relation that the ternary bound excludes.

## The uniform dissociation proposal fails

The primitive positive word
\[
                 w=(1,1,1,3,1,3)
\]
lies in \(K<A<2K\), with \(D=295\), \(g=5\), and
\[
                 \rho=(905,1505,2405,3755,1445,2315).
\]
Its binary masks 11 and 52 both have value 6165. Thus the 64 binary
vectors yield 63 values, while the 729 ternary vectors yield 665
values. The binary collision has
\[
 c=(1,1,-1,1,-1,-1),\quad
 \lambda=\tfrac15(1,-1,1,-1,-1,1),\quad
 \psi(c)=118\pmod{295},\quad r(c)=5.                      \tag{11}
\]
This refutes the claim that primitive positive words have distinct
bounded digit sums. It also exhibits the direction of (8): the
collision recovers the factor 5 that is present in the numerator.
It does not select the omitted factor 59. A different pair of its
binary values gives \(N=5\) and does select 59.

On the attained twin, the retained collision has denominator 139,
equal to the full original gcd. Therefore the collision law alone
does not exclude saturation. Both examples satisfy the complete
cyclic branch equations; the positive example is rational and
does not refute an additional hypothesis requiring original integrality.

Allowing all integer collisions does not fix this direction. For
\(\Lambda_\rho=\{c\in\mathbb Z^K:c\cdot\rho=0\}\),
\[
                  \psi(\Lambda_\rho)
                  =\operatorname{Ann}_D(\rho_0),         \tag{12}
\]
whose order is \(g\). To prove surjectivity, start with
\(c_0=v(1,0,\ldots,0)\) for an annihilator element \(v\).
Write \(c_0\cdot\rho=\Delta t\), and subtract
\(L^{\mathsf T}(t,0,\ldots,0)\). This preserves \(\psi\)
and makes the dot product zero. Hence unrestricted collision
denominators have lcm \(g\). For a chosen bounded collection their
lcm \(h\) only divides \(g\); the cofactor \(g/h\) remains
uncontrolled. The binary \((17,27)\) control with \(g=5\) has
no collisions at all, hence \(h=1\), displaying that cofactor.
Calling it absent would reverse (8).

## A held conditional bound and the collision burden on survivors

There is still a quantitative consequence when the digit sums are
distinct. Every prefix satisfies \(E_j\le A-K+j\), so
\[
       \rho_i\le2^{A-K}(3^K-2^K),\qquad
       W<K2^{A-K}3^K.
\]
If \(M_b=b^K\), (2) therefore gives
\[
 g<\begin{cases}
       2K2^A(3/4)^K,&b=2,\\
       4K2^{A-K},&b=3.
    \end{cases}                                         \tag{13}
\]
For positive conductor, the
[[theory/g1_tower/L328_rhin87_effective_measure/_index|qualified
L328 measure supplies the width bound]]
\(2^A/\Delta<1024K^{14}\), by the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|width-lemma
derivation]]. Consequently
\[
 \frac g\Delta<
 \begin{cases}
  2048K^{15}(3/4)^K,&b=2,\\
  4096K^{15}/2^K,&b=3.
 \end{cases}                                             \tag{14}
\]
Both are less than one for \(K\ge512\). At 512, use
\((3/4)^3<1/2\) to bound the first by \(2^{-24}\), and
the second by \(2^{-365}\). For subsequent integers, the factor
\((1+1/K)^{15}\) is at most \(512/497\), which keeps both
ratios decreasing. This follows by bounding its binomial series
by the geometric series with ratio \(15/K\).

L328 retains its recorded tier-1 derivation and its unverified
published-source proof qualification. No p-adic source theorem is
used in (13)--(14). These bounds exclude the stated dissociated
families for \(K\ge512\). Below 512, either an actual certificate
such as (3)--(5) is required, or one may consume the separately
qualified published all-cycle period floor stated on the
[repeated-factor page](repeated_factor_selector.md). That floor
exceeds 512 and closes this remainder for actual nontrivial cycles;
its cited proof and computation remain unverified. Without it the
small range is not closed uniformly here.

Conversely, an integral survivor has
\[
 M_b\le\left\lfloor\frac{(b-1)W}{\Delta}\right\rfloor+1.
\]
On the same width input, some binary fiber has size greater than
\((4/3)^K/(1025K^{15})\), and some ternary fiber has size greater
than \(2^K/(2049K^{15})\). These follow by dividing \(b^K\) by
the preceding bound for \(M_b\). If a fiber's affine span has
dimension \(d\), projection to suitable \(d\) coordinates is
injective, so its size is at most \(b^d\). Thus survivors require
many independent bounded collision vectors. This is a necessary
condition, not a collision classification or a bound on their
denominators. Its rank still grows with \(K\).

## Positive primitive words can have almost maximal collision fibers

Weakening distinctness to a fixed exponential number of values does
not give an all-word repair. Use the already retained
[primitive saturation family](large_gcd_controls.md), with coprime
\(u,v\ge2\), \(d=uv\), and the four actual blocks
\[
 B_{00}=(1,2,2),\quad B_{10}=(2,1,2),\quad
 B_{01}=(1,3,1),\quad B_{11}=(2,2,1).
\]
At block position \(j\), use \(B_{\mathbf1_{u\mid j},\mathbf1_{v\mid j}}\).
The retained primitivity proof gives \((K,A)=(3uv,5uv)\), and
the [periodic annihilation proof](periodic_residual.md) gives
\[
 H=\frac{5\Delta}{(32^u-27^u)(32^v-27^v)}\mid g,
 \qquad Q=\Delta/H=\frac{(32^u-27^u)(32^v-27^v)}5.
\]
These are original-conductor divisors. No coprimality of \(H,Q\)
is presumed.

Every block map is \(x\mapsto(27x+C)/32\), where
\(C=23+6a+8b\in[23,37]\). Its cyclic boundary states lie
in \([23/5,37/5]\): apply the map at a minimum and a maximum.
An individual positive-exponent step is at most
\(x\mapsto(3x+1)/2\), so the two intermediate states are at
most \(58/5\) and \(179/10\). Thus all actual states obey
\(0<x_i<18\), giving \(W<18K\Delta\). Since every digit
sum is a multiple of \(g\),
\[
 M_b\le\left\lfloor\frac{(b-1)W}{g}\right\rfloor+1
       \le18(b-1)KQ+1.                                  \tag{15}
\]
For \(u=n,v=n+1\), \(Q<32^{2n+1}/5\), whereas
\(K=3n(n+1)\). Consequently \(\log M_b=O(\sqrt K)\)
for either fixed base, and some fiber has size
\[
             \frac{b^K}{18(b-1)KQ+1}
                =\exp\bigl(K\log b-O(\sqrt K)\bigr)
\]
or larger. There is no uniform exponential loss from the full
\(b^K\) vectors on primitive positive words. In particular,
neither a lower bound \(M_b\ge c^K\) with fixed \(c>1\),
nor a fiber upper bound \(c^K\) with fixed \(c<b\), follows
from those hypotheses.

At \((u,v)=(2,3)\), the complete binary box has 202912 values
and maximum fiber 7 among its \(2^{18}\) vectors. At
\((8,9)\) and \((16,17)\), (15) proves a binary fiber larger
than \(2^{120}\) and \(2^{635}\), respectively. These two
large boxes are not enumerated.

This does not refute the scale-sensitive test (3): the small
18-letter control satisfies it. The same small state height that
allows dense collisions also makes its right side small. These
families are already excluded by legal-state capacity: an integral
orbit would have \(K\ge18\) distinct positive odd states below
18, where only nine are available. They are not survivors in the
remaining integral complement. The failure decides against a
word-only exponential counting justification, while leaving open
a joint argument using the actual span and collision structure.

## A different matched-branch attempt: anchor at the trivial fixed point

An alternative takes \(A_i=\rho_i-\Delta\). A primitive word other
than \((2)\) has no zero \(A_i\): a rational state equal to 1
has the unique odd 2-adic itinerary \((2)\), which then repeats.
The exact branch equation is
\[
       2^{e_i}A_{i+1}=3A_i+(4-2^{e_i})\Delta.             \tag{16}
\]
For \(N_i=\operatorname{sf}_6(A_i)\),
\(\gcd(D,N_i)=g\) exactly; its multiplier modulo \(D\) is
a signed smooth unit times \(u_i\). This avoids the nonunit
loss of a general combination, but supplies no size decrease.

The two retained \((17,27)\) words have respective minima
\(10367971\) and \(7212745\) among all these \(N_i\), both
larger than \(D=5077565\). The positive collision word (11) has
minimum 305, exceeding 295. The twin attains \(N_i=D=139\).
These exact controls refute a universal word-only strict size
bound for this anchor. Equation (16) contains positive, zero and
negative carries as the exponent passes through 1, 2 and 3;
discarding their signs would remove the matched equation.

## Post-mortem and remaining link

Bounded digit sums are a genuine restriction of the combination
operation: their coefficients and span are fixed in advance, and
the examples supply original prime powers, valuations, orders and
whole-gcd bounds. The proposed all-word justification by distinctness
fails on (11). Exact branch matching does prove the bounded-carry
law (9), but its arithmetic conclusion points toward saturation.
Replacing its unknown collision count by the bound \(g\) would
use the original unknown gcd again. Enlarging the digit alphabet
also admits the explicit base-four integer collision.

The saturation family defeats the weaker attempt to obtain any
fixed exponential distinct-value count from positive primitivity.
Its fibers can be almost as large as the entire digit cube, while
the actual orbit height stays bounded. A retry must therefore keep
the span in (3), or prove an additional restriction on the remaining
integral domain. A uniform collision-count estimate detached from
height is not that restriction.

The fixed-point anchor is a materially different attempt to use the
positive offset. It has an exact unit multiplier, yet both positive
same-cell controls defeat its strict size estimate. Retrying that
one-value estimate requires a proved additional integral-domain
restriction; its recurrence alone is insufficient.

The supported choice is to retain bounded combinations as certificate
operations, while rejecting both blanket dissociation and anchored
one-value descent as their uniform justifications. The survivor
collision burden is explicit, but no theorem converts it to an
omitted prime power. A useful next attack must extract information
from those actual collision carries, their span and original positive
integer recovery, with an independent bound covering the cofactor in (12),
or replace the mechanism. A larger digit census, the two-log cap on
\(v_p(\Delta)\), and unrestricted collision closure supply none of
that information. The hardest original-integrality link has not
moved through the finite certificates on this page.

The [exact evidence](evidence/_index.md) retains every word, mask,
collision vector and valuation/order control used here. It also
checks all binary and ternary fibers on a small complete composition
domain. That finite test corroborates the proofs, not an all-word
extraction theorem.
