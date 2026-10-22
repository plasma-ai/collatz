---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/phase_and_crossing
desc: |
  Two actual nonlocal selectors tested against DEEP. Logarithmic phase
  returns retain an uncontrolled integer winding; bounded backward
  contexts cannot repair it into near-critical squares. Critical count
  crossings are cofinal at zero lower growth but have opposite-parity
  endpoints. Neither selector supplies the required plateau or lift.
tags: []
sources: []
created: 2026-10-21T11:31:03Z
updated: 2026-10-21T11:31:03Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/phase_and_crossing

This tests two nonlocal constructions for the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/_index|fixed-orbit
DEEP supplier]]. The deductions are author-recorded by Plasma AI. They
decide the stated proposed inferences, not the full forcing joint. In
particular, a cofinal family of approximate returns is not an inventory
of eligible mechanical powers with one nonzero lift ceiling.

Fix one positive shortcut orbit x_t, with Div, H2_V, global NT and
unbounded odd depths as on the owning sketch. All selections below stay
on this orbit. No limiting sequence of different positive seeds is used
to construct an infinite orbit. The finite controls test only the
particular implications identified below.

## Operation: return the logarithmic phase at actual odd times

Write z_i=x_(tau_i) for successive actual odd points, let
a_i=tau_(i+1)-tau_i, and put alpha=log_2(3). The exact recurrence is

\[
 z_{i+1}=\frac{3z_i+1}{2^{a_i}},\qquad
 \log_2 z_{i+q}-\log_2 z_i
 =q\alpha-B+\eta_{i,q},\quad
 B=\sum_{j=i}^{i+q-1}a_j,                            \tag{1}
\]

where eta_(i,q) is the sum of log_2(1+1/(3z_j)) on those q
odd steps. Set m_i=min_(t>=tau_i) x_t. Div makes m_i tend to
infinity. The value-tail estimate of
[[theory/g2_divergence/L926_actual_bridge_core_escape/_index|L926,
at author tier 0]], gives

\[
 0<\eta_{i,q}\le\frac{K}{3\log 2}m_i^{-\gamma}
 \quad\hbox{for every }q\ge1.                       \tag{2}
\]

Here log in the denominator is natural logarithm. This uses L926's
whole-orbit counting input, with its qualitative constants and unread
original source dependencies. It is not a new source import or an
extension of L887. The logarithmic-phase mechanism also appears, with
its distinct SAT configuration, in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/actual_configuration|bounded-depth
configuration]]. Its positional consumer is not assumed here.

Choose integer pairs (p_j,q_j) with q_j tending to infinity and
q_j alpha-p_j tending to zero. After each chosen H2 checkpoint, take
the first actual odd time, and take the checkpoint sufficiently late
that (2) tends to zero. This is a genuine common cofinal selection of
actual phase-return pairs, and their gaps B_j are at least q_j. H2
supplies the checkpoint; the following odd base need not itself be pd,
and no bounded waiting time or depth bound at that base is asserted.
Both endpoints eventually lie beyond any previously fixed finite halo.

The attempted implication is that these returns can be made into
covered squares with a uniform lift. Its **deciding test** retains
the integer discarded by reduction modulo one. Put W=B-p. Then

\[
 \log_2\frac{z_{i+q}}{z_i}
 =-W+(q\alpha-p)+\eta_{i,q}.                        \tag{3}
\]

Neither (2) nor phase recurrence bounds W. Even W=0 would give
only a small relative change in value. The square test is the separate
integer condition

\[
 v_2(z_{i+q}-z_i)\ge B,
 \qquad 0<|z_{i+q}-z_i|\le C(n,V)2^B.               \tag{4}
\]

On a divergent orbit the difference is nonzero. Equality of the first
B parity bits is equivalent to the valuation condition: each shared
shortcut branch decreases the difference's 2-adic valuation by one.
When it holds, (4) gives the actual square lift with its original sign.
No implication from a leading-digit or logarithmic match to this
trailing-digit condition is established.

Div is used essentially in (2), not to infer recurrence of low bits.
Global NT controls growth from every fixed base but gives no bound on
the integer W at these moving bases. Unbounded depth supplies neither
that bound nor the mechanical coding. These distinctions remain even
though the phase-return pairs themselves really are cofinal.

### Actual controls outside the old repeated events

The six signed (19,12) controls in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/return_controls|retained
return controls]] are tested after their old event ends. On each entire
convergent orbit choose the first subsequent odd pd point of depth at
most three; its pd status is checked against the entire future. Advance
by q=665 odd points and use p=1054. The exact finite product in (1)
lies strictly between 1 and 1+2^(-20), and

\[
 \frac{999}{1000}
 <2^W\frac{z_{i+665}}{z_i}
 <\frac{1001}{1000}.                               \tag{5}
\]

Nevertheless the actual data are:

| Old repetition | Selected time | New endpoint | B | W | Matching parity length |
|---|---|---|---|---|---|
| 1111 | 21111 | 22369 | 1258 | 204 | 3 |
| 752 | 14288 | 15561 | 1273 | 219 | 4 |
| 662 | 12578 | 13878 | 1300 | 246 | 3 |
| 303 | 5757 | 7081 | 1324 | 270 | 4 |
| 931 | 17689 | 19041 | 1352 | 298 | 1 |
| 572 | 10868 | 12180 | 1312 | 258 | 1 |

The minimum value in each segment has at least 5488 binary digits.
Thus a small finite correction and an actual shallow pd base do not
repair the phase-to-parity inference. These are six different finite
controls, not divergent examples or a counterexample to Div/H2/NT.
Their true infinite correction products are not asserted to converge.
The check uses only the displayed finite products.

**Post-mortem.** The operation really preserves the fixed orbit and can
be nonlocal. Its scalar return discards an integer winding, and then
does not control the physical parity match or the value scale in (4).
Invoking equidistribution would still discard those quantities. A
repair must provide actual time changes or a joint arithmetic return;
renormalizing the endpoint by a power of two is not such a time change.

## Attempted repair: use actual backward contexts

Pure dyadic correction has an immediate branch obstruction. Suppose
both original endpoints are odd. Moving them backwards through actual
zero chains by a and b steps replaces their values by 2^a z_i and
2^b z_(i+q), and their gap by P=B+a-b. To neutralize W requires
b-a=W. If a differs from b, their value difference has valuation
min(a,b). The incoming zero chain before the later odd endpoint has
length at most B-1, so P>a>=min(a,b). The new pair cannot be a
square. Dividing an odd endpoint by two is not an actual forward step.

There is a stronger obstruction allowing arbitrary bounded actual
backward words, including odd letters. Fix M>=0 and define

\[
 \epsilon_M=\min\bigl(\{1\}\cup
    \{\operatorname{dist}(k\alpha,\mathbb Z):1\le k\le M\}\bigr)>0.
                                                               \tag{6}
\]

Take original odd times u<v, let B=v-u and let q be their odd-step
count. Suppose |q alpha-p|<epsilon_M/4 for an integer p. Move
back by actual offsets 0<=a,b<=M, obtaining s=u-a and t=v-b.
Suppose P=t-s>M, the actual length-P words at s and t agree,
and their common weight N satisfies |N alpha-P|<epsilon_M/4.
Then necessarily

\[
 a=b,\qquad B=p=P,\qquad N=q.                       \tag{7}
\]

To prove it, let k_a and k_b count the odd steps from s to u and
from t to v. Literal interval counting gives N=q+k_a-k_b and
P=B+a-b. Hence

\[
 |(k_a-k_b)\alpha-(B-p+a-b)|<\epsilon_M/2.           \tag{8}
\]

Since |k_a-k_b|<=M, (6) forces k_a=k_b. The remaining integer
B-p+a-b is zero. The two identical parity prefixes contain their
original odd endpoints at offsets a and b, each smaller than P.
If a<b, the bit at offset a is one in both words, so the common
prefix has strictly more ones before b than before a. This contradicts
k_a=k_b. The case b<a is the same. Thus a=b and (7) follows.

This is a statement about **backward** contexts. A new event starting
after an original endpoint is not covered by this proof. The constant M
is fixed across the event family; an offset bounded by its prefix time
is not a uniform M. For fixed M, two near-critical families eventually
meet (6), so bounded backward contexts cannot remove nonzero winding.

**Post-mortem.** Actual recentering preserves branch information, but
near-criticality fixes its net odd count, and the repeated prefix then
fixes its offset. The hoped-for freedom to remove W is absent. Growing
contexts or genuine forward surgery remain different operations and
would owe their actual carries, occurrence and lift estimates. This
obstruction gives no such construction and no all-context impossibility.

## Distinct replacement: slide a physical count window

Retain the physical clock instead of folding it modulo a logarithm.
For a fixed P>=2 put

\[
 F_t(P)=\sum_{j=t}^{t+P-1}(x_j\bmod2),\qquad
 K=\lfloor P/\alpha\rfloor,
 \quad 3^K<2^P<3^{K+1}.                            \tag{9}
\]

Consider first the zero-lower-growth case
g=liminf_(t->infinity) log_2(x_t)/t=0. NT forces cofinally many
t with F_t(P)>=K+1. Otherwise every sufficiently late disjoint
P-block has at most K odd steps, so its logarithmic product drift
is at most K alpha-P<0. This contradicts NT at that fixed tail
base. Similarly g=0 forces cofinally many F_t(P)<=K. Otherwise
the disjoint blocks all have drift at least (K+1)alpha-P>0;
positive carries give linear growth at their endpoints. Between them
T(x)>=x/2 fills the fixed-length gaps, contradicting g=0.

The exact increment is

\[
 F_{t+1}(P)-F_t(P)=b_{t+P}-b_t\in\{-1,0,1\},
 \qquad b_t=x_t\bmod2.                              \tag{10}
\]

Thus both crossings K to K+1 and K+1 to K occur cofinally.
For any sequence P tending to infinity, one may select these crossings
on a common cofinal set of actual times, after any prescribed H2
checkpoints. This selection imposes no bound on the wait or depth at
the crossing. Div, NT and the additional g=0 condition do the work;
H2 and DEEP supply no extra coding in this argument. The g>0
complement remains explicit.

The proposed implication was to interpolate between expansion and
contraction and obtain a bounded return, then a square. Its **death
test** fails exactly at the crossing: (10) says the two endpoints have
opposite parity. Their difference is odd. They do not agree even in
the first parity bit, and (4) fails for every P>=1.

The value difference also has no discrete intermediate-value property.
Writing D_t=x_(t+P)-x_t, a downward count crossing gives

\[
 D_{t+1}=\frac{D_t-2x_t-1}{2},                      \tag{11}
\]

and an upward crossing gives

\[
 D_{t+1}=\frac{3D_t+2x_t+1}{2}.                     \tag{12}
\]

The jump is of order x_t. For each fixed P, once the divergent
orbit is large enough, windows of weight at most K contract and
windows of weight at least K+1 expand. Indeed their carries are
uniformly bounded for that fixed P, while the nonzero multiplicative
gap is fixed. Equations (11)--(12) can jump directly across zero;
they need not produce a small difference or any divisibility by 2^P.

### A full-future pd control for the interpolation failure

For any pair P,K from (9) with K>=2, prescribe
v=1^(K+1)0^(P-K), of length L=P+1 and weight O=K+1, with
carry c. For every N>=L+3O define

\[
 n_N=[-c(3^O)^{-1}]_{2^N}.                          \tag{13}
\]

These are positive odd integers with actual word v followed by N-L
zeros. Their endpoint Q_N lies in [1,3^O]. The proof of
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829's
positive completion and whole-future pd certificate]], at tier 0,
applies with at least 3O padding zeros. Time K is a genuine pd
point of depth one: every subsequently prescribed branch is even,
and the endpoint bound controls its entire subsequent future.

At time zero the count is K+1; at time one it is K. The pair's
value difference is odd, and for all sufficiently large N the two
differences have opposite signs. Moreover

\[
 n_N=\frac{Q_N2^N-c}{3^O}\longrightarrow\infty,
 \qquad \frac{|x_P-x_0|}{2^P}\longrightarrow\infty. \tag{14}
\]

The first limit follows from Q_N>=1, and the second from the fixed
positive coefficient 3^(K+1)/2^P-1 in x_P-x_0. Thus the gap
scale cannot be repaired by a constant depending only on this finite
pd profile. These varying seeds are not a fixed-orbit counterexample,
and (14) does not refute an orbit-dependent C(n,V).

The exact checks use (P,K)=(5,3),(19,11),(65,41),(84,52),
(485,306),(1054,664), each with four padding lengths. Every
control has the stated entire-future pd certificate. No assertion
about divergence, global NT or the subsequent orbit's growth is made.

**Post-mortem.** The sliding operation supplies actual cofinal
near-critical counts in the g=0 case. The same exact increment that
allows the count to cross forces a parity disagreement, while the
affine value map makes a macroscopic jump. Thus count continuity
does not supply value continuity or repetition. The finite controls
show this with positive realization and a genuine shallow pd point.
A proof using more than these facts could still work, but the
interpolation mechanism itself supplies no bounded lift.

## Plateau replacement and the unresolved arithmetic

The next attempted repair keeps a whole level interval instead of a
crossing. Equation (10) proves the exact equivalence

\[
 F_t(P)=F_{t+1}(P)=\cdots=F_{t+P}(P)
 \quad\Longleftrightarrow\quad
 b_{t+j}=b_{t+P+j}\quad(0\le j<P).                 \tag{15}
\]

Thus a plateau of P+1 count values really is an actual square. The
cofinal crossing argument supplies neither such a plateau at a
near-critical level nor a bound for its lift. Unbounded odd runs give
long plateaus at level P, with the constant word one, not the required
near-critical primitive periods. Mechanical shape is a further
restriction even after (15) holds.

Trying to use cancellation in the signed difference does not repair
this: on a matched branch D_(t+1)=3^(b_t)D_t/2, but each mismatch
inserts the actual term of order x_t in (11) or (12). A scalar
telescoping count of upward and downward crossings gives no small
sum of those differently weighted reset terms. No bound for that sum
has been derived from H2, NT or the reciprocal tail estimate.

**Post-mortem.** Equation (15) identifies, rather than weakens, the
old square requirement. Calling a desired plateau a recurrence theorem
would merely rename it. The full pair of actual values and its reset
terms must be retained in any further use of the sliding operation;
a bound on the number or signs of count crossings is insufficient.
The value-scale comparison must hold on those same growing plateaus,
with one C(n,V), and their words must have a proved consumer.

## Contribution and remaining cases

The phase selector's cofinality and the zero-growth count selector's
cofinality are proved at author standing. The proposed implications
from them to the required events fail at the stated steps. No DEEP
supplier link is closed, and these preliminary selections do not
reduce its hardest missing arithmetic to a proved easier condition.

The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/nonlocal_returns/_index|exact
evidence]] retains the nonlocal signed controls, all small positive
11010 controls, unrestricted maximal-lift samples, the finite pd
crossings, plateau equivalence and the L886 range. The new phase
probe on L886's large control starts strictly beyond its right halo;
it constructs no replacement square. Any proposed plateau contained
in that halo is still subject to L886's exclusion. No original sign,
three-shift or physical address is changed into a consumer input.

L887 remains the conditional consumer for growing eligible events of
bounded repetition. Its unbounded-repetition complement, arbitrarily
sparse events, failure of a common lift bound and absent mechanical
inventory all remain open. L925 and L926 keep their separate held
interfaces. The g>0 case is not handled by the count-crossing proof,
and the g=0 case is not excluded by it. A new arithmetic estimate on
the actual reset cocycle, or a different fixed-orbit construction,
is needed before this route can advance beyond these deciding tests.
No literature theorem, independent warrant or whole-CARRY conclusion
is inferred from this exploration.
