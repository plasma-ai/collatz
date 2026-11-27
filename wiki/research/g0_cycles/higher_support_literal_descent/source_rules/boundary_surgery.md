---
name: research/g0_cycles/higher_support_literal_descent/source_rules/boundary_surgery
desc: "Actual source boundaries give exact literal splice admission; disjoint commutator defects admit coupled native descent."
tags: []
sources: []
created: 2026-10-28T11:25:56Z
updated: 2026-10-28T11:25:56Z
---

# research/g0_cycles/higher_support_literal_descent/source_rules/boundary_surgery

***

This proves [[theory/g0_cycles/L2575_literal_boundary_gluing/_index|L2575]].
Use the [[research/g0_cycles/higher_support_literal_descent/source_rules/modular_contraction|literal word convention]] for odd $m>1,b$.
Every constructor below takes actual source arcs before forming its target.

## Four-boundary gluing

Keep two nonempty source arcs $P,Q$ in cyclic order, separated by nonempty
deleted arcs. Their four distinct shortcut boundaries are $x_0\to x_1$ and
$x_2\to x_3$, and their lengths and weights are $(a,k)$ and $(c,l)$. Thus

$$2^ax_1=m^kx_0+bC(P),\qquad 2^cx_3=m^lx_2+bC(Q).$$

Assume the kept word has at least one one. Put $d=2^{a+c}-m^{k+l}$.
Since $C(PQ)=m^lC(P)+2^aC(Q)$, its literal cyclic root is

$$
y_0=\frac{-m^{k+l}x_0+m^l2^a(x_1-x_2)+2^{a+c}x_3}{d}
=x_0+\frac{2^a\bigl(2^c(x_3-x_0)+m^l(x_1-x_2)\bigr)}{d}.
$$

The target is the unique cyclic root of $PQ$; the word proves every target
parity, edge and seam. Its positivity requires $bd>0$, and original primitive
rank and nontriviality are separate checks. This identity does not fit a
previously chosen numerical target.

For an ordinary source, $d$ is odd, so exact integer admission is

$$d\mid 2^c(x_3-x_0)+m^l(x_1-x_2).$$

For source conductor $q$ and desired grid $q_0\mid q$, set $X_i=qx_i$.
Exact admission to denominator dividing $q_0$ is divisibility of the first
formula's integer numerator, with $X_i$ substituted, by $|d|q/q_0$.
This is the entire condition, including all prime powers and forcing.

For $w=(1^{12},2,3,7)$, keep shortcut arcs $[10,15)$ and $[16,19)$.
The result is binary $11101010$, odd word $11222$, counts $(5,8)$.
If $Y$ is the intermediate block boundary, both incident equations are

$$32Y=81y_0+73,\qquad 8y_0=3Y+2.$$

Hence $y_0=283/13$, $Y=746/13$, and the odd target phases are
$(283,431,653,493,373)/13$. The actual source has conductor
$2428309=13\cdot186793$ and primitive odd period 15; the target conductor
is 13 and its primitive odd period is 5. In actual odd source phases,

$$y_0=\frac{-507x_{10}+176x_{11}+72x_{13}+192x_{14}}{13}.$$

The four source numerators are
$(971171603,1457971559,1641735697,615954425)$ over $2428309$.
To derive this expression, the shortcut boundary law has coefficients
$(-243,96,-96,256)/13$ at shortcut indices $(10,15,16,19)$.
At the latter three indices substitute
$X_{15}=(3x_{13}+1)/2$,
$X_{16}=(3x_{13}+1)/4$ and
$X_{19}=(3x_{14}+1)/4$, where $X$ denotes shortcut phases in this sentence.
The constant 88 is then $88(2x_{11}-3x_{10})$.
Thus four actual odd phases, both block equations and full closure are retained.

Separate pointwise return guards are not necessary. The ordinary offset-59
source $(1,3,2,1,1,2,5,1,1,4,7)$ has coprime counts $(11,28)$.
Keeping $[0,1)$ and $[3,12)$ gives $d=295$, boundary values $(1,31,38,104)$,
and two defects $-7,103$, neither zero modulo 295. Nevertheless

$$486(-7)+1024(103)=102070=295\cdot346.$$

The coupled law gives root 347 on an ordinary six-cycle of maximum 571.
This is an ordinary control showing why independent defect cancellation is
too restrictive; it is not a unit-forcing existence theorem.

## Disjoint commutators

For adjacent blocks $P,Q$ with the above counts, let
$d_P=2^a-m^k$, $d_Q=2^c-m^l$. Direct composition gives

$$\delta=C(QP)-C(PQ)=d_QC(P)-d_PC(Q).$$

At three actual boundaries $x_0\to x_1\to x_2$ this is

$$b\delta=-d_Qm^kx_0+(2^{a+c}-m^{k+l})x_1-d_P2^cx_2.$$

A swap preserves the length and weight of its interval. Consequently,
several disjoint swaps have exactly additive carry defects, with weights
$2^{\text{earlier length}}m^{\text{later weight}}$ unaffected by the other
swaps. There are no interaction terms. If the original word is admitted on
the requested grid, its changed word is admitted precisely when the sum is
zero modulo $|D|/\gcd(|D|,|b|q_0)$. For an ordinary unit source this
modulus is the entire $|D|$. Rank still requires a separate check.

Take the primitive eight-source $11311213$, with $D=1631=7\cdot233$ and
odd phases $(1807,2827,4357,1663,2611,4033,3083,4741)/233$.
Cyclic cuts $(1,2,4,6,12,13)$ give blocks

$$1\mid10\mid01\mid110110\mid0\mid1.$$

Swap the first two blocks and the fourth and fifth. The weighted defects
are 1458 and 8160, with separate residues 2 and 5 modulo 7. Neither move
alone is admitted; together they give $12121222$, primitive odd period 8,
maximum $4201/233<4741/233$. At this cut origin the carry increases from
19789 to 29407, so the root increases from $2827/233$ to $4201/233$.
A decrease at a selected origin is not necessary for a decrease of the
cyclic maximum. Here 7 is the full native modulus; it is not the ordinary
modulus 1631.

This repairs an exact deletion obstruction for that source. A proper deletion
has $A'<13$. If $K'=8$, its determinant is negative. In the wider box
$K'<8,A'\le13$ no positive determinant is divisible by 233, and complete
enumeration of the literal words finds only trivial targets of conductor
dividing 233. Thus even arbitrary deletion support in this box supplies no
nontrivial native target. Count-preserving coupled swaps fall outside that box.

## Complete finite control classes

The evidence enumerates all one- or two-arc deletions by cyclic cut sets,
all pairs of disjoint adjacent-block swaps with nonempty separating blocks,
and every qualifying removal from one one-run and one zero-run. For swaps,
six nonempty cyclic blocks are cut and blocks 1/2 and 4/5 are exchanged;
three distinct cyclic choices cover the separating gaps. Each target is
checked for full admission, positivity, nontriviality and lower original rank.
Deletion targets are deduplicated by their primitive cyclic word.

| Source / requested grid | One/two-arc lower cycles | Paired-swap lower cycles | Guarded-run lower cycles |
| --- | --- | --- | --- |
| $(1^{12},2,3,7)$ / 13 | 5 | 0 | 0 |
| $(1^{12},2,3,7)$ / 1 | 0 | 0 | 0 |
| $11311213$ / 233 | 0 | 1 | 0 |
| $3x-1$ through 5 | 0 | 0 | 0 |
| $3x-1$ through 17 | 1 | 0 | 0 |
| $5x+1$ through 13 | 1 | 0 | 0 |
| $5x+1$ through 17 | 1 | 0 | 0 |
| $5x+1$ through 1 | 0 | 0 | 0 |
| offset 59, word $111313$ | 0 | 2 | 0 |
| offset 59, word $121213$ | 0 | 0 | 0 |
| offset 59, eleven-phase source above | 5 | 0 | 0 |
| offset 31, word $(3,1,2,2,3,1,4,1,3,1,1,1)$ | 0 | 0 | 0 |
| negative conjugates of the two $3x-1$ cycles | 0 | 0 | 0 |
| trivial positive unit cycle | 0 | 0 | 0 |

The $3x-1$ descent ends in $(5,7)$; both $5x+1$ descents end in $(1,3)$,
whose terminality under the tested operations is also checked. Full source
words and exact search bounds are in the [[research/g0_cycles/higher_support_literal_descent/source_rules/evidence/_index|evidence]].
No even-even restriction discards a coprime control. These finite facts leave
the [[research/g0_cycles/higher_support_literal_descent/source_rules/_index|ordinary unit-source supplier]] open.
