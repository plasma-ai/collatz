---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/count_return_transport
desc: |
  A complete actual count excursion cancels its value-sized resets only
  into a nonzero carry difference. Positive whole-future pd controls
  defeat the proposed bounded return. Forward retiming can repair
  winding and parity, but still needs a common absolute lift bound.
tags: []
sources: []
created: 2026-10-21T12:46:06Z
updated: 2026-10-21T12:46:06Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/count_return_transport

This tests two operations on the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/_index|fixed-orbit
DEEP sketch]]. All deductions and controls are author-recorded by Plasma AI.
Neither operation supplies the required common cofinal eligible events and
one nonzero signed-lift ceiling. The first proposed forcing implication fails;
the second is a valid repair operation with an unproved supplier.

Fix one actual positive orbit x_t=T^t(n), with Div, H2_V, global NT
and unbounded odd depths as on that sketch. Put b_t=x_t mod 2 and
alpha=log_2(3). The constructions used to select times below stay on this
one orbit. Families of different positive seeds are used only to test the
specific finite implications, never as divergent-orbit counterexamples.

## A closed count excursion retains its full carry

For a fixed P>=2 set K=floor(P/alpha),
F_t=sum_(t<=j<t+P) b_j and D_t=x_(t+P)-x_t. In the case
g=liminf log_2(x_t)/t=0, the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/phase_and_crossing|actual
critical-crossing argument]] supplies both directions K to K+1 and
K+1 to K cofinally. Choose a downward crossing t beyond a prescribed
H2 checkpoint and any previously fixed halo. Let t+h be the first
subsequent return to K+1. It exists by cofinality of upward crossings,
and

\[
 F_t=F_{t+h}=K+1,
 \qquad F_{t+j}\le K\quad(1\le j<h).                 \tag{1}
\]

Choosing successive P tending to infinity gives common cofinal actual
excursions in this g=0 case. The selection gives no bound on h, the
waiting time or the depth at the excursion. The g>0 complement is not
covered. H2 locates checkpoints before the selections; NT and g=0,
not H2, force the crossings.

The proposed improvement over a single crossing was to transport across
the **entire** excursion and cancel its value-sized reset terms. Let U
and V be the actual length-h words at t and t+P, and let c_U,c_V
be their affine carries. Endpoint count equality in (1) gives
|U|_1=|V|_1=J. Therefore the exact transported difference is

\[
 2^hD_{t+h}=3^JD_t+E,
 \qquad E=c_V-c_U.                                  \tag{2}
\]

This is a genuine cancellation of the intervening actual-value terms,
but it does not say that E is zero or small. It is the difference of
the two independently composed actual carries, not a freely chosen
residue or a fixed S-unit coefficient.

More precisely, for distinct equal-weight words of length h, let ell
be their first differing position. Then

\[
 v_2(c_V-c_U)=\ell.                                 \tag{3}
\]

To prove this, divide each carry by the common odd number 3^J.
If o_i counts the preceding ones, the result is the finite sum of
2^i/3^(o_i+1) over one positions. Terms before ell agree. Exactly
one sum has an odd multiple of 2^ell at ell; all later terms
are divisible by 2^(ell+1) in the 2-adic integers. Multiplication
by 3^J preserves the valuation. Equivalently, for words of possibly
different weights J_U,J_V, the same argument gives valuation ell
for 3^(J_U)c_V-3^(J_V)c_U.

At the downward crossing, U starts in one and V in zero. Thus
E is odd. Abelian count return has not created even one extra bit of
agreement between these transporting words. The high divisibility of
3^JD_t+E in (2) is imposed by the actual endpoint; treating it as
smallness would discard the very quantity the selector must control.

**Deciding test.** Does the minimum of |D_s|/2^P over the whole
closed excursion have a bound depending only on its finite pd and
count profile, or does one of its points necessarily start an actual
P-square? The following family answers both questions negatively.
It does not answer whether the full Div/H2/NT conjunction could
supply a bound depending on its one fixed seed.

## Positive pd excursions with no small intermediate gap

Fix P,K with 3^K<2^P<3^(K+1), K>=2 and E_0=P-K>=2.
Put J=K+1, Z=ceil(3J/2), and prescribe

\[
 W=1^J0^{E_0},\quad |W|=P+1,
 \qquad v=1\,0^Z W^2.                              \tag{4}
\]

Write L=|v|, O=|v|_1 and c=c_v. For every N>=L+3O define

\[
 n_N=[-c(3^O)^{-1}]_{2^N}.                           \tag{5}
\]

The positive-completion proof of
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829,
at author tier 0]], gives the literal actual prefix v followed by
N-L zeros and endpoint q_N in [1,3^O]. Time zero is a genuine
whole-future pd point of depth one. Within the prefix, every later
nonzero depth is at most J and occurs at time at least Z+1, so its
score 3d-2t is below 3. The padding certificate bounds the entire
remaining actual future, rather than assuming that it converges.

The selected downward crossing is at s=Z+1; it is the first one
after the checkpoint. Its first return is at s+h with h=J+1.
The count is J at both ends and J-1 at the J interior positions.
Before s, positive-time departing bits are zero, so the count cannot
decrease; the initial one departs below the critical level, since
P<2J and Z>=3J/2. This also verifies the first-crossing selection.
The transporting words and defect are exactly

\[
 U=1^J0,
 \qquad V=01^J,
 \qquad c_V-c_U=3^J-2^J.                            \tag{6}
\]

Thus the closed excursion has an exponentially large, odd carry
difference, despite equality of its two transported odd counts.

Every D_(s+j), 0<=j<=h, is an affine function of n_N with a
nonzero leading coefficient. Indeed, the length-P window has weight
J or J-1, and its multiplier 3^(F_(s+j))/2^P is never one.
Also

\[
 n_N=\frac{q_N2^N-c}{3^O}\longrightarrow\infty.
\]

There are only h+1 positions. Consequently

\[
 \min_{0\le j\le h}\frac{|D_{s+j}|}{2^P}
       \longrightarrow\infty.                    \tag{7}
\]

For sufficiently large N the endpoint gaps are positive and all
interior gaps negative. The whole excursion therefore jumps across
zero twice without any small gap. It also has no actual P-square
at any of these starting positions. The prescribed word has period
P+1; comparison with shift P compares adjacent letters of its cyclic
period. The matching lengths at these starts are at most
max(J-1,E_0-1)<P. Every first disagreement lies within the two
prescribed copies. This checks physical parity, not merely the counts.

The evidence uses six cells through (P,K)=(1054,664), each at four
padding lengths. It checks every point of the closed excursion, its
first-return property, both independently composed carries, the branch
guards and the whole-future pd certificate. No limit over these varying
seeds is used to produce a positive divergent orbit.

**Post-mortem.** Complete transport does remove the individual
value-sized resets, but replaces them by the full carry difference.
Equal counts are insufficient for its 2-adic precision, and the
entire closed excursion need not improve the absolute value scale.
The example refutes the proposed finite-profile interpolation, even
with actual positivity and a global pd checkpoint. It leaves open a
new estimate using the whole fixed divergent orbit. Retrying count
cancellation alone adds no such input; the replacement below keeps
the actual forward contexts and tests parity separately from size.

## Distinct replacement: retime both endpoints forward

The backward-context obstruction in the phase-return analysis does
not prohibit forward retiming. Here is its exact interface.

Fix M>=0 and put
epsilon_M=min({1} union {dist(k alpha,Z):1<=k<=M})>0.
Let u<v be actual odd times, let B=v-u and q be the odd count
between them, and suppose |q alpha-p|<epsilon_M/4. Move forward
by actual offsets 0<=a,b<=M to s=u+a and t=v+b, with
P=t-s>0. Let k_a,k_b be the odd counts in the two added contexts,
and N the count from s to t. If also
|N alpha-P|<epsilon_M/4, then

\[
 k_a=k_b,\quad N=q,\quad P=p,
 \qquad B-p=a-b.                                   \tag{8}
\]

Indeed N=q-k_a+k_b and P=B-a+b. Subtract the two small
logarithmic errors. Irrational separation at the fixed M forces
k_a=k_b, and then the remaining integer is zero. Unlike backward
retiming, the new repeated prefixes do not contain the original odd
endpoints, so the odd-rank argument does not force a=b. Only
|B-p|<=M is necessary. A winding outside this range cannot be
repaired by these bounded forward contexts.

Even when the new length-P words agree, their lift must still be
bounded. Let k=k_a=k_b, m=max(a,b), z_u=x_u,z_v=x_v, and
let c_a,c_b be the two context carries. The original sign is retained
in the exact normalized gap

\[
 y=\frac{x_s-x_t}{2^P}
  =\frac{3^k(2^{m-a}z_u-2^{m-b}z_v)
             +2^{m-a}c_a-2^{m-b}c_b}{2^{P+m}}.       \tag{9}
\]

It is an integer when the actual words give a square. Its numerator
needs an absolute bound on the same selected pairs; a small relative
phase error does not give that bound.

### Winding and parity really can be repaired

Take a canonical mechanical word w of length P and weight Q with
3/2<P/Q<2. Its last one is at P-2. Prescribe the actual context
100 w^2. At its first odd point u, and at v=u+P+1 (the last
odd point of the first w), the physical gap is P+1 and the
odd count is Q. Advance by a=3 and b=2. The resulting points
s=u+3 and t=s+P start the actual square w^2. Thus winding one
has been removed, with equal added odd counts one. The original
endpoints agree for exactly two parity bits, whereas the new ones
agree for at least P bits.

This construction is realizable with genuine whole-future pd as
well. Use the fixed prefix

\[
 v=1\,000\,100\,w^2                                \tag{10}
\]

in (5), with its own L,O,c, and N>=L+3O. Time zero is pd of
depth one: after the initial zeros the prescribed depths are at most
two, and the same padding bound controls every subsequent state.
Here u=4, s=7, v=u+P+1 and t=s+P. The next bit after w^2
is zero, whereas w starts in one. The square is exactly maximal;
its lift is odd, and the new matching length is exactly P.

For each fixed w, as N tends to infinity the start x_s tends
to infinity. Since delta=2^P-3^Q is nonzero,

\[
 y_N=\frac{\delta x_s-c_w}{2^{2P}},
 \qquad |y_N|\longrightarrow\infty.                 \tag{11}
\]

The same family therefore retains a full-future shallow pd point,
actual forward repair, the exact square and its correct sign, while
losing any bound determined just by that finite profile. In (9) it
has k=1, m=3 and c_a=c_b=1, so

\[
 y_N=\frac{3(z_u-2z_v)-1}{2^{P+3}}.                 \tag{12}
\]

Its folded ratio 2z_v/z_u approaches 3^Q/2^P as the padding
grows. Small phase error thus coexists with a growing **absolute**
folded gap. The evidence uses (P,Q)=(19,12),(84,53),(485,306),
(1054,665); each satisfies |Q alpha-P|<1/40. Since
epsilon_3>1/8, all meet the small-error premise in (8). These
inequalities are checked by exact integer powers, not rounded logs.

An additional small explicit control has u=0, z_u=501515438749,
s=3, x_s=188068289531, v=20, z_v=254178873337 and
t=22, x_t=190634155003. Its period is 19, weight 12 and new
lift -4894. It is a positive actual prefix 100 w^2, not an
assertion of divergence. It demonstrates why the backward-context
obstruction cannot simply be asserted for forward contexts.

**Post-mortem.** Bounded forward retiming can repair a bounded winding
and can produce the required physical parity match. It is therefore
a real operation, not an independent dyadic rescaling. The proposed
supplier still fails at two separate steps: no common cofinal family
with those actual contexts and matching words has been forced, and
neither their occurrence nor their phase accuracy bounds (9). The
completed family shows the second gap even when the first is supplied
on a finite profile. A bound depending on that profile or its seed is
not a theorem giving one C(n,V) along a fixed divergent orbit.

## Controls, standing and remaining link

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/count_returns/_index|exact
controls]] also apply the excursion selector to all 17 retained small
11010 events, ten maximal lift-one controls, six unbounded-lift
samples, all six signed mechanical-parent controls and a segment
strictly past the certified L886 halo. The six signed controls at
P=19 have maximum matching lengths 5,0,2,7,5,3 on their selected
excursions; all gaps in those excursions exceed 2^P by many binary
orders. These are convergent controls, not a divergent sample.

The L886 range is retained exactly, with its old lift greater than
one; the new selections both start and end beyond its right endpoint.
No replacement is asserted inside that halo. Forward repair consumes
literal actual contexts, never an arbitrary predecessor or a reduced
residue address. When its word is eligible, the new square uses its
own canonical physical address P+1 and its own unchanged lift sign.

No hard event-supply link is closed. Closed excursions are forced
only in the g=0 branch and have failed as a finite-profile supplier.
Forward retiming survives the backward obstruction but still owes
actual common cofinal occurrence and an event-independent bound for
the exact numerator in (9), with eligible growing words or a proved
consumer for those obtained. This is an exact unpaid obligation, not
a proved easier reformulation. No credible forcing estimate for that
numerator has been obtained from Div/H2/global NT.

The unbounded-repetition, arbitrarily sparse, absent-inventory and
no-common-ceiling complements remain open. L887 is still only its
qualified author-tier-0 fixed-linear-box consumer; L885 still needs
actual parent context. L925 and L926 retain their separate source
qualifications and do not supply the missing return. No outside
theorem, independent review, SAT conclusion or whole CARRY result
is added by these tests.
