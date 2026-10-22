---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/shadow_lattice_coupling
desc: |
  Exact leading-prefix/parity overlap, a shadow-rounding consumer at the
  actual value threshold, and the signed rounding-defect telescope.
  Finite floored realizations and a periodic rational control locate
  the missing infinite integer-orbit forcing; SAT remains open.
tags: []
sources: []
created: 2026-10-21T01:53:43Z
updated: 2026-10-21T01:53:43Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/shadow_lattice_coupling

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/actual_configuration|actual
future-floor configuration]] supplies phase precision tied to the
current value. The question here is whether overlapping that precision
with the low-bit itinerary, or rounding its real shadow, forces a
contradiction on the same integer orbit. The formulas and conditional
consumer below are author-recorded by Plasma AI. The forcing step is
not proved, and this page is not a replacement SAT proof sketch with
an easier hard link.

## The exact overlap boundary

Let `L>=k>=1`, `m>=1`, and fix a leading binary word represented by
`a` with `2^(k-1)<=a<2^k`. The positive integers of bit length `L`
having that prefix form the half-open interval

\[
 I_{L,k,a}=[a2^{L-k},(a+1)2^{L-k}).
\]

A length-`m` shortcut parity word selects one residue modulo `2^m`.
This follows inductively: the affine map after `m` steps has odd
numerator coefficient, and the two lifts of a residue modulo `2^m`
give opposite next parities. Consequently:

- If `m<=L-k`, every parity word occurs exactly `2^(L-k-m)` times
  in `I_(L,k,a)`.
- If `m>L-k`, every parity word occurs at most once there, and
  exactly `2^(L-k)` of the `2^m` words occur.

Thus independence ends at `k+m=L`, not at `m=L`. For example, at
`L=4,k=3,m=2` the leading word `100` permits only `00` and `10`,
realized by 8 and 9. The leading word `101` permits only `01` and
`11`, realized by 10 and 11. These prefixes already interact before
the parity horizon reaches the bit length.

In particular, neither fixed-prefix completion nor this independence
lemma rules out a growing-precision coupling in the range `k+m>L`.
A formula derived from the orbit recurrence may still have useful
consequences; being derived from that recurrence is not a proof that
all such consequences are exhausted. What is missing is a proved
constraint on the actual overlapping coordinates that a consumer can
use.

## What a phase-interval test retains

For a prescribed finite word `w_0,...,w_(M-1)`, put

\[
 O(s)=\sum_{t<s}w_t,\qquad R_s=3^{O(s)}2^{-s},\qquad
 S_s=\sum_{\substack{t<s\\w_t=1}}\frac{1}{3R_t}.
\]

Starting at a real number `n>0`, the affine branch sequence has the
exact form `z_s=R_s(n+S_s)`. It is the genuine shortcut orbit through
time `M` precisely when the integer/parity constraints are also met.

Suppose a rational `a>1` satisfies `R_s>=a^s` for `0<=s<=M`.
Then

\[
 0\le S_s\le K_a:=\frac{a}{3(a-1)},\qquad
 R_sn\le z_s\le R_s(n+K_a),\qquad z_s\ge a^s n.
\]

The sum bound is the geometric sum of `1/(3a^t)`. Every such word
has a positive integer realizer `n_M<=2^M`: take its residue modulo
`2^M`, using `2^M` for the zero residue. This realizer satisfies all
the displayed bounds on the entire finite prefix. Its truncated
product satisfies, exactly,

\[
 n_M\left(\prod_{\substack{t<s\\w_t=1}}
       \left(1+\frac{1}{3z_t}\right)-1\right)=S_s\le K_a.
\]

Thus its logarithmic phase error is at most `K_a/(n_M ln 2)`
through the prefix. This precision is of order `1/n_M`, while the
parity horizon `M` is at least the bit length of `n_M` when the word
begins with one. Overlap is present; it has not emptied the finite
language. If the word avoids `1^(B+1)` and ends in zero, the depth
cap is genuine at all times before `M`. The future after `M`, its
cap, divergence, and an infinite floor are not certified.

For the actual infinite shadow `r_s`, one has

\[
 r_0=S_s+R_s^{-1}r_s.
\]

Using only `0<r_0<=C` and `r_s>0` in a phase-interval test therefore
leaves the word inequality `S_s<C`. A positive product floor already
supplies `S_s<=K_a`. This explains the failure of that particular
interval test: after the terminal shadow is discarded, it does not
use an additional integer constraint. It is not a prohibition on
all arguments using overlapping leading and trailing information.

**Post-mortem.** The intended step was to use the growing precision
to delete every capped branch after a horizon comparable to the
base's bit length. Exact finite realizers survive both that overlap
and the geometric shadow estimate. The test has discarded the
condition that the *same* integer realizes the entire infinite
tail. Larger finite prefix counts cannot recover it. Retrying this
interval test without another integer-orbit relation has no stated
mechanism; a different use of the actual shadow is considered next.

## Rounding the shadow gives an integer comparison

Let `z_t` be a positive integer shortcut orbit on which the future
products converge, and let

\[
 r_t=z_t(P_t-1)>0,\qquad
 r_{t+1}=\frac{3^{w_t}r_t-w_t}{2},\qquad w_t=z_t\bmod2.
\]

These are the actual products of the configuration, not freely
chosen real corrections. Fix `0<=delta<1/5`. Suppose for some
`u>=0`, `m>=1`,

\[
 \operatorname{dist}(r_{u+s},\mathbb Z)\le\delta
       \qquad(0\le s\le m).
\]

Write `q_s` for the nearest integer to `r_(u+s)`. The nearest
integer is unique and nonnegative. The integer
`3^(w_(u+s))q_s-w_(u+s)-2q_(s+1)` has absolute value at most
`(3^(w_(u+s))+2)delta<=5delta<1`. It is therefore zero. In
particular `q_s` has parity `w_(u+s)`, and

\[
 q_{s+1}=\frac{3^{w_{u+s}}q_s-w_{u+s}}2.
\]

The integers `-q_s` consequently follow the shortcut `3x+1` map,
extended to all integers by the same parity branches, and share the
first `m` parities of `z_u`. The parity-cylinder
bijection gives `2^m | z_u+q_0`. Positivity gives the useful bound

\[
 \boxed{\quad 2^m\le z_u+q_0\le z_u+r_u+\delta.\quad}
\]

At a linear-floor base from
[[theory/g2_divergence/L876_linear_floor_bases_bounded_shadow/_index|L876]],
`r_u` is bounded by a constant depending only on the slope. For
example, if `a=2^c` and `K_a=a/(3(a-1))`, then
`r_u<=C_c:=K_a exp(K_a)`, since `z_u>=1`. Thus a lattice-near
window with
`m>log_2(z_u+C_c+delta)` would contradict the positive integer
orbit. This is an actual value-dependent consumer on the shortcut
clock. Positive density of isolated lattice-near times is not enough;
the condition concerns all `m+1` consecutive shadow values.

The strict threshold in this one-step argument is sharp. With
`w=1`, `r=31/5`, `r'=(3r-1)/2=44/5`, the nearest integers are 6
and 9, both at distance `1/5`. The first integer has the wrong
parity, and `3*6-1-2*9=-1`. This is a real one-step boundary
control, not an orbit counterexample.

## The rounding-defect budget does not force a long window

The next attempt was to charge every failure of exact integer
rounding against the finite reciprocal budget. It produces a signed
weighted identity, not the needed unweighted budget.

At every time choose `q_t=floor(r_t+1/2)`, set `e_t=r_t-q_t`, and
define the integer defect

\[
 D_t=3^{w_t}q_t-w_t-2q_{t+1}.
\]

On any interval of `m` consecutive zero defects, the integers `-q_t`
follow the same parities as `z_t`. The same argument therefore gives
`2^m<=z_u+q_u` without requiring small `e_t` throughout the interval.
The lattice-near hypothesis above is one sufficient way to force zero
defects at every step.

Since `|e_t|<=1/2`, one has `|D_t|<=2`, and `|D_t|<=1` at an
even step. From `2e_(t+1)=3^(w_t)e_t+D_t`, at any fixed base `u`,

\[
 \frac{e_{u+N}}{R_u(N)}-e_u
   =\sum_{s<N}\frac{D_{u+s}}{3^{w_{u+s}}R_u(s)},\qquad
 R_u(s)=3^{O_u(s)}2^{-s}.
\]

On a capped divergent orbit the product is convergent and bounded,
so `R_u(s)=z_(u+s)/(z_u P_(u,s))` tends to infinity. Moreover
`sum_s 1/R_u(s)<infinity`: the odd reciprocal sum is finite by
the [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/scalar_inputs|survivor
mass bound]], and between successive odd values the even
reciprocal sum is less than the reciprocal of the next odd value.
The displayed series therefore converges absolutely to `-e_u`.

Its individual weights nevertheless tend to zero. Infinitely many
nonzero integer `D_t` are compatible with the finite weighted
budget, and the signs also allow cancellation. This does not price
the number or spacing of defects, and it yields no long interval
with all `D_t=0`, still less the stronger lattice-near hypothesis.

An exact symbolic control makes the limitation explicit. Put
`P=110`, `Q=10`, and repeat `A=PPPQ` forever. One period has

\[
 T_A(X)=\frac{2187X+3767}{2048},\qquad
 R_A=\frac{2187}{2048}>1.
\]

Every prefix has `R_s>=(257/256)^s`; it suffices to check the
eleven prefixes of a period and then multiply period factors.
The word's convergent real series gives a periodic shadow with
initial value `3767/139` and
successive numerators, over the common denominator 139,

\[
 3767,5581,8302,4151,6157,9166,4583,6805,10138,5069,7534.
\]

In particular the distance of `5069/139` to the nearest integer
is `65/139>1/5`. Nearest-integer rounding gives

\[
 (D_0,\ldots,D_{10})=(0,-1,0,1,-1,0,0,0,1,-1,0).
\]

The nonzero defects have density `5/11`, although their weighted
series converges to `-14/139`; its one-period sum is `-14/2187`.
The real shadow is bounded at every time, and the depth cap and
linear product floor hold on the word. Its two-adic seed is the
negative nonintegral rational `-3767/139`, not a positive integer.
The control therefore defeats forcing from these word/real-shadow
conditions alone. It does **not** satisfy or refute the full SAT
hypotheses.

**Post-mortem.** Rounding supplies a genuine integer comparison and
an exact threshold, so it reaches information the phase interval
discarded. The attempted DRS charge then loses it again: finite
reciprocal mass weights defects by quantities tending to zero, and
the exact defect identity is signed. The periodic control proves
that these retained conditions permit infinitely many defects and
no long lattice-near window. A larger census or a better constant in
the same weighted sum cannot supply an unweighted charge. An
argument using integrality of the entire positive orbit may still
exclude this behavior; none is proved here.

## Remaining interface

In the linear case, L876 supplies frequent actual bases with bounded
`r_u`. The rounding argument consumes a long consecutive lattice-near
window starting at such a base. No theorem supplies that window, and
no inequality bounds the number of rounding defects in the units
the consumer needs. In the critical case, even a constant bound on
`r_u` is not supplied by L876; the cofinal future-minimum
configuration still has its sublinear error bound.

The exact overlap boundary leaves growing-precision coupling open.
The phase-interval and rounding-budget attempts here do not solve
that link, do not make it more tractable by a proved reduction, and
do not establish a universal obstruction to it. Their consumer is
retained to specify what an additional arithmetic argument would
have to deliver, not as a renamed recurrence premise counted as
progress. No SAT, CARRY, or L528 exclusion follows.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/evidence/_index|research
evidence]] checks the overlap counts, finite floored realizers,
rounding boundary, and the periodic control in exact arithmetic.
The all-length implications above rest on the written proofs.
