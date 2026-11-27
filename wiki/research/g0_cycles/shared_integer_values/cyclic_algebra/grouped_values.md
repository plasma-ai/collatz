---
name: research/g0_cycles/shared_integer_values/cyclic_algebra/grouped_values
desc: Coincident-slot weighted averages preserve literal forcing and sometimes produce a shorter integer cycle; differing odd parts remain outside the construction.
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T11:49:59Z
---

# research/g0_cycles/shared_integer_values/cyclic_algebra/grouped_values

Let $K=gk,E=ge$ with $g=\gcd(K,E)>1$ and $\gcd(k,e)=1$.
The original successor is one connected cycle. Define

$$
\delta_i=ie-kS_i,\quad r_i=ie\bmod k,\quad
h_i=(\delta_i-r_i)/k,\quad w_i=2^{-h_i},
$$

$$
F_r=\sum_{r_i=r}w_i,\qquad L_r=\sum_{r_i=r}w_ix_i.
$$

These are the actual grouped forcing and shared values, with no separately
selected matching. At phase $j$, put $r=je\bmod k$, $r'=(j+1)e\bmod k$
and $b^0_j=\lfloor(j+1)e/k\rfloor-\lfloor je/k\rfloor$. The successor
bijection gives

$$
w_{i+1}=2^{e_i-b^0_j}w_i,\qquad
mL_r+cF_r=2^{b^0_j}L_{r'}.
$$

If $F_r=A2^{v_r}$ for one positive odd $A$, then
$y_j=L_r/F_r$, $b_j=b^0_j+v_{r'}-v_r$ satisfy
$my_j+c=2^{b_j}y_{j+1}$, $b_j\ge1$, $\sum b_j=e$ and
$\min y\ge\min x$. If the original $x_i$ are integers and
$\gcd(A,2^e-m^k)=1$, these $y_j$ are integers too.
[[theory/g0_cycles/L8670_grouped_literal_descent/_index|L8670 gives the full
denominator and positivity proof]]. For $m=3,c=1$ this contradicts a
counterexample chosen with least odd period. Without that minimality
argument it is a descent implication, not an exclusion of all input cycles.

The primitive word
$(1,1,1,1,3,1,1,1,1,4,1,1,1,1,5)$, with $K=15,E=24$, has
$F=(2,1,1/2,2,1)$ and collapses to $(1,1,1,1,4)$ with values
$(211,323,491,743,1121)/13$. The original minimum is
$25936331/2428309>5$. These are rational examples demonstrating that the
class is nonempty; they are not asserted to be integer cycles.

Uniform availability is false for arbitrary rational profiles. The
primitive word $(1,1,1,1,1,1,1,1,2,6)$ has $K=10,E=16$,
$\min x=58537/6487>5$ and
$F=(9/8,9/16,5/16,9/8,9/16)$, whose odd parts are $(9,9,5,9,9)$.
For a fixed phase grouping and edge-compatible positive dyadic weights,
changing the proposed output exponents rescales phase weights by powers
of two. Thus it does not change these odd-part ratios. More general
source-dependent or nonlinear operations are not covered by this obstruction.
The native offset-59 cycle through 217 has odd parts $(3,3,1)$; the
offset-13 cycle through 131 has $(13,7,5,13,7)$. Both survive.

When $g=2$, a common odd part is either 1, in which case the word repeats
a $k$-word, or $A=2^t+1$ with $t\ge1$. At every phase the two levels then
differ by $t$. If $X_j,Y_j$ are the actual values at lower and higher
level, respectively, their difference $z_j=2^tX_j-Y_j$ obeys

$$
3z_j+c(2^t-1)=\sigma_j2^{b_j}z_{j+1},\qquad
\prod_j\sigma_j=-1,\qquad \sigma_j=-1\Longrightarrow b_j\ge t+1.
$$

[[theory/g0_cycles/L8671_two_sheet_signed_difference/_index|L8671 derives
this complementary component from the same original rows]]. The signs
record whether the original successor exchanges the two level labels.
This remains usable when the average keeps an odd denominator.
[[research/g0_cycles/shared_integer_values/cyclic_algebra/signed_returns|The signed
graph]] supplies finite exclusions and the next uniform question.

Varying separations need a different coupling. The
[[research/g0_cycles/shared_integer_values/cyclic_return_decoders/_index|actual
return decoders]] construct shorter literal integer cycles for several
such grammars using a common localized affine map and exact cyclic
joining. Their rational controls have integral twisted differences,
so independent exclusion of that component is false. These conditional
constructions enlarge the covered source class; their uniform supplier
remains open.
