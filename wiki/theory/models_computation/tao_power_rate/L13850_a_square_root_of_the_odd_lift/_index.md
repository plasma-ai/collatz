---
name: theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift
desc: |
  The lift x to 4x+1 has a positive square
  root on odd integers. It gives a partner
  using exactly one more shortcut at the
  same odd date. Its first meeting time and
  the trits preserved by its odd powers obey
  a sharp joint bound.
tags: []
sources: []
id: L13850
statement: |
  Use odd returns S of shortcut T and let
  G_n count shortcuts in n returns. For odd r>0
  put k=v_2(r+1), u=(r+1)/2^k. Keep 3^k u
  congruent to 3 mod 4. Put A(x)=4x+1 and
  U_(2j)=A^j r, U_(2j+1)=A^j(2r+1) for j>=0.
  These lists partition the positive odd integers.
  The successor V satisfies V^2=A. For x=U_i
  and positive odd l the first n with
  S^n(V^l x)=S^n x is k+1 and the difference
  G_n(V^l x)-G_n(x) is l. Assuming the finite-place
  rational Subspace Theorem, for log_2(r+1),l=O(N)
  with arbitrary i and N tending to infinity,
  k+(log_2 3)v_3(V^l x-x)<=log_2(r+1)+o(N).
  Equality without the error occurs for l=1,
  i=0, r=2^k 3^p-1 with integers k>=1, p>=0
  and k+p odd.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13849]
created: 2026-12-13T18:43:56Z
updated: 2026-12-13T18:46:49Z
---

# theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift/_proof|_proof]]: Remove the initial lifts by reducing the first
gap. The position of the first larger gap
then distinguishes the two parts of each list.
The changes lie at most at three dates.

***

**One extra shortcut can be imposed at every positive
odd input.** The same construction gives a sharp
restriction on preserving trits at a later site.

## Statement

Let $T(2x)=x,T(2x+1)=3x+2$ and for positive odd $x$
put $g(x)=v_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$ and
$G_n(x)=\sum_{0\le i<n}g(S^i x)$. Use binary logs
and $\theta=\log 3$.

For each positive odd $r$ put
$$
           k=v_2(r+1),\qquad u=(r+1)/2^k .
$$
Keep just those $r$ with $3^k u\equiv3\bmod4$.
Let $A(x)=4x+1$. The lists
$$
 U_{2j}(r)=A^j r,\qquad U_{2j+1}(r)=A^j(2r+1),
          \qquad j\ge0                                       \tag{1}
$$
partition the positive odd integers. Let $V$ act
by advancing one place on each list. Then $V^2=A$.
For $x=U_i(r)$ and any positive odd $\ell$,
$$
 \begin{aligned}
 \min\{n\ge0:S^n V^\ell x=S^n x\}&=k+1,\\
 G_n(V^\ell x)-G_n(x)&=\ell\qquad(n\ge k+1).
 \end{aligned}                                               \tag{2}
$$

Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
For $N\to\infty$ and $\log(r+1),\ell=O(N)$,
uniformly in $i\ge0$ and positive odd $\ell$,
$$
 \boxed{\displaystyle
     k+\theta v_3(V^\ell x-x)\le\log(r+1)+o(N).}              \tag{3}
$$
Equality without the error holds at $x=r=2^k3^p-1$
with $k\ge1$, $p\ge0$, $k+p$ odd and $\ell=1$.

Consequently, fix any positive odd $z$ and
$\alpha>\log_3(3/2)$. To have
$$
             V^\ell(S^jz)\equiv S^jz
                          \pmod{3^{\lceil\alpha j\rceil}}
$$
with $\ell>0$, even or odd, requires $\ell/j\to\infty$.
This includes the precision for reusing all $j$
initial gaps, by choosing $\alpha=1$.

## What it does not give

The partners constructed at one starting site
may change the earlier gaps when used at a later
site. No bound for all replacements with arbitrarily
many different gaps is asserted here.

## Comparison

[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827]] compares rational ratios at meetings
with two possibly different odd dates. Here the dates
are the same and the duration changes by a prescribed
odd integer. The comparison covers positive lifts,
gap changes, arrival times and meeting ratios in the
ledger, theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
The partition and the exact meeting are elementary.
The bound on trit precision uses the local inequality
of [[theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting/_index|L13849]].

## How to verify

Check the first gap larger than one on each list.
Track the intermediate sites through the first
meeting, then remove common powers of $A$ before
applying the local estimate.

## Roadmap

- [x] Construct the positive square root and prove (3).
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine the least positive exponent at later sites.
