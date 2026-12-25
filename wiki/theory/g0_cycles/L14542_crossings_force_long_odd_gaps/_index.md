---
name: theory/g0_cycles/L14542_crossings_force_long_odd_gaps
desc: |
  The reduced denominator selects shifts with integral crossing
  offsets. Near odd spread nine each crossing needs three long
  gaps. Many positive rational cycles share one large divisor
  while the residual order is the full period gcd.
tags: []
sources: []
id: L14542
statement: |
  Let w be a primitive shortcut word of length n with K>0 ones,
  D=2^n-3^K>0, N=sum over ones at positions i from zero of
  2^i 3^(number of later ones). Use its positive rational cycle
  starting at N/D. Write d=D/gcd(D,N), g=gcd(n,K), A=n/g,
  P=K/g, F_j=2^(jA)-3^(jP). For b dividing D with d dividing b
  put s_b=ord_b(2^A/3^P), s_1=1, H_b=g/s_b.
  Let x_i be the cyclic odd sites, M,X their minimum and maximum,
  e_i the outgoing shortcut gaps, r_e the count of gap e.
  For 1<=j<g put l=jP, k_i=jA minus the sum of l gaps from i,
  B_i=x_(i+l)-2^k_i x_i. After multiplication by 2^max(0,-k_i)
  the denominator is d/gcd(d,F_j). The count J_b of positive
  to negative changes in B_i summed over j divisible by s_b
  is at least H_b-1 and congruent to H_b-1 modulo two.
  For X<=16M each such crossing is a different pair x,8x+1
  and forces X>=9x+2. Hence if also X<9M+2 then s_d=g.
  For 8X<=75M and M>=870 let J count all pairs x,8x+1.
  Then J_b<=J, 24J<=K, 2J<=8K-5n, 2J<=r_3, 3J<=r_3+r_4.
  The incoming gaps read backwards at these pairs contain
  disjoint initial strings 3113(21)^2 and 1113(12)^2 or
  31132(21)^3 and 11114(12)^3 respectively.
  For 81X<=4096M, J_b<=8 sum_(e>=3) r_e, sharpened when
  M>10^6 or d=1 to J_b<=5r_3+4r_4+5r_5+5r_6+6r_7.
  There exist lengths n tending to infinity with K=floor(n/log_2 3), n-K log_2 3 tending
  to zero and g tending to infinity for which one divisor C of D with
  log_2 C=n-o(n) divides N for 2^Omega((n/ln n)^(1/4))
  or more primitive rotation classes with gaps one or two,
  0<X-2M<1, M/K tending to infinity and s_d=g.
  [map: shortcut T on positive rationals of odd denominator]
status: proved
tier: 0
depends_on: [L14358]
created: 2026-12-24T05:45:52Z
updated: 2026-12-24T07:24:58Z
---

# theory/g0_cycles/L14542_crossings_force_long_odd_gaps

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_proof|_proof]]: Compute the denominator of each shifted difference. Follow both
predecessors of a crossing and count the marked sites by their
logarithms. Interlace two periodic choices of a single moving
odd site to obtain positive rational cycles.

***

**The reduced denominator selects the shifts with integral
crossing offsets. Near odd spread nine, each crossing requires three
separate gaps of length at least three.**

## Statement

On positive rationals of odd denominator use $T(x)=x/2$ for
even numerator and $(3x+1)/2$ for odd numerator. Let $w$ be
a primitive binary word (not a proper power) of length $n$
with $K>0$ ones. Index positions from zero. Put
$$
 \begin{aligned}
 D&=2^n-3^K>0,\qquad
 N(w)=\sum_{i:w_i=1}2^i3^{\sum_{h>i}w_h},\\
 d&=D/\gcd(D,N(w)),\qquad g=\gcd(n,K),\\
 A&=n/g,\qquad P=K/g,\qquad F_j=2^{jA}-3^{jP}.
 \end{aligned}
$$
The cycle from $N(w)/D$ has this parity word. Denote its odd
sites in cyclic order by $x_i$, their minimum and maximum by
$M,X$, their outgoing gaps in shortcut steps by $e_i$, and the
number of gaps of length $e$ by $r_e$.

For any $C\mid D$ dividing $N(w)$ take $b=D/C$, so $d\mid b$.
Use positive divisors throughout. Set $s_1=1$ and for $b>1$
let $s_b$ be the multiplicative order of $2^A/3^P$ modulo $b$.
Then
$$
 H_b=g/s_b=\max\{h:h\mid g,\ b\mid F_{g/h}\},
 \qquad H_b\mid H_d.                                      \tag{1}
$$
For $1\le j<g$ take $l=jP$, $E_i=\sum_{h=0}^{l-1}e_{i+h}$,
$k_i=jA-E_i$ and $B_i=x_{i+l}-2^{k_i}x_i$. In lowest terms,
$$
 \operatorname{den}(2^{\max(0,-k_i)} B_i)
      =d/\gcd(d,F_j).                                     \tag{2}
$$
Sum the counts of $B_i>0>B_{i+1}$ over the $j$ divisible by
$s_b$, calling the result $J_b$. Then
$$
       J_b\ge H_b-1,\qquad J_b\equiv H_b-1\pmod2.            \tag{3}
$$
For $X\le16M$ each counted crossing gives a distinct ordered
pair $x,8x+1$ of odd sites with $9x+2\le X$. Thus
$$
 \begin{aligned}
 X\le16M,\quad X<9M+2 &\ \Longrightarrow\ s_d=g,\\
 s_d=g &\ \Longleftrightarrow\
 \frac{D}{F_{g/\ell}}\nmid N(w)
 \ \text{for every prime }\ell\mid g.
 \end{aligned}                                             \tag{4}
$$
Here the equivalence holds without the spread conditions.
When $s_d=g$, each prime power $\ell^v$ exactly dividing $g$
must divide the local order at some $p^a$ exactly dividing $d$,
hence divides $p^{a-1}(p-1)$.

**Narrow spread.** Suppose $8X\le75M$ and $M\ge870$. Count
all pairs $x,8x+1$ of odd sites in $J$, regardless of lag.
Starting with the incoming gap, the two lists read backwards
begin with one of these rows. Powers repeat strings.

| Case | At $x$ | At $8x+1$ |
| --- | --- | --- |
| A | $3113(21)^2$ | $1113(12)^2$ |
| B | $31132(21)^3$ | $11114(12)^3$ |

All the indicated gaps are disjoint across and within pairs.
Writing $J_A,J_B$ for the two counts,
$$
 \begin{aligned}
 J_b&\le J=J_A+J_B,\qquad 24J\le K,\qquad 2J\le8K-5n,\\
 r_1&\ge9J_A+12J_B,\qquad r_2\ge4J_A+7J_B,\\
 r_3&\ge2J,\qquad r_3+r_4\ge3J.
 \end{aligned}                                             \tag{5}
$$

**Wider spread.** Suppose $81X\le4096M$. Then
$$
 \begin{aligned}
 J_b&\le8\sum_{e\ge3}r_e,\\
 J_b&\le5r_3+4r_4+5r_5+5r_6+6r_7
                 &&\text{if }M>10^6\text{ or }d=1.
 \end{aligned}                                             \tag{6}
$$

**Common divisor.** There exists a sequence of lengths $n\to\infty$
with $K=\lfloor n/\log_2 3\rfloor$, $n-K\log_2 3\to0$ and
$g\to\infty$ and one $C\mid D$ per length with
$\log_2 C=n-o(n)$ dividing $N(w)$ for at least
$2^{\Omega((n/\ln n)^{1/4})}$ primitive rotation classes.
Their gaps are one or two, $0<X-2M<1$, $M/K\to\infty$
uniformly and $s_d=g$.

## What it says

For integer cycles $d=1$, so taking $b=1$ requires at least
$g-1$ crossings. For rational cycles, (2) tests every lag with
integral mean duration, even when prime factors of the different
$F_j$ overlap. The common divisor example leaves only $o(n)$
bits in the denominator but loses every nonzero selected lag
for $b=d$.

## What it does not give

Integer closure requires $d=1$. The test $s_d=1$ alone only
requires $d\mid F_1$. At $g=1$ there is no lower count beyond
zero. Even $g=2$ permits a single crossing in (5).

## Comparison with earlier results

For the rational cycle equation see Lagarias (1990), Theorem 2.1
and §3. For invariance of the common divisor under rotation see
Halbeisen and Hungerbühler (1997), Lemma 9. The [proof](_proof.md)
derives the identities used here.

[[theory/g0_cycles/L1068_rational_shift_crossing_exclusion/_index|L1068]]
and [[theory/g0_cycles/literal_compensation/L10625_balanced_shift_crossing/_index|L10625]]
use sign changes at balanced shifts.
[[theory/g0_cycles/L1069_half_arc_conductor_split/_index|L1069]]
and [[theory/g0_cycles/literal_compensation/L10633_half_crossing_normal_form/_index|L10633]]
give half-lap tests.
[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774(A)]]
counts all nested intervals for integer cycles.
[[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_index|L14358]]
bounds integer crossings at the wider spread. Here the denominator
selects a subgroup of shifts, and (5) counts separate long gaps
in the narrower band.

[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_index|L1052]]
gives large cancellation on positive rational cycles.
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456]]
superposes periodic exchanges at critical weight.
[[theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_index|L14497]]
has a common divisor for many words when $D<0$.
[[theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_index|L14507]]
prescribes a numerator under a zero hypothesis. The ten-gap example
in the paper's cycle chapter already has $g=2$ and
$X-2M=1053/6487$. Here many positive classes share the same
divisor with $g$ unbounded and additive excess below one.

## Standing

Author-recorded at tier 0. The [proof](_proof.md) derives the
shift formula, narrow bounds and construction directly. No
independent verification tier is claimed.

**Dependency roles.** Only (6) uses the finite tables of
[[theory/g0_cycles/L14358_crossings_and_long_odd_gaps/_proof|L14358, proof Sections 2 to 5]]
at tier 0. The minimum check there applies only to integers.

## How to verify

Check (2) at each prime before reducing the order. For (5),
read both strings backwards and count the marked phases over
one full lap. In the construction check which bit moves the odd
site later, then compare both ends of the intervening arc.

## Roadmap

For integer cycles in (5) with $g>1$, a proof that $J<g-1$
would exclude the entire band for those periods. Neither the
gap counts nor the common divisor example supplies this bound.
