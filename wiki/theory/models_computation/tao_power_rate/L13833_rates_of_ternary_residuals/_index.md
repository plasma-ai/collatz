---
name: theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals
desc: |
  In a finite row of ternary residues the excess
  of the largest inverse offset above the least
  odd lift has a limiting distribution of logarithmic
  rates. It assigns positive mass to each class
  of inputs meeting at equal odd dates.
tags: []
sources: []
id: L13833
statement: |
  For ternary Haar probability m and the offsets
  of L13832 let v be the least positive odd lift
  of z modulo 3^k. Put X=(M_(k+a)(z)-v)_+/v. As
  k,a tend independently to infinity, the image
  of 3^k dm on X>0 under -ln(X)/k tends weakly
  to a finite measure summing over classes of odd
  positive inputs meeting at equal odd dates. Each
  class has positive weight, at zero on escape and
  at (s/p)ln(2)-ln(3) for a cycle of p odd returns
  in s shortcuts. For ln(16/15)<c<ln(4/3) the limit
  of 3^k m{X>exp(-ck)} is zero exactly under full
  convergence. For each 0<h<2 the limit of the
  integral of X^h against 3^k dm is finite and zero
  exactly in the absence of escape.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13832]
created: 2026-12-13T10:55:01Z
updated: 2026-12-13T10:56:39Z
---

# theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_proof|_proof]]: Remove inverse gaps before comparing with the
ordinary target. The same change of variable
aligns all sources meeting at a fixed date.
Truncate in the sources uniformly in both depths,
then pass to the limit within each class.

***

**Exceeding a moving odd threshold detects every
class of ordinary inputs. The exponential rate of
the excess separates the class of one from all
other classes. Its positive moments isolate escape.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on positive integers.
On positive odds put $g(x)=v_2(3x+1)$,
$Sx=(3x+1)/2^{g(x)}$ and $H_k(x)=\sum_{i<k}g(S^ix)$.
Use the offsets $M_n$, their limit $M$ and Haar
probability $m$ on $\mathbb Z_3$ from
[[theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_index|L13832]].

Partition **all** positive odds into classes $C$
by $y\sim r$ if $S^k y=S^k r$ for some $k\ge0$.
Let $[r]$ denote the class of $r$. For $y\in C=[r]$
put $e_r(y)=H_k(y)-H_k(r)$ at any such meeting.
Define
$$
 \begin{split}
 E_r&=\{t\in\mathbb Z_3:\exists y\in C,\
                      M(y+2^{e_r(y)}t)>y\},\\
 q_C&=m(E_r),\qquad u_C=m(E_r\mid 3\nmid t).
 \end{split}
$$
These numbers are independent of the representative.
The map induced by $S$ on classes is a bijection and
$$
 q_C>0,\qquad \sum_Cq_C<\infty,\qquad
            3q_{SC}=q_C+2u_{SC}.                              \tag{1}
$$

For $k\ge1$, $a\ge0$ let $v=v_k(z)$ be the least
positive **odd** integer congruent to $z$ modulo $3^k$.
Write $b_+=\max(b,0)$ and put
$$
          X_{k,a}(z)=(M_{k+a}(z)-v)_+/v .
$$
Write $X_{k,\infty}$ for the version using $M$.
At fixed $k$, replacing that version by the finite one
in the positive mass test costs at most
$$
  3^k m\{X_{k,a}=0<X_{k,\infty}\}\ll 3^{-a/40}.              \tag{2}
$$

Say that a class escapes if the forward trajectory
of a member tends to infinity. Otherwise it enters
a cycle. Put $\lambda_C=0$ on escape. On reaching a
cycle of least period $p$ under $S$ with $s$ shortcuts
per period put $\lambda_C=(s/p)\ln 2-\ln 3$.
For every bounded continuous $f$ on the real line,
as $k,a\to\infty$ independently, with $X=X_{k,a}$,
$$
   3^k\int_{X>0}f(-\ln(X)/k)\,dm
                  \longrightarrow \sum_C q_C f(\lambda_C). \tag{3}
$$
For any $\ln(16/15)<c<\ln(4/3)$,
$$
 \lim_{k,a\to\infty}3^k m\{X>e^{-ck}\}
 =\lim_{k,a\to\infty}3^k m\{X>0,\ v>1\}
 =\sum_{C\ne[1]}q_C .                                         \tag{4}
$$
The common value is zero exactly when every positive
integer reaches one. For $0<h<2$ the limit
$$
                 \lim_{k,a\to\infty}3^k\int X^h\,dm          \tag{5}
$$
is finite and zero exactly when no positive integer
escapes.

## What it says

Each finite row uses only $k+a+1$ ternary digits.
One can let either length grow arbitrarily slowly.
For (4) it would suffice to obtain an upper bound
tending to zero along a single such sequence.

## What it does not give

The error estimate (2) truncates the offset. It
does not bound the time for two ordinary inputs
in the same class to meet. The positive powers in
(5) discard every cycle.

## Comparison

L13832 counts first crossings of fixed thresholds.
Here the threshold is set by the same digits as the
offset. The search covered greatest offsets, ternary
residuals, trit masses and residual rates in the
ledger, theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI. L13832 supplies
the moment and first crossing bounds.

## How to verify

Check the unit restriction on the shifted predecessor
and the ordinary odd restriction on the nominal one.
Keep the same ternary variable for every source at a
common target. Bound the discarded sources before
passing to either limit.

## Roadmap

- [x] Identify the limiting mass and rates.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove that (4) vanishes.
