---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/polynomial_descent
desc: A rational polynomial parameter pays the complete original-source price and isolates two-output escape from short relation counting.
tags: []
sources: []
created: 2026-10-29T04:00:00Z
updated: 2026-10-29T07:33:44Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/polynomial_descent

***

## Target and complete sketch

The target is the exclusion of one positive integer realizing every prefix
of the tape $d_i=10+i$, $g_i=\lceil3(11+i)/10\rceil$. It remains open.
It is one calibration of L527's $X_{1/10}$ leg; no conclusion about the
whole leg, other $X_c$ words or $K_c$ follows.

1. The reset recurrence gives a single compatible dyadic bank $\rho$.
   A fixed realizer must be that same bank at every prefix. The ordinary
   reset-series value $R$ is used only in real estimates.
2. [[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|The safe asymmetric sources]]
   have exact field values, integral scales and complete coefficient heights.
   The five scalar-descent equations retain the original bank.
3. [[theory/g1_tower/L10557_proportional_gap_scalar_output_quotient/_index|The scalar quotient consumer]]
   excludes a fixed rational bank, hence an integer bank, if two independent
   scalar outputs fit a useful cofinal value-height bound. Integral source
   membership and minimum real-input norm are distinct properties of the
   same output.
4. [[theory/g1_tower/L10561_proportional_gap_phase_irrationality/_index|Conditional phase rigidity]]
   identifies the precise scalar shape assertion L10560 with irrationality
   of $\rho$, assuming L10557/L10558's estimates and their stated gcd premises.
   **Gap PHASE:** neither side is proved. The implication back from the
   positive-integer exclusion is unknown.
5. [[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_index|Rational-parameter descent]]
   gives another supplier. At $x_0=2^{13}/a^{10}$, coefficientwise polynomial
   relations give actual integral inputs with every evaluation denominator
   and original weight paid. This construction does not require L10558's
   all-prime scalar-content comparison.
6. At degree at most $h$, a coefficient-count argument produces a relation
   of coefficient log height $O(h)$. Shortestness removes the factor
   $a^{10}x-2^{13}$ and proves that its evaluated input is nonzero.
   **Gap ESCAPE:** two independent scalar outputs among sufficiently short
   relations are not established. A nonzero input may lie in the kernel of
   the full source map or of scalar projection; L10564 gives an actual
   63-dimensional counterspace in the scalar deformation.
7. The explicit sufficient bound is

   ```text
   log2 H+10d log2(3) <= (gamma-epsilon)h^2,
   gamma=111761/9000-(4673/600)log2(3)>13013/184500,
   ```

   for fixed $\epsilon>0$, cofinally in $h$, for two tuples with independent
   evaluated scalar outputs. In particular $d=O(h)$ and $\log H=o(h^2)$
   suffice. This uses the same original positive integer, not a changing
   sequence of finite realizers.

All new auxiliary results have author-recorded tier 0 standing. No independent
review or strict-keystone ruling is supplied. The existing projected joint
construction in [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_output|the scalar-output sketch]]
still needs its own cofinal containment and covering estimates.

## Finite phase tests

The exact source HNF, including every prime, gives:

| $h$ | $g_h$ | $s_h$ | cyclic modulus | root $b_h/g_h$ |
| --- | --- | --- | --- | --- |
| 18 | $3^{696}$ | $2^{5112}\cdot50857$ | $50857$ | $15790$ |
| 30 | $475\cdot3^{1666}$ | $2^{13151}\cdot320368703025385$ | $50857^2$ | $1980997654$ |

For the expanded rectangle of L10561 with $\delta=1/5$, the exact bound
$3^{200}<2^{317}$ enlarges the two exponents. Rational tail intervals and
continued fractions then certify:

| $h$ | source precision $K_h$ | denominator bound $2^J$ | error bound $2^{-E}$ | convergents | violations |
| --- | --- | --- | --- | --- | --- |
| 18 | 5111 | $J=1019$ | $E=3301$ | 602 | 0 |
| 30 | 13150 | $J=2829$ | $E=9170$ | 1698 | 0 |

If the rational center of the phase is $\theta_0$ and its radius is $r$,
the test first checks $2\cdot2^J(2^{-E}+2^Jr)<1$. Legendre's criterion
therefore puts every reduced possible violator among the tested convergents.
Each is excluded by its whole rational interval. Reducing a nonprimitive
violator only improves both bounds. The nearest fractions at the two orders
differ, but neither is a violator. These separated finite tests do not prove
the eventual-adjacent-order premise of the rigidity argument or a cofinal
sequence of empty rectangles.

## Exact failures and paid repairs

**Counting alone does not give scalar escape.** For $N\ge8$, impose

```text
x1=x2=x3=0, 2^L x4-x5=0, 2^L x6-x7=0,
output=(x4,x6).
```

The descent and scalar-zero kernels have dimensions $N-5$ and $N-7$.
Every nonzero output needs input sup norm at least $2^L$, while $N-7$
independent unit vectors give zero output. The finite check uses $N=80$,
$L=100$. This refutes a generic count-to-output inference, not the actual
polynomial construction. The rank-55 full-source quotient does not grow
with the number of windows; cheap local null directions cannot be counted
again as new output directions.

**A formal relation can vanish at the evaluation point.** Multiplication
by the primitive polynomial $3^{10}x-2^{13}$ gives a nonzero formal tuple
whose every coordinate vanishes at $x_0$. The retained degree-two example
does this to a degree-one relation. Removing ordinary integer content does
not remove this primitive polynomial factor. The shortest-vector argument
in L10562 repairs point-zero evaluation, but not scalar escape.

**Adjacent Casoratians produce unusable vertical outputs.** For adjacent
sources $(A,C),(A',C')$, the multipliers $(-A',A)$ give
$(A_{\rm out},C_{\rm out})=(0,AC'-A'C)$. Any nonzero integral scalar
projection $c$ has $v_2(c)-\operatorname{bitlength}|c|\le-1$; primitive
division leaves the constant $1$ up to sign. The field determinants are
nonzero at every adjacent pair for $(a,h)=(3,6),(3,12),(5,6)$, which does
not repair this all-order obstruction to that particular recipe.

**Individual inverses retain scalar rank but lose the price.** Set
$U=A^{-1}$ and clear all twenty coordinate denominators by $d$.
The actual integer multiplier $dU$ has scalar pair $(d,\pi(dUC))$.

| $(a,h)$ | denominator bits | primitive value-height margin range | independent pairs |
| --- | --- | --- | --- |
| $(3,6)$ | 11014–11050 | −10226 to −10188 | 6 |
| $(3,12)$ | 36633–36715 | −34124 to −34054 | 15 |
| $(5,6)$ | 16166–16215 | −15395 to −15344 | 6 |

These are fully paid finite failures, not lower bounds for every joint
source construction. Conversely, a retained original-input pair at $a=3$,
$h=12$ has primitive $(V,H)=(2564,2558),(2561,2555)$, hence margins
$6,6$. Its original weighted input bit lengths are $141,142$ and its
unweighted bit lengths are $141,141$. The uniform source-precision minus
triangle-height bounds give only $-2,-1$ for this pair. Actual scalar
cancellation and valuation improve these finite values; a uniform theorem
retaining that gain is open. No global shortest-input claim is made.

**Scalar escape is available at an excessive degree bound.** A generic
adjugate section of the five polynomial equations evaluates onto the
whole actual descent kernel. Its coefficient log height is $O(h+\log h)$,
but the bound $d\le5L$, $L\le31h^2/50$, permits an evaluation price
$31\log_2(a)h^2$, far beyond $\gamma h^2$. This only defeats that
certificate. At $h=6$, the actual degree-104 adjugate pairs, their full
prices and formal identities are retained in L10562's evidence.

## Next quantitative link

The finite low-degree coefficient maps have full row rank at
$(a,h,d)=(3,6,1),(3,12,3),(3,18,6),(5,6,1)$, and their scalar
evaluations add two ranks. At one extra degree, surjectivity gives rational
evaluation onto the actual descent kernel. At $a=3,h=6,d=2$, retained
integral polynomial rows evaluate to rank 75. This is a tested mechanism
for reducing the adjugate degree; its missing input is a coefficient-height
bound for two independent scalar outputs. Rational surjectivity alone pays
neither the denominators of a section nor its height.

The [[research/spine_potential/g1_tower_kill_l527/proportional_gap/scalar_fibers|scalar-fiber construction]]
now identifies a sharper quantitative link. Fixing either held positive-margin
input at h12 and degree four forces coefficient maximum at least 2^993.
Allowing input changes along the same scalar-output line gives explicit
555/554-bit lifts, with their new original-source costs fully paid.
The next bound must control two scalar classes and their integral corrections
jointly, while keeping degree and coefficient height inside L10562's allowance.
The finite repair leaves this route live; it supplies no cofinal estimate.
Actual phase arithmetic remains a separate route with its conditional
irrationality strength and L10558 premise explicit.

## Controls and evidence

Changing $\eta$ negates $C,\rho,R$ and preserves the norms. The result for
the increasing-depth $3x-1$ tape does not exclude its bounded-depth cycles.
At $a=5$, both the phase-rigidity numerical criterion and the polynomial
price allowance fail. Its bank chart is $2^dM\equiv\eta\pmod3$; the
bounded reset $32=25+7$ is retained, along with $8=9-1$ for $3x-1$.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page]]
specifies the exact retained witnesses and complete replay. Every finite
claim above has its finite scope. The unknown cofinal scalar escape and
phase estimates remain gaps.
