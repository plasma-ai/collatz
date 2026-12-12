---
name: theory/models_computation/tao_power_rate/L13801_second_binary_digit_at_an_odd_return
desc: |
  At three odd steps per input bit, the fraction of outputs
  starting with two binary ones converges exactly when no
  orbit escapes. Its lower limit is zero exactly when every
  orbit reaches one.
tags: []
sources: []
id: L13801
statement: |
  Write Sx=(3x+1)/2^v2(3x+1) on positive odd integers.
  Fix an integer m>=3. Let a_b be the fraction of positive
  odd x<2^b for which S^(mb)x starts with 11 in binary.
  Let rho be the relative natural density reaching one.
  On every fixed infinite arithmetic progression of positive
  integers b the lower and upper limits lie in the closed
  interval [(1-rho)/3,(1-rho)/2]. The lower limit is zero
  iff all positive starts reach one. The sequence converges
  iff no positive start escapes. If escape occurs the range
  on every sufficiently late block of some fixed length on
  that progression is bounded below by a positive constant.
  The proof gives a continuous periodic profile and intervals
  of arbitrarily high concentration near the infinite
  correction at each escaping odd unit.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13783, L13787, L13790, L13795]
created: 2026-12-12T15:37:36Z
updated: 2026-12-12T15:37:36Z
---

# theory/models_computation/tao_power_rate/L13801_second_binary_digit_at_an_odd_return

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13801_second_binary_digit_at_an_odd_return/_proof|_proof]]: Use the phase of the product along an escaping orbit.
  Concentration of a random series in the real and ternary
  metrics forces the periodic profile to vary.

***

**Count the fraction of outputs beginning with two binary
ones. Convergence of the fraction rules out escape. A zero
lower limit rules out every exception to convergence to one.**

## Statement

On the positive odd integers write
$$
 g(y)=v_2(3y+1),\qquad Sy=(3y+1)2^{-g(y)}.
$$
Set $L(y)=1$ if the leading two binary digits of $y$ are
both one and $L(y)=0$ otherwise, including at $y=1$. For
integers $b\ge1$ and fixed integer $m\ge3$, put
$$
        a_b=2^{1-b}\sum_{1\le x<2^b,\ x\ {\rm odd}}L(S^{mb}x).
$$
Let $\rho$ be the relative natural density on the odds of
the basin of one. Along any fixed infinite arithmetic
progression of positive integers $b$,
$$
 \begin{aligned}
  \tfrac13(1-\rho)\le\liminf a_b
      &\le\limsup a_b\le\tfrac12(1-\rho),\\
  \text{all positive starts reach one}
      &\iff \liminf a_b=0,\\
  \text{no positive start escapes}
      &\iff a_b\text{ converges}.
 \end{aligned}                                                  \tag{1}
$$
Escape means tending to infinity. Under escape there are
$\epsilon>0$ and a positive integer $N$ such that the
difference between the largest and smallest values on any
sufficiently late block of $N$ consecutive terms of the
progression exceeds $\epsilon$.

### The periodic profile

Use binary logarithms and put $\theta=\log 3$, $\beta=\theta-1$.
For an odd cycle $C$ write $q_C$ for its least period under
$S$, $p_C$ for the sum of its gaps on one lap and $\rho_C$
for the relative natural density of its basin on the odds.
Write
$$
           Q(x)=\prod_{i\ge0}\frac{3S^i x}{3S^i x+1}.
$$
On escaping starts $Q$ is bounded below by an absolute positive
constant. The measures
$$
 \frac2X\sum_{\substack{1\le x\le X,\ x\ {\rm odd}\\ x\ {\rm escapes}}}
             \delta_{Q(x)}
$$
have a weak limit $\mathcal D$ on $[0,1]$. Let $\mu$ be its
image under $q\mapsto -\log q$ modulo one. Then
$$
 \begin{aligned}
     a_b&=H(mb\theta)+o(1),\\
     H(r)&=\sum_C \rho_C(2-p_C/q_C)+\int G(r+s)\,d\mu(s),\\
     G(u)&=\begin{cases}
        2^{-1-u},&0\le u\le\beta,\\
        1-2^{-u},&\beta\le u\le1 .
     \end{cases}
 \end{aligned}                                                  \tag{2}
$$
Extend $G$ periodically. The sum includes the cycle of one.

If $v$ escapes and is an odd integer prime to three, then for
every $M>0$ and every neighborhood of $Q(v)$ there is a closed
interval $J$ of positive length inside the neighborhood,
strictly to the left of $Q(v)$, with
$$
                         \mathcal D(J)>M|J| .                    \tag{3}
$$
The intervals need not be centered at $Q(v)$.

## Comparison

[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774]]
studies the ordering of binary mantissas on cycles.
[[theory/models_computation/tao_power_rate/L13789_terminal_bits/_index|L13789]]
studies bits at a terminal time. [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
tests an odd count near descent.
[[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_index|L13800]]
uses a first passage at an odd return. Here a single
leading digit at a late odd return gives both tests by
the variation and size of one periodic function. The
comparison covers the ledger, theory and research on leading
binary digits, late counts and the correction product.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|L13783]]
bounds the reciprocal sum on escape and supplies the
component densities.
[[theory/models_computation/tao_power_rate/L13787_sparse_unit_classes/_index|L13787]]
gives singularity of the joint real and ternary series.
L13790 couples the state and count.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives many visits with bounded real offset.

**Scope.** Neither convergence of the fraction nor a zero
lower limit is established.

## How to verify

Check the count at the change of clocks. Distinguish odd
returns from shortcut steps when averaging cycle phases.
In (3) check that all selected inverse paths are integral,
that their sets of visitors are disjoint and that the
offset bound is absolute.

## Roadmap

- [x] Give the limiting profile and the two tests.
- [x] Force concentration at every escaping odd unit.
- [ ] Independent adversarial verification for tier 1.
- [ ] Control the lower limit of the observed fraction.
