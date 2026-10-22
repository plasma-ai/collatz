---
name: theory/g1_tower/L781_tower_mahler_linear_obstruction/_proof
desc: |
  A support-clustering lemma excludes polynomial Mahler relations by a
  unique minimum coefficient valuation. The literal tower satisfies its
  hypotheses, and finite affine systems reduce to such a relation.
tags: []
sources: []
created: 2026-10-20T01:14:12Z
updated: 2026-10-20T01:14:12Z
---

# theory/g1_tower/L781_tower_mahler_linear_obstruction/_proof

***

This is the author-recorded proof of
[[theory/g1_tower/L781_tower_mahler_linear_obstruction/_index|L781]].
All limits of formal series below mean coefficientwise limits. Evaluation
at `2/3` is separately taken in `Q_2`.

## The exponent and valuation lemma

Let `S_j` satisfy the general hypotheses on the card. Suppose that

\[
 \sum_{a=0}^m P_a(x)H(x^{b^a})=Q(x),\qquad
 H(x)=\sum_{j\ge0}2^jx^{S_j},                         \tag{1}
\]

and some `P_a` is nonzero. Clear rational denominators, so all polynomial
coefficients are integers. Let `J` be the largest index with `P_J!=0`;
fix a nonzero coefficient `c` of `x^ell` in `P_J`. Let `D` bound all
degrees of the nonzero `P_a`. Write `v_min` for the minimum 2-adic
valuation of their nonzero integer coefficients, and set
`R=v_2(c)-v_min>=0`.

Examine the coefficient of degree

\[
 n_i=b^J S_{k_i}+\ell.                               \tag{2}
\]

For large `i`, this exceeds `deg Q`. Because the consecutive support
gaps tend to infinity, the only term from `P_J H(x^(b^J))` at (2) is
`c 2^(k_i)`. Indeed a second such term would require two distinct support
exponents at distance at most `D/b^J`; early support exponents are too
small to contribute once `i` is large.

A contribution from a smaller dilation `a<J`, with coefficient `c_(a,t)`
at polynomial degree `t`, must satisfy the exact exponent relation

\[
 b^aS_h+t=b^JS_{k_i}+\ell,
 \quad\hbox{so}\quad
 S_h=b^{J-a}S_{k_i}+(\ell-t)/b^a\ge2S_{k_i}-D.       \tag{3}
\]

The clustering hypothesis and `S_(k_i)->infinity` give
`S_(k_i+R)<2S_(k_i)-D` for all sufficiently large `i`. Thus every (3)
has `h>k_i+R`. Its coefficient has valuation

\[
 v_2(c_{a,t}2^h)\ge v_{\min}+h
     >v_{\min}+k_i+R=v_2(c2^{k_i}).                  \tag{4}
\]

There are only finitely many polynomial terms. If there are no lower
contributions the selected coefficient is already nonzero; otherwise
(4) makes it the unique term of least valuation. Factoring that power of
two leaves an odd integer plus even integers, so the coefficient cannot
vanish. This contradicts (1). The case `J=0` has no lower contributions
and uses only the gap argument. Therefore all `P_a` vanish, and then
`Q=0`.

This proof locates the obstruction in the exponent relation (3): for any
fixed upper bound on the index difference it eventually has no solution
near the chosen block starts. Fixed polynomial coefficients have bounded
valuation differences and therefore cannot compensate for the required
unbounded index difference. Signs and exact exponent coincidences at
distant indices are allowed throughout.

## The literal tower satisfies the hypotheses

For one block suppress `i`. All intermediate headrooms before stopping
exceed `kappa>=50`, so every `D_h` is positive, the headroom strictly
decreases, and the loop stops. Since the headrooms decrease, the
`D_h` are nonincreasing in construction order. Every window run satisfies

\[
 D_h\ge\left\lfloor\frac{\kappa_i-3}{5}\right\rfloor,
\]

and the anchor `L_i` satisfies the same bound. Consequently the run
lengths in word order tend to infinity; so do the consecutive `S` gaps.

The displayed floor recurrence gives

\[
 u_h\ge\frac35u_{h-1}-\frac45,
 \qquad
 u_h+2\ge\left(\frac35\right)^h(3L_i+2).             \tag{5}
\]

For any fixed integer `h`, the right side minus 2 eventually exceeds
`kappa_i=25(i+1)`. If `r_i<=h`, applying (5) at `r_i` would contradict
`u_(r_i)<=kappa_i`. Hence `r_i->infinity`.

Inverting the first inequality of (5) and iterating backwards from the
terminal headroom yields, whenever the indices exist,

\[
 u_{r_i-h}+2\le\left(\frac53\right)^h(\kappa_i+2).
                                                               \tag{6}
\]

Let `k_i=a_i` be the first run index of block `i`. For a fixed `R`, take
`i` large enough that `r_i>R+1`. The first `R+1` word-order runs are
then all window runs. From `D_h< u_(h-1)/5`, (6) bounds their sum by

\[
 \frac{\kappa_i+2}{5}
     \sum_{h=1}^{R+1}\left(\frac53\right)^h=O_R(i).  \tag{7}
\]

Earlier anchors alone give

\[
 S_{k_i}\ge\sum_{h<i}L_h=L_i-32.                    \tag{8}
\]

Thus `0<=S_(k_i+R)-S_(k_i)=O_R(i)` while `S_(k_i)` grows at least
exponentially. The ratio tends to 1. Also `k_i->infinity`, since every
earlier block contributes runs. This verifies every hypothesis of the
lemma directly from the construction, without the tower's H1 proof.

The threshold in (7) is essential. For example, at block 10 the shift
`R=12` reaches beyond its eleven window runs, and
`S_(k_10+12)-2S_(k_10)=566`. No assertion about all finite block starts
has been substituted for the eventual bound.

## Signed telescoping and evaluation

With one leading zero and one zero between runs, run `j` starts at
`t_j=S_(j-1)+j+1`. Its contribution to `C_N/3^(O_N)`, at any later
completed-run endpoint, is

\[
 \frac{2^{t_j}}{3^{S_{j-1}}}
       \left(1-\left(\frac23\right)^{d_j}\right)
 =2^{j+1}\left(x^{S_{j-1}}-x^{S_j}\right)_{x=2/3}.  \tag{9}
\]

This follows by summing the geometric contributions of its individual
one-steps in `C_(N+1)=3^(w_N)C_N+w_N 2^N`.
For any `0<=a<=b`, collection gives the polynomial identity

\[
 \sum_{j=a}^b2^j(x^{S_{j-1}}-x^{S_j})
  =2^a x^{S_{a-1}}+\sum_{j=a}^{b-1}2^jx^{S_j}
       -2^b x^{S_b}.                                \tag{10}
\]

The terminal negative term must be kept at a finite cutoff. Specifically,
at `N=S_n+n+1`, the end of run `n`,

\[
 \frac{C_N}{2\,3^{S_n}}
 =1+\sum_{j<n}2^j(2/3)^{S_j}-2^n(2/3)^{S_n}.        \tag{11}
\]

The terminal term has valuation `n+S_n=N-1`, tending to infinity.
The terms defining `H_*(2/3)` have valuations `j+S_j`, also tending to
infinity. Hence (11), with `nu=-lim C_N/3^(O_N)`, proves

\[
 -\nu(w^*)/2-1=H_*(2/3).                            \tag{12}
\]

Formally the terminal monomial in (10) tends to zero as its degree tends
to infinity. Thus `sum_i F_i=1+H_*`. Grouping `q` consecutive blocks,
starting at `a`, changes this total only by the finite polynomial
`sum_(i<a)F_i`. These regroupings are valid both formally and at `2/3`:
the omitted run terms' valuations tend to infinity. This proves the
interface for every fixed `q`, including all ten specified starts for
`q=1,2,3,4`.

To trace the odd-branch constant, replace it by `c` in the carry
recursion. Then `C_N^(c)=cC_N`, every term in (9)--(11) is multiplied by
`c`, and `-nu_c/2=c+cH_*(2/3)`. In particular deletion (`c=0`) rebuilds
zero carry and zero carry-derived series. It does not leave a nonzero
seed series to which a value theorem could be applied. No such theorem
is used here.

## Eliminating finite auxiliary states

Suppose `G` has `d>=1` components and satisfies the affine system on the
card. Put `G_j=G(x^(b^j))`, with the same notation for substituted
coefficient matrices. Forward iteration, requiring no inverse matrix,
expresses each `G_j`, `0<=j<=d`, as a rational vector plus a rational
matrix times `G_d`. Therefore, writing `H_j=H_*(x^(b^j))`,

\[
 H_j=\rho_j+U_jG_d,\qquad
 \rho_j\in\mathbb Q(x),\quad U_j\in\mathbb Q(x)^{1\times d}.
                                                               \tag{13}
\]

The `d+1` rows `U_j` are linearly dependent over `Q(x)`. Choose a
nonzero tuple `lambda_j` annihilating them. Then
`sum_j lambda_j H_j=sum_j lambda_j rho_j`. Clearing all rational
denominators gives a nontrivial polynomial relation forbidden by the
lemma. If `d=0`, the output is rational and the lemma with `m=0`
already excludes it. A rational affine output for a grouped total gives
one for `H_*` by subtracting its finite prefix and its constant.

This also includes equations using a finite collection of dilations
`b,...,b^K`. For a system
`G=P+sum_(k=1)^K A_k G(x^(b^k))`, introduce the `K` vector states
`V_h=G(x^(b^h))`, `0<=h<K`. The first row is
`V_0=P+sum_k A_k V_(k-1)(x^b)` and the other rows are
`V_h(x)=V_(h-1)(x^b)`. This is a first-order affine system at base `b`,
so the same elimination applies. Unrelated multiple bases are not
covered by this conversion.

The obstruction is entirely formal. Evaluating a non-Mahler series at a
rational point need not give an irrational number. Thus neither (12)
nor the absence of a functional equation settles seed nonintegrality.
