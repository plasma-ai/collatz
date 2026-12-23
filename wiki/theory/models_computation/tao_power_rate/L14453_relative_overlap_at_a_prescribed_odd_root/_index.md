---
name: theory/models_computation/tao_power_rate/L14453_relative_overlap_at_a_prescribed_odd_root
desc: |
  The total overlap with other odd roots and rotations in a
  band is negligible relative to one root's diagonal mass.
  The root may grow. This isolates a first visit at any date
  but does not force a visit.
tags: []
sources: []
id: L14453
statement: |
  Use binary logs. For positive odd rationals of odd denominator
  put S(v)=(3v+1)/2^g with g=v_2(3v+1), and let G_b(v) sum g
  for b returns.
  Take w=2f for the density of L13786. From positive odd y
  sample successive inverse steps v to u=(2^g v-1)/3>0
  with probabilities w(u)/(3w(v)), g>=1 integral. Write
  D_(y,d)=2^(-H_d) 3^d u_d mod 3^d for state u_d after d
  steps of total H_d. Put P_(y,d)(t)=3^d w(y) Pr(D_(y,d)=t),
  C_zy(e)=mean_t P_(z,d)(2^e t) P_(y,d)(t) over all residues,
  and K=sqrt(32/pi). For U>=1,W>=0 with log U+W=o(sqrt d),
  uniformly over positive odd y<=U divisible by three,
  the sum over positive odd z and integers e with |e-log(z/y)|<=W
  of |C_zy(e)/(w(y) sqrt d)-K[z=y,e=0]| tends to zero.
  The columns P_(y,d)(2^k t)/sqrt(K w(y) sqrt d) on these y
  and integers k with |k-log y|<=W/2 have Gram error o(1) in operator
  norm against uniform probability. For x=1 or 5, b>=0, h
  integral, put F(b,h)=3^(b+d) Pr(D_(x,b+d)=3^b 2^(-h)
  D_(y,d) mod 3^(b+d)) using independent samples. Let A(b,h)
  equal F(b,h) minus F(b-1,h-2) if x=1 and b>=1, and F(b,h)
  otherwise. With theta=log 3, tau the first b>=0 with
  S^b y=x or infinity, the sum over all b and integers h with
  |h-theta b-log(y/x)|<=W of |w(x) A(b,h)/sqrt d
  -K[b=tau,h=G_b(y)]| tends uniformly to zero. Summing at
  h=ceil(theta b+log(y/x)) over b alone gives the same
  conclusion with indicator [b=tau]. [map: odd return S]
status: proved
tier: 0
depends_on: [L13744, L13786, L13804, L13889, L14424]
created: 2026-12-23T02:48:08Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14453_relative_overlap_at_a_prescribed_odd_root

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14453_relative_overlap_at_a_prescribed_odd_root/_proof|_proof]]: Transfer short clock comparisons to one root after stopping
the inverse process in a bounded interval. Control every
competing shift together, then identify the atom of the
stopped difference with exact agreement of both records.

***

**One prescribed odd root separates from all competing
roots even when its weight is smaller than every inverse
power of the depth.**

## Statement

Use binary logarithms and $\theta=\log 3$. On positive odd
rationals of odd denominator let
$$
 g(v)=v_2(3v+1),\qquad S(v)=(3v+1)2^{-g(v)},\qquad
 G_b(v)=\sum_{i=0}^{b-1}g(S^iv).
$$
Thus $G_b$ counts shortcut steps through $b$ odd returns.
For a residue $r\bmod 3^n$ put $c_n(r)=q/3^n$ where $q$ is
its unique odd lift in $(0,2\cdot3^n)$. Negative powers of two
in a residue ring always use the modular inverse.

### Relative error for one root

Write $w=2f$ for the real offset density $f$ of L13786.
From a positive odd integer $y$ follow inverse steps from $v$
to $u=(2^g v-1)/3>0$ with probabilities $w(u)/(3w(v))$ for
each admissible integer $g\ge1$. Let $u_d$ be the state and
$H_d$ the sum of the chosen gaps after $d$ steps. Put
$$
 \begin{aligned}
 D_{y,d}&=2^{-H_d}3^d u_d\bmod 3^d,\\
 P_{y,d}(t)&=3^d w(y)\Pr(D_{y,d}=t),\\
 C_{zy}(e)&=3^{-d}\sum_{t\bmod 3^d}P_{z,d}(2^e t)P_{y,d}(t),
 \qquad K=\sqrt{32/\pi}.
 \end{aligned}
$$
Use all residues, including zero. Count different integer
exponents separately even if they induce the same permutation.

Let $U=U_d\ge1$ and $W=W_d\ge0$ satisfy $\log U+W=o(\sqrt d)$.
Uniformly in odd multiples of three $1\le y\le U$,
$$
 \sum_{\substack{z>0\ {\rm odd},\ e\in\mathbb Z\\
                  |e-\log(z/y)|\le W}}
 \left|\frac{C_{zy}(e)}{w(y)\sqrt d}-K[z=y,\ e=0]\right|
                  =o(1).                                      \tag{1}
$$
There is no upper bound on $z$. For these $y$ and integers
$|k-\log y|\le W/2$, put
$$
 V_{y,k}(t)=P_{y,d}(2^kt)/\sqrt{K w(y)\sqrt d}.
$$
With the norm for uniform probability on the same grid,
uniformly over complex arrays,
$$
 \left\|\sum_{y,k}a_{y,k}V_{y,k}\right\|_2^2
          =(1+o(1))\sum_{y,k}|a_{y,k}|^2 .                     \tag{2}
$$

### First visits at all dates

For $x=1$ or $5$, $b\ge0$ and $h\in\mathbb Z$ use independent
samples to form
$$
 \begin{aligned}
 F(b,h)&=3^{b+d}\Pr(D_{x,b+d}\equiv3^b2^{-h}D_{y,d}
                                        \pmod{3^{b+d}}),\\
 A(b,h)&=
 \begin{cases}
 F(b,h)-F(b-1,h-2)& x=1,\ b\ge1,\\
 F(b,h)&\text{otherwise}.
 \end{cases}
 \end{aligned}
$$
The subtraction uses the preceding cell's own normalization.
Let $\tau=\inf\{b\ge0:S^b y=x\}$, with $\inf\varnothing=\infty$.
Under the same assumptions and with the same uniformity,
$$
 \sum_{\substack{b\ge0,\ h\in\mathbb Z\\
             |h-\theta b-\log(y/x)|\le W}}
 \left|\frac{w(x)A(b,h)}{\sqrt d}
             -K[b=\tau,\ h=G_b(y)]\right|=o(1).                \tag{3}
$$
One clock per date suffices. For $h_b=\lceil\theta b+\log(y/x)\rceil$,
$$
 \sum_{b\ge0}\left|\frac{w(x)A(b,h_b)}{\sqrt d}
                         -K[b=\tau]\right|=o(1).               \tag{4}
$$

## What it says

The only term of leading order in (3) comes from the actual
first visit, if its clock lies in the band. In (4) a hit
always contributes. No bound on the first date is needed.
The weight $w(y)\asymp y^{-2}$ makes the normalization in (1)
important. At $y\asymp 2^{d^{1/4}}$ a whole row could be lost
at negligible absolute cost.

## What it does not give

The estimates give no lower bound forcing an arrival at
one. The same comparison at five allows real misses.
For instance $S(21)=1$ and $S(1)=1$.

## What was on file and what is new

L13786 gives the real density and uniform absolute convergence
for a fixed smooth starting law. L13810 relates a signed
grid average to truncated entry times. L13804 controls the
merger of a whole family of affine starts on fair bits.
Here a transfer estimate for varying functions controls the
error relative to one growing root before any first-visit
restriction. This permits summation over every competing root
and every integer shift in the band.

## Standing

Proved, tier 0. The [proof](_proof.md) derives the transfer,
the uniform sum and its applications using the conditional
clock limit in Section 4 of the proof of L14424.
The argument comes from working notes on ternary overlaps.
Two Astra readers examined the transfer and first visits
independently of this writeup.
Independence from the writers of the notes is unspecified.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
supplies the density, the fixed-law approximation and the
Fourier bound in its proof, Section 2.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
bounds failure for a pair with bounded translation and count shift.
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]]
gives the estimates on distinct affine functions in Section 2
of its proof.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the product correction before a first visit.
[[theory/models_computation/tao_power_rate/L14424_agreement_at_two_ternary_depths/_index|L14424]]
gives the joint limit of two clocks on the uniform grid
conditional on the retained trits, in Section 4 of its proof.
All five are used at tier 0.

## How to verify

Check the pointwise transfer at a small state reached before
half the inverse steps. At the next cut check the order of
summation and absolute value. In the passage between cuts
weight each possible merger failure by its incoming probability.
Check the delay $-j$ and the conditioning residue in Section 6.
Finally check the sign of the clock shift in (3) and the
subtraction of the lap at one.

## Roadmap

At $x=1$ a positive lower limit of
$\sum_{b\ge0}w(1)A(b,h_b)/\sqrt d$ for each fixed $y$
would force a visit by (4). Such a bound remains open.
