---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/minimum_floor_excursions
desc: |
  A literal minimum-floor slice preserves the complete compact cycle
  consumer and permits a root-calibrated boundary rate. That rate is
  unproved. Two actual excursions defeat every nondecreasing band
  potential; the unrestricted return-matrix condition is exactly the
  cycle exclusion on that band and leaves a terminal-tail obligation.
tags: []
sources: []
created: 2026-10-21T12:50:55Z
updated: 2026-10-21T12:50:55Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/minimum_floor_excursions

***

This attacks the strict supplier of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase|compact
actual-phase consumer]] by retaining the minimum of a hypothetical
cycle in its literal inverse paths. The conditional composition below
is proved at Plasma AI author standing. The needed decay estimate is
not proved. A proposed closure by a nondecreasing boundary potential
fails on actual integer paths; the more general full Green construction
retains an unresolved quantitative return and terminal estimate.
No nontrivial positive cycle or counterexample to the decay estimate
is constructed.

## The minimum supplies a strict consumer margin

Write `U(n)=(3n+1)/2^(v2(3n+1))` on positive odd integers. For
odd `y>200000` put

\[
 d_y=\ln(1+1/(3y)),\qquad
 p_y=\frac{\ln2}{\ln3+d_y},\qquad
 u_y=\sigma(p_y)=-\log_2(1-p_y).
 \tag{1}
\]

Then `kappa_1<p_y<pc=ln2/ln3` and `5/4<u_y<3/2`, with
the density fence `kappa_1` of the compact consumer. Suppose a
nontrivial positive cycle has least odd point `y`, odd period `K0`
and total exponent `A0`. The same finite first-descent certificate
through 200000 puts `y>200000`. Multiplying the odd-step equations gives

\[
 \eta_0=\frac{A_0\ln2-K_0\ln3}{K_0}
       =\frac1{K_0}\sum_{x\text{ in the odd cycle}}d_x.
 \tag{2}
\]

A fixed odd point obeys `(2^a-3)y=1` and hence is one. Thus
the nontrivial cycle has a point at least `y+2`. Set
`k_y=d_y-d_(y+2)>0`. It follows that

\[
 0<\eta_0\le d_y-k_y/K_0<d_y,\qquad
 p_0=K_0/A_0>p_y,\qquad
 p_0-p_y\ge
 \frac{\ln2\,k_y}{K_0(\ln3+d_y)^2}.
 \tag{3}
\]

The least shortcut point is also the least odd point. Each odd
shortcut step increases its positive input; the subsequent halvings
have their least value at the next odd endpoint.

For a compact slice at an odd endpoint `y`, restrict the actual suffix
in equation (15) of the compact page to paths whose odd values are
all at least `y`, including both endpoints. Call the resulting slice
`E_(tau,y)^floor`. All intermediate shortcut values are then at
least `y` as well. Keep the original denominator `binom(A,K)`, the
prefix law, both affine dilations, the literal additive offset, the
real cut and the conductor residue. This is a subset of the original
sum, with no renormalization or independence claim after restriction.

Rotate the cycle word to start at its least point `y`. Every decorated
word `u w0^r` used by the compact consumer has a suffix staying above
`y`; its entire lower bound therefore lies in this one restricted slice:

\[
 E_{\tau,y}^{\rm floor}\ge\frac3{16A}q^{\alpha(p_0)},
 \qquad A=r^2A_0^2,\quad K=r^2A_0K_0,\quad
 m=rK_0,\quad q=3^m.
 \tag{4}
\]

The compact page's explicit repetition conditions still apply. In
particular this restriction removes no original finite cycle cell.

## The exact boundary estimate and its composition

On odd states `n>=y` define

\[
 \begin{split}
 R_a(n)&=(2^a n-1)/3,\\
 P_{p,y}f(n)&=
 \sum_{a\ge1:\ 3\mid2^a n-1,\ R_a(n)\ge y}
       3p(1-p)^{a-1}f(R_a(n)),\\
 F_{p,y,m}&=(P_{p,y}^m1)(y).
 \end{split}
 \tag{5}
\]

The word-to-path injection and binomial mode bound of
[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_proof|L908]]
apply to this subset without change. Since `y` is odd, no even
completion factor is needed, and

\[
 E_{\tau,y}^{\rm floor}\le(A+1)F_{p,y,m},\qquad p=K/A.
 \tag{6}
\]

An inverse path of total exponent `B` ends at an odd `z>=y`.
Its literal affine identity gives `2^B y=3^m z+S>=3^m y`.
On the same path set, for `p>=p_y`, its weights satisfy

\[
 \frac{w_p}{w_{p_y}}=
 \left(\frac{\Lambda(p)}{\Lambda(p_y)}\right)^m
 \left(\frac{3^m}{2^B}\right)^{\sigma(p)-\sigma(p_y)}
 \le\left(\frac{\Lambda(p)}{\Lambda(p_y)}\right)^m,
 \quad \Lambda(p)=3p(2/3)^{\sigma(p)}.
 \tag{7}
\]

Unlike the unrestricted comparison, this needs no power of the root
height. The unproved sufficient estimate is

\[
 F_{p_y,y,m}\le C_y3^{\alpha(p_y)m}\quad(m\ge0),
 \qquad C_y\ge1\text{ finite},
 \tag{B}
\]

for every odd `y>200000`. It asks for the boundary exponent, with
no extra strict margin and no uniform bound on the constants `C_y`.
A proof must control those constants; naming an unproved supremum
does not construct them.

Put `beta(p)=log3 Lambda(p)` and `D(p)=beta(p)-alpha(p)`.
L908 proves `D'(p)<0`. Equations (6)--(7) and (B) would give

\[
 E_{\tau,y}^{\rm floor}\le(A+1)C_y
 q^{\alpha(p_0)-\delta_y},\qquad
 \delta_y=D(p_y)-D(p_0)>0.
 \tag{8}
\]

The derivative formulas and (3) give the useful explicit lower bound

\[
 \delta_y>
 \frac{(\ln3-\ln2)k_y}
 {K_0\ln3(\ln3+d_y)^2}.
 \tag{9}
\]

Indeed `alpha'-beta'>(log2(3)-1)/ln3` throughout the interval.
Also `beta'(p)=(1-p log2(3))/(p(1-p)ln3)>0` for `p<pc`.
Consequently the exponent in (8) equals
`alpha(p_y)+beta(p0)-beta(p_y)>0`, and is strictly below
`alpha(p0)`. Apply equation (11) of the compact consumer with

\[
 C_{\rm phase}=\max(1,2C_y),\quad d=1,\quad v=2,\quad
 g=\delta_yK_0\log_2 3>0,\quad x_0=y.
 \tag{10}
\]

It gives a finite explicit repetition contradicting (4) and (8).
Thus (B) would close all of L526 through the actual phase, including
the finite remainder. This is a conditional implication, not an estimate
for (5). No implication between (B) and the stronger common-rate
supplier, in either strict logical sense, is asserted here.

## A concrete full Green function, and the attempted excursion closure

Let `T_(s,y)` have the same branches as (5), with weight
`(3/2^a)^s`. The normalization is exact:

\[
 P_{p_y,y}=\Lambda(p_y)T_{u_y,y},\qquad
 \text{(B)}\ \Longleftrightarrow\
 T_{u_y,y}^m1(y)\le C_y e^{-u_yd_y m}.
 \tag{11}
\]

Fix `s=5/4`, `r=u_y/s>1` and construct

\[
 V_y=\sum_{m\ge0}T_{s,y}^m1,\qquad W_y=V_y^r.
 \tag{12}
\]

Termwise domination by
[[theory/g0_cycles/L902_positive_inverse_green_potential/_proof|L902's
full Green function]] proves finiteness and `V_y>=1`.
Nonnegative summation gives `T_(s,y)V_y=V_y-1`.
The power argument of
[[theory/g0_cycles/L904_powered_green_transient_obstruction/_proof|L904]]
then proves a finite `T_(u_y,y)W_y`, with

\[
 \frac{T_{u_y,y}W_y(n)}{W_y(n)}=
 \left(1-\frac1{V_y(n)}\right)^r\sum_a\pi_a(n)^r<1,
 \quad
 \pi_a(n)=\frac{(3/2^a)^sV_y(R_a(n))}{V_y(n)-1},
 \tag{13}
\]

on nonzero rows; zero rows have ratio zero. This keeps the total
power exactly `u_y`. It supplies no uniform exponential rate.

The floor removes only the exponent-one branch in the finite band

\[
 \mathcal B_y=\{n\ge y:\ n\text{ odd},\ 2n<3y+1\}.
 \tag{14}
\]

For `a>=2` and `n>=y>1`, `R_a(n)>=y`. The construction attempted
to use the loss in (14) after summing complete excursions, initially
by a boundary potential increasing with height. It must retain the
time of each return and the terminal paths that have not returned.

Here is the exact obligation. For `n,z in B_y`, let
`K_(ell)(n,z)` sum `(3^ell/2^B)^u` over literal inverse paths
of length `ell` from `n` to `z`, staying at least `y`, with all
intermediate states outside `B_y`. Let `b_m(n)` be the total weight
of paths of length `m` from `n` that have no subsequent visit to
`B_y` through time `m`, with `b_0=1`. For `f_m=T_(u,y)^m1`
on the band, first-return decomposition gives

\[
 f_m=b_m+\sum_{\ell=1}^m K_{\ell}f_{m-\ell}.
 \tag{15}
\]

For `d>0` set `E_d=sum_(ell>=1)e^(d ell)K_ell` and
`b_d=sum_(m>=0)e^(dm)b_m`, allowing infinity. Nonnegative
path decomposition gives

\[
 \sum_{m\ge0}e^{dm}f_m
       =\sum_{j\ge0}E_d^j b_d.
 \tag{16}
\]

If `rho(E_d)<1` and `b_d` is finite, the right side is finite and
gives `f_m(n)<=C(n)e^(-dm)` with a controlled constant. This is
a sufficient exponential-moment construction, stronger than a mere
bound at its exact boundary rate. Finiteness of a critical Green sum
does not justify (16) at `d=u_y d_y`; both factors require a new
estimate there.

## Actual returns defeat every nondecreasing band potential

Take any odd `y>200000` with `y=91 mod243`. Two literal inverse
first-return paths to `B_y` are

\[
 \begin{split}
 (2):\quad &y\longmapsto(4y-1)/3,\\
 (4,1,1,1,1):\quad
 &y\longmapsto(16y-1)/3
 \longmapsto(32y-5)/9
 \longmapsto(64y-19)/27\\
 &\hspace{18mm}\longmapsto(128y-65)/81
 \longmapsto(256y-211)/243.
 \end{split}
 \tag{17}
\]

The congruence makes every displayed value integral and odd.
Both endpoints exceed `y` and are in `B_y`; every intermediate
value of the second path lies above the band. The last intermediate
inequality is exactly `13y>=211`, and all earlier intermediate
values are larger. The inequality placing its endpoint above `y` is
`13y>211`. Thus all these assertions hold in the stated range.

For any positive nondecreasing `h` on `B_y`, and `1<u<=2`,
these two terms alone give

\[
 \frac{(E_0h)(y)}{h(y)}
 \ge(3/4)^u+(243/256)^u
 \ge\frac9{16}+\frac{59049}{65536}
 =\frac{95913}{65536}>1.
 \tag{18}
\]

For `d>=0`, `E_d>=E_0`, so no such `h` can satisfy
`E_dh<=h`. In particular constant and nonnegative-power height
potentials on the band fail, regardless of how they are continued
outside it. This applies at the required `u=u_y`.
Indeed any finite positive global `H` with
`e^d T_(u,y)H<=H` must satisfy `E_d(H|_(B_y))<=H|_(B_y)`:
iterate its inequality until the first band return or a finite time
cutoff, discard the nonnegative nonreturn terms, then let the cutoff
increase. This argument uses the full terminal values of `H`.

For example, `y=200323` has the actual inverse paths

\[
 \begin{split}
 &200323\to267097,\\
 &200323\to1068389\to712259\to474839\to316559\to211039.
 \end{split}
\]

This root is a transient: its forward odd path is
`200323 -> 300485 -> 56341`, with exponents `(1,4)`. It is not
a cycle counterexample. The obstruction family cannot be removed
by excluding a finite set of floors. It also survives an arbitrarily
long finite test for an initial increasing climb: for any `L>=1`
choose `c>0` with `2^(L+1)c=92 mod243` and put
`y=2^(L+1)c-1>200000`. It satisfies the required congruence, and
its first `L` forward odd exponents are one. This does not assert
an infinite survivor or failure of a fixed-root estimate.

The failure of (18) does not apply to the generally nonmonotone
`W_y` in (12). Replacing its true terminal values by an increasing
height envelope is precisely the discarded information in this
attempt; the return multiplicity cannot be paid by the floor alone.

## The unrestricted return matrix contains the cycle question exactly

The matrix `E_d` in (16) is finite and has at most one nonzero
entry in each column. Indeed, a fixed `z in B_y` has one forward
trajectory. Its first positive return to `B_y`, if it occurs before
leaving `[y,infinity)`, determines the unique length, target and
exponents. No claim that these first-return searches all terminate
is needed to define the matrix or to prove this statement.

Every directed matrix cycle is an actual odd cycle staying at least
`y` and visiting `B_y`, and conversely. At `d=u d_y`, the product
of the matrix weights around one such cycle is

\[
 \exp(u d_y K)(3^K/2^A)^u
   =\exp\left(u\sum_{x\text{ in the odd cycle}}(d_y-d_x)\right)>1
 \qquad(y>1).
 \tag{19}
\]

The strictness follows from the same argument as (3). A finite
functional graph with no directed cycle has a nilpotent matrix.
If it has a directed cycle, the corresponding strongly connected
component has spectral radius equal to the geometric mean of its
cycle weights. Therefore

\[
 \rho(E_{u d_y})=0\quad\hbox{or}\quad\rho(E_{u d_y})>1,
 \tag{20}
\]

and `rho(E_(u d_y))<=1` holds exactly when there is no positive
cycle staying above `y` and visiting this band. Requiring that
condition at every odd `y>200000`, together with the finite minimum
input, is exactly L526. It is not an easier independent supplier.
At the trivial minimum `y=1`, the exponent-two self-loop instead
has tilted weight one; this is the required exception.

This does not forbid proving a sufficiently explicit supersolution
by additional arithmetic. It identifies why an uncomputed spectral
radius or the existence of an unspecified positive boundary vector
cannot replace that work. Even after the return condition, (16)
still needs its time-weighted terminal term. Critical convergence
of (12) alone provides neither estimate.

## A further burden on the terminal construction

Suppose a literal path from odd `z>y` first hits `y` after `t`
odd steps and stays above `y` beforehand. Its preterminal values
are distinct: a repetition before its first hit would trap the
deterministic orbit away from `y`. Sorting them and using
`ln(1+v)<=v` gives

\[
 \sum_{i<t}d_{U^i(z)}
 \le\frac13\sum_{j=1}^t\frac1{y+2j}
 \le\frac16\ln(1+2t/y).
 \tag{21}
\]

The path telescope therefore implies

\[
 T_{u_y,y}^t1(y)\ge
 (y/z)^{u_y}(1+2t/y)^{-u_y/6}.
 \tag{22}
\]

If (B) held, every such first passage would obey

\[
 d_y t\le\ln(z/y)+\frac16\ln(1+2t/y)+\frac{\ln C_y}{u_y}.
 \tag{23}
\]

For example, `ln(1+2t/y)<=3d_y t+ln3` gives the explicit
necessary logarithmic bound

\[
 t\le\frac2{d_y}
       \left(\ln(z/y)+\frac{\ln C_y}{u_y}+\frac{\ln3}6\right).
 \tag{24}
\]

To check the elementary inequality used here, maximize
`ln(1+bt)-ct` for `b=2/y`, `c=3d_y`; its maximum is at most
`ln(max(1,b/c))<ln3`, since
`d_y>=1/(3y+1)`. This concerns first passages above the particular
floor, not all stopping times or the basin of one. No violating
infinite path family is known here. It shows what a terminal estimate
must prove beyond counting distinct integer states or knowing that
the critical Green function is finite.

## Post-mortem and current sketch

The minimum restriction retains the actual phase and the complete
cycle consumer. Its root-calibrated rate (B) would suffice by a
proved strict comparison, with the explicit finite remainder (10).
That rate remains unproved. The attempted nondecreasing potential
for complete boundary excursions is false by (17)--(18), even at
arbitrarily large floors. Retrying that closure with a larger finite
exceptional set or different nonnegative height power cannot work.

An unrestricted boundary matrix does retain the addresses, but its
spectral condition (20) is the cycle question itself. It is useful
bookkeeping, not a reduced hard link. Its terminal construction also
owes the first-passage control exposed by (23). Neither this matrix
description nor the powered Green identity supplies the missing rate.

The surviving concrete candidate is the full, nonmonotone function
(12), with its exact terminal weights retained. An adequate arithmetic
excursion estimate for it has not been found. The direct joint
prefix/suffix law of the compact page remains a separate open option;
no estimate for it follows from this failed closure. There is no
claim here that either remaining obligation is easier than the strict
inverse link it replaces. The hardest quantitative link to L526 has
not moved.

The route's deterministic evidence checks the restricted phase and
inverse dictionaries on finite cells, the two return words and their
unbounded congruence construction, the band boundaries, and the trivial
exception. The conditional implication and the infinite obstruction
rest on the arguments above. No finite test certifies (B), the
time-weighted terminal bound, or a whole-cycle exclusion.
