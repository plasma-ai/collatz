---
name: theory/models_computation/tao_power_rate/L14322_squared_cost_of_progression_currents
desc: |
  Long progressions with common bounds on binary and ternary
  precision cannot save a fixed fraction of the squared cost
  of sending no current. Any current saving a fixed fraction
  must separate certain pairs of residue classes. Routing
  strict arrivals to two achieves such a saving using L13814.
tags: []
sources: []
id: L14322
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2. At integer
  B>=3 let h>=0 vanish outside [3,B], Kh(y)=sum_(Tx=y) h(x),
  E_B(h)=sum_(y>2) y ([y<=B]/y+Kh(y)-h(y))_+^2, including exits.
  Put N=ln B, n=log_2 N, alpha=log_3 2, H=H_2(alpha) in bits,
  C=1/(1-H). Fix A>0 and 0<epsilon<C. Uniformly over common
  integer caps b,t>=0 with b+t/alpha<=(C-epsilon)n, as B grows
  the infimum of E_B(h) is (1+o(1))N over all finite sums of
  entries g(x)[x in I][x=a mod m]. Here I is an integer interval
  in [3,B] with at least m' N^20 sites, a is integral, m>=1
  is an integer with v_2(m)<=b, v_3(m)<=t and m' is the part
  of m coprime to six. Require g>=0 with supremum plus total
  variation at most A times its mean on all of I.
  Set d=floor(Cn-n^(9/10)), k=b+ceil(epsilon n/3),
  D=2^k 3^floor(alpha(d-k)). Use all binary words w of length d
  with floor(alpha d)+2 ones and count within d^(2/3) of alpha i
  on each circular interval of length i<=d. Let xi_w be the
  rational fixed point of its shortcut branches in order,
  P_w=2D/3^(first bit), F_w(P)=(P/D) sum_(x=xi_w mod P) h(x).
  The classes modulo D and P_w together have reciprocal mass
  at most N^o(1) in [3,B], counting multiplicities. For any h
  as above without the table restriction, limsup E_B(h)/N < 1 implies
  sum_w (F_w(D)-(1+1/(2d))F_w(P_w))_+ >= N^(1-o(1)).
  Using L13814 (2), sending 1/x to two from each odd strict
  arrival x>1 at one through B^(1/130) gives the same imbalance
  and cost (1-b_1/130)N+O(1), with b_1>0 as in that estimate.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814]
created: 2026-12-23T00:38:26Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14322_squared_cost_of_progression_currents

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14322_squared_cost_of_progression_currents/_proof|_proof]]: Mark residues of rational periodic points using past ternary
and future binary digits. Most starting mass reaches a mark
or exits before absorption. Weight the rotations to compare
the two progressions in each step of a dual test.

***

**As the cutoff grows, the progression tables below cannot
save a fixed fraction of the cost of sending nothing, even
with no bound on the number of entries.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers.
At an integer cutoff $B\ge3$ send current $h(x)\ge0$ along
$x\to Tx$ from each $3\le x\le B$. Extend $h$ by zero elsewhere.
Use brackets for indicators and $z_+=\max(z,0)$. Define
$$
 Kh(y)=\sum_{Tx=y}h(x),\qquad
 E_B(h)=\sum_{y>2}y\left(\frac{[y\le B]}y+Kh(y)-h(y)\right)_+^2 .
$$
The sum charges sites above $B$ and absorbs arrivals at $2$.
Put
$$
 N=\ln B,\quad n=\log_2 N,\quad \alpha=\log_3 2,\quad
 H=-\alpha\log_2\alpha-(1-\alpha)\log_2(1-\alpha),\quad
 C=\frac1{1-H}.
$$

Fix $A>0$ and $0<\epsilon<C$. Choose common nonnegative integer
caps $b,t$ with $b+t/\alpha\le(C-\epsilon)n$. A table is any
finite sum of entries
$$
 g(x)[x\in I][x\equiv a\bmod m],\qquad
 v_2(m)\le b,\quad v_3(m)\le t,\quad |I|\ge m'N^{20},
$$
where $I\subseteq[3,B]$ is an interval of integers, $a$ is any
integer, $m$ is a positive integer and $m'$ is its largest
divisor coprime to six.
On all of $I$, before restricting to the residue class, require
$g\ge0$ and
$$
 \sup_I g+\sum_{x,x+1\in I}|g(x+1)-g(x)|
                  \le\frac A{|I|}\sum_{x\in I}g(x).
$$
Then uniformly over the caps as $B\to\infty$,
$$
                 \inf_{h\text{ a table}} E_B(h)
                       =(1+o(1))N .                              \tag{1}
$$

There is a necessary condition for small cost even without the
table restriction. For large $B$ take
$$
 d=\lfloor Cn-n^{9/10}\rfloor,\quad
 k=b+\lceil\epsilon n/3\rceil,\quad q=d-k,\quad
 e=\lfloor\alpha q\rfloor,\quad D=2^k3^e .
$$
Let $\mathcal W$ consist of binary words of length $d$ with
$J=\lfloor\alpha d\rfloor+2$ ones. Require also that every
circular interval of length $1\le i\le d$ have count of ones
within $d^{2/3}$ of $\alpha i$. Write $\xi_w$ for the fixed
point of the affine composition read from left to right,
using $z/2$ on zero and $(3z+1)/2$ on one. Its denominator
is coprime to six. For first bit $w_0$ put
$$
 P_w=\frac{2D}{3^{w_0}},\qquad
 F_w(P)=\frac P D\sum_{\substack{3\le x\le B\\x\equiv\xi_w\bmod P}}h(x)
                    \qquad(P=D,P_w).
$$
The sum of $1/x$ over all these classes in $[3,B]$, counting
once for each word and each modulus, is at most $N^{o(1)}$.
For any sequence of nonnegative currents with
$\limsup_{B\to\infty} E_B(h)/N<1$,
$$
 \sum_{w\in\mathcal W}
    \left(F_w(D)-\left(1+\frac1{2d}\right)F_w(P_w)\right)_+
                  \ge N^{1-o(1)} .                              \tag{2}
$$

For comparison let $h_*$ route $1/x$ to $2$ from each odd
$1<x\le B^{1/130}$ admitting an $r$ with $T^r x=1$ and
$T^i x>2^{(r-i)/128}$ for $0\le i<r$. Add these currents
on shared edges. Using the strict arrival estimate of L13814,
this current satisfies (2) and
$$
 E_B(h_*)=E_B(0)-\frac{b_1}{130}N+O(1),\qquad b_1>0,              \tag{3}
$$
where $b_1$ is the coefficient in that estimate for target one.

## What it says

The zero current costs $\sum_{3\le x\le B}1/x=N+O(1)$.
The progressions may overlap and their moduli, coefficients
and intervals may vary with $B$. An interval may prescribe
leading binary digits as long as it meets the length bound.
On an interval within one octave, $g(x)=x^p$ for fixed real
$p$ satisfies the variation condition with $A=2^{1+|p|}$
by monotonicity and the ratio of its extremes.

Each entry averages too evenly across the paired residue classes
in (2). The example in (3) separates the classes using only paths
known to reach the ordinary cycle.

## What it does not give

The precision caps must hold simultaneously across the table.
The proof does not establish that $C$ is optimal or bound the
saving for signed sums of entries. It supplies no unrestricted
construction of cost $o(N)$ and excludes neither an escape
nor an additional cycle.

## Comparison

[[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]]
uses individual negative cycles to obstruct a stopping rule.
[[theory/spine_potential/L112_germ_channel_lockin/_index|L112]]
controls the time a positive input follows a negative periodic
point in the odd map. Here a growing family of rational periodic
points gives a single test against the entire table.

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
bounds reciprocal masses at exits and cycles by a signed
difference at a common date.
[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_index|L14187]]
counts components by reciprocal mass at a cutoff. Formula (1)
bounds the cost of currents prescribed at the individual
sites, allowing positive residuals everywhere.

## Standing

Proved, tier 0, recorded by Plasma AI. The argument comes from
working notes on finite currents. Two Astra readers independent
of the original writer and the card's author checked the source
argument, one by derivation and one by trying to refute it.
The author of this card derived the covering estimate, the
multiplicity and norm bounds, the comparison on progressions
and the routing example. The readings concern the working text
and confer no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
at tier 0 supplies the positive logarithmic mass in (3).
Its proof is taken as given. The table bound and the necessary
condition for a fixed fractional saving use only elementary
estimates.

## How to verify

In the [proof](_proof.md) check the order of the two blocks
at a marked site, then bound the multiplicity below one period.
Check the two possible moduli $P_w$ when averaging an entry.
Retain the exit terms in the pairing and stop the example
one step before its arrival at one. No computation is needed.

## Roadmap

A construction of cost $o(N)$ would have to maintain (2)
while reducing the positive residuals across the whole box
and at its exits. The strict arrivals in (3) give only a fixed
saving.
