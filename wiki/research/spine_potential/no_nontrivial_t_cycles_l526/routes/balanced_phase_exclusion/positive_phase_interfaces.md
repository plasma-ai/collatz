---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_phase_interfaces
desc: |
  Exact interfaces between the restricted phase, inverse rates,
  complete cylinder laws, finite repairs and absorption-packet ranks.
  Their conditional consumers retain different open inputs: decay at
  positive integer addresses, all-basin repair and positive packet renewal.
tags: []
sources: []
created: 2026-10-21T07:33:45Z
updated: 2026-10-21T07:33:45Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_phase_interfaces

***

The target is all of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The interfaces here are author work by Plasma AI, at tier 0. They
identify which conclusions compose and which inequalities still need
proof. The sufficient alternatives below are separate routes to the
target; their open premises are not treated as established inputs.

## Common conventions and the two phase consumers

All words use the literal shortcut branches `x/2` and `(3x+1)/2`.
For length `A`, weight `K`, and carry `S`, the positive conductor is
`D=2^A-3^K` and the real fixed point is `x=S/D`. The coarse phase is
`(S*3^(-m) mod D)/D`; no proper divisor replaces `D`. Both coarse
constructions use the same fourth-power Fejer kernel, including `J_3=1`.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_cycle_consumer|coarse
consumer]] and the [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/coarse_bulk|inverse
construction's coarse consumer]] use the identical density parameter

\[
 p=\kappa_1=\frac{\ln2}{\ln3+1/600000},\qquad
 \alpha_*=1-\frac{h_2(p)}{p\log_2 3}.
\]

Their finite input is the exact first-descent check through 200000.
The restriction `0<x<=A` defines
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/localized_coarse_phase|the
localized average]] with the original denominator `binom(A,K)`.
It is not renormalized on the surviving set. The explicit repetition
choice in the coarse consumer, enlarged by
`r>=ceil(sqrt(x0+1))`, preserves its lower bound for every hypothetical
positive cycle. A proved `L-BULK` bound with exponent below `alpha_star`
would therefore close all positive cells, with no separate finite
remainder. Its upper estimate remains open.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase|compact
tent variant]] uses the same literal phase, full denominator and real
cut, but replaces the Fejer kernel by a tent of an explicit adaptive
radius. It has its own complete conditional consumer and no wider real
tail. L906 bounds this joint quantity by `14A^4 q^beta(P)`, where
`P=K/A` is the cell density. Its exponent is exactly
`log3(3P(2/3)^(-log2(1-P)))`, the critical inverse factor at `P`.
This is a proved composed upper bound, not an identification of the
conditioned word law with the inverse path law. Its strict excess over
the cycle exponent remains positive. L907 rules out removing literal
suffix realizability even while keeping the full prefix law.
[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_index|L908]]
transfers a strict geometric inverse bound at the density fence into
each fixed endpoint slice of this compact variant. That inverse gain
is still open, but this implication owes no further prefix estimate.

The inverse construction has a second consumer that does not require
a bound for the coarse average. Put `b=1-p` and, for positive odd `n`,

\[
 (P_pf)(n)=\sum_{a\ge1:\,3\mid 2^a n-1}
        3p\,b^{a-1} f((2^a n-1)/3),\qquad f_m=P_p^m1.
\]

If a single `epsilon<alpha_star` satisfies
`f_m(n)<=C(n)3^(epsilon*m)` for every positive odd root, with each
`C(n)>=1` finite, the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_renewal|direct
cycle consumer]] excludes all nontrivial cycles. Indeed a cycle of
density `kappa=K0/A0>=p` supplies, at each of its odd roots, a repeated
inverse path of weight

\[
 3^{rK_0 e(\kappa;p)},\qquad
 e(\kappa;p)=1+\log_3p+(1/\kappa-1)\log_3 b
            \ge e(p;p)=\alpha_*.
\]

The inequality follows because `e(kappa;p)` increases in `kappa`.
An explicit contradictory repetition is any integer

\[
 r>\frac{\ln C(n)}{K_0(\alpha_*-\epsilon)\ln3}.
\]

Thus this route needs a strict exponent at each fixed positive odd
root, but does not need a uniform bound on `C(n)`. A bound uniform in
root height would be a different, stronger assertion.

## What the inverse supplier proves

[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]]
constructs an infinite-address potential. For
`sigma=-log2(b)>1`, `Lambda=3p(2/3)^sigma`, and
`Z_sigma=sum_(z positive odd) z^(-sigma)`, it gives

\[
 f_m(n)\le\Lambda^m n^\sigma Z_\sigma,\qquad
 V(n)=\sum_{m\ge0}\Lambda^{-m}f_m(n)<\infty,\qquad
 P_pV=\Lambda(V-1).
\]

The exact path identity retains every intermediate `+1` factor,
all positive inverse branches, and repeated cycles. It assumes no
forward convergence theorem. Its exponent is on the wrong side of
the sufficient budget by the strictly positive amount

\[
 \log_3\Lambda-\alpha_*
   =\frac{-\ln(1-p)}{600000\ln2\ln3}>0.
\]

The finite Green sum at this critical rate does not imply an
exponential improvement in `m`. Moreover L902's positive-root family
`n_t=2*3^t-1` makes `V` unbounded and gives
`sup_n P_pV(n)/V(n)=Lambda`. This rules out a uniform smaller
one-step factor for that potential; it does not rule out a strict
asymptotic estimate at each fixed root using a different argument.

[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|L901]]
obstructs a specified finite residue and pole class of one-step
potentials. Together these results retire those local certificates.
They leave a nonlocal first-arrival and return estimate open. Neither
result supplies the strict gain required by either cycle consumer.

## Nonlinear gain and verified finite exceptions

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_branching|nonlinear
construction]] uses a separate free parameter `s>1`. Put
`p_s=1-2^(-s)`, so `p_s` need not equal the fixed density fence `p` above,
and define

\[
 T_s f(n)=\sum_{a\ge1:\,3\mid2^a n-1}
       (3/2^a)^s f((2^a n-1)/3),\qquad
 V_s=\sum_{m\ge0}T_s^m1.
\]

L902 gives finite `V_s` and `T_s V_s=V_s-1`. For `r>1`,
`u=rs` and `W=V_s^r`,
[[theory/g0_cycles/L904_powered_green_transient_obstruction/_index|L904]]
proves that `T_u W` is finite and has row ratio

\[
 \theta(n)=\frac{T_uW(n)}{W(n)}
   =\left(1-\frac1{V_s(n)}\right)^r\sum_a\pi_a(n)^r<1,
 \quad
 \pi_a(n)=\frac{(3/2^a)^s V_s((2^a n-1)/3)}{V_s(n)-1}.
\]

This formula applies when `3` does not divide `n`; divisible rows
are zero. The convergence follows from the finite total of the nonnegative
branch contributions, not from summing a polynomial envelope for `W`.
The strict local inequality supplies no uniform quantitative slack.

Let `F` be a finite set of positive odd integers containing one, every
member verified to reach one. The held finite input permits
`F={1,3,...,199999}`. Write `J=|F|-1`. The open supplier is

\[
 \theta(n)\le q<e^{-u/600000}\qquad(n\notin F),\quad q>0.
\]

The finite-exception lemma proves that this would suffice. With
`a=(3/4)^u`, choose `max(q,a)<qbar<exp(-u/600000)` and put

\[
 S=\sum_{k=0}^{J}\frac{\bar q}{(\bar q-q)^{k+1}},\qquad
 C=\max\left(S,
       \frac{1+(1-a)S/\bar q}{1-a/\bar q}\right).
\]

Then `T_u^m1(n)<=C V_s(n)^r qbar^m` at every positive odd root.
An inverse path starting above one can visit each member of `F`
at most once and cannot visit one. At one its sole repeated transition
has weight `a`; an exit cannot return. These facts pay all exceptional
visits and repetitions without assuming that arbitrary trajectories enter
`F`. The displayed constants include the complete finite remainder.

For a nontrivial cycle with `K` odd steps and total exponent `A`,
the finite minimum fence gives `0<A ln2-K ln3<=K/600000`.
Its `j` repetitions contribute at least `exp(-ujK/600000)` to
`T_u^(jK)1(n)`. Setting `d=-ln(qbar)>u/600000`, any integer

\[
 j>\frac{\ln(CV_s(n)^r)}{K(d-u/600000)}
\]

contradicts the upper estimate. This is another complete direct
consumer; it makes no assertion about the conditioned coarse law.

For a fixed `s`, the proposed supplier can equivalently be sought as
a largest-branch estimate with a suitable power:

\[
 M_s(n)=\sup_a\frac{(3/2^a)^s V_s((2^a n-1)/3)}{V_s(n)}
       \le\kappa<e^{-s/600000}\qquad(n\notin F).
\]

The supremum uses the same admissible exponents, with `M_s=0` on empty
rows. Take `kappa>0`. The bound implies `theta<=kappa^(r-1)`. Choosing
`r>(-ln kappa)/(-ln kappa-s/600000)` supplies the required `q`.
Conversely the row bound gives `M_s<=q^(1/r)`. An adequate inequality
at some base exponent remains open; the full certificate below rules
out `s>=5/2` outside this particular `F`. A sufficient bound on the
accumulated weak-branch credit along actual inverse paths is a separate
open replacement.

[[theory/g0_cycles/L903_inverse_word_entropy_concentration/_index|L903]]
refutes uniform entropy growth for the complete finite-horizon word
law at positive roots congruent to `-1 mod 3^m`. That law has no
Green terminal weight, and the roots vary with `m`; it cannot be
substituted for `pi_a`. L904's actual transient `3077` defeats adequate
uniform powered drift for every `s>=3,r>1` on the whole domain.
It belongs to the verified `F`, so it does not refute the displayed
off-`F` supplier. For `1<s<2`, the proved averaged ternary norm gain
also fails to settle the question: a depth-`m` pointwise cylinder costs
`3^(m/v)`, which loses that gain, and positive integer addresses have
ternary measure zero. A new arithmetic estimate remains necessary.

## Complete Green tests and the remaining occupation estimate

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|strict
inverse sketch]] retains the same literal branches, weights and finite
set. Its contributions are author tier 0. They identify the strength of
the missing estimates and decide particular suppliers, without proving
a strict rate.

[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933]]
proves that the free-power estimate at all roots outside `F`, for some
`u>0` and `d>u/600000`, is equivalent to a common exponential lower
bound on their least depth-`m` ancestor, at a rate greater than
`1/600000`. The constants may depend on the root. Its rate-free
version is L526 itself. This characterizes the arithmetic obligation;
it is not a supplier of that growth. The fixed-geometric form has
separate explicit thresholds, so a free choice of `u` is not transferred
to L908's fixed exponent without another argument.

[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_index|L934]]
also distinguishes the all-roots hypothesis from the off-`F` direct
consumer: at root one the strict rate would imply a logarithmic total
odd stopping-time bound on its basin. No such extra conclusion is
claimed from the off-`F` form with arbitrary root constants alone.
[[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_index|L939]]
does obtain that consequence when one common constant bounds the root
factor by `C n^h`, with `h<=u`, on the basin of one. It evaluates the
rate at the last value outside `F`, cancelling that root factor against
the literal path weight. Every `K>u/d` then gives
`tau(z)<=K ln z+B` on the basin. Conversely a basin stopping bound
with some `K<600000` supplies suitable `u>1,d>u/600000` and a
common factor `C n^u`. The equivalence concerns existence of suitable
parameters; it neither bounds constants at every prescribed pair nor
covers arbitrary root-dependent constants. It assumes no convergence
of roots outside the basin. Polynomially controlled fixed-geometric
suppliers inherit this consequence, but no such supplier is proved.

[[theory/g0_cycles/L936_uniform_green_branch_convergence/_index|L936]]
shows that a uniform local branch gap outside any finite set would
force eventual periodicity of every positive orbit. At the stated
adequate threshold outside `F`, it would imply full convergence and
a logarithmic stopping-time bound. These are conditional consequences,
not counterexamples to a branch gap or to the weaker occupation method.

[[theory/g0_cycles/L935_off_f_green_branch_obstruction/_index|L935]]
does give an actual off-`F` obstruction: at `425645`, the incoming
branch through `283763` owns more than `249999/250000` of the full
Green mass for every `s>=5/2`. A complete finite source classification
and an analytic tail pay all omitted source heights and arrival times.
This refutes the displayed adequate branch and powered-row bounds in
that range. It does not refute smaller exponents, a larger finite
exceptional set, or a fixed-root rate with arbitrary finite constants.

[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|L937]]
sums the full conditional Haar Green law for `1<s<2`, including every
later time. Its branch concentration near the negative fixed address
defeats a uniform Haar spread premise. The conclusion supplies no
positive integer witness. The size-adapted conditional-mean potential
of [[theory/g0_cycles/L938_adaptive_haar_green_drift_obstruction/_index|L938]]
does fail at the actual positive root `86093441`, for every positive
power of that potential. Its terminal-step expansion is not a
counterexample for the full integer function `V_s`.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/occupation_attempts|occupation
argument]] keeps the entire identity

\[
 T_u^m1(n)=W(n)\mathbb E_n\left[
       \frac{\prod_{i<m}\theta(X_i)}{W(X_m)}\right].
\]

The required exponential estimate includes the terminal denominator
and every later visit. Finite source entropy gives no arrival-depth
bound. Actual arbitrarily long first-descent words defeat uniform
scalar or power-weighted time credit, and separated high-digit families
defeat the tested digit-sum potentials after every fixed block. Those
roots vary with the witnesses, so these failures do not refute a
fixed-root estimate. The full integer occupation rate remains open;
neither a ratio of partial Green sums nor an almost-everywhere theorem
can be substituted for it.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/integer_address_tests|literal
integer-address tests]] reject three proposed payments for that law.
At the first mismatch with the retained rational template, an actual
cheaper exponent increases the complete constant geometric row by
`2^s`; this is not a comparison of complete Green-weighted rows.
A six-step viable greedy choice loses to another viable word, and a
twelve-step integer continuation renews three matching ternary digits
twice at cheaper edges. The affine mismatch term prevents treating
the initial matching digits as a nonrenewable reserve. The proved
family preserves these failures above every fixed exceptional floor,
but its roots vary. It supplies neither a counterexample to a
fixed-root asymptotic rate nor a bound for the complete weighted law.

## The complete cylinder law and a root-dependent consumer

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/syracuse_measure|Syracuse
measure identity]] puts every inverse word in one law. This uses the
weighted inverse operator `T_u`, distinct from the shortcut map `T`.
For `u>0`, let independent exponents have probabilities
`P(a_i=k)=(2^u-1)2^(-uk)`, put `A_j=sum_(i<j)a_i`, and let
`mu_u` be the three-adic law of

\[
 S=\sum_{i\ge0}3^i2^{-A_{i+1}},\qquad
 \lambda_u=\frac{3^u}{2^u-1}.
\]

The exact normalization, including all exponents and later returns, is

\[
 T_u^m1(n)=\lambda_u^m\mu_u(n+3^m\mathbb Z_3).
\]

Summing over `0<=n<3^L`, for `m>=L`, gives the mass of the
cylinders whose ternary digits in positions `L,...,m-1` are zero,
multiplied by `lambda_u^m`. The off-`F` form removes balls whose
root has odd part in `F`. Corollary 2 there equates a common decay
rate with arbitrary finite root constants to the corresponding bounds
on every fixed finite window, with arbitrary finite window constants.
It supplies an exact object for the estimate, not a proof of that
estimate. Coarse balanced flattening has not supplied its value at
these specified addresses.

Proposition 6 there gives a weaker sufficient hypothesis directly for
all L526. For one common `u>0`, suppose every positive odd `n` outside
`F` has finite `C(n)` and a rate

\[
 d(n)>u\ln\left(1+\frac1{3n}\right),\qquad
 T_u^m1(n)\le C(n)e^{-d(n)m}\quad(m\ge0).
\]

At the least odd value `n` of a hypothetical nontrivial cycle, L933's
checked finite exceptions put `n` outside `F`. If the odd period has
length `K`, its repeated inverse word gives
`T_u^(jK)1(n)>=exp(-ujK ln(1+1/(3n)))`, contradicting this bound.
Thus the exponent may depend on the root and its required margin may
shrink with `n`. The common requirement `d>u/600000` implies this
one, but no converse or actual rate is supplied. This direct cycle
consumer uses no new transfer to L908's fixed-geometric phase estimate;
that separate interface is not asserted for the variable rate.

Haar-almost-everywhere decay and the opposite behavior at typical
points of `mu_u` do not decide the positive integers, a null set for
both laws. Reflection preserves absolute Fourier data while exchanging
the zero-digit and negative-integer digit conditions. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/phase_rigidity|phase-rigidity
tests]] also show why scalar height and final congruence alone have not
paid the required gain: a changing literal word can use all its height
to pay the available ternary precision, while an actual return has zero
closing residual and is a separate case. The failed uniform norm,
interval contraction and Mellin suppliers retain their stated scopes.
None bounds the complete positive-root law at either required rate.

## First visits, time charges and periodic returns

The [first-arrival decomposition](actual_phase/inverse_branching.md#first-arrivals-do-not-remove-the-return-obligation)
applies to the complete `T_u` law. It separates a spatial source bound
from the time margin required above. Write `U` for the positive odd
map, and let `tau_n(z)` be the first time the forward orbit of `z`
reaches `n`, including time zero. Put

\[
 b_h(n)=\sum_{\tau_n(z)=h}
       \left(\frac nz\right)^u
       \prod_{i<h}\left(\frac{3U^i(z)}{3U^i(z)+1}\right)^u.
\]

The product is the literal affine correction. The
[simple-path occupation theorem](positive_inverse_gain/simple_path_occupation.md)
proves that every finite simple positive shortcut path has at most
`6X^(39/40)` values at most `X>=1`, with reciprocal tail above `R>=1`
at most `240R^(-1/40)`. Its finite-path proof removes the last
`floor(log2 X)` vertices before using the iterate injectively.
Every first-visit segment is simple, even when its terminal root is
periodic. Its unpowered affine correction lies between `exp(-80)`
and one, so the displayed product lies between `exp(-80u)` and one.

If `n` is nonperiodic, each source has one hitting depth and
`T_u^m1(n)=b_m(n)`. For every `u>0` and each fixed depth the
strict law and exact-price law are therefore comparable:

\[
 e^{-80u}\sum_{U^m z=n}(n/z)^u
 \le T_u^m1(n)\le\sum_{U^m z=n}(n/z)^u.
\]

Both depth sums are finite, also for `0<u<=1`, because the lower
comparison and the finite geometric row of `T_u` bound the price
sum. For `u>1`, the complete uncharged sum is at most
`n^u sum_(z positive odd) z^(-u)`. More precisely, for `d>=0`,

\[
 e^{-80u}n^u\sum_{\tau_n(z)<\infty}z^{-u}e^{d\tau_n(z)}
 \le\sum_{m\ge0}e^{dm}T_u^m1(n)
 \le n^u\sum_{\tau_n(z)<\infty}z^{-u}e^{d\tau_n(z)}.
\]

These inequalities hold for nonnegative extended sums. They remove
the accumulated affine-product loss, but leave the exponential time
moment unproved for every positive `d`. Distinct low-vertex counting
bounds a visited maximum, not the duration in terms of the source
and endpoint heights. Finite charged mass at exponent `d` supplies
a pointwise rate at `d`; a pointwise rate at `d_0` supplies finite
charged mass only at the stated weaker exponents `d<d_0`.

If `n` is periodic with least odd period `K` and total division
exponent `A`, set `delta=A ln2-K ln3>0` and `Q=exp(-u delta)`.
Every path is its first visit followed by a number of complete returns.
Determinism and multiplicativity give

\[
 T_u^m1(n)=\sum_{jK\le m}Q^j b_{m-jK}(n),\qquad b_0(n)=1.
\]

For nonnegative sums the charged series factors as

\[
 \sum_{m\ge0}e^{dm}T_u^m1(n)
 =\left(\sum_{h\ge0}e^{dh}b_h(n)\right)
   \left(\sum_{j\ge0}(Qe^{dK})^j\right).
\]

Thus convergence of that series requires `d<u delta/K`, even if
every late first visit has already been bounded. A pointwise bound
`T_u^m1(n)<=C(n)exp(-dm)` has the weaker necessary restriction
`d<=u delta/K`; equality is not ruled out by the return word alone.
Series convergence at the boundary and a pointwise rate at the
boundary must not be identified.

At a least odd cycle value `n`, the positive offsets give
`delta/K<=ln(1+1/(3n))`. The sufficient rate above is strictly
larger than `u delta/K`, so its repeated-word contradiction is
explicit: choose an integer
`j>ln(C(n))/(d(n)K-u delta)`. Neither a first-visit estimate nor a
result whose hypothesis already assumes nonperiodicity proves this
all-root rate. The trivial odd cycle at one, with `Q=(3/4)^u`,
checks the return multiplicity; it lies inside the exceptional set
and is not a counterexample to a statement restricted outside it.

The [chain-limit identity](positive_inverse_gain/real_ternary_limit.md)
gives real Syracuse sum `n(1-P)` and three-adic sum `n`.
Simple-path occupation proves that they coincide from a positive
integer exactly on a pure repeated integer cycle. Summable chains,
uniformly summable chains and nonperiodicity are consequently
equivalent at positive odd integer roots. The all-root supplier off
`F` is equivalent to L526, using the same verified finite-entry
input. There is no extra slow-nonperiodic reciprocal-divergence case;
the open quantitative remainder is elapsed time and the repeated-cycle
factor, not uncharged reciprocal summability.

## Finite stopping policies and the full cycle consumer

[[theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/_index|L940]]
uses the same actual positive odd inverse branches and `T_s` weights,
but a different sufficient premise. Put
`s=3/2`, `c=200001/200000` and `F={1,3,...,199999}`.
Set `J_0=0` on `F` and one elsewhere, and keep `J_k=0` on `F` while

\[
 J_{k+1}(n)=\min\{1,cT_sJ_k(n)\}\qquad(n\notin F).
\]

Stopping pays one; entering `F` pays zero. Continuing retains every
actual exponent with its priced weight `c(3/2^a)^s`. The open input is
one finite `k(n)` with `J_{k(n)}(n)<1` for every positive odd `n`
outside `F`. The depth may depend on the root. This is a complete
conditional route to L526 without an all-time inverse-rate premise.

Indeed L933(f)'s checked finite entry makes every hypothetical
nontrivial odd cycle disjoint from `F`. For its length `K` and exponent
sum `A`, the literal positive offsets give
`0<A ln2-K ln3<K/600000`. Its priced inverse-edge product is therefore
`G=c^K(3^K/2^A)^s>1`, since `ln c>s/600000`.
Writing `g_i` for those edges, choose positive cyclic values with
`g_i h_(i+1)=G^(1/K) h_i` and `max h_i=1`. The full recurrence
preserves `J_k(n_i)>=h_i`, so a vertex with `h_i=1` has cost one
at every depth. The proposed all-root strict certificates contradict
that vertex. This argument covers every period; the finite input pays
all roots in `F`. There is no unexamined finite cycle range in this
conditional implication.

For a finite height `H`, force a payment of one at every root above
`H`. The full outgoing tail at the first admissible exponent `a_0`
whose child exceeds `H` is exactly

\[
 \frac{(3/2^{a_0})^s}{1-4^{-s}}.
\]

The resulting `J^H_k` dominates `J_k` and converges to it for every
fixed root and depth as `H` increases. Thus a strict finite-depth
certificate exists at a root if and only if one exists at some finite
height and depth. L940 gives the complete certificate
$J^{86093441000}_{106}(86093441)<691/1000$, with all 105743 reachable
states and every boundary exponent accounted for by exact integer
enclosures. This passes L938's particular root using a different
construction; it gives no bound on the height or depth needed at
an unexamined root.

At matching parameters an all-time rate with `d>ln c` supplies this
stopping premise. No converse for Collatz is established; the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/adaptive_stopping|finite-arm
example]] separates the two assertions only for general positive
kernels. Neither the conditional consumer nor the one-root certificate
supplies L908's fixed-geometric estimate, the minimum-floor boundary
rate, or a bound for the proportional-prefix endpoint-return term.
The stopping operation kills `F`; the minimum-floor operation instead
deletes every inverse path that drops below its chosen minimum. These
different killed laws are not identified.

The stopping page refutes every fixed height multiple on actual long
spines. Its proposed growing-height proof still leaves the factor
`c^j` unpaid at a depth-`j` boundary leaf. First-entrance estimates
cannot delete a priced cycle return. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/source_reweighting|source
reweighting tests]] further delimit the unchanged-word copying and
specified exponential Green transforms. The remaining construction
must pay the total priced leaf mass at every required integer; none
of those scoped failures proves that this is impossible.

## Exact stopping price and the remaining time cost

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/exact_stopping_price|exact-price
construction]] keeps the same literal inverse branches and killed set
`F`. On an edge from `n` to `y=R_a(n)=(2^a n-1)/3`,

\[
 \left(\frac3{2^a}\right)^s
 \left(1+\frac1{3y}\right)^s=\left(\frac ny\right)^s.
\]

Define `E_s f(n)=sum_a(n/R_a(n))^s f(R_a(n))`, with the same
admissible exponents, and `I_0=J_0`. Kill `F` and iterate
`I_(k+1)=min(1,E_s I_k)` elsewhere. The exact price along a path
ending at `z` is `(n/z)^s`. For `s>1`, a nonperiodic root outside `F` has
distinct inverse sources across all depths. With every value above
an integer height `H>=max(n,max F)` frozen at cost one, this gives

\[
 I^H_k(n)\le\frac{n^s(H-1)^{1-s}}{2(s-1)}
 \quad\text{for some }k\le\lceil H/2\rceil+1.
\]

At `s=3/2`, `H=max(n^3+2,max F)` makes this bound strictly below
one. Both bounds assume that the root is nonperiodic. On a
nontrivial cycle the vector `(x/x_max)^s` is instead a preserved
lower bound, so `I_k(x_max)=1` at every depth. Consequently the
all-root exact-price stopping assertion is equivalent to L526;
the source-counting proof cannot establish its own nonperiodicity
hypothesis.

For L940's `s=3/2`, `c=200001/200000` and verified `F`, every surviving
child exceeds 200000 and `(1+1/(3y))^s<c`. Thus `I_k<=J_k`, also
with a common finite height. A priced certificate implies an exact
certificate. The reverse implication has not been proved for Collatz.
The common strict-rate hypotheses also imply cycle exclusion, but
their converse from L526 is not supplied by this equivalence. In
particular, the exact construction removes the elapsed-time charge
that remains in the priced boundary mass; its polynomial height
bound cannot simply be inserted into the `J_k` argument.

The positive rational cycle with `K=971`, `A=1539` rejects proposed
suppliers only when their hypotheses transfer to its rational lattice.
Integer spacing does not transfer. Its arbitrarily long literal integer
shadows therefore require the separate integer tests above, whose
changing roots do not settle a fixed-root occupation estimate.

This distinction also matters for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_repair_boundary|periodic-repair
boundary]]. A fixed inverse word with `L` odd steps transports an
integer endpoint displacement only when `3^L` divides it. That
fixed-word divisibility condition gives no depletion law when the
endpoint and exponents change: the integer-address tests explicitly
regenerate matching precision. Neither fact constructs the periodic
integer boundary, pays all later inverse visits, or transfers a
strict rate between the different killed operators.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/basin_minimum_repair|least-basin
alternative]] permits a finite coalescer by comparing with the minimum
of the whole eventual-cycle basin. Its fixed-word repetition criterion
does not forbid digit regeneration under changing words. Its rational
basin control rejects only forcing hypotheses shared by that lattice.
The variable-clock height condition and the ternary companion's missing
bridge give no occupation bound, and the rounded completion's reciprocal
cost can stay bounded on repeated original periods. These are separate
tested suppliers, not a new impossibility claim for integer occupation.

## The exact endpoint interface and the compact transfer

In a unit window of the localized average the endpoint satisfies
`1<=y<=A+1`, `3` does not divide `y`, and its integer suffix
predecessor is positive. The suffix begins with a 1 and contains
exactly `m` ones. If its length is `ell`, put `t=v2(y)` and
`n=y/2^t`. Completing the suffix by `t` zero steps ends at the odd
root `n`. Its accelerated odd exponents then satisfy

\[
 a_1+\cdots+a_m=\ell+t,
 \qquad \prod_{i=1}^m 3p\,b^{a_i-1}
         =(3p)^m b^{\ell+t-m}.
\]

This matches the positive inverse operator's branches and weights.
It does not identify the two measures. Both phase averages still use
fixed-length, fixed-weight words, with the exact cut weights and
prefix interval masses of
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/coarse_shadow_windows|the
suffix law]]. The interval center contains `z-lambda_u*y`, its radius
contains the suffix slope, and the real cut further restricts the
prefix.

For the compact tent there is now a proved upper transfer. Use the
cell density `P=K/A`, and denote the compact slice at `y=2^t n`
by `E_(tau,y)`. Every prefix integral is at most one. The original
coefficient satisfies
`binom(A-ell,K-m)/binom(A,K)<=(A+1)P^m(1-P)^(ell-m)`.
Completing each literal suffix by its `t` even steps is injective
into the inverse paths to `n`. Hence L908 proves

\[
 E_{\tau,y}\le(A+1)(1-P)^{-t}P_P^m1(n).
\]

Its pathwise density comparison transfers an estimate at the fixed
fence `p=kappa_1` to every `P>=p`. If
`P_p^m1(n)<=C(n)3^(epsilon*m)` with `epsilon<alpha_star`,
then

\[
 E_{\tau,y}\le(A+1)C_y
         q^{\alpha(P)-(\alpha_*-\epsilon)},
 \quad
 C_y=(1-p)^{-t}y^{\sigma(p_c)-\sigma(p)}C(n),
 \qquad\sigma(P)=-\log_2(1-P).
\]

All decorated words of the cycle consumer lie at one fixed endpoint.
Thus finite root constants suffice; a uniform growth bound on `C(n)`
is not needed to obtain its explicit contradiction. The strict inverse
premise remains open. Arbitrary root constants do not, however, give
a polynomial bound for the full sum over `1<=y<=A`.

For wider windows the endpoint is only constrained by
`-T<y<=A+T`. The positive inverse theorem therefore cannot be applied
to every kernel tail without another estimate. L908 does not supply
those wider-tail bounds for `G_loc`. The nonlinear Green criterion
above has a free power parameter and its own direct consumer; it is
not automatically an estimate for the specific geometric operator at
`p=kappa_1`. This distinction preserves both routes without assuming
an unproved parameter comparison.

## Minimum-floor boundary interface

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/minimum_floor_excursions|minimum-floor
construction]] restricts the compact slice at an odd endpoint `y`
to literal suffix paths whose odd values are at least `y`. The entire
decorated-cycle lower bound survives when `y` is the cycle minimum.
Its inverse operator `P_(P,y)` deletes only branches falling below
that floor. At the same density `P=K/A`, the subset version of L908
therefore gives `E_(tau,y)^floor<=(A+1)P_(P,y)^m1(y)`.

Put `d_y=ln(1+1/(3y))` and `p_y=ln2/(ln3+d_y)`. The mean
cycle defect is strictly below `d_y` for a nontrivial cycle at `y`;
hence its density `P` exceeds `p_y`. The exact pathwise comparison is

\[
 P_{P,y}^m1(y)\le
 \left(\frac{\Lambda(P)}{\Lambda(p_y)}\right)^m
 P_{p_y,y}^m1(y).
\]

The floor removes the root-height factor, since the same paths satisfy
`2^B>=3^m`. Thus the unproved boundary rate
`P_(p_y,y)^m1(y)<=C_y3^(alpha(p_y)m)` would compose with the
consumer with strictly positive gap
`D(p_y)-D(P)`, where `D=beta-alpha`. The linked account gives
its explicit finite repetition threshold. Neither this transfer nor
its lack of an additional strict margin proves the boundary rate.

The full critical Green function restricts to this floor and can be
powered with total exponent `sigma(p_y)` exactly. The attempted
nondecreasing boundary envelope for it fails, including above every
finite exceptional cutoff. Replacing that envelope by an unspecified
boundary supersolution is not a repaired estimate: the complete
first-return matrix has spectral radius zero or greater than one at
the requested time tilt, according as the corresponding actual cycles
are absent or present. Its terminal excursions need a separate
quantitative bound. No fixed-root rate or whole-method impossibility
is inferred from these scoped failures.

This killed operator differs from the unrestricted integer operator in
L933--L938. Those ancestor equivalences and Green counterexamples are
not asserted for the floor-restricted law. In particular L935's
large-base-exponent witness does not refute the minimum-floor candidate
at base exponent `5/4`; the two-return calculation is its own test.

## Proportional-prefix and first-entrance interface

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/proportional_prefix_phase|proportional-prefix
construction]] retains a fixed suffix length `b=m/theta`, a prefix
of length `L=ell m` and weight `L/2`, and the original full-cell
denominator. Its total density is
`p=(1+ell/2)/(1/theta+ell)`, distinct from `theta`. Its radius is
rounded from `8A exp(-eta m)`, where `eta=ln2/theta-ln3`.
The normalized selected slice is
`Xi_(y,b)=binom(L,L/2)2^(-L) J_b/H_b`. Any controlled exponential
bound in `L` would close every nontrivial cycle through the explicit
finite repetition threshold on that page.

The fixed-endpoint transfer remains valid for this subset, but its
critical inverse estimate does not suffice: the inverse exponent exceeds
the decorated cycle signal by exactly
`sigma(p)*eta+ell*D(1/2||p)>0`. No parameter interpolation or
automatic rate gain is imported from L902 or L908.

A fixed-count fractional moment does prove an exponential estimate
for the strict first-entrance part of `J_b/H_b`. The height separation
comes from distinct actual odd states before the first hit. It fails
to cover paths that already visited the endpoint. Those paths contain
a literal floor return, and their renewal sum includes the predecessor
`z=y` on each repeated return word. The central prefix window then
contains almost all of its mass. The whole marked estimate is equivalent
to L526 given the finite minimum input; the first-entrance estimate
is not a substitute for it. This neither supplies nor refutes the
unrestricted inverse-occupation rate.

## Minimum decoding and repeated-word exits

[[theory/g0_cycles/L895_minimum_parity_decoder/_index|L895]] gives a
finite arithmetic decoder at a positive rational cycle minimum.
With `L=A+ceil(log2 K)` and
`M=floor(1/(2^(A/K)-3))`, its least parity residue obeys
`r_L<=M` exactly when the fixed point is an integer. A nonzero
return defect is rejected by its specified mismatch bit; a zero
defect persists. This is not an exclusion of the latter case.
[[theory/g0_cycles/L896_minimum_residue_stopping_equivalence/_index|L896]]
identifies the proposed strict minimum-residue gap with a global
coefficient-stopping property. Neither side of that equivalence is
proved. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/_index|minimum
construction]] thus retains a precise open integer complement.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/arithmetic_height|arithmetic-height
test]] rules out eventual pointwise nonincrease for
`kappa log(n/e)+F(sigma(n))`, `kappa>0`, on positive integers prime
to `3e`, for fixed positive `e` prime to six. Here `sigma` records
a fixed congruence and finitely many polynomial valuations, and the
joint correction `F` is arbitrary. Actual expanding segments have two
separately fixed endpoint signatures, so their unbounded growth defeats
any fixed correction difference. The pair-energy identity also holds,
but its proposed minimum-and-spacing relaxation has both signs on
explicit noninvariant sets. Neither result excludes cycle-specific
inequalities or the decoder's zero defect.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/_index|bounded-climb
alternative]] shares the literal affine carry but uses actual
trajectory returns rather than a conditioned word law.
[[theory/g0_cycles/L865_exact_repeated_word_exits/_index|L865]] computes
the maximal repetitions of any chosen word from its full integer
coordinate. Its depletion is exact while that word is fixed.
Changing words incurs the full switch offset, whose cyclic product
is an equality. Contracting words can have a positive zero coordinate.
These cases remain part of the target.

[[theory/g0_cycles/L866_finite_coordinate_return_loops/_index|L866]]
excludes ranks in its fixed finite polynomial-coordinate,
magnitude-monotone class by actual ascending returns. Its starting
integer may grow with the requested precision. It neither constructs
a nontrivial positive cycle nor excludes every adaptive rank.

[[theory/g0_cycles/L867_height_selected_word_exits/_index|L867]]
supplies a specific selector: at an odd anchor `x>=3`, take complete
run words up to the first boundary with length at least the binary
height of `x`. Its full integer coordinate is nonzero. It allows one
or two maximal copies, and exactly one if the selected word contracts.
A hypothetical selected-word period gives `K<4h(n)` at its true global
minimum `n`. The qualified effective estimate in
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
together with exact comparisons and finite literal descent, closes
that local exception. L328 retains its existing source qualifications;
this use does not independently verify its source theorem.

An arbitrary longer cycle need not equal a selected word. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/height_selected_returns|selected-exit
construction]] still needs a global switch or reselection budget on
full integer states with the original floor retained. The general
contracting zero problem for arbitrary words is not claimed solved.
Local repetition depletion cannot replace the global budget in a phase
argument.

[[theory/g0_cycles/L868_selected_exit_digit_regeneration/_index|L868]]
tests that budget on actual cap-four height-selected exits. In its family,
all input constant binary runs have length at most seventeen, while higher exit
residues can be prescribed arbitrarily. The input and exit have the same
next raw type `(4,1)` and valuations `(6,3)` of `49z+65` at two and
three. Thus the specified longest-run and coordinatewise-monotone
height/run ranks fail even after removing any finite range of starting
floors. Unrestricted digit or history dependence is not excluded.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/digit_regeneration|primitive-word
compression test]] keeps a distinction needed for composition. For its
word `W=((4,1),(1,1),(2,1),(3,1))`, height selection chooses `W^r`,
used once; compression selects
`W` and its `r` maximal copies. The primitive coordinate decreases
locally, but the next change of word has an unpaid cost. Exact moving,
residual and frozen-coordinate witnesses prevent treating this local
decrease as a global rank. A complete alternative still needs a payment
on the full integer trajectory with its original floor retained, or an
additional restriction on positive integer cyclic chains.

The input and exit integers vary with the prescribed output precision.
Consequently this family does not contradict the inverse premise above,
which allows a separate finite `C(n)` at each fixed root. Its arbitrarily
long finite raw continuations neither hold that root fixed nor construct
an infinite bounded-climb survivor. L868 and L907 address different
losses of information: the former keeps actual trajectories and refutes
specified reselection statistics; the latter drops literal suffix
realizability and admits a false return. Neither supplies a signed
phase estimate, and combining them gives no such estimate.

## Finite words and canonical entry

[[theory/g0_cycles/L869_finite_radix_path_reduction/_index|L869]]
gives an exact alternative representation of the integer-cycle obligation.
For a finite rational-base word of length `L` with noninteger value of
reduced denominator `2^s`, the budget `L-s` decreases at every accepted halving
and is unchanged by appending one. Under a cap `M` on consecutive
append steps, every such path has at most `(M+1)(L-s)+M` edges.
Every directed word cycle has positive integer values and actual
shortcut parity, and every positive integer cycle has its canonical
word cycle. Thus acyclicity on word values at least three is equivalent
to L526. The fractional rank supplies no rank on those integer states
and no weighted inverse growth rate.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/canonical_tail|canonical-entry
calculation]] fixes a separate gap in the proposed greedy ordinal
budget. With `X_j=n_j+1` at selected endpoints and
`f(X)=floor((X-1)/2)`, its first entry into the last infinite layer
has ordinal `omega+f(X_0)`. Before a stop or a new climb record,
the subsequent remainder, while the preceding remainder is positive,
is exactly `min_(0<=i<=j)(i+f(X_i))-j`. The original floor is
retained. This identifies the reachable deadline; it does not bound
the future positive trajectory before that deadline. The fully
initialized `3n-1` cycle through seventeen exhausts the same budget,
so its local growth bounds and canonical initialization do not alone
supply the positive-sign barrier.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/radix_normalization|normalization
tests]] also retain exact failures of digit-count, suffix-credit,
integer-priority and padded-precision payments. A successful integer
rank or canonical non-exhaustion theorem would close L526 through the
bounded-climb consumer. To supply the quantitative phase consumer
instead, a construction must additionally control the weighted
inverse paths at its required exponential rate. The finite-word
correspondence and entry identities provide no such estimate.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/carry_ancestry|carry-ancestry
construction]] pays a persistent cut through canonical normalization.
If its integer prefix has value `v`, a halving with cut carry
`q in {0,1,2}` sends it to `(v-q)/2`; odd steps leave it unchanged.
After `E` halvings its exact ledger is
`v_0=2^E v_E+sum_(e<E)2^e q_e`. First absorption occurs after
`h(v_0)-1` or `h(v_0)` halvings, where `h(v)` is binary height.
This is a bound for one cut. The actual initialized path from 31
absorbs at 445 without descent or a new climb record, so restarting
at the absorbed integer requires another payment.

Charge the greedy ordinal only at the first selected endpoint after
absorption, retaining the same original floor, cap, literal stop tests
and climb-record schedule. Its conditional rank is

\[
 \omega^\omega(M-m)+\omega\alpha+h(v).
\]

The product `omega alpha` has `omega` on the left. Surviving prefixes
pay intermediate selected exits; an ordinal drop pays a renewed cut;
a new record pays the remaining rank. This available ordinal budget
dominates the earlier per-exit budget. Thus non-exhaustion of the
earlier rule implies non-exhaustion of this packet rule, with no
converse asserted. Positive packet non-exhaustion would close the
bounded-climb statement and then L526 through L2's tier-1 minimum
reduction. That non-exhaustion remains open. Composing the paid carry
identities around a cycle recovers the ordinary affine identity,
without an extra deficit or an inverse-rate estimate.

## Combined standing and next link

The retained improvements are an exact critical inverse construction,
a convergent nonlinear gain and finite-exception repair, a finite minimum
decoder, height-selected word exits, a finite-word cycle correspondence,
an exact canonical-entry deadline, and an all-length digit-regeneration
obstruction to the specified rank repairs. The strict inverse rate has
an exact least-ancestor interface; complete Green and occupation tests
also delimit its proposed suppliers. L939 identifies the additional
basin stopping-time burden of polynomial root control. L940 supplies
a separate full cycle consumer and one complete finite stopping
certificate. Carry ancestry pays one prefix and gives a larger
conditional packet budget. Exact-price stopping characterizes L526
without a time margin; the actual integer-address witnesses reject
three local attempts to supply that margin. The scoped counterexamples
decide the tested local suppliers. Their infinite
assertions rest on their proofs; finite evidence tests the declared
identities and witnesses. None proves a quantitative upper gain at
the actual closing phase.

The complete Syracuse law retains all weighted words in the same
normalization, and its root-dependent rate has a direct full-cycle
consumer. The [[theory/g0_cycles/L973_separator_clock_transfer/_index|L973
separator transfer]] separately supplies exact integer acceptance and a
conditional intermediate-height bound. Neither result supplies the
other's missing input: the local transfer gives no weighted cylinder
decay, and the measure identity gives no forced smaller member of a
particular cycle basin.

Uniform simple-path occupation now gives a depth-independent
comparison between strict weights and exact prices at nonperiodic
roots, and characterizes integer real/three-adic coincidences as purely
periodic chains. This settles the qualitative nonperiodic part but
supplies neither the time exponent nor exclusion of the root's repeated
cycle word. The separate
[basin-kernel construction](periodic_coalescence/basin_kernel.md)
uses L974's exact restriction transfer and L975's elementary rigidity.
Its missing finite semantic family or all-input unit-state identity
is not obtained from occupation bounds. Conversely those restriction
identities provide no gain for the complete weighted inverse law.

The live phase choices are the original-measure localized interval
estimate and a strict positive-root inverse growth estimate. The latter
has a precise off-`F` branch criterion and an unpaid time/return estimate.
The specified branch criterion fails for `s>=5/2`; the positive integer
question for `1<s<2`, and also `2<=s<5/2`, is not settled by those tests.
The Haar concentration and adaptive-mean obstruction do not enlarge
that parameter range for the full integer Green function.
The minimum-floor restriction has a complete root-calibrated conditional
consumer but no adequate excursion estimate; its nondecreasing boundary
closure is retired. No hardest quantitative link is discharged by that
reduction or by the return-matrix identity.
The proportional-prefix construction bounds its strict first-entrance
complement and fixes its finite consumer. Its endpoint-return component
still carries the cycle question, and central coarse flattening supplies
no gain on that term.
The minimum-pinning complement remains open, and the bounded-climb route
still owes positive non-exhaustion at its initialized absorption packets.
Its returned identities provide no strict inverse exponent or phase gain.
The finite stopping alternative separately owes one complete priced
certificate at every required integer; its exact boundary sum and
one-root success do not discharge that universal obligation. The
weaker exact-price equivalence does not prove the priced supplier
or a strict occupation rate, and changing-root regeneration does
not refute either full supplier.
Each complete sufficient alternative would imply L526; none is completed
by combining the currently held identities alone.

The least-basin finite-repair alternative has a complete minimality
consumer and no periodic-output obligation. Its universal supplier is
nevertheless equivalent to L526. The tested whole-word constructions
have not forced an integer origin below that minimum, including the
transient prefix and the short-run or missing-block complement. It
supplies neither a strict inverse rate nor the original signed-phase
estimate. No new cycle exclusion follows from this alternative.
