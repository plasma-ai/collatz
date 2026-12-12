---
name: theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities
desc: |
  Sampling the ternary densities on positive odd integers
  with a summable weight detects escape. A single positive
  increment or a sum over compositions measures the whole
  density reaching one.
tags: []
sources: []
id: L13797
statement: |
  For iid positive gaps with P(g=a)=2^(-a) write H_i for
  partial sums, Y_j=sum_(i=1)^j 3^(i-1)2^(-H_i), and
  R_j(y)=3^j P(Y_j=y mod 3^j). Over j>=0 and positive odd y
  the sum of |R_(j+1)(y)-R_j(y)|/(y(3y+1)) is finite.
  Write R(y)=lim R_j(y), c=ln(4/3)/2. For each set F of
  positive odds with x in F iff Sx in F for the odd Syracuse
  map S, the sum D_F=sum_(y in F) R(y)/(y(3y+1))
  is at most c times its relative natural density, with equality
  iff F contains no escaping site. Write D for all odds and
  rho for the relative density of visitors to one. As j and h
  tend to infinity, 3^(j+h) times the expectation of
  1/(1-Y_h)-1/(1-Y_(h-1)) on Y_(j+h)=1 mod 3^(j+h), with
  zero off that event, tends to c rho. For compositions of
  2(j+h) into j+h positive parts use the first j for Y_j,
  with total v. Let w_i be partial sums of the last h parts,
  w_0=0 and w=w_h. Let r be least positive with r=Y_j mod 3^j
  and 3^h r+sum_(i=1)^h 3^(h-i)2^(w_(i-1))=2^w mod 2^(w+1).
  As j tends to infinity, sqrt(4 pi j) times the sum of
  3^j 2^(-v)/(r(3r+1)) over these compositions tends to D
  for 0<=h=o(sqrt j) and to c rho for h/sqrt j tending to
  infinity. In particular the latter limit equals c iff every
  positive integer reaches one.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13782, L13783, L13784]
created: 2026-12-12T13:08:02Z
updated: 2026-12-12T13:08:02Z
---

# theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|_proof]]: The mass lost at each odd step gives a summable weight.
  The part retained on an escaping orbit is positive. A
  bound with the gap total retained gives the formula for
  compositions.

***

**A positive sum over compositions of $4j$ into $2j$ parts
tends to $\ln(4/3)/2$ times the density reaching one.**
There is no terminal value or first visit condition on
the compositions. Changing the place where the composition
is split gives a test for escape alone.

## Statement

On positive odd integers put $Sx=(3x+1)/2^{v_2(3x+1)}$.
Write $\rho$ for the relative natural density among the
odds of those reaching one, and put $c=\ln(4/3)/2$.
Escape means tending to infinity.

Let $g_i$ be independent with $\Pr(g_i=a)=2^{-a}$ for
positive integers $a$. Put
$$
 H_i=\sum_{k=1}^i g_k,\qquad
 Y_j=\sum_{i=1}^j 3^{i-1}2^{-H_i},\qquad
 R_j(y)=3^j\Pr(Y_j\equiv y\bmod 3^j).
$$
Use the inverse of two in the congruence. Take $Y_0=0$
and $R_0=1$.

**Sampling on the positive odds.** We have
$$
 \sum_{j\ge0}\sum_{y>0\ {\rm odd}}
       \frac{|R_{j+1}(y)-R_j(y)|}{y(3y+1)}<\infty .
$$
In particular $R(y)=\lim_j R_j(y)$ exists at every such
integer. For any set $F$ of positive odd integers with
$x\in F$ if and only if $Sx\in F$, write $\rho_F$ for
its relative natural density among the odds. Then
$$
 D_F=\sum_{y\in F}\frac{R(y)}{y(3y+1)}\le c\rho_F ,
$$
with equality exactly when $F$ contains no escaping site.
Write $D$ for the sum over all positive odd integers.

**One residue.** As $j,h\to\infty$ independently,
$$
 3^{j+h}\mathbb E\left[{\bf1}_{Y_{j+h}\equiv1\bmod3^{j+h}}
       \left(\frac1{1-Y_h}-\frac1{1-Y_{h-1}}\right)\right]
          \longrightarrow c\rho .
$$
Evaluate the increment in the reals. It is positive on the
indicated event. Use zero off the event.

**Compositions.** For integers $j\ge1$, $h\ge0$, take
every ordered list of $j+h$ positive parts with total
$2(j+h)$. Use the first $j$ parts for the $g_i$ defining
$Y_j$ and let $v$ be their sum. Write the last $h$ parts
as $a_1,\ldots,a_h$ with partial sums $w_i$ starting at
$w_0=0$. Put
$$
       w=w_h,\qquad P=\sum_{i=1}^h 3^{h-i}2^{w_{i-1}} .
$$
Let $r$ be the least positive integer satisfying
$$
    r\equiv Y_j\pmod{3^j},\qquad 3^h r+P\equiv2^w\pmod{2^{w+1}}.
$$
As $j\to\infty$,
$$
 \sqrt{4\pi j}\sum_{\rm lists}\frac{3^j2^{-v}}{r(3r+1)}
   \longrightarrow
   \begin{cases}
       D,& h=o(\sqrt j),\\
       c\rho,& h/\sqrt j\to\infty .
   \end{cases}
$$
Thus $h=0$ tests for escape and $h=j$ tests for any
exception. A limit superior at least $c$ in the latter
case is equivalent to full convergence.

## Comparison

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
studies the densities under Haar probability. The ordinary
integer sites here form a set of Haar measure zero.
[[theory/models_computation/tao_power_rate/L13788_zero_trits/_index|L13788]]
detects escape by a strict excess on an interval of
representatives. Here the test for escape uses a fixed
weight on all positive odds and takes a deficit. The
balanced first visits in
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]]
use a terminal congruence at one. The composition formula
here applies to every list and uses two congruences at the
split. These comparisons come from searches of the ledger,
theory and research for ternary densities, reciprocal sums,
discounts and first visits.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|L13783]]
provides the arrays, their signed mass and the density of
invariant sets. L13784 gives the moment estimate and the
bound on the correction along a path of distinct states.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
gives positivity at a fixed odd target prime to three.
The proof uses the lattice local central limit theorem
for independent geometric gaps.

**Scope.** The opposite bound $D\ge c$ is open. It would
exclude escape and would allow other cycles. The lower
bound $c-o(1)$ for the composition sum with $h=j$ is also
open, even along a subsequence.

## How to verify

Check the difference of the two transport operators and
the contribution of an individual escaping component. Then
check the late terms of the local estimate with the shifted
argument, followed by the ternary and binary congruences
on the same middle site. The order of the first parts is
inverse time and the last parts are in forward time.

## Roadmap

- [x] Determine the sign of the sampled mass difference.
- [x] Derive both limits for the composition sum.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove the lower bound at an equal split.
