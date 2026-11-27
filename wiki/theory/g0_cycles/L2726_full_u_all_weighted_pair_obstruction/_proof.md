---
name: theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/_proof
desc: "Complete exponent-tail reduction for the full-U same-type weighted-pair obstruction, its all-root repairs, and its exact ordinary-S limitation."
tags: []
sources: []
created: 2026-10-28T19:00:00Z
updated: 2026-10-28T19:00:00Z
---

# theory/g0_cycles/L2726_full_u_all_weighted_pair_obstruction/_proof

***

All assertions have author standing. The published logarithm theorems
identified below are external premises. Their proofs are not reconstructed
here. The computation checks their hypotheses and every finite remainder;
an unrestricted-weight statement does not follow from a finite window alone.

## Source and normalization

Read the complete word from [the retained input](evidence/assets/word.json).
For a positive word $e$ of length $n$, put

$$
\rho(e)=\sum_{i=0}^{n-1}3^{n-1-i}2^{e_0+\cdots+e_{i-1}}.
$$

The direct closed sums at all rotations check the card's totals, primitivity,
band, changing half-height, minimum and source recurrences. Each numerator
$\rho_i$ is divisible by $M$. Write $R_i=\rho_i/M$, so that

$$
x_i=R_i/D,\qquad 2^{e_i}R_{i+1}=3R_i+D.
$$

Every $R_i$ is positive and prime to 6, and $\gcd(R_i,D)=1$.
The lifted differences $U_i=(2^{\ell_i}R_i-2^{r_i}R_{i+t})/D$
are nonzero integers with $1\le|U_i|\le1235$, and are antiperiodic.
With $\alpha_i=e_i+\ell_i-\ell_{i+1}$, both same-source closures
are checked directly:

$$
N(\ell)+N(r)=D S_0,\qquad N(r)-N(\ell)=M U_0,
\quad N(q)=\sum_{i<t}3^{t-1-i}2^{\sum_{j<i}\alpha_j+q_i}.
$$

Set $W_i=D S_i$, let $f_i$ be its full 2,3-part, and set $V_i=W_i/f_i$.
Thus $\bar S_i=V_i/D$ and every $V_i$ is prime to 6. Since
$W_i=2^{\ell_i+1}R_i-D U_i$, all S denominators are also exactly D.
Ordinary S is explicitly absent. The finite bounds needed below are

$$
D<\min R,\quad \max R<2^{507},\quad \max R<2^{21}\min R,
$$

$$
D<\min V,\quad \max V<2^{507},\quad \max V<2^{27}\min V.
$$

The lists of 612 physical representatives and 306 S representatives are
each distinct. Dividing individual S points by $f_i$ leaves the entire
smooth-weight family unchanged, up to a global smooth factor.

Let $\operatorname{core}_6(z)$ remove all factors 2 and 3 from $|z|$.
For either numerator list $T=R$ or $T=V$, clearing weight denominators gives
$H_6(T_i/D-\varepsilon2^b3^cT_j/D)=\operatorname{core}_6(Z)/D$.
Interchanging indices negates both exponents and preserves the norm.
It suffices to consider unweighted pairs, the two positive axes,
$T_i-\varepsilon2^b3^cT_j$ with $b,c>0$, and
$3^cT_i-\varepsilon2^bT_j$ with $b,c>0$.

If $T_i=T_j$, a nonzero expression is $T_i/D$ times a nonzero element
of $\mathbb Z[1/6]$. Its norm is at least $T_i/D>1$.
All other zero cases are excluded by the 2- and 3-valuations.

When both weight exponents are positive, the numerator is prime to 6.
A strict difference requires $2^b3^c<(\max T+D)/\min T$.
The rectangles $1\le b,c\le21$ for R and $1\le b,c\le27$ for V
are therefore sufficient. Positive sums with both exponents nonzero are
prime to 6 and exceed D. All these finite comparisons pass exactly.

## Pure-axis tails

Both signs are checked on the 2-axis through exponent 128 and the 3-axis
through exponent 64. Their minima are one. For unequal $T_i,T_j$, apply
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent Theorem 3, which supplies the p-adic valuation bound]],
to $(2,\varepsilon T_i/T_j)$ at $p=3$, or
$(3,\varepsilon T_i/T_j)$ at $p=2$. Field and residue degrees are one;
the source's g values are respectively 2 and 1. The arguments are p-adic
units and multiplicatively independent: their 2- and 3-valuations would
otherwise force $T_i=T_j$.

Choose $\log A_1=2$ and $\log A_2=512$. The input bounds imply all
height and local lower bounds. For positive exponent u the source has
$b'=u/512+1/2\le u$. Its prefactor times the two heights is less
than $72\cdot1024$ at $p=3$ and $243\cdot1024$ at $p=2$,
using $\log2>2/3$. Since $1<\log3<6/5$, the maximum term is
at most $\log u+12$. Thus

$$
v_p(T_i-\varepsilon q^uT_j)<300000(\log u+12)^2,
\qquad(q,p)=(2,3)\text{ or }(3,2).
$$

In these tails the spread bound gives
$|T_i-\varepsilon q^uT_j|/D>q^{u-1}$. A strict norm requires
$v_p>(u-1)/2$. This is incompatible with the displayed bound for
$u\ge10^{12}$: $\log(10^{12})<28$ and
$(10^{12}-1)/2>300000\cdot40^2$, and the ratio
$(u-1)/(\log u+12)^2$ increases there.

The residual intervals are excluded by exact discrete logarithms.
A 2-axis exponent $b\ge129$ requires $3^{80}$ to divide its numerator,
because $2^{128}>3^{79}$. Base 2 generates the units modulo $3^{80}$,
with order $2\cdot3^{79}$. Successive ternary digit lifting computes
each $L_i$ with $2^{L_i}=T_i\pmod{3^{80}}$. For both signs, no residue

$$
b\equiv L_i-L_j+\frac{1-\varepsilon}{2}3^{79}
\pmod{2\cdot3^{79}}
$$

has a representative in $[129,10^{12})$.
A 3-axis exponent $c\ge65$ requires $2^{96}$ to divide its numerator,
because $3^{64}>2^{95}$. Write each odd unit modulo $2^{96}$ uniquely
as $s_i3^{K_i}$, with $s_i\in\{-1,1\}$ and K modulo $2^{94}$.
For $s_i=\varepsilon s_j$, no residue $K_i-K_j$ has a representative
in $[65,10^{12})$. Both periods exceed the cutoff. Unique lifting digits
and final modular identities are checked; the group orders follow from
$v_3(2^{2\cdot3^s}-1)=s+1$ and $v_2(3^{2^s}-1)=s+2$ for $s\ge1$.

## Opposite-sign exponent tails

Suppose $0<|3^cT_i-2^bT_j|<D$, with $b,c>0$. Put
$\lambda=b\log2-c\log3-\log(T_i/T_j)$. The equality case is
impossible by the 2-valuation. Since $D<\min T$,

$$
|\lambda|<2\cdot3^{-c},\qquad b<2c+65.
$$

Apply [[../library/matveev_2000_linear_forms/_index|Matveev Corollary 2.3, display (2.6), for the real logarithm lower bound]],
with degree one, real logarithms of $(2,3,T_i/T_j)$, heights $(1,2,512)$,
coefficients $(b,-c,-1)$ and the allowed $B^*=\max(b,c,1)<2c+65$.
The source's $C_1(3)\le2^{38}$ gives

$$
\log|\lambda|>-10^{15}(1+\log(2c+65)).
$$

It follows that $c<10^{20}$. At that boundary the right logarithm is
less than 62, while $10^{20}-1>63\cdot10^{15}$; the difference
thereafter increases.

Let $\theta=\log_2 3$, $\mu_{ij}=\log_2(T_i/T_j)$ and take

$$
p=3864812267597295609689840565,\qquad
q=2438425051595107335801557824.
$$

Certified rational logarithm intervals establish for every unequal pair

$$
\eta_{ij}=\|q\mu_{ij}\|-10^{20}|q\theta-p|>0.
$$

For R they also establish $3^{70}\min\eta_{ij}>3q$, and for V,
$3^{71}\min\eta_{ij}>3q$. A strict cut would give
$|b-c\theta-\mu_{ij}|<3\cdot3^{-c}$; multiplying by q and using
$qb-cp\in\mathbb Z$ contradicts the respective inequality whenever
$c\ge70$ or $c\ge71$. Below these cutoffs, the sharper spread bound
gives $b<2c+22$ for R and $b<2c+28$ for V. Every remaining integer
weight is checked with exact nearest distances between sorted scaled lists.
There is no strict difference.

For the logarithm enclosure, use the first 128 terms of
$2\operatorname{atanh}(u/v)$ for $0\le u/v\le1/3$, rounding
each down at scale $10^{100}$. The tail is less than $10^{-100}$
because $3^{257}>3\cdot10^{100}$; total rounding and tail are below
$129\cdot10^{-100}$. Reducing n to $n/2^{\lfloor\log_2 n\rfloor}$
gives natural logarithm enclosures, then interval division gives base-2
logarithms. Outward rounding to scale $10^{80}$ preserves all bounds.
No floating-point comparison decides a sign or an exclusion.

## Boundary, repairs and ordinary scope

The exact identities $x_{37}-x_{343}=-6$ and
$\bar S_1-2\bar S_2=-3$ attain norm one. Thus neither same-type family
contains a nonzero strict cut. At the actual minimum root any valid
endpoint envelope, paired coefficient majorant or subdivision using only
these forms must also be at least one at the closed point.

Two positive forms outside that family do give strict cuts:

$$
z_1=\frac{2x_{156}+x_{144}+x_{455}}{2^3 3^9},\qquad
z_2=\frac{216x_{462}+x_{195}+x_{501}}{2^9 3^{12}}.
$$

Both are fully smooth-normalized, with $0<z_1<113/200$ and
$0<z_2<17/500$. Here $h_{195}=0$, $f_{195}=216$, so $z_2$ is
the normalization of $x_{462}+\bar S_{195}$.
[[research/g0_cycles/full_u_weighted_selection/cut_selection|The all-root coefficient construction supplies the exact interval used for these repairs]]:
at each root write $x_i=\lambda_i m+\beta_i$ and use the scalar
product bound, the word-weighted product bound, and every minimum inequality.
Prune only upper bounds below 3. Four roots survive, including root 458.
For $z_j=A_jm+B_j$, the checker establishes at every surviving root

$$
U_r|A_1|+|B_1|<283/500<1,\qquad
U_r|A_2|+|B_2|<17/500<1.
$$

These are full interval bounds, not merely evaluations at the closed point.
On an ordinary source the smooth-normalized forms would be nonzero
integers: the full removed valuations are computed from that same closed
source, whose conductor is prime to 6. Ordinary spacing would then
contradict the strict bounds. The present source is rational and supplies
neither ordinary S nor an ordinary target.

Native integer controls for $3x-1$ and $5x+1$ preserve the localization
norm lower bound, with primes 2 and 5 in the latter case. Their lack of a
primitive even-even antecedent is not sign or multiplier separation.
The positive three-point and mixed x/S suppliers, and the legal periodic
half-target construction from the ordinary conjunction, remain open.
