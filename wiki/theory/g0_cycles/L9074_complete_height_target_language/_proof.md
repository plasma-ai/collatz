---
name: theory/g0_cycles/L9074_complete_height_target_language/_proof
desc: "Free initial height represents every positive same-cell admitted target at level A minus K, without supplying a rank descent."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9074_complete_height_target_language/_proof

***

Use [[theory/g0_cycles/L9073_variable_height_divisor_transport/_index|L9073 for the complete numerator and carry transport]].
Since $D>0$, $E=A-K\ge1$. Put $\Delta_i=F_i-S_i$, with
$\Delta_0=\Delta_K=0$. On every cyclic interval, the sum of
$f_i-e_i$ is target excess $\sum(f_i-1)$ minus source excess
$\sum(e_i-1)$. Each excess lies between zero and $E$, so

\[
\max_i\Delta_i-\min_i\Delta_i\le E.
\]

Therefore $h_i=E-\max_j\Delta_j+\Delta_i$ lies in $[0,E]$, has
maximum $E$, is cyclic, and satisfies $f_i=e_i+h_{i+1}-h_i$.
The full-divisor condition supplies its integer carry through L9073.
If the target differs from the source, $\Delta$ is nonconstant,
some height is below $E$, and every carry is positive. If the words
are identical, all canonical heights equal $E$ and the carry is zero.
This proves representation completeness, not the existence of a different
target or a rank improvement.

## Fixed-cut sublanguage and its exact failure

If $h_0=L$, the identity $F_i-S_i=h_i-L$ proves the stated
prefix inequalities and their converse. Increasing $L$ by one sends
$h$ to $h+1$ and $C$ to $2C$, leaving the target unchanged.
Each prefix deficit is at most $E$, so no target enters this subclass
after level $E$. A proper target has $F_i\le S_i$, strict for
at least one interior index; termwise numerator comparison gives
$N(f)<N(e)$.

For the explicit words

\[
e=(1,1,1,2,2,2,2,2),\qquad f=(1,1,2,1,1,2,2,3),
\]

literal numerator recursion gives $D=1631$, $G=1$, and

\[
\min x(e)=10865/1631,\qquad \min x(f)=9145/1631.
\]

The source is cut at its minimum and starts with three ones. Prefix
dominance would force the target's first three exponents all to be one.
No target rotation has that run. Thus every rotation is outside the
fixed-cut subclass at every level, despite $b(e)=5>b(f)=4$.
At level two the free heights and initial carry are

\[
(h_0,\ldots,h_7)=(1,1,1,2,1,0,0,0),\qquad C_0=25170.
\]

They recover the target exactly under its native forcing $1631$.
All intermediate rows are in the retained evidence.

## Original rank, with no hidden class restriction

Any positive same-cell target has $b(f)\le A-K=E$. A binary source
has $b(e)=E$. If the target repeats a shorter primitive word $r$
$s>1$ times, then $E(r)=E/s<E$. Otherwise a strict block decrease
lowers rank; at equal blocks a smaller actual minimum does so.
For a source cut at its minimum, a proper target with $h_0=L$
has $Y_0<X_0$, hence a smaller minimum. Free initial height does
not automatically give this last inequality; it requires its own check.

At actual ordinary forcing, this rank is the well-founded integer
rank $(E,b,m)$. A nontrivial positive unit-three source has
$m\ge3$, so multiplying its orbit ratios gives

\[
3^K<2^A=\prod_i(3+1/x_i)<4^K.
\]

The target cannot be the unit cycle or its repetitions, since those
would require $A=2K$. Rational native labels may be used to check
a specified rank comparison, but do not establish ordinary admission.

For arbitrary positive source exponents, each new block occurs exactly
when $e_i=1$ and $h_{i+1}>h_i$; a previous block disappears exactly
when $e_i>1$ and $h_i-h_{i+1}=e_i-1$. Subtracting these counts
proves the block formula. It need not be negative. Indeed the
[[theory/g0_cycles/L9065_nonbinary_rational_rank_obstruction/_index|retained nonbinary rational counterexample]]
has no lower-rank target even in this complete language. The evidence
reconstructs all 3003 compositions in its cell, all 504 admitted
presentations in 56 rotation classes, using level six; none improves
the native rank $(6,3,4423)$. This replay is a scope check, not a
new ordinary obstruction.
