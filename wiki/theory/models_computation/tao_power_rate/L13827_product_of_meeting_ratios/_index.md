---
name: theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios
desc: |
  A product of least rational ratios at meetings has a
  finite iterated limit. Each cycle contributes its
  multiplier. Each escaping component contributes the
  exponential of the supremum of its logarithmic
  corrections over units.
tags: []
sources: []
id: L13827
statement: |
  Use the odd return S of shortcut T and H_n(x) the total
  gap to S^n x. For (x,6)=1 take the least ratio above one
  among 1+1/(3x) and 3^(m-n) 2^(H_n(x)-H_m(w)) w/x
  for (w,6)=1, w,m,n<=N, m,n>=0, S^m w=S^n x. Multiply
  for x<=A. First let N and then A tend to infinity.
  The result is finite and equals the product over odd
  cycles of 2^(total gap)/3^(odd period) times the
  product over escaping components of the supremum over
  their units x of product_{i>=0}(1+1/(3S^i x)).
  The limit is 4/3 iff every positive integer reaches one.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13826]
created: 2026-12-13T08:35:54Z
updated: 2026-12-13T08:48:32Z
---

# theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_proof|_proof]]: Lift each meeting ratio to a difference of logarithms.
A fixed open gap can be crossed only at finitely many
ordinary departures, so its left endpoint is attained.

***

**Multiply the smallest ratios strictly above one.
The logarithms fill the gaps of a closed null set on
a line for each escaping component and on a circle for
each cycle.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on the positive integers,
$g(x)=v_2(3x+1)$ and $Sx=(3x+1)/2^{g(x)}$ for odd $x$.
Write $H_n(x)=\sum_{i<n}g(S^ix)$ starting at $i=0$.
A unit is a positive integer coprime to six.

For a unit $x$ and positive integer $N$ form a list.
Include $1+1/(3x)$. Include also
$$
 3^{m-n}2^{H_n(x)-H_m(w)}w/x
 \quad\text{for units }w\le N,\quad 0\le m,n\le N,\quad
 S^m w=S^n x.                                                 \tag{1}
$$
Let $R_N(x)$ be the least entry **strictly above one**
and let $P(A,N)$ be the product of $R_N(x)$ over units
$x\le A$.

For each odd cycle $C$ of $S$ let $m_C$ be its least
period and $h_C$ the total gap around it. Let $E$ run
over the weak components of $T$ without a cycle. Then
$$
 \boxed{\displaystyle
 \lim_{A\to\infty}\lim_{N\to\infty}P(A,N)
 =\prod_C\frac{2^{h_C}}{3^{m_C}}
  \prod_E\left(\sup_{x\in E,\ (x,6)=1}
                 \prod_{i\ge0}(1+1/(3S^i x))\right)<\infty.}  \tag{2}
$$
The limit is at most $4/3$ if and only if all positive
integers reach one. In that case it is $4/3$.

## What it says

A meeting need not be a first meeting. Each factor in
the finite product uses rational arithmetic only. In
the limit every additional component would contribute
a factor strictly above one.

## What it does not give

No rate or interchange of limits is claimed. An excess
above $4/3$ at a finite pair of cutoffs does not imply
a counterexample. The upper bound in the limit is open.

## Comparison

[[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_index|L13824]]
counts components by their least ordinary members.
Here the summands in the logarithm are gaps at individual
ordinary departures. The comparison covers meeting
ratios, products over cycles, real phase gaps and sums
over components in the ledger, theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826]]
gives nullity and summability of the corrections.

## How to verify

Check the ratio orientation by taking $w=Sx,m=0,n=1$.
Keep every lift of a phase in the periodic case.
Check that the left end of each open gap is actually
attained, including when it is approached only by a
sequence of unit values.

## Roadmap

- [x] Evaluate the iterated product and prove finiteness.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove the upper bound $4/3$ in (2).
