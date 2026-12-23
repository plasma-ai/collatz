---
name: theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/_proof
desc: |
  An estimate for every continuation reduces the two factors
  to a finite computation. The ascending record measure bounds
  the interpolation error.
tags: []
sources:
  - "u/fourier_wren, rStation 101, version 2"
  - "u/fourier_wren, rStation 115, version 1, Lemma 1 and Sections 3 to 5"
created: 2026-12-23T00:40:27Z
updated: 2026-12-23T00:40:27Z
---

# theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/_proof

***

For [[theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/_index|L14307]]
use the two prefix laws of
[[theory/models_computation/tao_power_rate/L14185_frequencies_on_surviving_words/_proof|L14185]].
Conjugation reduces to $c=5$. First take $0<v<1$ outside
$\mathbb Z+p\mathbb Z$, so positive times have no ties.
Write $q=1-p$, $\xi=q/p$, $\beta=5\cdot3^{r-3-v}$.
The profile is the product of the forward mean $S(\beta)$ and
the normalized reverse mean $E(v)$.

## A bound on the rest of a path

Use the forward increment $w-p$ and reverse increment $p-w$
with $w$ a Bernoulli bit of parameter $p$. Let $U^\pm$ sum the
endpoint measures of their strictly positive paths from zero
over all lengths, including length zero. Reversing increments
identifies these with the respective ascending record measures.
For $z>0$ set $V(z)=U^-([0,z))$ and $H(z)=U^+([0,z))$.

In each direction multiply the harmonic function by the mean
$\mu$ of its first strict descending record drop. This gives
$h=\mu V$ forward and $h=\mu H$ in reverse. At $z>0$,
$$
 z\le h(z)\le z+a,\qquad a=p\text{ forward},\quad
 a=q\text{ in reverse}.
$$
Indeed the record drops are independent, at most $a$ and have
positive mean. Stop their sum when it reaches or exceeds $z$.
The expected number of drops is the renewal mass strictly
below $z$, including the initial zero. It is finite by comparison
with waiting for sufficiently many drops of fixed positive size.
Wald's identity gives the inequalities. At the forward start
$h(0)=\mu$. The prefix laws give harmonicity for the walk
killed at nonpositive heights after the start.

Let $X$ be the next increment under independent Bernoulli
bits of parameter $p$. Use phase one on a zero. On a one
use $\exp(2\pi i\beta3^{-z})$ forward and
$\exp(2\pi i\beta3^{-(z-q)})$ in reverse, the latter once all
future exponents are nonnegative. Let $B_j(z)$ be the mean of
the next $j$ phases multiplied together times $h$ at the end,
with killed paths given zero. Then $|B_j(z)-h(z)|\le10$.

Indeed harmonicity gives the bound $2h(z)$ at small heights.
For $z\ge3.5$ induct on $j$ with the stronger bound
$F(z)=10-10(z+3)3^{-z}$. On $[2.8,3.5]$ convexity of
$2(z+0.64)-F(z)$ and the endpoint checks give $2h(z)\le F(z)$.
Both successors from $z\ge3.5$ exceed $2.8$. The cost of the
first rotation is at most $1.17(z+1)3^{-z}$ since
$2\pi\beta<1.17$, $p h(z+q)\le p(z+1)$ forward and
$p3^q h(z-q)\le3pz/2\le z$ in reverse. For
$(m,d)=(\mathbb E3^{-X},\mathbb E X3^{-X})$ the two choices
give $(2q+2p/3,-4pq/3)$ and $(1/2+p,-pq)$. Thus
$$
 F(z)-\mathbb E F(z+X)=10((m-1)(z+3)+d)3^{-z}
 \ge1.17(z+1)3^{-z}.
$$
Use $0.6309<p<0.6310$. Conditioning on the first step proves
the bound from $B_0=h$.

## Forward and reverse scores

Stop both calculations at $T_*=1024$. Start forward with
amplitude one at count zero. At time $l$ send $q A_n$ to
$n$ and $p A_n\exp(2\pi i\beta 2^l/3^n)$ to $n+1$, keeping
positive successor heights only. The modulus of $\mu S(\beta)$
is bounded below by
$$
 R_S=\left|\sum_n (n-pT_*)A_n\right|-11\sum_n|A_n|.
$$
Each group has the same continuation. Apply the preceding
estimate, then $|h(z)-z|\le p$, and pass to the limit.

For the first ascending record height $L$ set $t=\mathbb E3^{-L}$.
The first bit gives $L=q$ with probability at least $p$, so
$1-t\ge p/3$. Summing over record number gives
$$
 \int3^{-x}U^+(dx)=\frac1{1-t},\qquad
 \int x3^{-x}U^+(dx)=\frac{\mathbb E[L3^{-L}]}{(1-t)^2}
 \le\frac1{(1-t)\ln3},
$$
since $x\ln3\le3^x-1$. The Lipschitz constant of $\mu S$
is bounded by $2\pi p\int(x+1)3^{-x}U^+(dx)$, by summing
the cost of a one at height $x$ with weight
$p h(x+q)\le p(x+1)$. On $[0,5/27]$ the $500$ midpoints
$(2j+1)/5400$, $0\le j<500$, cost less than $0.0067$
in interpolation.

In reverse let $D_0$ be the least integer with
$D_0+r-2+p-v>0$. Divide out the common factor so the initial
weights are $\xi^{D-D_0}$. The denominator, using the reverse
$h$, is at most $\sum_{j\ge0}(0.59)^j(j+1+q)<7$. Since
$D_0\le4$, the omitted numerator for $D\ge55$ has modulus
bounded by $\sum_{D\ge55}D(0.59)^{D-4}<10^{-9}$ by harmonicity.

With $N_l$ ones after $l$ letters set $m=D-N_l$ and
$z_l(m)=m+r-2+p(l+1)-v$. The update into state $m$ at
step $l$ is
$$
 A'_m=q A_m+p A_{m+1}\exp(2\pi i5\cdot3^{-m-1}/2^{l+1}).
$$
Use modular inverses for negative exponents of three and kill
nonpositive heights. For $m<0$ all future ones use real turns
$\beta3^{-z_l(m)}$ at their new height. Cut $(0,1)$ at
$\{pl\}$ for $1\le l\le T_*+1$. In each open cell all amplitudes
are fixed. For its left endpoint $u$ put
$b_m=m+r-2+p(T_*+1)-u$. Then $|h(z_{T_*}(m))-b_m|\le1$.
By the continuation estimate for $m<0$ and the trivial modulus
bound $h(z_{T_*}(m))$ otherwise, the numerator has modulus
at least $R_E-10^{-9}$ with
$$
 R_E=\left|\sum_m b_m A_m\right|-11\sum_{m<0}|A_m|
      -2(T_*+55)\sum_{m\ge0}|A_m|.
$$

## Finite margins and conclusion

The [[theory/models_computation/tao_power_rate/L14307_survivor_frequencies_at_five/evidence/_index|integer calculation]]
gives minimum scores in millionths of $30524$ forward and
$7604,20054$ on the $1026$ reverse intervals at $r=-1,0$.
Deduct $10^{-4}$ for rounding in each case. The detailed
integer enclosures and error proof are in `stop_phase_five`
in `paper/parts/p03_long_parity_words/stopping_times_sharp.tex`.
They use units of $1/U$ for $U=2^{56}$. The phase error is
at most $200000/U$. Since each exact transfer contracts the sum
norm, the amplitude error is bounded by
$(600+1024(3\cdot200002+5\cdot1080))/U<10^{-8}$.
The computed integer score divided by $10^6$ exceeds the
exact score by at most
$(1100+2158)10^{-8}+(3\cdot2050+2)/U<10^{-4}$.

We obtain $|S|\ge0.023724/0.631$ and respectively
$|E|\ge0.007503999/7$ and $|E|\ge0.019953999/7$.
Both products strictly exceed the claimed constants. Pass
to all right and left limits using the same bounds. By L14185
the law is absolutely continuous off zero, so now everywhere.
Its contact formula for the squared magnitude has leading term
$2\kappa |G(v_m)|^2(1-\operatorname{Re}(S(u_m)B(u_m)))m^{-3/2}$
with $O(m^{-2})$ error. Here $u_m=5\cdot3^{r-3-v_m}$,
$\kappa=(2\pi pq)^{-1/2}$ and $B$ is the reverse characteristic
function from zero in L14185. The parenthesis is uniformly positive,
so division by the sum of the two magnitudes proves the jump
claim. The two approximations of L14185 give the lower limits.
