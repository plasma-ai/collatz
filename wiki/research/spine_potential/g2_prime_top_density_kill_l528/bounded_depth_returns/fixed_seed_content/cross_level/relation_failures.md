---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_failures
title: Genuine relations, first failures and full-content controls
desc: |
  Formal-zero guards, minimal-support nonvanishing, removed odd content, and exact failures of uniform local charging and small-residue frequency arguments.
tags: []
sources: []
created: 2026-10-26T18:15:00Z
updated: 2026-10-26T18:15:00Z
---

# Genuine relations, first failures and full-content controls

**Standing.** Author arguments and exact counterexamples to the particular
assertions stated below. L528 and a divergence-dependent height-selection
theorem remain open. The [relation-coset construction](relation_cosets/_index.md)
uses these distinctions to preserve a live same-source supplier problem.

## Formal identities versus integer input

For $z=x+1\ge2$, write $2^tz_t=3^{O_t}z_0+E_t$.
A balanced relation at distinct cuts satisfies
$\sum c_i=\sum c_i z_{\tau_i}=0$.
At scale $N=\max\tau_i$ its complete polynomial is

$$
F_c(Z)=\sum_i c_i2^{N-\tau_i}
 (3^{O_{\tau_i}}Z+E_{\tau_i})=A_cZ+B_c.
$$

Either $A_c=B_c=0$ is a formal identity, or $A_c\ne0$ and
$F_c=A_c(Z-z_0)$ is a genuine ordinary-source relation.
General small integer coefficients do not distinguish them.
Two disjoint even-state branches give the formal identity with
coefficients $(3,-2,-3,2)$ at cuts $(t,t+1,s,s+1)$.

If the coefficient at the latest supported cut is odd, however,
$A_c$ is odd. In particular every nonzero balanced signed relation
with coefficients in $\{-1,0,1\}$ is genuine.
This preserves the [signed subset-collision argument](integer_operations.md):
for odd-step starts $w_j\le z_0(3/2)^j$, the inequality

$$
2^k>(k+1)\left(2z_0((3/2)^k-1)+1\right)
$$

forces equal-cardinality subset sums and hence such a relation.
It does not force all its cuts into an arbitrary shallow-pd set.
The bound also does not transfer to quinary growth $(5/2)^j$.

The [retained 90-relation fixture](relation_cosets/evidence/assets/balanced_relations.json)
contains 24 genuine initial polynomials and 66 formal zeros.
All relations, source evaluations and subsequent failures are reconstructed,
not accepted from a stored status field. Four primitive failures are signed
powers of two. An unfiltered small-relation census therefore cannot be
treated as a test of ordinary-integer occurrence or primitive arithmetic.
Changing a genuine relation by a formal identity is instead the full
coset freedom used by L4308.

## First mismatch and minimal support

Let $R_j=\sum c_i z_{\tau_i+j}$ and let $k$ be the first mixed
branch shift of the support. Common affine branches preserve $R_j=0$
through $j=k$. For generalized branches $pz/2$ and $(z+\sigma)/2$,
with $p,\sigma$ odd, let $J_1$ be the even-valued group at that split.
Then

$$
R_{k+1}=\frac{p-1}{2}\sum_{i\in J_1}c_iw_i
       +\frac{\sigma}{2}\sum_{i\notin J_1}c_i,
\qquad w_i=z_{\tau_i+k}.
$$

The formula does not guarantee nonvanishing for general support.
At source $z_0=28$, cuts $(0,1,2,8)$ and coefficients
$(1494,-990,-679,175)$ have initial polynomial $-6075(Z-28)$.
The first bits are mixed, yet $R_1=0$ and $R_2=61875$.
The primitive first-nonzero polynomial is $252951Z-42628$.

For three distinct values, the primitive balanced relation is their
differences vector divided by its gcd; there is no two-value relation.
At its first split there is a singleton $i$, and

$$
R_{k+1}=\pm\frac{c_i((p-1)w_i-\sigma)}2.
$$

Here $c_i$ is a nonzero even integer and the other factor is odd.
Thus $R_{k+1}\ne0$ and $v_2(R_{k+1})=v_2(c_i)-1$.
This proves immediate failure for minimal triples, but gives no full-height
bound and does not say the initial polynomial is genuine.

There is also a signed small-support fact for the positive ternary map.
If a signed balanced relation is minimal under restriction to a proper
supported subset and has fewer than twelve terms, its first mismatch
fails immediately. Otherwise cancellation would give
$S_1=e_1/2$, where $e_1=\sum_{J_1}c_i$ and
$S_1=\sum_{J_1}c_iw_i$ is even. Hence $4\mid e_1$.
If $e_1=0$, each parity group is a proper balanced subrelation.
If $e_1\ne0$, each group must contain both signs: with only one sign,
positive values cannot sum to half the signed cardinality.
An imbalance of at least four with both signs requires at least six
members in each group, giving at least twelve in total.
The retained evidence checks twelve signed fixtures meeting this
minimality hypothesis. No uniform bound below twelve is forced for H2.

## The primitive odd cofactor is a quotient

Suppose a raw first-nonzero form satisfies
$Az_0+B=2^TR\ne0$. Let $g=\gcd(A,B)=2^eg_{\rm odd}$.
Then

$$
\operatorname{odd}\left(\left|(Az_0+B)/g\right|\right)
=\frac{\operatorname{odd}(|R|)}{g_{\rm odd}}.
$$

The integer consumer therefore bounds the primitive surplus $S$ by

$$
S\le\log_2z_0
 -\log_2\left(\frac{\operatorname{odd}(|R|)}{g_{\rm odd}}\right).
$$

Replacing that quotient by the raw odd part is false.
At $z_0=28$, the globally-pd cuts $(5,9,20,23)$ have values
$(72,122,396,446)$ and depths $(3,1,2,1)$.
The signed relation $(1,-1,-1,1)$ has first failure at shift two,
$R=-486$, and full odd content $243$.
Its primitive form is $-2313141Z-2340916$, evaluating to $-2^{26}$.

On the same complete orbit, the globally-pd cuts $(37,43,46)$ have
values $(1620,2052,2309)$ and depths $(2,2,0)$.
The primitive balanced triple $(-257,689,-432)$ has first failure
$R=997272=8\cdot124659$, complete content $997272$, and primitive form

$$
4815249257781Z+5910509137460,
$$

which evaluates to $2^{47}$.
Both global pd conditions can be checked through the terminal $2,3$ cycle.

An unbounded family makes the same distinction. For a positive multiple
$a$ of eighteen, take $z_0=(2^{a+3}-8)/27$ and cuts $(3,4,a+2)$.
Their actual values are $(2^a-1,2^{a-1},2\cdot3^{a-2})$.
Let $d$ be the gcd of their balanced differences vector. The immediate
failure and its complete polynomial are

$$
R=\frac{(3^{a-2}-2^{a-2})(2^{a+1}-3)}d,\qquad
F(Z)=R(27Z+8).
$$

Here $R$ is positive odd, its full content, and unbounded.
Indeed $d\le2^{a-1}-1$, while the numerator has order $6^a$.
The primitive evaluation is $2^{a+3}$.
The sources vary and the cut at three is not pd; this is ordinary
prefix reconstruction, not a same-source infinite supplier.
The evidence checks $a=18,36,54,72,90,108$ directly.

## Failure costs and the missing charging identity

For three comparable initial values with maximum/minimum at most $C$,
common positive branches preserve that ratio. At the first ternary
split, $|c_i|\ge2$ gives

$$
|R_{k+1}|\ge2w_{\min}-1,\qquad
\max_i z_{\tau_i+k+1}\le\frac32 Cw_{\min}.
$$

Consequently the unnormalized failure cost is at least
$(4-2/w_{\min})/(3C)$.
On a hypothetical divergent orbit, the odd-step starts tend to infinity.
Arbitrarily late tail-minimum starts and their next two odd starts have
$C=9/4$. Their failure costs are at least $4/9$, and a subsequence
has distinct unbounded failure times.
A summable crude lower bound does not imply that these larger costs
are summable.

What is missing is an upper-bound identity assigning such costs to a
finite budget. A uniform local reciprocal version is false even for
genuine relations at globally-pd cuts.
Use
[[theory/g2_divergence/L4307_shallow_pd_lattice_anisotropy/_index|L4307's convergent family]]
at $m=4$:

$$
k=266+8748h,\quad h\ge0,\qquad
Q=\frac{2^k+5}{6561},\qquad z_0=4096Q-4.
$$

The orbit follows $(110)^4$, then $k$ zeros to $2,3$.
All depths are at most two.
The formal relation $(9,-17,8)$ on cuts $(0,3,6)$ fails first at shift
seven, with cost exactly six and coefficient-normalized cost $3/17$.
Its full primitive form is $-729Z-868$, content $144$ and precision eleven.

More decisively, the globally-pd cuts $(0,1,3)$ admit coefficients
$(768Q-1,256Q,-1024Q+1)$ with initial polynomial exactly $Z-z_0$.
They first fail at shift two, with

$$
R=-128Q(18432Q-19),\qquad
(A,B)=(9-18432Q,\ 36-32768Q).
$$

Their full content divides $45$, since it is odd and divides
$8192\cdot45$. The coefficient-normalized failure cost is

$$
\frac{128Q(18432Q-19)}
 {(2048Q-2)(10368Q-9)}>\frac1{10},
$$

and tends to $1/9$. But $\sum_{t=0}^{13}1/z_t=O(2^{-k})$.
No fixed constant times this local reciprocal sum pays the stated cost
uniformly. The evidence reconstructs $k=266,9014$.
A nonlocal, source-dependent and divergence-dependent charging theorem
is a distinct open input, not excluded by this family.

## Causal residues do not alone bound future growth

For $A_t=p^{O_t}$ define the least residue
$r_t=E_t2^{-t}\bmod A_t$. The exact updates are

$$
\begin{array}{ll}
\text{bit }1:& A'=pA,\quad r'=p(r+(r\bmod2)A)/2,\\
\text{bit }0:& A'=A,\quad
r'=\bigl(r+\sigma+((r+\sigma)\bmod2)A\bigr)/2\bmod A.
\end{array}
$$

They follow by division by two in the appropriate odd modulus.
When an actual positive state satisfies $z_t<A_t$, its residue is $z_t$
and future states remain below their moduli. The normalized residue
contracts while the modulus can multiply by three or five.
That contraction alone bounds neither the original state growth nor
its future odd-step frequency.

For any ternary target $w\ge2$ with $w\not\equiv1\pmod3$, choose
$0\le h<6$ so that
$q=2^h(w-1)+1$ is divisible by three and $v=2q/3\not\equiv1\pmod3$.
Powers of two cover the units modulo nine; among the three choices
making $3\mid q$, at most one has the excluded predecessor residue.
The actual word $10^h$ maps $v$ to $w$.
Repeating backwards prepends arbitrarily many odd steps while fixing
the endpoint. Taking $w=2^K$ for odd $K$ makes $w/3^R$ arbitrarily
small, followed by $K$ consecutive actual odd steps.

The tiny ratio can coexist with a globally shallow pd cut: prepend
2000 odd steps to the time-one state of the displayed $k=266$ family.
That cut has global pd depth one and future word $10(110)^3$.
Its endpoint ratio is below $2^{-2904}$.
This refutes a uniform finite-window inference from small least-residue
ratio, not a pointwise infinite theorem using fixed-source divergence.

The evidence checks the residue updates on all words of lengths one
through ten for $3x+1$, $3x-1$, and $5x+1$, totaling 6138 words.
Quinary controls preserve $z=3x+1\equiv1\pmod3$; signed controls retain
the vanishing cycle form $Z-4$. No real limit, varying positive lift or
two-adic source provides the missing integer-height input.
