---
name: theory/g0_cycles/L905_coarse_negative_cycle_burden/_proof
desc: |
  Negative suffixes keep their original word mass. A finite rotation
  and divisibility argument escapes all kernel zeros, yielding the
  necessary exponent and explicit negative minimum consequences.
tags: []
sources: []
created: 2026-10-21T06:29:54Z
updated: 2026-10-21T06:29:54Z
---

# theory/g0_cycles/L905_coarse_negative_cycle_burden/_proof

***

Use the card's definitions. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_negative_shadow_burden|full
construction]] gives the same argument with all intermediate finite
inequalities; the deduction is recorded here as a claim proof.

Choose any negative cycle word `v` of length `a` and weight `k`, at
its minimum absolute value `x0=-M`. Its affine map is
`F_v(x)=rho*x+x0(1-rho)`, with `rho=3^k/2^a>1`.
For large integers `r` choose

\[
 A=16r^2a^2,\quad K=\lceil pA\rceil,\quad
 L=A-ra,\quad h=K-rk,\quad q=3^{rk}.
\]

These cells are deep, have density at least `p`, and satisfy
`(rk)^2<=K`. Their prefix cells are deeper, since deleting an
expanding suffix increases the logarithmic contraction. In a deep
positive real word cell of length `L`, weight `h`, every rotation
class has an odd fixed point at most `h/(3 ln2)<=A`: multiplying
the formal branches gives logarithm at least `ln2`, whereas all
odd points greater than that value would give a smaller logarithm
by `ln(1+t)<t`. Each rotation class has at most `L` elements.
Thus at least `binom(L,h)/L` prefixes `u` have `0<x(u)<=A`.

For `w=u v^r`, write `lambda_u=3^h/2^L` and
`lambda_w=3^K/2^A`. Composition gives

\[
 d_0=x(w)-x_0=
  \frac{\rho^r(1-\lambda_u)}{1-\lambda_w}(x(u)-x_0),
 \quad 1<d_0\le B\rho^r,\quad B=2(A+M).
 \tag{1}
\]

The suffix fixes the actual residue `x0 mod q`. Its original
probability has the falling-factorial lower bound

\[
 \frac{\binom Lh}{\binom AK}
       \ge\tfrac12[p^k(1-p)^{a-k}]^r.                  \tag{2}
\]

Indeed `min(p,1-p)>1/3`, and replacing the factors by their
Bernoulli values loses at most `3(ra)(ra+1)/A<=3/8` in total.

Put `c=3^k`, `b=2^a`, `eta=1/(8(b+c))`, and choose the least
integer `J>=0` with `c^J>B rho^r+4`. Then
`c^J<=c(B+4)rho^r` and `J/r` tends to `gamma<1`.
For sufficiently large `r`,

\[
 J<r,\qquad B2^{-a(r-J)}\le2\eta/3.
 \tag{3}
\]

At rotations `w_j=v^j u v^(r-j)`, put `q_j=c^(r-j)`.
Their distances to the actual integer center are
`d_j=rho^(-j)d_0`, and `d_j/q_j<=2 eta/3<1/2`.
Some `j<=J` has `dist(d_j/4,Z)>=eta`. Otherwise nearest integers
`l_j` satisfy `c l_(j+1)=b l_j`, since the error is less than
`(b+c)eta<1`. Coprimality forces `c^J` to divide `l_0`, while
its size is less than `c^J`. Then `l_0=0` and `d_0<4 eta<1`,
contrary to (1).

For that rotation, with `n_j=floor(q_j/4)`,

\[
 (n_j+1)d_j/q_j=d_j/4+c_jd_j/(4q_j),\quad c_j\in\{1,3\}.
\]

The second term is at most `eta/2`, so the numerator sine has
absolute value at least `eta`. Using `n_j+1<=q_j/2` and
`sin(pi d_j/q_j)<=pi d_j/q_j` yields

\[
 J_{q_j}(\theta_{q_j}(w_j))
       \ge\frac{128\eta^8}{\pi^8}\frac{q_j}{d_j^8}.
 \tag{4}
\]

At every fixed `j`, rotation is a bijection of the word cell. Sum
over `j` before bounding the average, so selected prefixes keep their
original weights even when their good rotations differ. Equations
(1)--(4) give

\[
 \sum_{j=0}^J G_{q_j}(A,K)
   \ge\frac{64\eta^8}{\pi^8 c A B^8(B+4)}
                    q^{e_v-9\gamma}.                 \tag{5}
\]

The denominator is at most a cycle-dependent constant times `A^10`.
Every level `(r-j)k` is in the card's domain. Its assumed upper
bound makes the sum at most `(J+1) C A^d q^epsilon`.
As `A` and `J` are polynomial in `r` while `q=3^(rk)`,
(5) forces `epsilon>=e_v-9 gamma`.

For the minimum consequences put `sigma=-log2(1-p)>1` and
`beta=1+log3(p)+(pc^(-1)-1)log3(1-p)`. Algebra and the negative
cycle product give

\[
 e_v=\beta+\sigma\gamma,\quad
 \beta-\alpha=\frac{\sigma}{600000\ln3},\quad
 \gamma<\frac1{(3M-1)\ln3}.
 \tag{6}
\]

The last inequality follows by multiplying
`(1-1/(3 n_i))^(-1)` over its odd steps, with `n_i>=M`.
If `M>=1600001`, (6), `sigma>1` and `9-sigma<8` give
`e_v-9 gamma>alpha`, a contradiction.

The retained rational logarithm bounds certify `alpha>1/20` and
`ln3>1`. Hence for `M>=268`,

\[
 e_v-9\gamma>1/20-8/(3M-1)>1/25.
\]

At the assumed exponent `1/25`, every negative cycle therefore meets
the integers with absolute value at most 267. The literal finite
checker follows each of them to a point in the separately checked
cycles through `-1,-5,-17`. An orbit starting on a cycle cannot enter
a different cycle. This proves the conditional classification. The
finite check asserts nothing about other negative starting integers,
and the upper-bound hypothesis has not been proved.
