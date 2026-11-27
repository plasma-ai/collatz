---
name: research/g0_cycles/nonlinear_supported_generation/acceptance
desc: "Literal factor operations, whole-state coordinate qualifications, exact conductor charges and conservative descent limits."
tags: []
sources: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# research/g0_cycles/nonlinear_supported_generation/acceptance

***

## Literal ratios and class escape

Fix $S$ and let $P$ be a finite set of actual integer neighbors with both
entries supported on $S$. Write $v_t=(v_p((t+1)/t))_{p\in S}$ and
$\kappa_t=v_t\bmod2$. This equals the parity vector of $t(t+1)$.
For an odd prime multiplier $m$, a neighbor is eligible when its odd entry
is $mu$ with multiplier valuation exactly one, and its even entry is
$2^E v$, where $u,v$ are positive odd $m$-free integers. Its sign is
$c=1$ if the odd entry is $t$ and $c=-1$ otherwise. Thus
$mu+c=2^E v$, and its oriented dynamical ratio is $\rho(t)^c$.

An accepted signed product of old ratios stays in their quadratic span;
same-Pell-class substitution preserves its individual class. Those facts
do not apply to separating the factors of a positive product.

If accepted entries $x<y$ satisfy $y-x=\gcd(x,y)$, their gcd cancellation
is another supported unit gap. For example 22 and 33, on the ordinary path
$7\to11\to17\to13$, give $(2,3)$. Likewise 94 and 141 on
$31\to47\to71\to107\to161$ do so. In a positive nontrivial
periodic source the exponent-one edge forcing this construction is proved
in L9086. It produces a negative fixed row, not a positive target.

Complementary splitting $\rho(a)\rho(b)=\rho(c)$ has the exact divisor
form $(a-c)(b-c)=c(c+1)$. Examples are $21\mapsto(27,98)$,
$141\mapsto(188,567)$ and $213\mapsto(216,15407)$, on the path
supports just specified. The latter support includes prime 7 from the
endpoint 161. Cross-sums must be supported. One split increases scalar
rank and quadratic-span dimension by at most one, since its two new vectors
sum to the old one. Two eligible children cannot split one eligible parent,
by the multiplier valuation parity. Joint source-product factorization
removes that particular restriction; L9083 gives the exact hyperbola formula.

Exact radical extraction has a separate limited scope. If $t+1=w^e$,
then $w-1$ is a supported neighbor; if $e$ is even, $w$ is one too.
If $t=w^e$ with odd $e$, then $w$ is a supported neighbor. These follow
from the divisibilities of $w-1$ into $w^e-1$ and, in the stated parity
cases, of $w+1$ into $w^e-1$ or $w^e+1$. Native eligibility still needs
checking. The pairs 3 and 8 already test these cases. There is no universal
supplier of such a nontrivial perfect-power parent from a positive cycle.

For positive child $a_i=(d_i+q_i)/\delta_i=3u_i$ from a source product
$p_i/q_i$ with $\delta_i=p_i-q_i$, its output of exponent $e_i$ is
$v_i=(d_i+p_i)/(2^{e_i}\delta_i)$. Literal matching to the next chosen
child is exactly

$$
3\delta_{i+1}(d_i+p_i)
=2^{e_i}\delta_i(d_{i+1}+q_{i+1}).
$$

This equation is additional to divisor, congruence, support and eligibility
tests. The complementary child also remains part of the product identity;
discarding it changes occupation and must be justified separately.

## Nonnegative occupation and both characters

Let a native unit-offset cyclic source have states $n_0,\ldots,n_{k-1}$
and exponents $a_i$, with $\alpha=A/k$. Assume first that the whole-state
prime valuation vectors are independent over the rationals and that the
added row's ordinary-prime ratio admits whole-state coordinates $g_i$.
Its oriented ratio is $2^E m^{-1}\prod_i n_i^{g_i}$, independently of
whether the native neighbor ratio is $\rho$ or $\rho^{-1}$.
For $N$ copies of it and $H_i$ copies of source row $i$, prime balance is

$$
H_i-H_{i-1}=N g_i.
$$

For integer $g_i$, with no prescribed total, a nonnegative integer solution
exists exactly when $\sum_i g_i=0$: set
$H_i=z+N\sum_{j\le i}g_j$ and increase the integer $z$. For rational
coordinates require every $Ng_i$ integral. For prescribed total length
$M=\sum_iH_i+N$ the extra congruence is

$$
M-N+N\sum_i i g_i\equiv0\pmod k,
$$

and nonnegativity must hold for the resulting fixed $z$. This follows by
summing $H_i$ and using $\sum_i g_i=0$. Put
$b_i=i\alpha-\sum_{h<i}a_h$; cyclic summation by parts gives exponent sum

$$
\alpha M+N\left(E-\alpha+\sum_i b_i g_i\right).
$$

Thus degree zero is not the same as dyadic charge zero. Pairwise coprimality
of the states suffices for independence, but independence is not automatic.
When it fails, or an added direction lies outside their span, use the full
prime-incidence matrix instead:

$$
B H+\sum_j N_j d_j=0,\qquad H_i,N_j\in\mathbb Z_{\ge0}.
$$

No free whole-state coordinates are assigned to partial-state directions,
open paths or state 1. The M17 construction has actual prime characters
and explicit integer occupation, so its two character charges need no
independence assertion about arbitrary sources.

## Conductor and changed blocks

For a word $w$ applied from left to right under $mn+c$ put
$X_w=2^{\sum w}$, $Y_w=m^{|w|}$, and
$C(w)=\sum_i m^{|w|-1-i}2^{\sum_{h<i}w_h}$. Induction on the word gives

$$
F_w(n)=\frac{Y_w n+cC(w)}{X_w},\qquad
n_w=\frac{cC(w)}{X_w-Y_w}.
$$

Hence an integer source base $n$ and any proposed changed blocks $v,z$
have the exact residuals and charge

$$
R_y=cC(y)-(X_y-Y_y)n,\quad
K=Y_zR_v+X_vR_z,\quad
D'=X_vX_z-Y_vY_z,\quad n'=n+K/D'.
$$

This follows by composing the two affine maps, using
$C(vz)=Y_z C(v)+X_v C(z)$. The initial ordinary integrality condition is
$D'\mid K$; positivity and the actual native equations must also be
checked. For odd forcing and positive letters, an integral cyclic start
has odd integral rotated states: the rotated carry relations and odd
$D'$ propagate divisibility through each power of two. Negative or zero
starts are not accepted as positive ordinary states.

| native source base; changed blocks | $K$ | $D'$ | result |
|---|---:|---:|---|
| 3x−1 at 17; $(1)(2)$ | 12 | −1 | M5 |
| 5x+1 at 13; $(1)(3,3)$ | 12 | 3 | F17, new primes 17 and 43 |
| 3x+47 at 65; $(1,1,1,1)(4)$ | 9072 | 13 | $9917/13$, rejected |
| 5x+1 at 13; $(1)(4)$ | −84 | 7 | trivial F1 |

The last conductor has prime 7 absent from the source state support but
canceled by its carry numerator. Conductor support is not state support.
Conversely a supported denominator does not mean a canceled denominator.
The two-row theorem requires divisibility by the actual boundary gcd.

For several disjoint changed blocks of unchanged individual lengths and
exponent sums, with source totals $k,A$, the same composition gives

$$
K=c\sum_j m^{k-\mathrm{end}_j}2^{\mathrm{prefix}_j}
       (C(w'_j)-C(w_j)),\qquad n'=n+\frac{K}{2^A-m^k}.
$$

The end index counts rows and the prefix counts divisions before block $j$.
This is a joint congruence, not an inference from separately accepted blocks.
Two turns of M5 illustrate the failure: replace one $5\to7\to5$
block by $7\to5\to7$ and leave the other. The boundary scales are
$7/5$ and 1. Both blocks are supported ordinary paths, but their proposed
word $(2,1,1,2)$ gives $C=103,D=-17,K=-18$ at base 5 and start
$103/17$. L9088 gives a stronger failure after supported class escape and
prime balance, for all 21 orders of the retained exponent multiset.

## Conservative factorizations and actual descent

If the full positive eligible target family replaces $r$ whole source
turns by an exact product identity, prime balance gives

$$
2^B/3^N=(2^A/3^k)^r,\qquad N=rk,\quad B=rA.
$$

Thus the mean is unchanged. For a nontrivial positive source every state is
greater than one, so $1<\rho(3n_i)<4/3$ and
$\log_2 3<A/k<2$. A same-mean normalized positive word has positive
rational start; if it is integral it cannot be fixed 1, whose mean is two.
Integrality and strict primitive descent are still missing.

The primitive odd period of any same-mean target is divisible by
$k/\gcd(A,k)$. In particular when $\gcd(A,k)=1$, conservative replacement
cannot lower odd period. Height or another rank requires its own proof;
a lower bound or upper bound for the minimum state is not a maximum bound.
Selecting only a subfamily can change the mean, but then the discarded
factors cannot be used to claim unchanged balance. L9087 pays that selection
by displaying an actual smaller native cycle.

Finally, the ordinary accelerated map has a unique successor at each state.
Two native cycles sharing a state coincide. A distinct literal target must
replace the whole cycle component. Adding a supported incoming branch or
relabeling a rational normalization does not accomplish this.
