---
name: theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles
desc: |
  Two finite means of the real offset of an inverse word separate
  nonperiodic targets from sites of cycles wholly inside the box.
  The sum on odd returns has a limit comparable to the density
  entering extra cycles. A bounded subsequence of the shortcut
  sum detects finiteness of the extra cycles.
tags: []
sources: []
id: L14193
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2. For odd x
  let Sx be the odd part of 3x+1. For integer B>=3 put I=[3,B]
  on the integers, ell=ceil(log_2 B), L=100B ell, z=1-1/L and
  q=1-1/(100B). For y in I use all binary words of length t
  with ones at 0<=i_1<...<i_j<t satisfying A=2^t y mod 3^j,
  A=sum_(k=1)^j 2^(i_k) 3^(j-k). Put Z=A/(2^t y), w=3^j/(2^t y).
  Only the target has a size cutoff. Include all visits and
  the empty word with Z=0 and w=1/y. At odd y let nu_y
  give Z weight z^j w for the empty word and words beginning in
  one with j<=30L ell and t<=8j+24ell. Write G(y), R(y) for
  mass and normalized mean. At every y in I use all retained
  words with t<=2000B ell and give Z weight q^t w. Write
  B U_B(y), m_B(y) for mass and normalized mean.
  Off cycles both measures where defined have support in [0,9/29).
  For a cycle C other than {1,2} let P be its least shortcut
  period, C_o its odd sites, K=|C_o|, eta=P ln 2-K ln 3,
  r=exp(-eta), d_C its full basin density and r_C the least
  positive input in its basin. If C is contained in I then
  R(y)>3/8 and G(y)>1.9 on C_o, and m_B(y)>37/100 on C.
  For such C let V_B(C) sum 1/x over x in I reaching C without
  leaving I. Uniformly for large B, F=G(y)/L on C_o or U_B(y)
  on C satisfies 1+V_B(C)/(eta ln B) << F << d_C/eta. The
  upper bound also holds on the eligible sites in I of cycles
  crossing the boundary. On contained cycles the distribution
  function of nu_y/G(y) at odd sites is within O(r_C^(-1/50)+1/ell)
  of that of the uniform law on [0,1].
  For y in C_o and i=1,2 let m_i(y) be moment i of the weak
  limit of the sum of unit atoms at D=1-Z for first visits to y
  from all positive starts through X, divided by X as X tends
  to infinity. Here there is no time cutoff.
  With kappa=ln(4/3)/2 and a_+=max(a,0), put
  W_B=sum_(odd y in I) G(y)(R(y)-1/3)_+/(Ly) and
  E_B=sum_(y in I, y=5 mod 6) U_B(y)(m_B(y)-1/3)_+.
  As B tends to infinity W_B tends to the absolutely convergent
  kappa sum_(extra C) sum_(y in C_o)
  (2m_1(y)/(3(1-r))-m_2(y)/(1-r^2))/y, comparable to the density
  sum_(extra C) d_C of entering any extra cycle. For large B
  W_B >> sum_(C contained in I) V_B(C)/ln B and
  E_B >> sum_(C contained in I) K(1+V_B(C)/(eta ln B)).
  E_B has a bounded subsequence iff there are finitely many
  extra cycles. Separately, for each integer d>=1 there are
  positive c=1 mod 6^d and y=5 mod 6 with y/c arbitrarily large
  for which the shortcut mean with A replaced throughout by cA
  has liminf above 47/100 as B tends to infinity at fixed c,y.
  This test includes retained words with negative source. For
  every positive c=1 mod 6^d the odd branch (3x+c)/2 preserves
  the first d bits at every start. Congruence tests agree for
  j<=d and lists of words through any length N are permuted
  over all residues mod 3^N.
  [map: positive shortcut T and odd return S, comparison with T_c]
status: proved
tier: 0
depends_on: [L3, L13778, L13889, L14132, L14147, L14150, L14158, L14169]
created: 2026-12-22T22:25:08Z
updated: 2026-12-22T22:30:36Z
---

# theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_proof|_proof]]: Recover the source from the ternary congruence, sum the laps
after a first visit and bound the discarded tails. Count strict
arrivals to compare the mass with the trapped starts. The two
moments of the first visit give the limit on odd returns.

[[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/evidence/_index|evidence/]]: Check both inverse codes on 3776 word and target pairs, including
493 pairs with both endpoints odd. Check the tail and mean bounds
and 41 distinct examples with a different odd step.

***

**At a nonperiodic target each offset is below $9/29$.
On a cycle contained in the box, the mean exceeds $3/8$ on
odd returns and $37/100$ on shortcuts.**

## Statement

Take $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers.
For odd $x$ let $Sx$ be the odd part of $3x+1$. Write $J_t(x)$
for the number of odd $T^i x$ with $0\le i<t$. For each integer
$B\ge3$ put
$$
 I=[3,B]\cap\mathbb Z,\qquad \ell=\lceil\log_2 B\rceil,\qquad
 L=100B\ell,\qquad z=1-1/L,\qquad q=1-1/(100B).
$$

For $y\in I$ read a binary word in forward order with its ones
at $0\le i_1<\cdots<i_j<t$, where $t$ is the word length. Put
$$
 A=\sum_{k=1}^j 2^{i_k}3^{j-k},\qquad
 Z=\frac A{2^t y},\qquad w=\frac{3^j}{2^t y}.
$$
Retain the word exactly when $A\equiv2^t y\pmod{3^j}$.
Use the same word for this congruence and the real offset $Z$.
It gives one positive source $x$ with $T^t x=y$ and $J_t(x)=j$.
Only the target has a size cutoff. Count repeated visits.
The empty word gives weight $1/y$ at zero in each applicable sum.

**Odd returns.** At odd $y\in I$ use the empty word and the
retained words starting with one. Require $j\le30L\ell$ and
$t\le8j+24\ell$. These are paths from odd $x$ with $S^j x=y$.
Set
$$
 \nu_y=\sum z^j w\,\delta_Z,\qquad
 G(y)=\int d\nu_y,\qquad R(y)=\frac1{G(y)}\int u\,d\nu_y(u).
$$

**Shortcuts.** At every $y\in I$ use all retained words with
$t\le2000B\ell$. Set
$$
 \xi_y=\sum q^t w\,\delta_Z,\qquad
 B U_B(y)=\int d\xi_y,\qquad m_B(y)=\frac1{B U_B(y)}\int u\,d\xi_y(u).
$$

If $y$ is nonperiodic, the support of either measure where
defined lies in $[0,9/29)$. An extra cycle is a positive
$T$-cycle other than $\{1,2\}$. For every cycle $C\subset I$,
with odd sites $C_o$, we have
$$
 R(y)>3/8,\qquad G(y)>1.9\quad(y\in C_o),\qquad
 m_B(y)>37/100\quad(y\in C).
$$

**Uniform mass estimates.** For each extra cycle let $P$ be
its least shortcut period, $K=|C_o|$ its odd period and
$$
 \eta=P\ln2-K\ln3,\qquad r=e^{-\eta}.
$$
Let $d_C$ be the natural density of all positive starts reaching
$C$ and $r_C$ the least start in this full basin. For $C\subset I$
write $V_B(C)$ for the sum of $1/x$ over $x\in I$ reaching $C$
without leaving $I$, including the sites of $C$ itself.

Uniformly for large $B$ and $C\subset I$, take $F=G(y)/L$ at
any $y\in C_o$ or $F=U_B(y)$ at any $y\in C$. Then
$$
       1+\frac{V_B(C)}{\eta\ln B}\ll F\ll\frac{d_C}{\eta}.         \tag{1}
$$
The upper bound also holds at the eligible sites in $I$ of
cycles crossing the boundary. For $C\subset I$ and $y\in C_o$,
$$
 \sup_{0\le u\le1}\left|\frac{\nu_y([0,u])}{G(y)}-u\right|
                   \ll r_C^{-1/50}+\frac1\ell .
$$
The implied constants are absolute.

**Summed tests.** At $y\in C_o$ let $\mu_y$ be the weak limit
as $X\to\infty$ of
$$
 \frac1X\sum_{\substack{1\le x\le X\\ t_y(x)<\infty}}
       \delta_{D_x^{(y)}},\qquad
 D_x^{(y)}=\frac{x3^{J_t(x)}}{2^t y},\qquad
 t=t_y(x)=\min\{i\ge0:T^i x=y\},
$$
where $\min\varnothing=\infty$. Here all positive starts count
and only the first visit contributes. Put $m_i(y)=\int u^i\,d\mu_y(u)$
for $i=1,2$ and $\kappa=\ln(4/3)/2$. With $a_+=\max(a,0)$ set
$$
 \begin{aligned}
 W_B&=\frac1L\sum_{\substack{y\in I\\y\ \mathrm{odd}}}
         \frac{G(y)}y(R(y)-1/3)_+,\\
 E_B&=\sum_{\substack{y\in I\\y\equiv5\bmod6}}
         U_B(y)(m_B(y)-1/3)_+ .
 \end{aligned}
$$
The odd sum has the absolutely convergent limit
$$
 \lim_{B\to\infty}W_B
   =\kappa\sum_{C\ \mathrm{extra}}\sum_{y\in C_o}\frac1y
      \left(\frac{2m_1(y)}{3(1-r)}-\frac{m_2(y)}{1-r^2}\right)
   \asymp\sum_{C\ \mathrm{extra}}d_C.                             \tag{5}
$$
The rightmost sum is the density of entering any extra cycle.
For large $B$,
$$
 W_B\gg\sum_{C\subset I}\frac{V_B(C)}{\ln B},\qquad
 E_B\gg\sum_{C\subset I}K\left(1+\frac{V_B(C)}{\eta\ln B}\right).
$$
Here the sums run over cycles wholly in $I$. The sequence $E_B$
has a bounded subsequence exactly when there are only finitely
many extra cycles.

**A different odd step.** Fix an integer $d\ge1$. For positive
$c\equiv1\pmod{6^d}$ take $(3x+c)/2$ at odd $x$ and keep even
halving. The first $d$ departure bits at each start agree with
those for $T$. Replacing $A$ by $cA$ throughout the shortcut
test preserves each congruence with $j\le d$. For any integer
$N\ge0$ this permutes the lists of retained words of length
at most $N$ over all residues modulo $3^N$. There are such $c$
and $y\equiv5\pmod6$ with $y/c$ arbitrarily large for which
the modified mean at fixed $c,y$ has lower limit above $47/100$
as $B\to\infty$. The modified test keeps every word passing
the congruence, even if its inverse source is negative.

## What it says

Every visit after the first appends whole laps. The two tests
use the same correction $D=1-Z$ and weight $D/x$ before discount.
The discounts retain enough laps on any cycle in the box to
separate its mean from every nonperiodic mean. The upper bound
in (1) allows summation over cycles even when only some of
their sites have entered the box.

## What it does not give

The finite mean gaps require the whole cycle in $I$. The odd
distribution estimate uses the smallest input in the entire
basin, which can be smaller than the least cycle site.
A permutation of ternary residues need not preserve the real
offsets at the chosen integer targets. Neither test supplies
an upper bound excluding extra cycles. Escape remains open.

## Comparison

At a single depth the undiscounted mass is $K_t(y)/y$ on the
shortcut clock by the recursion in
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (2)]]
and $\Pi_j(y)/y$ without the gap cutoff in the
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|periodic weights of L14170]].
L13846 couples the real and ternary offsets at the least odd
representative. L14037 sums $(1-D)/x$ and L14040 studies
endpoint maxima. L14183 treats reciprocal first entries.
L14167 studies inverse optima and L14177 gives exponential
rates for weighted levels. Here each mean uses both $D/x$
and $D^2/x$ at a prescribed integer target, counting all laps.
L14021 and L14050 recover
the density entering extra cycles by first crossings and
terminal measures. L14053 also separates crossing rates.
L13791 tests finiteness by a limiting profile of gap counts.

## Standing

Proved at tier 0 on the inputs below, recorded by Plasma AI.
The two tests come from working arguments on inverse words.
A separate Astra reading checked the joint argument, including
the two truncations, multiplicity of strict arrivals, passage
to the sum over cycles and finite examples. This reading was
independent of the original derivation and the writing of this
card. The proof here derives the two gaps, mass estimates,
distribution bound, summed tests and altered example from the
stated inputs. Those results are used at their recorded tier 0
without rederiving their proofs. No formal proof or independent
verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction on first visits and one least lap.
The positive cycle product identity of
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (i) and (ii)]]
relates the lap to $\eta$.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
bounds the density of each unit visitor's predecessors from below.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
supplies strict arrivals uniformly in the unit target.
The elementary bound in
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
controls the reciprocal tails for the odd distribution estimate.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives $\mu_y$ of mass $d_C$.
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
gives the first two moment limits as odd depth grows at fixed $y$.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
identifies the density of the union of the extra basins.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/_proof|proof]]
check the odd gap order, the lap discount on each clock, the
multiplicity bound at the last strict arrival and the domination
of partially observed cycles in (5). From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14193_two_inverse_tests_for_extra_cycles/evidence/_index|finite checks]]
cover the coding, rational inequalities and altered examples.
No extra cycle of $T$ is known on which to test the cycle bounds.

## Roadmap

Either $\liminf_{B\to\infty}W_B=0$ or a simultaneous bound
$m_B(y)\le1/3$ for all $y\in I$ with $y\equiv5\pmod6$ along
an unbounded sequence of $B$ would exclude every extra cycle.
Both upper estimates remain open.
