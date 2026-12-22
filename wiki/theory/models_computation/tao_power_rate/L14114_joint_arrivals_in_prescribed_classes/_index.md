---
name: theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes
desc: |
  A sharp local limit for first arrivals when each dyadic
  interval has a quota and prescribed low bits. The cost
  of a target divisible by three comes from halvings alone.
tags: []
sources: []
id: L14114
statement: |
  For the shortcut T and each I_a=[2^a,2^(a+1)), a>=0,
  prescribe a class modulo 2^d_a, d_a>=0, an integer quota
  0<=m_a<=2^a and optionally a class modulo 3^e with fixed e.
  An allowed target set A obeys the classes and quotas.
  Put t_a=2^(-d_a), r_a=min(t_a,m_a/2^a), s_a=sqrt(t_a r_a)
  except that s_a=r_a when the class requires 3 to divide
  the target. Every allowed A has a limiting first-target
  law in total variation and the joint local limit L13807 (2)
  iff sum_a sqrt(1+a) s_a converges. The error sums over
  targets after taking the supremum over time and odd count
  separately at each target. On divergence one such A has
  a limiting first-target law but infinite error sum at every
  positive cutoff. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13807, L14113]
created: 2026-12-19T07:40:41Z
updated: 2026-12-19T07:41:56Z
---

# theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes/_proof|_proof]]: Sum the variation on a progression. For the converse
exclude earlier visits by reading part of the prescribed
word or by counting first crossings.

***

**Restricting the low bits can preserve the frequencies of
the first targets without preserving the local estimate
for the two arrival counts.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Write $\log$ for the binary logarithm. In each
$I_a=[2^a,2^{a+1})$, $a\ge0$, prescribe one residue modulo
$2^{d_a}$ and an upper bound $m_a$ on the number of targets,
with integers $d_a\ge0$ and $0\le m_a\le2^a$.
One may also prescribe a residue modulo $3^e$, with $e\ge1$
fixed. All residues, binary widths and quotas can vary
from interval to interval.

Put
$$
 t_a=2^{-d_a},\qquad r_a=\min(t_a,m_a/2^a),\qquad
 s_a=\begin{cases}
 r_a & \text{if the ternary residue requires a multiple of three},\\
 \sqrt{t_a r_a} & \text{otherwise}.
 \end{cases}
$$
The following conclusion holds for every set $A$ obeying
these restrictions if and only if
$$
                     \sum_a\sqrt{1+a}\,s_a<\infty .                \tag{1}
$$

For uniform starts through $N$ the first target in $A$
has a limiting law in total variation as $N\to\infty$,
including a separate label for no visit. Write $\mu_z$
for the limiting mass of $z$. Let $F_z(h,j)$ sum $1/x$
over starts $x$ making their first visit at $z$ after
$h$ steps with $j$ odd departures. Include time zero. Use zero for impossible indices.
Put $\theta=\log 3$, $\gamma=1-\theta/2$, $c=\gamma\ln2$,
$b=\log z+h-\theta j$ and let $\phi$ be the standard normal
density. The joint estimate is
$$
 \lim_{B\to\infty}\sum_{z\in A}
 \sup_{\substack{h,j\in\mathbb Z\\ b\ge B}}
 \left|\sqrt{b/\gamma}\,F_z(h,j)-
 2c\mu_z\phi\left(\frac{2\gamma(h-b/\gamma)}
                         {\theta\sqrt{b/\gamma}}\right)\right|=0. \tag{2}
$$
The supremum is over integer pairs, chosen separately for
each target. The limit is for each fixed set $A$.

On divergence there is one allowed $A$ with a limiting
first-target law and infinite sum in (2) for every $B>0$.

## Example

Take $m_a=\lfloor 2^a/a^2\rfloor$ and
$d_a=\lceil C\log a\rceil$ for large $a$, $C>0$.
With unit ternary residues, or no ternary restriction,
the ordinary first-target law exists for every such $A$.
The joint guarantee holds exactly for $C>1$.
Indeed for $0<C\le2$ the terms in (1) have order
$a^{-(1+C)/2}$. For $C>2$ they are $O(a^{1/2-C})$.
If every target must be divisible by three, (1) holds
for every $C>0$.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
gives the unrestricted comparison, the local limit from
its source estimate and the first crossing construction.
[[theory/models_computation/tao_power_rate/L14113_changes_in_prescribed_binary_classes/_index|L14113]]
gives the ordinary progression estimate and the bounded
word for prescribed ternary digits.

## How to verify

Check the effect of deleting a multiple of three on later
first visits. In the converse count the earlier tests
before selecting distinct endpoints. Check the summation
when binary widths decrease abruptly.

## Roadmap

- [x] Allow arbitrary binary widths and fixed ternary precision.
- [ ] Control one target moving through successive intervals.
