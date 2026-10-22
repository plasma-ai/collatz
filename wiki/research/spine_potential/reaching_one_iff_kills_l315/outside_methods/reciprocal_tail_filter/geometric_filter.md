---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/geometric_filter
desc: |
  Literal constant zero blocks create reciprocal poles and large finite
  reciprocal errors. Summing adjacent pointed ranks cancels their periodic
  part exactly; the resulting value has priced binary content and a changed
  ternary residue, and remains large on natural pd-profile completions.
tags: []
sources: []
created: 2026-10-21T14:43:17Z
updated: 2026-10-21T14:43:17Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/reciprocal_tail_filter/geometric_filter

***

This author-recorded construction by Plasma AI tests the proposed
[finite real-tail estimate](finite_remainders.md), then an exact
repair that cancels its geometric factor. The target remains the
whole positive-natural H1 exclusion. The arguments distinguish an
infinite positional H1 control from actual natural finite controls.

## Real convergence does not make the reciprocal small

Let an even-exit word begin `0^g 1^b 0`, with `g>=2`, `b>=1`.
Its literal series has

\[
F(X)=A_g(X)+O(X^{g+b}),\qquad
A_g(X)=\sum_{i=0}^{g-1}(3X)^i.
\]

For `1<=q<=g+b`, the finite reciprocal `P_q=[1/F]_<q` is
therefore the same truncation of

\[
\frac1{A_g(X)}=\frac{1-3X}{1-(3X)^g}.
\tag{1}
\]

The degree-`j` coefficient is `3^j` for `j=0 mod g`, `-3^j`
for `j=1 mod g`, and zero otherwise. Set `rho=2/3` and
`d_g=2^g-1`. Write `q=kg+r`, `1<=r<=g`. Direct summation gives

\[
d_gP_q(\rho)=
\begin{cases}
1+(d_g-1)2^{kg},&r=1,\\
1-2^{g(k+1)},&2\leq r\leq g.
\end{cases}
\tag{2}
\]

If the positive real series converges, `F(rho)>=d_g`. For `r=1`,
the reciprocal error `E_q=P_q(rho)F(rho)-1` is at least
`(d_g-1)2^(kg)>=2^q`. For the other phases it is negative and
has magnitude at least `2^(g(k+1))>=2^q`. Thus

\[
\boxed{|E_q|\geq2^q\quad(1\leq q\leq g+b).}
\tag{3}
\]

This is conditional on convergence of `F`, not on a numerical
estimate for its unseen tail. It applies in particular to any
positive natural H1 tail with the stated prefix, using the
existing real-convergence input. A larger whole-future pd floor
does not change (3). It can make a normalized tail small while
the reciprocal error is large in absolute value.

There are literal infinite H1 words with this obstruction. Fix
`g>=2`, `D>=25g`, and concatenate

\[
1^D0^g\,1^{D+1}0^g\,1^{D+2}0^g\cdots .
\tag{4}
\]

Let `D_i=D+i` and `t_i` be the start of run `i`. The run-peak
scores `S_i=3D_i-2t_i` satisfy

\[
S_i-S_{i+1}=2D_i+2g-3>0.
\]

The peak after each zero block dominates every point of that
block, since `3(D_i+1)>2g`. Inside run `i`, exactly the first

\[
p_i=\left\lfloor\frac{2D_i+2g-3}{5}\right\rfloor+1
\tag{5}
\]

positions are pd. Their smallest depth is
`A_i=D_i-p_i+1`, which tends to infinity. These facts compare
against all later peaks, since those peaks strictly decrease.
Thus (4) satisfies the full implication-form H1, and every run
has more than `D_i/25` initial pd points.

At the even exit of a run of depth `E`, its series factors as

\[
F_E(X)=A_g(X)Q_E(X),\qquad
Q_E(X)=\sum_{j\geq0}3^{gj}X^{k_j},\quad
k_j=j(E+g+1)+j(j-1)/2.
\tag{6}
\]

The quadratic exponents make `Q_E` analytic for `|X|<1`.
All the nontrivial `g`-th roots of unity, divided by three,
are zeros of `A_g` and hence of `F_E`. Its reciprocal Taylor
series has radius at most `1/3`, and cannot converge at `2/3`.
For `g=2` the pole is already at the real point `-1/3`.
Nevertheless, with `a=3^g rho^(E+g+1)<1`,

\[
d_g\leq F_E(\rho)\leq\frac{d_g}{1-a}<\infty.
\tag{7}
\]

Indeed consecutive summands of `Q_E(rho)` have ratio
`3^g rho^(E+g+1+j)<=a`. No positive natural decoder for (4)
is asserted. Equations (4)--(7) refute the proposed reciprocal
convergence implication from literal coefficients, positional H1
and positive real convergence alone. Equation (3) separately
prices the same local obstruction when natural realization and
real convergence are hypotheses.

## Cancel the geometric contribution in the actual integers

Use the [pointed-panel conventions](finite_remainders.md). Assume
the bridge from `e=3^A u-1` to `z+1=2^E v` is exactly `0^g`,
and the next bridge, from `f=3^E v-1`, is `0^g` followed by an
odd run of depth `E+1`, with start core `w`. Thus

\[
3^A u+d_g=2^{E+g}v,\qquad
3^E v+d_g=2^{E+g+1}w.
\tag{8}
\]

Both equations keep the literal positive carrier. Consider the
original integers `j_q,...,j_(q+g-1)`, of total ranks `q+1,...,q+g`.
Require pd status separately for their rows. The following bounds
suffice for zero convolution boundary and for the reciprocals to
remain in the range (1):

\[
q+2g-3\leq E-A,\qquad q+g-1\leq E+g+1.
\tag{9}
\]

Here `G=A_g-1`, so `G(rho)=d_g-1`, and the same-value identity is

\[
2^{l+1}j_l=C-B(d_g-1)P_l(\rho),\quad
C=2^{E+g}v-(d_g-1),\quad B=3^Ev.
\tag{10}
\]

Write `P_l(rho)=(1+s_r 2^(kg))/d_g` in the phases of (2).
Then `j_l` is the sum of a multiple of `2^(-l-1)` and a
period-`g` term. The latter has zero sum over a complete period:

\[
\frac{d_g-1}{2}-2^g\sum_{r=2}^g2^{-r}=0.
\]

Summing (10) over `g` consecutive ranks therefore gives

\[
\sum_{i=0}^{g-1}j_{q+i}
 =\frac{d_gC-(d_g-1)B}{2^{q+g}}
 =2^{E-q}U,
\quad U=d_gv-2(d_g-1)w.
\tag{11}
\]

The second equality uses both equations (8). This is an exact
integer filter on the original determinants, not an upper bound.
The matrix rank is allowed to vary only within a range whose pd
status has separately been proved.

Put `c=v_3(d_g)` and assume `A>c`. Each original rank has
`2^(l+1)j_l=1 mod 3^A`. Consequently

\[
2^{E+g}U\equiv d_g\pmod{3^A},\qquad v_3(U)=c.
\tag{12}
\]

Also `U` is odd, since `d_g,v` are odd and its second term is
even. Hence the complete binary and ternary content of (11) is
`2^(E-q)3^c`. After removing it, the same remaining integer is

\[
K=U/3^c\ne0,\qquad
2^{E+g}K\equiv d_g/3^c\pmod{3^{A-c}}.
\tag{13}
\]

Its lower threshold is the least absolute representative of
`(d_g/3^c)2^(-(E+g))` modulo `3^(A-c)`. The former threshold
`ell_(q+1)` cannot be reused. Every allowed starting rank in (11)
leaves exactly the same `K`; changing `q` only changes binary
content. No assertion about additional arbitrary divisors of `K`
is made without transporting their own residue and nonvanishing.

For `g=2`, this specializes to

\[
K=v-4w/3,\qquad
(j_q+j_{q+1})/3=2^{E-q}K,\qquad
2^{E+2}K\equiv1\pmod{3^{A-1}}.
\tag{14}
\]

Thus even the simplest pole removal spends one ternary exponent
as well as the displayed binary content.

## Actual natural controls after all these costs

For integers `g>=2`, `D>=25g`, and `b>=3`, take the finite word

\[
v_{D,g,b}=1^D0^g\,1^{D+1}0^g\cdots0^g1^{D+b-1}.
\tag{15}
\]

Use
[[theory/g1_tower/L829_finite_pd_profile_completion/_proof|L829's congruence completion]]
with total one-count `O`, word length `L`, padding `H=3O`, and seed
`[-C_v (3^O)^(-1)]_(2^(L+H))`. It is a positive natural seed,
realizes every prescribed branch, and its endpoint after the
padding is at most `3^O`. The bound
`8(27/64)^O(27/32)^k<1` controls the entire unseen future.
Thus the pd decisions through `L` are exactly the finite score
decisions, without a termination assumption.

For every `i<=b-3`, use the last pd point in run `D_i=D+i`
and the next run of depth `E=D_i+1`. Their old depth is
`A=D_i-floor((2D_i+2g-3)/5)`, by (5). Their score drop is
`(2D_i+2g-3) mod 5`, and the two bridges in (8) are actual.
All the first `q0=ceil(E/25)` points of the later run are pd.
The elementary bounds `D_i>=25g` give `A>c` and
`q0+g-2<=E-A`. Thus all original panel indices `1<=l<=q0` have zero
convolution boundary and the stated reciprocal, and every
`q` with `q+g-1<=q0` gives a certified filter (11).

Their carriers are large for a proved reason. Since the first
padding state is at least `2^H`, the natural growth inequality
`T(x)+1<=(3/2)(x+1)` gives, at any of these run starts,

\[
v\geq2^{H-L-E}\geq2^{H-2L}>3^A.
\tag{16}
\]

For the last inequality, `L=O+g(b-1)` and
`O=bD+b(b-1)/2`, so

\[
H-2L=O-2g(b-1)\geq2(D+b-1)\geq2A.
\]

The first inequality holds at `b=3,D>=25g` and increases with
`b`: its increment is `D+b-2g-2>0`. Finally `2^(2A)>3^A`.
The estimate is only used on the finite natural completions.

Since `E>=25g+1`, `(3/2)^E>2^(g+2)`. Substituting the second
equation (8) into `U` gives

\[
U=\left(d_g-\frac{(d_g-1)3^E}{2^{E+g}}\right)v
  -\frac{d_g(d_g-1)}{2^{E+g}}<-d_gv.
\]

Here `(d_g-1)/d_g>=1/2` makes the strict comparison immediate.
Together with (16), this proves

\[
\boxed{|K|>v>3^A\geq3^{A-c}.}
\tag{17}
\]

The filtered integer exceeds its entire residue modulus, at every
allowed starting rank. The number of consecutive panels on one
natural orbit can be made arbitrarily large by increasing `b`,
and their certified rank ranges are unbounded with `D`.
The seed changes with the finite word; no infinite natural H1
realization or uniform H1 cutoff across these seeds follows.

For `g=2` the original panels also fail the small-value test after
all row, column, binary and ternary content is considered. Put
`a=3^(E-1)v` and use `w` from (8). Directly from (10),

\[
j_q=(-1)^q a+\frac{(2^{E+1}-3^{E-1})v-1}{2^q}
    =(-1)^q a+2^{E+1-q}(v-4w/3).
\tag{18}
\]

Each is odd in the stated range and a ternary unit. Odd `q`
gives `j_q<-a`; even `q>=2` gives `j_q>a/2>3^A`.
The first equation (8), with `A>=2`, gives `v_3(v)=1`.
The first row's first entry is `2^(E+1)v-1`, and its other
entries are powers of two and three times `v`. The first entry
is coprime to `6v`. Each later row has its diagonal entry
`(3^Ev+1)/2`, also coprime to `6v`, and its first-column entry
is powers of two and three times `v`. These comparisons prove
that every row and column is primitive. Thus (18) has neither
unremoved row or column content nor a binary-content explanation
for the failed original threshold comparison.

## Post-mortem

The attempted analytic supplier mistook a positive convergent
series for a controllable reciprocal. Literal zero blocks already
force the error (3); the infinite H1 family supplies actual poles,
not a finite-radius numerical guess. Finite multiplication repairs
the identity, but leaves that error and the full boundary to pay.

Cancelling the geometric contribution is a different, exact repair.
It removes the periodic part of the same integer sequence, but
then exposes (11). Once its binary content and changed ternary
modulus are restored, all its certified starting ranks give the
same large value (17). A sign-phase or rank search within this
range cannot improve it. These facts decide against using this
local filter as a uniform supplier from finite natural pd data.
They do not refute a bound using additional whole-H1 information
to force different bridge geometry or later coefficients.

The remaining question is whether that entire natural future
forces an admissible selection beyond these local return regimes,
with a strict bound on its own nonzero integer. The isolated-zero
branch remains separate. No such selection or signed estimate is
proved, so no H1 exclusion link moved. A different attempt must
construct that extra relation, rather than assume reciprocal
convergence or repeat the geometric cancellation at higher ranks.
