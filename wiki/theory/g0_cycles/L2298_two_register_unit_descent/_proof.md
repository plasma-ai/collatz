---
name: theory/g0_cycles/L2298_two_register_unit_descent/_proof
desc: "Two computed registers admit signed-unit descent to their value-ideal minimum; a fixed arbitrary increment need not do so."
tags: []
sources: []
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T01:54:05Z
---

# theory/g0_cycles/L2298_two_register_unit_descent/_proof

***

This proves [[theory/g0_cycles/L2298_two_register_unit_descent/_index|the stated result]] at author scope.

## The unit combination

For nonzero $v,w$, set $A=\operatorname{strip}_{2,3}(v)$,
$B=\operatorname{strip}_{2,3}(w)$, $u=|v|/A$, $z=|w|/B$.
The positive integers $A,B$ are prime to six, and $u,z$ are units.
If $A\ne B$, choose $\epsilon=-1$ when $A\equiv B\pmod3$ and
$\epsilon=1$ otherwise. Then $A+\epsilon B$ is a nonzero multiple
of six. For coefficient vectors $C,T$ with numerators $v,w$, the
actual integral vector

$$
\operatorname{sgn}(v)zC+\epsilon\operatorname{sgn}(w)uT
$$

has numerator $uz(A+\epsilon B)$ and therefore norm at most

$$
\frac{A+B}{6d}\le\frac{\max(A,B)}{3d}.
$$

Primitive division can only lower it further. Replace the larger
register. The sorted pair of positive normalized numerator magnitudes
strictly decreases lexicographically, so the process terminates. At
termination the magnitudes agree. The equal case is not treated as
a zero-valued certificate.

## When the registers form a module basis

Each replacement has a signed unit as its coefficient on the replaced
register, so it is invertible over $R$. Primitive division of a basis
vector cannot contain a nonunit factor if the vector's division stays
in the coefficient module: that would make a basis element divisible
by a nonunit within the module. For integral annular lifts this follows
also from the coefficient-content property of L2297. Thus all
normalizers in this basis case are units and the registers continue
to span the same module.

The evaluated ideal is unchanged. At termination the two values are
unit associates, so either generates that ideal. Its norm is
$\operatorname{strip}_{2,3}(\gcd(v,w))/d$. If one basis evaluation
is initially zero, the other already generates the evaluated ideal;
if every evaluation is zero there is no nonzero value to minimize.
For rank one the same statement is immediate. The argument does not
use a hypothesized denominator greater than one.

For W1 and W2 the lifted-basis replay reaches $1/d$ in 211 and 212
updates. The two-drop comparison reaches $7/6487$ in six updates;
the single-drop comparison already has $7/13$. These are examples of
the uniform algebra, not a proof of a uniform strict denominator
inequality. On the four integer controls the annular minima are
$1,1,35,5$, respectively, so no exclusion is produced.

## A fixed increment has a residue obstruction

Give $e_1,e_2$ the values $1,73/5$. Start at $e_1$ and allow only
$e_2$ as increment. The coefficient of $e_1$ remains an $R$-unit,
including after primitive reduction, because any common integer
factor divides that unit coordinate. Hence every reachable value is

$$
(5u+73t)/5,\qquad u\in R^\times,\quad t\in R.
$$

A nonzero value of norm below one would have numerator an $R$-unit:
the only positive integer below five and prime to six is one.
Reduction modulo 73 would then force $5$ into the subgroup generated
by $-1,2,3$. The exact group has order 36 and is the quadratic-residue
subgroup; $5$ is not in it. The retained finite group computation
checks these statements directly. This excludes every such
fixed-increment sequence.

The full value module nonetheless contains $15e_1-e_2$ of value
$2/5$, norm $1/5$. The two-register algorithm reaches $(115,1)$ and
$(7,1)$ in three updates, both of norm $1/5$. This counterexample is
arithmetic, not a literal closed-cycle counterexample. It does not
refute selection from the whole canonical generating family.
