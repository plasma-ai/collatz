---
name: theory/g1_tower/L3195_h1_subpolynomial_carry/_proof
desc: Grouping complete pd gaps and summing over distinct integer odd parts gives a subpolynomial carry ceiling under H1.
tags: []
sources: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:10:00Z
---

# theory/g1_tower/L3195_h1_subpolynomial_carry/_proof

***

Write $c_i$ for consecutive sufficiently late pd anchors,
$d_i=v_2(y_{c_i})$, $e_i=c_i+d_i$, and $G_i=c_{i+1}-e_i$.
The recurrence and clearance results of
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] and
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453]] give

$$
Q_i=3d_{i+1}-2G_i>0,\qquad G_i<\tfrac32d_{i+1},\qquad d_i\longrightarrow\infty.
$$

Every intervening shallow run belongs to this complete gap. The proof
does not assume that all odd-run entry depths tend to infinity.

## Discount for a complete gap

The gap acts in $y$ coordinates as
$y_{c_{i+1}}=A_i y_{e_i}+B_i$, with
$A_i=3^{o_i}/2^{G_i}$, where $o_i$ counts its odd steps, and $B_i>0$.
The first step is even, so the offset starts at $1/2$. Thereafter an
odd step sends $B$ to $3B/2$, and an even step sends it to $(B+1)/2$.
For $B\ge1/2$, the former is at least the latter; this lower bound on
$B$ persists. Hence

$$
B_i\le\frac13(3/2)^{G_i}.
$$

Put $d=d_{i+1}$ and $h=\lfloor d/10\rfloor$. The exact inequality
$3^{15}<2^{24}$ implies $(3/2)^{3d/2}<2^{9d/10}$. Thus

$$
0<\frac{B_i}{2^d}<\frac13\,2^{-h}.
$$

The actual integer entry has $y_{c_{i+1}}=2^d m_{i+1}$, where $m_{i+1}$
is a positive odd integer. The preceding deep odd run changes no
normalized carry, so

$$
\frac{\Omega_{c_{i+1}}}{\Omega_{c_i}}
 =\frac{y_{c_{i+1}}}{y_{c_{i+1}}-B_i}
 =1+\frac{B_i}{y_{c_{i+1}}-B_i}.
$$

Since $B_i/y_{c_{i+1}}<2^{-h}/(3m_{i+1})\le1/3$,

$$
\log\frac{\Omega_{c_{i+1}}}{\Omega_{c_i}}
 \le\frac{B_i}{y_{c_{i+1}}-B_i}
 \le\frac{2^{-\lfloor d_{i+1}/10\rfloor}}{2m_{i+1}}. \tag{1}
$$

The logarithm here is natural.

## Distinct odd parts at each depth

A divergent deterministic integer orbit has no repeated state. For a
fixed depth $d$, different selected endpoints therefore have distinct
positive odd parts $m$, since $y=2^d m$. Among at most $R$ endpoints,
their reciprocal sum is at most the harmonic number
$H_R\le1+\log R$. This is exactly where arbitrary positive reals,
two-adic points and repeated cycle endpoints are excluded.

Fix an integer $h_0\ge0$. H1 allows a fixed pd anchor $c_I$ beyond
which all selected endpoint depths are at least $10h_0$ and every gap
has positive clearance. Sum (1) through $R\ge1$ transitions, grouped
by depth. The depth weights have the exact sum

$$
\frac12\sum_{d\ge10h_0}2^{-\lfloor d/10\rfloor}=10\,2^{-h_0}.
$$

It follows that

$$
\frac{\Omega_{c_{I+R}}}{\Omega_{c_I}}
 \le\exp(10\,2^{-h_0})R^{10\,2^{-h_0}}. \tag{2}
$$

No rate of H1, density of deep entries or bound on the intervening
shallow bursts has been used.

At even times $\Omega$ is multiplied by $1+1/y_t$ and at odd times it
is unchanged. It is therefore nondecreasing. The first pd anchor at
or after $t_n$ is at most the $(n+2)$-th pd anchor, because all previous
pd anchors are distinct odd times. Apply (2) there and choose $h_0$
with $10\,2^{-h_0}<\epsilon$. The finite initial segment is absorbed
into $C_{M,\epsilon}$, proving the first assertion.

## Full-content width and gain

For the complete original-prefix kernel, let
$B_P=[Pf]_{\le n}$ and $D_n(P)=\sum_i|p_i|2^i3^{n-i}$.
[[theory/g1_tower/L3181_weighted_carry_ceiling/_index|L3181's exact positive-carry identity]] gives

$$
|3^n(YP(2/3)+B_P(2/3))|\le Y\Omega_{t_n}D_n(P).
$$

This inequality is independent of the cutoff $N$. Take the supremum
over the kernel unit ball for the width. For a primitive image use
[[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184's full-gcd quotient identity]];
dividing a cleared lift by its full image content leaves
$|\ell_Y(z)|\le Y\Omega_{t_n}h_{n,N}(z)$.
The nonzero integer evaluation satisfies $2^{v_2\ell_Y(z)}\le|\ell_Y(z)|$,
which proves the gain bound. Roots are not divided into nonzero values.

## Scope and controls

The constants may depend on the original integer and its H1 cutoffs.
The width has a subpolynomial upper bound; no matching lower bound is
asserted. The theorem supplies no cofinal nonzero primitive direction
of useful size and does not prove L527.

The strict discount uses $(3/2)^{3/2}<2$, or $27<32$. In the five-map
coordinate $y=3x+1$, a gap has the envelope
$B\le(3/5)(5/2)^G$ instead. Since $(5/2)^{3/2}>2$, the depth weights
do not decay and cannot be summed as above. For the minus map the
coordinate $y=x-1$ has a negative even offset; dropping that sign
would change the argument. The control cycles have bounded depths
and repeated endpoints, so the harmonic and H1 hypotheses also fail.
The seed-seven affine root $9(M-7)/4096$ remains an actual zero.
