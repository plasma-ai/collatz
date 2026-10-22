---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_shadow_windows
desc: |
  Exact suffix-selected real intervals retain the ternary phase and
  original weights. Expanding negative-cycle suffixes refute a linear
  window budget inside the positive domain. Higher window powers still
  feed the kernel, but a polynomial height potential cannot supply them.
tags: []
sources: []
created: 2026-10-21T05:43:10Z
updated: 2026-10-21T05:43:10Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_shadow_windows

***

The target is the open coarse estimate (BULK) of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_cycle_consumer|complete
conditional cycle consumer]]. The identities and counterarguments below
are author-recorded. The attempted linear window estimate is false on
the required positive cells. A higher-power window estimate is still a
sufficient, unproved input; giving it a name is not a new estimate.

## The finite joint law

Write `F_z(x)=lambda_z x+beta_z`, where
`lambda_z=3^j/2^l`, `beta_z=S(z)/2^l` for a word of length `l` and
weight `j`. The composition convention is `F_(uv)=F_v o F_u`.
For a positive deep cell let

\[
 \lambda=3^K/2^A\le\tfrac12,\quad \delta=1-\lambda,
 \quad q=3^m,\quad 1\le m\le\sqrt K.
\]

Cut immediately before the last `m` ones. This uniquely writes `w=uv`,
where `v` begins with one, has length `b` and weight `m`, and `u` has
length `a=A-b` and weight `k=K-m`. The cut probability is

\[
 \pi_b=\frac{\binom{A-b}{K-m}\binom{b-1}{m-1}}{\binom AK},
 \quad m\le b\le A-K+m,\qquad \sum_b\pi_b=1.             \tag{1}
\]

Conditional on `b`, the two factors are independent uniform laws on
those sets. This is independence before the window event. Empty prefixes
and singleton suffixes remain in (1).

The real fixed point and its actual ternary address satisfy

\[
 x(w)=\frac{\lambda_v\beta_u+\beta_v}{\delta},\qquad
 r_v=\beta_v\bmod q=x(w)\bmod q.                         \tag{2}
\]

Indeed `lambda_v=0 mod q` and `delta=1 mod q`, in the ring of
rationals with denominator coprime to three. Define

\[
 d_q(w)=\operatorname{dist}(x(w),r_v+q\mathbb Z),\qquad
 P_{A,K,m}(T)=\Pr[d_q(w)\le T].                          \tag{3}
\]

For a fixed suffix, the event is exactly that `beta_u` lies in the
union, over **every** `j in Z`, of

\[
 I_{v,j}(T)=
 \left[\frac{\delta(r_v+jq-T)-\beta_v}{\lambda_v},
       \frac{\delta(r_v+jq+T)-\beta_v}{\lambda_v}\right]. \tag{4}
\]

Let `M_(a,k)(U)` be the probability that `beta_u` belongs to a union
of real intervals `U`. Appending the last bit gives the exact recursion

\[
 M_{a,k}(U)=\frac{a-k}{a}M_{a-1,k}(2U)
       +\frac{k}{a}M_{a-1,k-1}((2U-1)/3),                \tag{5}
\]

with only legal terms included. At `(a,k)=(0,0)` the value is
`1_(0 in U)`. The required joint mass is therefore

\[
 P_{A,K,m}(T)=\sum_b\pi_b\,
       \mathbb E_v M_{A-b,K-m}\left(\bigcup_j I_{v,j}(T)\right).
 \tag{6}
\]

Equations (1)--(6) are exact finite identities, not a gain.

### The integer centers and their omitted correction

For `y=r_v+jq`, set

\[
 z=\frac{2^b y-S(v)}q\in\mathbb Z.
\]

The integer `z` has the actual shortcut parity word `v` and satisfies
`T^b(z)=y`. To see the parity assertion, integrality of the full formal
iterate forces integrality of every prefix by reduction modulo its power
of two; division by two then enforces the specified branch parity. This
works for either integer sign. Changing `j` changes `z` by `2^b`.
Distinct suffix words give distinct residues for `z mod 2^b`.

The center and radius in (4) are exactly

\[
 z-\lambda_u y,\qquad \delta T/\lambda_v.                \tag{7}
\]

Thus an integer-trajectory description is available, but the prefix
still selects its real interval through both ends of that trajectory.
Dropping `lambda_u y` uniformly is invalid: the lattice includes
unbounded `y`. Keeping only one translate is invalid for the same reason.

## Which window estimates feed the kernel

For `q>=9`, the kernel of the consumer obeys

\[
 J_q(\theta_q(w))\le\min\{q,64q/d_q(w)^8\},              \tag{8}
\]

with the second expression omitted at zero. Use `n+1>=q/4` and
`sin(pi d/q)>=2d/q` for `0<=d<=q/2` in its defining formula.

For a fixed real `1<=s<8`, consider the sufficient estimate

\[
 P_{A,K,m}(T)\le\min\{1,C A^d q^{\epsilon-1}T^s\},
 \qquad 1\le T\le q/2,                                 \tag{W_s}
\]

on **all** the positive cells of the consumer, with explicit
`C>=2^s`, `d>=0` and `0<=epsilon<alpha_star`. These constants also
extend the displayed linear-in-probability upper bound to `T>=q/2`.
Split the distance into `d_q<=1` and
`2^j<d_q<=2^(j+1)`, `j>=0`. Equations (8) and (W_s) give

\[
 G_q\le
 \left(1+\frac{64\,2^s}{1-2^{s-8}}\right)C A^d q^\epsilon.
 \tag{9}
\]

The geometric tail accounts for all remaining distances. At `q=3`,
`J_3=1` already satisfies the resulting bound. In particular `(W_4)`
would imply (BULK) with constant `1094 C`. Its exponent could be
`epsilon=1/25`, which is below the certified `alpha_star>1/20`.
No estimate `(W_4)` is proved here.

## The linear window estimate is false on positive cells

Fix any `p` strictly between `kappa_1` and `pc=log_3 2`. For integers
`m` put

\[
 A=4m^2,\quad K=\lceil pA\rceil,\quad L=A-m,\quad k=K-m,
 \quad v=1^m,\quad q=3^m,\quad \rho_m=(3/2)^m.
 \tag{10}
\]

All sufficiently large `m` are in the exact domain of (W_s), with a
deep prefix as well. Explicitly, set `eta=1-p log2 3>0` and take

\[
 m\ge\max\left\{16,
 \left\lceil\sqrt{\frac{1+\log_2 3}{4\eta}}\right\rceil\right\}.
 \tag{11}
\]

Then `A-K log2 3>=1`, and the prefix gap is larger by
`m(log2 3-1)`. The density is at least `p>kappa_1`, and `K>=m^2`.

The suffix in (10) is the expanding affine word fixing `-1`:

\[
 \lambda_v=\rho_m,\qquad \beta_v=\rho_m-1,\qquad
 r_v=-1\pmod q.
\]

Nevertheless every fixed point of the **whole** word is positive,
because its conductor is positive. The exact real identity is

\[
 x(uv)+1=
 \frac{\rho_m(1-\lambda_u)}{1-\lambda}\,(x(u)+1).        \tag{12}
\]

The real rotation argument in the consumer supplies at least
`binom(L,k)/L` prefixes with `x(u)<=k/(3 ln 2)<=A`. On these,

\[
 0<x(uv)+1\le T_m:=2(A+1)\rho_m<q/2.                    \tag{13}
\]

The last comparison follows from `4(4m^2+1)<2^m` for `m>=16`.
It holds at 16, and the ratio of the right side to `4m^2+1`
increases thereafter. The nearest lattice point in (3) is exactly
`-1`, so the actual distance is `x(uv)+1`. There is no wrap-around
or translated support in this example.

The probability of the individual suffix, in the original word law, is

\[
 \frac{\binom{A-m}{K-m}}{\binom AK}
 =\prod_{i=0}^{m-1}\frac{K-i}{A-i}
 \ge\left(p-\frac1{4m}\right)^m
 \ge\tfrac12 p^m.                                      \tag{14}
\]

For the last inequality use
`(1-1/(4pm))^m>=1-1/(4p)>1/2`. It follows that

\[
 P_{A,K,m}(T_m)\ge\frac{p^m}{2A}.                       \tag{15}
\]

If `(W_1)` held, (13)--(15) would force

\[
 (2p/3^\epsilon)^m\le4C A^{d+1}(A+1),                  \tag{16}
\]

which is impossible as `m` increases. Indeed
`3/5<kappa_1<pc<16/25`, and `h2(kappa_1)>9/10`, the latter
following from monotonicity on `[1/2,1)` and `3^30>2^47`.
Since `log2 3<8/5`, these give
`alpha_star<31/256<1/8`. Also `(6/5)^8>3`, so
`log_3(2p)>1/8>epsilon`.

This refutes the existential linear window estimate for every allowed
`epsilon`, whatever its polynomial prefactor. It accounts for the
singleton suffix fiber with its exact weight; it is stronger than a
failure of a bound uniform in suffixes. It does **not** refute (BULK):
the kernel discounts the growing distance with its eighth power.

### The power needed to pay negative suffixes

The same calculation gives a useful test of a proposed exponent `s`.
Let `v0` be any actual negative integer cycle word, of length `a0`,
weight `k0`, fixed point `x0<0`, and slope
`rho0=3^k0/2^a0>1`. Use suffix `v0^r` and total length
`A=16r^2a0^2`, weight `K=ceil(pA)`. Prefix rotation and the same
real identity give, with `T` at most a polynomial in `A` times
`rho0^r`,

\[
 P(T)\ge \frac{c}{A}
       \bigl[p^{k_0}(1-p)^{a_0-k_0}\bigr]^r,
 \qquad T<3^{rk_0}/2                                   \tag{17}
\]

for all sufficiently large `r`, where `c>0` is fixed. The original
suffix probability is bounded below by half the displayed Bernoulli
weight: in its falling factorials every factor loses at most
`(ra0+1)/(A min(p,1-p))`, and Bernoulli's inequality bounds the
product loss by at most `3(ra0)(ra0+1)/A<=3/8`.

Write

\[
 e_{v_0}(p)=1+\log_3 p+
       (a_0/k_0-1)\log_3(1-p),\qquad
 \gamma_{v_0}=1-(a_0/k_0)\log_3 2>0.
\]

Thus `(W_s)` is impossible if
`epsilon<e_(v0)(p)-s gamma_(v0)`. This is a **necessary test**, not
an upper estimate. The retained exact log checks show that `s=4`,
`epsilon=1/25` passes this test for the known words through `-1`,
`-5` and `-17`, throughout `kappa_1<=p<=pc`. No classification of
negative cycles is assumed. A proof of a window estimate still owes all
other suffixes and every modular translate.

For these tests, `e_(v0)(p)` increases on the whole displayed interval:
its derivative has the sign of `1-(a0/k0)p`, positive because a
negative cycle has `k0/a0>pc`. It therefore suffices to enclose the
formula at `pc`; the evidence uses rational upper and lower bounds
for that endpoint and for each logarithm.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_negative_shadow_burden|negative-shadow
argument]] derives the resulting obligation for unknown negative cycles,
and also pays for the oscillating kernel zeros. At exponent `1/25`,
both the broad kernel estimate and `(W_4)` would classify all negative
cycles. The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/localized_coarse_phase|bounded
real refinement]] excludes these exhibited expanding suffixes and keeps
the positive consumer, without yet proving its upper estimate.

## Attempted repair by an integer-height potential

The integer centers in (7) suggest telescoping the suffix weight along
their actual trajectories. A candidate interval-density majorant would
pay the linear change of width `1/lambda_v=2^b/3^m`. Normalization by
`q=3^m` cancels its denominator. Under a Bernoulli tilt with parameter
`p`, the resulting path weight is

\[
 W_p(v)=2^b p^m(1-p)^{b-m}.                              \tag{18}
\]

For the fixed-length law this tilt changes no relative word weights:
all words in a cell have the same Bernoulli probability. Conditioning
must still be paid. The following proposed local supplier fails even
before its initial and terminal charges could be bounded.

Suppose there were `V(n)>0`, a threshold `M`, constants `c,C>0`
and a real `t` such that, for all positive integers `n>=M`,

\[
 c n^{-t}\le V(n)\le C n^{-t},\qquad
 2p^{b(n)}(1-p)^{1-b(n)}V(Tn)
       \le3^{\epsilon b(n)}V(n),\quad b(n)=n\bmod2.
 \tag{19}
\]

For every `k>=1`, choose `a=ceil(k log2 3)` and any binary word
of those counts. It is an actual parity prefix on one residue class
modulo `2^a`: solve `3^k n+S(v)=0 mod 2^a`; reduction at every
prefix gives integrality and the parities. Representatives can be
arbitrarily large, so every intermediate point can exceed `M` and
the ratio of endpoint to start can lie in `[1/2,2]`.

Telescoping (19) and using comparability would imply a bound independent
of `k` for

\[
 2^a p^k(1-p)^{a-k}3^{-\epsilon k}.                       \tag{20}
\]

But its exponential rate in `k` is

\[
 \log_3\bigl(3p(1-p)^{\log_2 3-1}\bigr)-\epsilon
 =\beta(p)-\epsilon,\qquad
 \beta(p)=1+\log_3 p+(p_c^{-1}-1)\log_3(1-p).
\]

For `kappa_1<=p<=pc`,

\[
 \beta(p)-\alpha(p)
   =(p_c^{-1}-p^{-1})\log_3(1-p)\ge0,
 \qquad \alpha(p)\ge\alpha_*.
\]

Thus (20) grows exponentially whenever `epsilon<alpha_star`, a
contradiction. Bounded residue corrections and finite changes of `V`
cannot repair (19), since they preserve the comparability hypothesis.
These witnesses are arbitrarily high **finite positive trajectories**,
not positive cycles. The argument excludes this local height-potential
supplier, not every potential depending on a prefix, scale or terminal
condition.

## Post-mortem and remaining argument

The linear window attempt failed because expanding suffixes can carry
enough original probability at growing distances from their negative
integer centers. Positivity of the complete fixed point does not remove
those centers from a wide window. A higher power of the distance can pay
the exhibited family, and (9) explains exactly why that repair still
feeds the coarse consumer. It is an open estimate, not a proved gain.

The subsequent height-potential attempt failed because every finite
nearly neutral parity word occurs on arbitrarily large positive starts.
Its weighted entropy excess survives any endpoint weight comparable to
a fixed power. An affordable initial/terminal budget therefore cannot
come from (19). The complete finite bridge still has the jointly chosen
interval centers `z-lambda_u y`; it is not an independent distribution
on integer trajectories.

A successful continuation must bound the weighted sum (6) using this
joint information, or replace the coarse supplier with a different
argument. No affordable nonlocal potential is constructed here. The
minimum input and full conditional consumer are held; the quantitative
upper bound, and hence L526, remain open. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/_index|exact
finite controls]] check the identities and sign fixtures, not either
uniform window estimate.
