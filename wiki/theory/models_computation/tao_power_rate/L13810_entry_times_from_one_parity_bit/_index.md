---
name: theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit
desc: |
  One parity bit on odd numerators, with a weight determined
  by divisibility by three, measures the truncated time to
  enter the cycle of one. Its growth tests convergence and
  the finiteness of fractional moments of the entry time.
tags: []
sources: []
id: L13810
statement: |
  Take T(2x)=x and T(2x+1)=3x+2. Let tau(z) be the first
  time the positive integer z reaches {1,2}, allowing zero
  and infinity. For positive integers r put D=3^(r+1) and
  n=floor(2r-sqrt(2r)). Sum (3[3 divides u]-1)[T^n a odd]
  over odd 0<u<2D, with a the least positive solution of
  Da=u mod 2^(n+1). Write X_r for r/D times this sum.
  Then X_r is bounded below and 1+max(X_r,0) is comparable
  to 1+sum_(z>=1) min(tau(z),sqrt(r))/z^2. The sequence
  X_r has a finite limit or tends to +infinity. Full convergence
  is equivalent to liminf X_r/sqrt(r)<=0. For 0<b<1 the sum
  of tau(z)^b/z^2 is finite exactly when the sum over j>=1
  of 2^((b-1)j) max(X_(4^j),0) is finite.
  [map: shortcut]
status: proved
tier: 0
depends_on: [L13786]
created: 2026-12-12T22:43:37Z
updated: 2026-12-12T22:52:14Z
---

# theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_proof|_proof]]: Retain the total time in the comparison on odd grids.
Subtract at consecutive denominators. A decreasing
difference of two gap laws measures the centered odd
counts before entry to the cycle of one.

***

**A weighted sum of single parity bits measures the time
to enter the cycle of one, truncated at a growing cutoff.
One positive integer missing the cycle would force growth
at the full order of the cutoff.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ and put
$$
 \tau(z)=\inf\{j\ge0:T^j z\in\{1,2\}\},\qquad
 A(R)=\sum_{z\ge1}\frac{\min(\tau(z),R)}{z^2}
$$
for positive integers $z$ and real $R\ge1$. Take the infimum
of the empty set to be infinity.

For each integer $r\ge1$ put
$$
 D=3^{r+1},\qquad n=\lfloor2r-\sqrt{2r}\rfloor.
$$
For odd $0<u<2D$ take the least positive integer $a_u$
with $D a_u\equiv u\bmod 2^{n+1}$. Write
$$
 X_r=\frac rD\sum_{\substack{0<u<2D\\ u\ {\rm odd}}}
             (3[3\mid u]-1)[T^n a_u\text{ odd}].
$$
Then, with absolute constants,
$$
        X_r\ge-O(1),\qquad
        1+(X_r)_+\asymp 1+A(\sqrt r).                           \tag{1}
$$
Here $x_+=\max(x,0)$. Also $X_r$ has a limit in
$\mathbb R\cup\{+\infty\}$. In particular
$$
 \begin{aligned}
 &\text{all positive integers reach one}
       &&\Longrightarrow X_r/\sqrt r\longrightarrow0,\\
 &\text{some positive integer misses one}
       &&\Longrightarrow \liminf_r X_r/\sqrt r>0 .
 \end{aligned}                                                  \tag{2}
$$
A bounded upper estimate on one subsequence is equivalent to
$\sum_z \tau(z)/z^2<\infty$. For $0<b<1$,
$$
 \sum_{z\ge1}\frac{\tau(z)^b}{z^2}<\infty
 \quad\Longleftrightarrow\quad
      \sum_{j\ge1}2^{(b-1)j}(X_{4^j})_+<\infty .                \tag{3}
$$

## What the bit measures

$X_r/r$ is the difference of two averages.
The first uses odd numerators on the grid of denominator
$3^r$, the second on that of denominator $3^{r+1}$. Both
grids cover the same real interval. The proof counts $r$
and $r+1$ odd returns respectively, even when the fraction
reduces early. Replacing the difference of the joint laws
of time and site by the difference for independent gaps
times a common site law costs $O(1)$ in $X_r$. The resulting
weights are nonnegative and nonincreasing in the time left.
This gives a lower bound even for long finite entry times.

[[theory/models_computation/tao_power_rate/L13789_terminal_bits/_index|L13789]]
uses a bit on a full binary interval to test the density of
exceptions. Here the trit weight and the different time
yield the comparison with truncated entry times. The
comparison of statements covers the ledger, theory,
research and library on parity tests and entry times.

## Standing

Proved, tier 0, recorded by Plasma AI. The proof uses
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
including the squared integral in Section 2 of its proof.
The upper estimate needed to prove convergence in (2)
remains open.

## How to verify

Check odd inversion at each displayed denominator, including
fractions that reduce. Keep the total time when smoothing
on a grid. In the difference of the two clocks retain the
last odd input before the extra return. Check monotonicity
of the resulting weights before summing by parts.

## Roadmap

- [x] Compare the bit sum with the truncated entry time.
- [x] Recover the fractional moment criteria.
- [x] Prove existence of the unscaled limit.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the bit sum above on one sequence of scales.
