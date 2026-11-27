---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking
title: "Original-source quiet-cut carry transport and escaping branches"
desc: "Conditional H2 transfer from cofinal carry returns, the inward mass required by zero-defect escape, and the open original-source and unbounded-lag inputs."
tags: []
sources: []
created: 2026-10-27T21:15:00Z
updated: 2026-10-28T06:41:53Z
---

# Original-source quiet-cut carry transport and escaping branches

***

The target remains L528. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|whole-original sketch]]
fixes a hypothetical least ordinary divergent H2 n, its smaller
h=(n-1)/2, and X_t=T^(t+1)n,Y_t=T^t h. All results below have
author standing. There is no whole-target proof or confirmed keystone.

## The two companion cases

A positive ordinary orbit that is not divergent repeats a value in a
finite set and is bounded. Thus precisely one of these cases remains:

1. The smaller h is bounded and eventually periodic.
2. It is divergent and non-H2, since otherwise h contradicts minimality.

The second case would be a counterexample to L527. Relative to the
unproved premise L527, excluding the first case is equivalent to L528.
This relative equivalence is not an unconditional barrier theorem and
does not prohibit arithmetic using the actual original prefixes.

In the first case, let the positive companion cycle have length l and
weight p. Its positive carry gives 3^p<2^l, and
s_h(t)=(p/l)t+O(1). Divergence of X gives the exact growth relation

    log X_t=s_n(t+1) log 3-(t+1) log 2+o(t),

because the odd-step corrections log(1+1/(3X)) tend to zero. Hence

    a_t log 3=log X_t+t(log 2-(p/l)log 3)+o(t),

so a_t tends to positive infinity at least linearly.
[[theory/g2_divergence/L4867_terminal_small_center_cutoff/_index|The terminal-center calculation]]
also gives X_t/3^a_t->0 and Y_t-X_t/3^a_t approaching the positive
cycle values from below. It excludes certain small special centers,
not arbitrary changing centers.

For fixed clocks, Y_(t+l)=Y_t but s_h(t+l)=s_h(t)+p: the odd
count is linear plus a periodic remainder, not periodic. Nor do
varying clocks preserve periodicity of the selected values. On source
one, the increasing clocks k_t=2t+e_t give T^k_t(1)=1+e_t for
any nonperiodic binary sequence e_t. The whole clock must stay in a
source-preserving comparison.

## Complete consumers for bounded lag

Let p_t=3^max(a_t,0),q_t=3^max(-a_t,0) and
c_t=q_t(X_t+1)-p_t(Y_t+1). The
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|valuation-locking theorem]]
proves that tail bounds |a_t|<=K and v2(c_t)<=H for nonzero c_t
give the complete comparison

    D_h(t)<=D_n(t+1)+5[(2K+1)H+2K].

During an output odd run, each input zero spends one unit of lag and
each common odd step spends one binary divisibility digit of nonzero c.
After these bounded delays, c=0 locks the remaining input run to the
output. Bounded lag alone transfers divergence, by contraction over
any hypothetical positive output cycle. Consequently these two bounds
would contradict least badness on this branch.

The [[theory/g2_divergence/L4874_half_source_normalized_price/_index|open normalized price]]
R_t=|q_t X_t-p_t Y_t|/3^|a_t|<n supplies
H=floor(log_2((n+1)3^K-1)). Its original binary-lift recurrence
retains the least source residue r and both exact endpoint powers of
three. The one lift is paid by R'<=(3R+1)/2. The zero lift keeps
r fixed and is the precise open step. The original-prefix hypothesis
cannot be replaced by a bound on free endpoints.

The [[theory/g2_divergence/L4877_interior_exit_depth_transport/_index|interior-exit refinement]]
needs a bound H only on common odd segments ending strictly inside a
Y-run. With at most J interruptions in each such run it gives loss
5J(H+1); bounded lag supplies J=2K. Benign common segments reaching
the output run's end need no bound. The exact exit carry is 3^j u
when the entry carry is 2^j u, u odd. An exit price less than
(n+1)3^K therefore implies j<K+log_3(n+1). That price is still
open and the odd unit can change between actual entries.

There is also a consumer which does not need an all-clock valuation
or height bound. Conditional on precisely L4864's stated rational
Subspace Theorem premise,
[[theory/g2_divergence/L4878_quiet_cut_carry_transport/_index|the per-run phase argument]]
sets C=3^K, V_t=C c_t/q_t, G_K=(C^2+C)/2 and proves

    D_h(t)<=max{D_n(t+1)+5L_K,
       3A_K+(33/10)log2(|V_t|+2G_K+1)}.              (Q)

Here L_K is a finite effective locking delay and A_K is a finite
constant not made effective. During one Y-run, V follows 3V/2 at
input ones and (V+C)/2 at input zeros, of which there are at most
2K. Both signs conjugate to at most 2K+1 expanding phases with
fixed positive centers and ordinary integer endpoints. L4864 bounds
the nonlocking run by (11/10)log2(|V_start|+1)+A_K. The carry
can grow by at most 3/2 per clock plus a bounded forcing. The strict
inequality 3^33<2^53 pays this growth in the complete future
supremum. No bound on the total number of runs is used.

Thus the precise open supplier on this branch can be weakened to

    for some finite W with cofinal actual input quiet cuts,
    liminf_(t->infinity, D_n(t+1)<=W) |c_t| < infinity. (S)

The input cuts use the complete future envelope; they can in particular
be actual present-dominated cuts of bounded depth. A finite prefix
estimate is insufficient. Under bounded lag, (S) is equivalent to a
bounded subsequence of R at those same cuts. Its bound need not be
less than n, since the literal h is already positive integral and
smaller. Bounded lag separately transfers divergence, so (S) and (Q)
would contradict least badness. All these implications remain at author
standing. No supplier, new independent tier or escaping-lag conclusion
is inferred from the phase theorem.

The [[theory/g2_divergence/L4884_returning_carry_h2_transport/_index|last-departure theorem]]
weakens the supplier further, under exactly the same phase premise:

    liminf_(t->infinity) |c_t| < infinity.                 (R)

No alignment of these bounded visits with quiet cuts is assumed. Before
each actual input quiet cut, take the last departure from a fixed carry
band, unless that quiet cut already lies in the band. The departure carry
is bounded. Swap the tracks and use the nonlocking-run estimate through
the interval before the quiet cut; the strict ternary discount bounds the
complete input envelope at the departure. These departures are cofinal
because bounded carry visits are cofinal. Equation (Q) then transfers H2.
This proves the implication from (R) to (S), not (R) itself.

Consequently a least bad bounded-lag pair must have \(|c_t|\to\infty\)
on its entire tail, conditional on the phase premise. Initial zero carry
does not supply repeated returns. An ordinary 107-bit control in L4884
reaches carry 9999 and returns to zero within one fixed 105-clock paired
prefix while retaining its full input floor. Its finite excursions and
eventual convergence do not decide recurrence on a hypothetical bad source.

## Ordinary rebuilding and the next sourcewise test

The [[theory/g2_divergence/L4879_unit_carry_depth_rebuilding/_index|fixed ordinary rebuilding witness]]
n=269082880852794390897586022395 reaches a=1,c=-2^j with
j=2,4,8,12 at clocks 5,18,41,83. Its displayed lag stays in [0,2]
and the entire displayed original input and consecutive-odd inverse
floors stay at least n. The unit-minus-one exit valuation drops to
zero or 1+v2(j), but exact connectors rebuild it. Thus neither that
local valuation drop nor v2(n+1)+2K is a global bound, even within
the odd-unit-minus-one subclass. The example converges and retains
the full normalized-price bound, so it does not refute L4874 or (S).

The separate source 5535 has X=22447,Y=2495,a=2,c=-16 at
clock 16, with input and output remaining runs four and six. Its 13
source bits are already fixed; all later original lifts have digit zero.
The full displayed floor and consecutive-odd inverse floor pass. A new
nonzero source bit cannot be required for each deep entry.

The exact original zero-lift interface of L4874 remains a tested
continuation. Retain the least source residue r, both endpoints X,Y
and both powers P,Q. One lifts pay the elementary R'<=(3R+1)/2
bound; zero lifts leave the original fixed. Seek (R) or (S), allowing
large intermediate carries. Existing complete-history price tests are
finite first tests of (S) as well. They do not prove a cofinal ordinary
selection. A sourcewise estimate, rather than a larger pruned census,
is the missing input. Unbounded recurrent lags and both escapes remain
outside all the bounded-lag consumers.

## What completed excursions do and do not supply

[[theory/g2_divergence/L4875_closed_return_controls/_index|A complete ordinary unit excursion]]
has input odd runs at most four, an output run of 59, and full
D_n(16)=6,D_h(15)=173, while retaining the original input floor.
It returns to exactly the same unit state. Thus closing the excursion
does not by itself provide a small local depth charge. The example
converges and does not refute an eventual source-dependent assertion
on a least bad original.

A separate exact finite-state language has arbitrarily long lag-zero
return gaps but output runs at most three. A selected lag-zero gap
envelope can therefore be infinite while the formal output envelope
is at most nine. Another label or the entire finite state set repairs
this clock. This invalidates treating failure of the sufficient gap
certificate as equivalent to failure of H2 transport.

For freely prescribed words, even discrepancy one is insufficient:
[[theory/g2_divergence/L4876_discrepancy_one_depth_separation/_index|the geometric block pair]]
has cofinally zero complete input envelopes but output envelopes
tending to infinity. It violates the half-source arithmetic at clock
three. A valid repair must use that actual arithmetic or supply the
sourcewise timing hypothesis of
[[theory/g2_divergence/L4870_recurrent_lag_renewal_transport/_index|the recurrent-lag theorem]].

## Hardest unresolved branch and attempted repairs

For bounded h, repeated companion cycle phases retain

    2^L B_q=3^s B_p+C(u)-3^a_q C(v),

where a_q-a_p=s(u)-s(v), v is the actual companion segment, and
u and B include the full original input prefix. Bare subtraction
cancels the original source coefficient but leaves changing powers
and carries; it has not isolated a fixed nonzero defect. An independent
inequality on those terms or a genuine source-preserving operation
remains open. Cancellation alone is not a prohibition on such an
inequality.

The cycle-period subtraction can be made exact in plus coordinates.
Write \(r\) for the cycle's odd weight and \(l\) for its length,
\(U=Y_t+1=Y_{t+l}+1\), \(Z=X_t+1\), and let \(u,v\) be the
two actual words of length \(l\). For late positive lag,
\(a'=a+|u|_1-r\) and

\[
C_+(v)=(2^l-3^r)U,\qquad
2^lc_{t+l}=3^{|u|_1}c_t+C_+(u)-3^{a'}C_+(v).
\]

After setting \(d_t=c_t/3^a+U=Z/3^a\), this is exactly

\[
2^ld_{t+l}=3^rd_t+3^{-a'}C_+(u).
\]

The full cycle boundary cancels the proposed fixed defect and leaves
native input forcing. Comparing one and two periods merely applies the
carry concatenation law. A bound on the actual input words, or a distinct
source-preserving operation, is still unknown. This calculation does not
rule out all arithmetic repairs of the periodic-companion branch.

For an ordinary divergent source the finite normalized limit has an
independent arithmetic input, described below. It supplies no confinement
of a real shadow in a fixed short interval. Odd-step clocks still have
varying multipliers 3/2^g, so a fixed-ratio geometric-progression theorem
does not apply directly. A switching-multiplier estimate is open.

The [[theory/g2_divergence/L4871_original_word_edit_constraints/_index|original edit identities]]
leave unequal clocks and weights available. A divergent positive
ordinary orbit is injective and, from its minimum n, satisfies for
theta>1

    sum_t (n/x_t)^theta <= 1+n/(theta-1).

This follows by comparison with all distinct integers x>=n. A finite
expected witness count alone does not imply a positive probability of
zero witnesses, and no pointwise ordinary-source edit theorem follows
from such a heuristic. Original integrality, payment and common future
remain separate obligations.

## Completed tails: equality and rate are separate

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|The distinct-prefix reciprocal estimate]]
gives sum_j 1/T^j(z)<infinity on any divergent ordinary source z,
since its orbit has no repeated value. Put P_z(t)=3^s_z(t)/2^t.
The exact product formula

    T^t(z)/P_z(t)
      =z product_(j<t, T^j(z) odd)(1+1/(3T^j(z)))

has a finite positive limit. Divergence then gives P_z(t)->infinity,
so the same limit is

    Lambda(z)=lim_(t->infinity)(T^t(z)+1)/P_z(t).

This uses ordinary distinctness and the arithmetic estimate of L6000,
not divergence of an arbitrary real affine history. It does not imply
anything about a bounded companion. On the bounded-lag branch both
ordinary sources diverge by L4873. Dividing the exact shifted residual
by P_n(t+1) gives

    (c_t/q_t)/P_n(t+1)
      =(X_t+1)/P_n(t+1)-2(Y_t+1)/P_h(t).

A bounded-carry cofinal subsequence therefore necessarily forces
Lambda(n)=2Lambda(h). Choosing the particular h=(n-1)/2 does
not prove this equality. If it does hold, set H(z)=Lambda(z)-(z+1).
The shift identity Lambda(T^s z)=P_z(s)Lambda(z) then gives

    c_t/q_t=3^a_t H(Y_t)-H(X_t).                     (T)

Equality selection and boundedness of this signed difference at the
actual quiet cuts are independent missing obligations. Reciprocal
summability makes each completion finite; it does not by itself bound
the signed residual in (T). An absolute tail bound or an estimate at
different clocks is not (S).

The same reciprocal estimate bounds the accumulated product in the
L4871 edit-cost identity, so its A_i=S_i/(3x_i) tends to zero on
an ordinary divergent source. It does not supply an integral paid edit:
one must still change an early bit and meet the last ternary constraint.

The sourcewise carry-return construction is a tested continuation
of the bounded-lag branch. The bounded-companion and unbounded-lag
cases retain their exact open input: an ordinary-source operation or a
complete carry/timing estimate. None is supplied by formal recurrence,
Haar-almost-sure behavior or changing finite originals. A focused check
of the two phase conjugations and the all-future supremum would address
the new consumer's pivotal uncertainty before substantial downstream
use; no independent standing is claimed in advance.

## Signed centers at actual quiet returns

[[theory/g2_divergence/L4880_completed_signed_quiet_returns/_index|The completed residual and signed-renewal theorem]]
makes the equality/rate interface exact. Put G_t=3^eZ_t/2^t,
M=(n+1)/2, Z_t=X_t+1 and U_t=Y_t+1. With F the contracting-step
plus-coordinate sum, it gives

    c_t/q_t=G_t Delta+3^a_t F(U_t)-F(Z_t),
    Delta=F(3M)-3F(M)=(3/2)(Lambda(n)-2Lambda(h)),
    c_t/(q_t G_t)->Delta.

For Delta!=0 there is no cofinal bounded absolute carry for this pair.
This does not exclude valuation arguments or whole-original operations.
For Delta=0 the signed difference remains the required input. Although
the total forward reciprocal mass is exactly Fstar=3+4F, its boundedness
at quiet cuts is a stronger sufficient condition, not an equivalence.
[[theory/g2_divergence/L4881_signed_quiet_mass_separation/_index|A fully coupled formal construction]]
has bounded lag and carry, Delta=0, positive exponential multiplier
growth and cofinal quiet cuts while the mass tends to infinity on every
bounded-depth subsequence. Long prefixes come from explicit, varying
ordinary originals; the infinite formal word has no ordinary original
here. Summability alone also supplies no positive exponential growth rate.

On the actual bounded-lag branch, the H2 input has cofinal quiet cuts.
One lag A recurs at them, and G_t->infinity permits a thinning t_i with
G_(t_(i+1))/G_(t_i)>=2. This proves cut selection without a bounded-delay
growth ladder. It does not bound the signed centers of these returns.

[[theory/g2_divergence/L4882_actual_return_center_correction/_index|The actual center formula]]
retains both equal-weight words u_i,v_i and the original incoming carry:

    E_i=q Cplus(u_i)-p Cplus(v_i),
    theta_i=E_i/(2^L_i-3^s_i),
    c_(i+1)=lambda_i c_i+(1-lambda_i)theta_i.

The complete signed renewal weights are positive and sum to one. Thus
Delta=0 and |theta_i|<=B imply |c_(t_i)|<=B. Conversely bounded carry
at these cuts bounds centers by three times the carry bound. Allowing
an existential thinning, the center formulation retains the exact signed
supplier; a particular first-available selector is only a sufficient test.

The first tests retain eleven complete ordinary source histories, including
27 and 23547. Every selected actual doubling return and finite telescoping
identity is replayed. The long finite controls converge, so they do not
define a nonzero divergent Delta or refute every local arithmetic supplier.
Their center sizes are neither a universal bound nor an infinite occurrence
theorem. The next arithmetic input is a bound

    |q Cplus(u)-p Cplus(v)| <= B(n)|2^L-3^s|

on a useful cofinal selection, using the exact retained original
r,X,Y,P,Q and zero-lift constraints. Large intermediate carries are
allowed. The independent equality Delta=0 still needs an argument.

## Actual window correction and a paid original guard

Equal input blocks do not force equal centers. L4882 retains one ordinary
original whose successive A=010000000111 windows have complete quiet
input cuts and a full displayed original floor but centers -2016/4015
and -4362/4015. The two-window minus one-window center residual has
ternary valuation one. Consecutive cofinal returns sharing a single
rational center would instead force constant integer carry by dyadic
divisibility; that hypothesis is an occurrence obligation. The displayed
contracting windows do not refute bounded centers at doubling cuts.

The parallel
[[theory/g2_divergence/L4883_paid_five_thirty_join/_index|paid original operation]]
uses unequal clocks and weights:

    n=26379591+1377495072k, m=20562591+1073741824k,
    T^5(n)=T^30(m), 0<m<n, k>=0.

The input and alternate original words are guarded in full, and every
n is divisible by three, so the operation is not a smaller ancestor of
n itself. The retained large witness keeps its entire original floor
through clock 241. This excludes the displayed original progression
from least divergent H2 sources, but does not force its guard on an
arbitrary source. A later encounter still needs the whole-prefix pullback
and price. Sourcewise center payment, completion equality, useful original
guard occurrence, and the unbounded-lag branches are exact remaining gaps.

## What an escaping zero-defect carry must spend

On the bounded-lag branch, put \(E=c/q\), \(f=X\bmod2\),
\(e=Y\bmod2\), and \(J=q(1-f)-p(1-e)\). The
[[theory/g2_divergence/L4885_escaping_carry_inward_mass/_index|exact inward-product theorem]]
gives, on a sufficiently late escaping tail,

\[
\frac{E_N/G_N}{E_T/G_T}
=\prod_{t=T}^{N-1}(1+J_t/c_t),\qquad |J_t|\leq3^K.
\]

If \(\Delta=0\), this positive product tends to zero. Therefore
\(\sum_t\max(0,-J_t/c_t)=\infty\), and in particular
\(\sum_t1/|c_t|=\infty\). Positive carry pays inward mass on
actual \(10\) steps and on \(00\) steps with positive lag;
negative carry pays on \(01\) and on \(00\) with negative lag.
The last-departure theorem supplies escape for a least bad bounded-lag
pair conditional on the phase premise; it does not supply \(\Delta=0\).

A finite total inward budget on one escaping ordinary pair would rule
out this zero-defect case without controlling every reciprocal carry
clock. The naive charge to a new nonzero source digit fails: on \(n=5535\),
at \(t=20\), \((X,Y,a,c)=(113642,12635,2,-81)\) and
\(J/c=-1/81\), after all thirteen source bits are fixed and while
the whole displayed input floor remains \(5535\). Conversely, an
unrestricted finite budget is false on the bounded \(n=11\) pair,
whose exact repeating carry cycle contributes inward mass \(1/3\)
per circuit. The proposed budget must retain escape and pay zero lifts.

This is a concrete open supplier, not a generic carry theorem. A retained
200039-edge formal feedback word checks the signed identities but has
no asserted infinite ordinary original, completion defect or growth limit.
The ordinary reciprocal estimate of L6000 applies to actual source
values, not directly to a changing signed difference \(c\). A bound
that identifies carry size with an orbit value without further arithmetic
is unsupported. Both the cumulative original-source budget and a direct
carry-return selection remain unrefuted by their finite tests.

## The ordinary source cannot be replaced by integer carry

[[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/_index|The exact bounded-lag controller]]
has two infinite continuations from the half-source lock. A feedback
continuation has negative carry of order sqrt(t), zero completion
defect, summable reciprocal multipliers, divergent potentials on both
tracks and infinite inward mass. Constant growth instead has nonzero
negative defect and can have real-shadow completion ratio in (1,3).
Both obey the literal integer-carry parity recurrence and have formal
H2 on both tracks. Their ordinary finite realizations vary with the
horizon; neither supplies an ordinary infinite source or an H1 companion.

Thus carry recurrence, bounded lag, positive real divergence, finite
completions and formal H2 do not give the desired inward budget,
bounded-potential recurrence or ternary-power completion ratio.
Treating the carry as an ordinary Collatz orbit would lose determinism:
it has two controlled successors, and repeating a carry does not repeat
an endpoint. The one ordinary original or its least-bad H1 companion
must enter a repair.

There is a useful exact simplification of the potential consumer. At
finite horizon H put w_Z(u)=P_Z(t)/P_Z(u). Summing its step changes
gives

    sum_(t<=u<H) w_Z(u)+3w_Z(H)=3+4tau_Z^H(t).

Since w_Y(u)/w_X(u)=3^(a_u-a_t), a bound |a|<=K gives, on
passing to finite completions,

    tau_Y<=3(9^K-1)/4+9^K tau_X

and the reverse inequality. Under Delta=0 this bounds
|c|<=3^K[3(9^K-1)/4+(1+9^K)tau_X]. Finite liminf tau_X
would therefore supply bounded carry at cofinal arbitrary clocks and
the conditional L4884 consumer. It remains an ordinary-source
supplier; the formal controller has both potentials tending to infinity.

The [[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/controls|original-source controls]]
also rule out charging a new carry-valuation record to a new nonzero
source bit. The single n=17023 has a new v2(c)=4 at clock23,
after its fifteen source bits, with complete D_X=4,D_Y=31 and the
displayed original floor. Its tracks converge, so the divergent-H1
version of an amortized source budget remains open.

A concrete repair is to charge the whole preparation of the nonlocking
long Y-runs selected by L4886. In the negative band [-5,-3],
C=-c/q satisfies C_next+1/27<=(3/2)(C+1/27). A target Y-run
with two X interruptions i<j has the exact boundary equation

    2^d c_end/3^d=c_start+27[(2/3)^i+3(2/3)^j].

This retains the odd unit, a ternary-unit reachability restriction and
the preparation interval. Exact finite searches exclude the next
d=24 and d=32 runs within 36 and 48 preparation clocks from
(-5,-2690010), in this band and with X odd runs at most d/2.
A different length d=19 is reached from (-5,-21870) after 24
preparation clocks. These finite results supply no uniform estimate
for an unbounded starting carry.

The actual original n=590938707794285061734395 realizes complete
Y-runs12 and19 at clocks24 and60. Their ternary-unit dyadic
difference still leaves residual -97525760/59049 after retaining
the unequal original prefixes and boundary carries. They are odd-run
windows, not L4280's screened zero gaps. Extending the shorter
least-source prefix changes its original by4299644990491*2^37;
free steering is therefore not a source-preserving operation.

The open link is an amortized estimate in the fixed ordinary n,
using H1 and the complete preparations, or a bounded potential/carry
subsequence. Local bit charges and arbitrary integral entries do not
provide it. Delta!=0, signed-center selection, unbounded recurrent
lag, both lag escapes and periodic companions remain distinct gaps.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_burst_debt|companion burst-debt argument]]
retains an elementary exponential carry requirement at nonlocking run
starts and its weighted future-mass consequence. The sharper conditional
phase estimate forces potential escape on an H1 companion, but supplies
no bounded recurrence. The explicit formal H1 control L4888 pays every
such debt with finite reciprocal mass. An unrestricted one-orbit NoUndo
assertion is therefore neither a word-level theorem nor an established
easier replacement for the coupled original-source preparation bound.

## Potential growth and the remaining return unit

For a divergent track \(x\), let
\(\tau_x(t)=P_t\Lambda_x-(x_t+1)\). At zero defect,
\(c=p\tau_Y-q\tau_X\). The
[[theory/g2_divergence/L4886_nonzero_carry_potential_return/_index|nonzero common-odd theorem]]
shows that a common odd segment of length \(j\) with nonzero carry
forces one endpoint potential to be at least \(3^j/(2\cdot3^K)\).
At that endpoint, putting \(A=x+1\), it also gives
\(\sum_{i\geq e,\,x_i\text{ even}}A/(x_i+1)\geq\min(A,\tau)/2\),
where \(e\) is the segment endpoint.

Unbounded common odd runs alone are insufficient: the formal zero-carry
word \(B^jA(B^{10}A)^\infty\), with \(B=1\) and
\(A=010000000111\), has endpoint potentials independent of \(j\).
For the actual least bad bounded-lag pair, however, the elementary
locking-delay estimate shows that output runs offending quiet input cuts
cannot lock. At most \(2K\) interruptions then supply cofinal
nonzero common odd segments of unbounded length. This selection uses
no Subspace Theorem premise; applying the potential conclusion still
requires the separate equality \(\Delta=0\).

The quantitative L6000 bound gives a further exact obstruction to a
bounded-unit repair. Set \(K_0=8/(1-2^{-1/40})\) and let \(M\)
be the future minimum of a selected track at such a segment's start.
Its normalized plus product satisfies, on a sufficiently late divergent
tail,

\[
\tau_x(t)/(x_t+1)
\leq \exp(K_0M^{-1/40})-1\leq2K_0M^{-1/40}.
\]

One track has start potential at least \(2^j/(2\cdot3^K)\).
Consequently its future minimum obeys

\[
M\leq\left[4\cdot3^K K_0\frac{x_t+1}{2^j}\right]^{40}.
\]

The unit \((x_t+1)/2^j\) is a positive ordinary integer. A uniform
bound on both tracks' units along these cofinal segments would contradict
divergence. No such bounded-unit selection is known. The inequalities
allow large units and deep future returns without a return below the
original \(n\); a paid operation or an additional source estimate is
still needed.
