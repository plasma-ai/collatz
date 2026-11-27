---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/real_and_norm_windows
desc: "Real-small pigeonhole output, exact zeros, norm windows and coefficient-dependent limits."
tags: []
sources: []
created: 2026-10-27T07:40:00Z
updated: 2026-10-27T08:08:53Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/real_and_norm_windows

This analysis concerns one complete literal source $x_i=n_i/d$, with
common reduced denominator prime to six. The target still requires an
actual integer source, hence $d=1$; proper rational sources are tests of
proposed stronger suppliers.

## What a box argument proves

Choose $s\ge2$ distinct states, an anchor $x_0$, and
$\Delta=\max_{j>0}|x_j-x_0|$. For an integer $B\ge1$ consider the
$(B+1)^{s-1}$ labelled values

$$
\sum_{j=1}^{s-1} b_j(x_j-x_0),\qquad 0\le b_j\le B.
$$

Their range has length at most $L=(s-1)B\Delta$. If

$$
(B+1)^{s-1}>L+1,
$$

two of these labelled values differ by less than one: otherwise their
increasing order would require range at least $(B+1)^{s-1}-1>L$.
Their coefficient difference is a nonzero zero-sum integer vector $c$,
with $|c_j|\le B$ off the anchor and $|c_0|\le(s-1)B$.

The value may be exactly zero. If it is nonzero, its denominator is prime
to six and $N(c\cdot x)\le|c\cdot x|<1$. Actual primitive division
can only improve the norm. For $s\ge3$ the required coefficient size has
order $\Delta^{1/(s-2)}$ up to constants depending on $s$. This does not
bound the coefficients by three or force nonvanishing.

For $G=\gcd_i(n_i-n_0)$ on this support, the complete zero-sum value lattice
is $(G/d)\mathbb Z$. The real-small vectors span the full zero-sum space
over $\mathbb Q$ exactly when $G<d$. Indeed the zero-value kernel has
rank $s-2$, and a Bézout vector of nonzero value $G/d<1$ supplies the last
direction. Conversely if $G\ge d$, every real-small vector lies in that
kernel. The condition is $G<d$, not merely
$\operatorname{strip}_{2,3}(G)<d$.

[[theory/g0_cycles/L2302_real_small_selector/_index|The two literal counterexamples]]
show why neither more states nor a larger coefficient box removes this
distinction. A non-formal class also does not exclude zero:
[[theory/g0_cycles/L2303_zero_class_kernel/_index|L2303]] gives the exact
zero-class subgroup and an unbounded-denominator family of counterexamples.

## A correct norm window

Choose a positive unit integer $U=2^A3^B$. Impose
$c\cdot n\equiv0\pmod U$ and seek

$$
0<|c\cdot n|<dU.
$$

The restricted image is $\operatorname{lcm}(G,U)\mathbb Z$. A point
exists exactly when $G/\gcd(G,U)<d$. Once $U$ absorbs the two- and
three-parts of $G$, this is $Q<d$, where
$Q=\operatorname{strip}_{2,3}(G)$.

Such a point gives the actual value $c\cdot x=Um/d$ with $0<|m|<d$;
therefore its norm is strictly below one. For the source $(19,31,49)/5$,
$U=6$ repairs the failed real-small window. The reformulation supplies no
new inequality proving $Q<d$. For $d=1$ it is impossible, and for a proper
rational immune source $1<d\le Q$ it is impossible as well. A hypothetical
uniform $3x+1$ theorem supplying it would have to rule out both cases.

## Keeping the affine term in a temporal window

Along an actual window write $x_{i+t}=A_t x_i+B_t$, with $A_t,B_t$
obtained from every literal row. Let $T$ be its exponent sum. For any
integer coefficient vector supported there,

$$
c\cdot x=\frac{\Lambda_c x_i+\beta_c}{2^T},
\qquad \Lambda_c,\beta_c\in\mathbb Z.
$$

If $\Lambda_c=0$, a nonzero value lies in $\mathbb Z[1/2]$ and has
norm at least one. If the value is zero and $\Lambda_c\ne0$, it fixes
the actual input as $x_i=-\beta_c/\Lambda_c$. Finally, if
$|c\cdot x|<1$ and $x_i>2^T+|\beta_c|$, then $\Lambda_c=0$:
otherwise the numerator has absolute value greater than $2^T$.

The last hypothesis retains its coefficient-dependent term. It gives no
coefficient-independent bound $x_i=O(2^T)$. On W1 the literal window
$(1,1,2)$ has $T=4$, and

$$
c=(1073,-715,1074,-1432),\qquad
c\cdot x=(8x_0-11448)/16.
$$

This is real-small and nonzero although $x_0>1431$. The actual hypothesis
$x_0>16+11448$ does not hold. Omitting $\beta_c$ would invalidate the
argument.

## Conditional rounding and fixed-support compression

[[theory/g0_cycles/L2304_five_label_rounding/_index|L2304]] uses an actual
formal translation of value two or six to round an adjacent increment,
then corrects the annular equation on at most five labels. Proper denominator
is exactly what makes its rounded value nonzero. It gives bounded support
but unbounded coefficients, and does not repair the integer case.

Even a successful three-label coefficient vector need not compress into
the original bounded pair-plus-triangle family on those same labels. The
following supports have equal original annular weights. Complete enumeration
of primitive zero-sum coefficient triples with supremum at most 128 gives:

| Source | Fixed labels | First strict coefficient supremum |
| --- | --- | --- |
| W1 | $(1,2,3)$ | 11 |
| W3 | $(0,2,3)$ | 19 |
| W4 | $(1,2,3)$ | 15 |

A same-height pair and a same-height canonical triangle use coefficients
of magnitude at most one and two respectively. Combining them with
multipliers of magnitude at most three gives supremum at most nine before
primitive division. Thus this same-support compression fails. A global
choice of four different labels remains open, and explicit global successes
for these sources are retained elsewhere on the sketch.

## Sign, controls and retained comparisons

For a signed word the positive magnitude source satisfies
$2^{a_i}x_{i+1}-3x_i=\epsilon$, where $\epsilon=\operatorname{sgn}D$.
Negating a positive $3x+1$ orbit gives a negative $3x-1$ orbit, not a
positive $3x-1$ source with the same labelled data. Norms are unchanged
by negation, but the literal positive labelled data still reads the sign
from its rows. No blanket impossibility theorem for sign-sensitive selection
follows from norm symmetry. L2303 also gives a formal signed translation
that changes values within a non-formal class.

The retained comparison asset contains 492 explicitly specified primitive
positive rational sources, not a complete census. Reconstruction verifies
each source's stated denominator and first numerator. Every one has a
strict ordinary pair; their ordinary stripped contents are $1$, $7$ or
$31$. These facts are comparisons only and supply no absence premise.
The exact negative and multiplier-five integer controls stay nonstrict;
zeros are never removed by a norm definition.
