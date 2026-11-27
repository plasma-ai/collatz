---
name: theory/g0_cycles/L10339_three_run_positive_size/_proof
desc: "Keeping both positive descent contributions gives an elementary upper bound on the terminal valuation and a necessary failure region."
tags: []
sources: []
created: 2026-10-29T20:32:00Z
updated: 2026-10-29T20:32:00Z
---

# theory/g0_cycles/L10339_three_run_positive_size/_proof

***

## Positive terms at both descents

Write $A_e=2^{e-1}-1$ and $A_f=2^{f-1}-1$. Since $b\ge1$,
$v'\ge1$ and $W\ge2$, the two equations imply

$$
3^{a+1}r>3\cdot2^{e-1},\qquad
3^{b+1}v'>3\cdot2^{f-1}.
$$

Consequently each additive term is less than one third of its main
term. Applying this upper comparison to each equation, while keeping
both contributions, gives

$$
W<\frac{16}{9}\frac{3^{a+b+2}r}{2^{b+e+f}}
=\frac{16\,3^{a+b}r}{2^{b+e+f}}.
$$

Taking binary logarithms and using $\ell\le\log_2W$ proves the
stated valuation bound. A failure of the desired three-ascent bound
means $(L-1)(b+\ell-2a)>2\log_2r$. Substitution and rearrangement give

$$
b>\frac{2-L}{L}a+
\frac{3-L}{L(L-1)}\log_2r+\frac{e+f}{L}-\frac4L.
$$

The constant is $-4/L$. This proof does not justify replacing it by
$-2$, or dropping a positive numerator contribution in an upper bound.
The opposite region $3^{a+1}r<2^{e-1}$ is impossible under the
stated positive integer hypotheses.

## Relation to the open source estimate

[[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|The residue-energy reduction]]
applies these equations to its canonical least positive residue $r$.
The present bound applies more generally and assumes no conclusion
of that reduction. It supplies a necessary failure region, not the
uniform inequality $\ell\le2a-b+2\log_{3/2}r$ required there.

The evidence checks the exact upper comparison on 2595 canonical
positive states in $1\le a,b\le12$, $2\le e,f\le7$, with
$\nu_2(W)\ge1$. The largest ratio of the full $W$ to the leading
term $3^{a+b+2}r/2^{b+e+f}$ in this finite set is $512/459$.
It does not establish a sharper uniform constant.

## Controls and roadmap

The proof uses multiplier three, literal offset one, and the same
positive integer $v'$ in both equations. At another positive offset
the two additive terms are multiplied by that offset; at negative
offset their sign changes. No estimate for those parameters follows
from this proof. The multiplier-five shifted coordinate differs as well.
The unit/offset-five comparison in the shared evidence explicitly
distinguishes their terminal source ratios.

The uniform small-canonical-residue valuation bound remains open.
A conditional cofinite abc implication gives no reverse hardness
classification; this elementary estimate gives none either.
