---
name: theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_proof
desc: |
  Positive deposits in the x+1 coordinate give the exact bridge
  identity and its lower bound. Cofinal H2 checkpoints and unbounded
  depths select actual run pairs with unbounded bridge defect.
tags: []
sources: []
created: 2026-10-20T21:30:00Z
updated: 2026-10-20T21:30:00Z
---

# theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_proof

This proves [[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_index|L882's
bridge identity, growth bound and cofinal selection]].

## The positive deposit coordinate

Put `U=x+1`. The two shortcut branches become

\[
 U\longmapsto\frac{3U}{2}\quad(x\text{ odd}),\qquad
 U\longmapsto\frac{U+1}{2}\quad(x\text{ even}).       \tag{1}
\]

For a binary word `h=(h_0,...,h_(L-1))` with weight `J`, define

\[
 Q_h=\sum_{\substack{0\le i<L\\h_i=0}}
       2^i3^{\sum_{i<j<L}h_j}.                         \tag{2}
\]

Composing (1) gives

\[
 U_{\rm out}=\frac{3^JU_{\rm in}+Q_h}{2^L},\qquad
 Q_h=c_h+2^L-3^J.                                     \tag{3}
\]

The empty word has `Q=0`. For a concatenation `ab`, the same formula
gives

\[
 Q_{ab}=3^{|b|_1}Q_a+2^{|a|}Q_b.                     \tag{4}
\]

Every summand in (2) is positive. Thus `Q_h=0` exactly for an
all-one word, including the empty word. If `h` begins in zero, the
`i=0` term is odd and all other terms are even. The deposit after
the first step equals one. At a subsequent position
`i>=1`, appending zero adds `2^i`, and appending one multiplies the
deposit by three. Induction gives a deposit at least `2^i-1`
after `i` steps: the zero update gives `2^(i+1)-1`, and the one
update is at least that value since `3(2^i-1)>=2^(i+1)-1` for
`i>=1`. Consequently

\[
 Q_h\text{ is odd},\qquad Q_h\ge2^L-1>0.              \tag{5}
\]

The bound is sharp on the all-zero word. No last-bit condition is
needed for (5). There is no general coprimality with three: `h=00`
gives `Q_h=3`.

## Actual odd runs and a pd separator

At a maximal odd-run start `a`, write `x_a+1=2^dm`, with `m`
positive and odd. Formula (1) shows that the next `d` steps are
odd and

\[
 x_{a+d}+1=3^dm.
\]

The point at time `a+d` is even. If `b` starts a later maximal
odd run, its predecessor is even as well. Hence the actual bridge
from `a+d` through `b-1` begins and ends in zero. Applying (3)
with `x_b+1=2^{d'}m'` gives

\[
 2^{L+d'}m'-3^{J+d}m=Q_h.                            \tag{6}
\]

Suppose `a+d<=k<b`, `pd(k)`, and `d_k<=V`. Applying the pd
inequality to the future time `b` yields

\[
 3d'\le3d_k+2(b-k)\le3V+2L.
\]

Thus `L>=ceil(3(d'-V)/2)`. Combining this with (5) proves the
stated exponential lower bound when `d'>V`.

## Cofinal selection on one fixed orbit

Assume H2 with one fixed finite `V`, and assume unbounded odd depths.
Every finite time prefix has a finite maximum depth, so the odd
depths are unbounded in every tail. Within an odd run the depth
decreases by one at every step, by (1). Therefore maximal odd-run
starts also have unbounded depths in every tail.

Choose any maximal odd-run start `a_0`. Given a selected start
`a_j` and its depth `d_j`, use H2 to choose a pd point `k_j`
with `k_j>=a_j+d_j` and `d_(k_j)<=V`. Then choose a later
maximal odd-run start `a_(j+1)>k_j` with

\[
 d_{j+1}>\max(d_j,V,j+1).
\]

Both choices exist by the two cofinal hypotheses. The selected runs
are disjoint; the connecting words may contain unselected runs.
For each consecutive selected pair, the preceding section gives

\[
 Q_{h_j}\ge
 2^{\lceil3(d_{j+1}-V)/2\rceil}-1\longrightarrow\infty.
\]

This construction uses neither divergence nor NT. It provides no
bound on the odd cores `m_j`, and no relation converting these
one-letter repetitions into a growing mechanical-word inventory.

## Identification with the signed bridge

For the word `1`, the data are `(A,K,c,delta)=(1,1,1,-1)`.
An actual run of length `d` has signed lift
`(-x_a-1)/2^d=-m`. Substituting both parent words as `1` into
the general bridge defect gives

\[
 W=-3^J+c_h+2^L=Q_h,
\]

and its signed identity is exactly (6). Thus bounded defect fails
on this selected inventory whenever its hypotheses hold. Since
the parent coordinates stay equal to one, this statement is distinct
from the large-coordinate arithmetic finiteness theorem.
