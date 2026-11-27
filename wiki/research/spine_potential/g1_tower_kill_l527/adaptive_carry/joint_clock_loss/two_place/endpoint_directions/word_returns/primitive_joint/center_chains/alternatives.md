---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/alternatives
desc: "Paid link controls, automatic intermediate integrality, the open logarithmic staircase loss and the exact-ramp limitation."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/alternatives

***

These alternatives use the qualified-path and chain notation of the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/_index|main sketch]].
All finite checks and elementary deductions are author-recorded; the
dimension-uniform inequality and the actual-word separation remain open.

## Fully paid link searches

The additive raw link gain does not charge its starting center; its
height was charged in the preceding link. If that starting center is
optimized freely in isolation, every positive link has maximum gain
Delta N: choose q_end=0 and

    q_start=(R-1)/3^Delta S.

The cleared nonzero residual is L, a power of three, so its outside part
is one; H(q_end)=1. Since both charged factors are at least one this attains
the maximum possible free-start gain. This construction was checked on
32 canonical word/length pairs. It does not improve a whole chain, since
the omitted starting height can be enormous.

For the raw jointly paid link price

    P=H(q_start)H(q_end)out(L[R+2^DeltaN q_end-3^DeltaS q_start]),

chain_checks.py exhausts ALL rational pairs with 0<P<=64. This has no arbitrary
center-height cutoff: P<=64 itself forces H(q_start)H(q_end)<=64. It covers
every reduced numerator/denominator in that finite price range. The source
and endpoint positivity tests are retained. Zero residuals are counted
separately, not assigned an outside part.

For initial links of lengths 1,2,4 the minima, where the cover finds one,
are respectively:

| word | length 1 | length 2 | length 4 |
|---|---:|---:|---:|
| regular_ramp | 7 | >64 | >64 |
| shallow_burst | 2 | 39 | >64 |
| 27 | 1 | 18 | >64 |
| 379 | 1 | 8 | >64 |
| 4099 | 1 | 2 | >64 |

For example the shallow two-edge minimum uses (-3,-5/13), cleared
residual 288 and price 39; the 27 two-edge minimum uses (-4/9,-2),
residual -27 and price 18. A found minimum is global because every lower
positive price is in the cover. A '>64' entry is only a certified low-price
exclusion. It is not a complete asymptotic decay estimate. The full-content
repair in the complete-center cover is a different price and has its own complete cover.

**Remaining link, unknown:** combine successive paid centers on the same
history, so that their global primitive price, nondegeneracy and height
satisfy (P5). Independently maximizing the free-start link cannot do this.

## Growing dimension and intermediate integrality

The proposed dimension-uniform statement remains UNPROVED and is not
refuted by the tests. For positive integers A,B, positive integer clocks K_i,D_i and nonzero
integer c_i, set N_i=sum_(t<i)K_t, S_i=sum_(t<i)D_t, N=N_j, S=S_j.
Suppose the full row

    3^S A+sum_(i<j)2^N_i 3^(S-S_(i+1))c_i=2^N B

is primitive and has no vanishing proper subsum. With a=log2(3), U-log asks
for finite C(eps),c(eps), independent of the row and its length, such that

    N-log2 A-sum log2|c_i|
      <= eps(N+aS)+C(eps)sum log2(2+K_i+D_i)+c(eps)

on every such staircase. The coefficient
C(eps) is unspecified. A failure at C=1 is not a refutation.

Its implication on qualified paths does not need the adjacent phase bound.
Jensen's inequality and S<=N+O(1) give

    sum log2(2+K_i+D_i)
      <=j log2(2+(N+S)/j)=o(N),

because K_i tends to infinity and hence j=o(N). The positive full row has
no proper zero subsum. Its gcd is prime to six and divides the fixed M and
all C_i; division preserves the staircase and only increases its deficiency.
Thus U-log would contradict Ex>=rho N-O(1), for small fixed eps, on the
retained qualified-path premises. This is a sufficient implication.
Calling U-log *strictly* stronger than L527 is unwarranted: no converse or
separation has been proved. A larger quantified domain alone is not a
strict-strength theorem.

### Integrality is already encoded: proved

Suppose A and all c_i are integers and the complete row equals 2^N B
with integer B. Let P_i be its prefix numerator at clock N_i. Splitting
the complete numerator at i gives

    2^N B=3^(S-S_i) P_i+2^N_i Z_i,  Z_i an integer.

The power of three is odd, so 2^N_i divides P_i. Every intermediate bank
P_i/2^N_i is therefore an integer, uniquely the successive affine quotient.
If A and c_i are positive, all these banks are positive. If every c_i is
prime to six, the next edge forces each nonterminal bank to be odd, and the
preceding edge forces each nonsource bank to be prime to three. With the
source prime to three and terminal bank odd, all banks are prime to six.

Thus the proposed repair 'add integrality of intermediate banks to U-log'
is FALSE as a source of new restriction: it is already a consequence of
the full integer equation. What U-log drops is actual word membership,
the coupling of depths and phases to the toll, and the fixed-source
infinite realization. Those remain possible additional inputs.

### Exhaustive finite census: completed at explicit scope

The evidence utility staircases.py exhausts the following complete finite
boxes, including both
signs, every nonzero |c_i|<=2^K and the unique positive source residue
A<2^N for each word. It keeps B>0, primitive whole rows and nondegeneracy.
Every retained and rejected positive-endpoint row independently checks all
the forced intermediate divisibilities above.

| j | Kmax | Dmax | words tested | primitive nondegenerate rows |
|---:|---:|---:|---:|---:|
| 1 | 10 | 10 | 40920 | 12557 |
| 2 | 3 | 3 | 7056 | 2728 |
| 3 | 3 | 3 | 592704 | 231960 |
| 4 | 2 | 2 | 331776 | 135784 |

At eps=1/100 the exact witnesses selected by diagnostic floating-log
rankings are 2^10*173=3^10*3+5 in the first box, repetitions of 8=9-1
in the second and third, and repetitions of 4=3+1 in the fourth. Their
identities, primitiveness and subsums are exact checks; the rankings are
diagnostic only and do not estimate a universal C(eps).

A separate scan of positive bank-one cycles K,D<=128 selects the familiar
256=243+13 control. The exact inequality

    2^800 > 13^100 * 2^8 * 3^5 * 15^100

shows that repeating this cycle defeats C(eps)=1 at eps=1/100, regardless
of a fixed additive constant. It does not refute an unspecified C(eps).

### Attempt to use actual phases in the counting repair

For a full positive word, the source congruence is

    M=-sum 2^N_i C_i 3^(-S_(i+1)) mod 2^N.

It is one nested residue condition, not an independent test at each bank.
Even restricting sum D_i<=N+O(1) and using the toll floor only gives an
upper bound on the number of residue classes, of the familiar form
2^(.951N+o(N)). It does not locate them. The class of one small integer
can occur in a set of exponentially small density. The finite census's
unchanged small-source cycles already illustrate why a location assertion
cannot be inferred just from counting, though those cycles have bounded
clocks and are not H1 counterexamples.

The exact missing input is a word-dependent separation of this residue
set from one fixed ordinary integer under growing clocks, or a paid
estimate that supplies (SUP-star). No such separation is proved here.
An additional intermediate-bank integrality filter would merely repeat
the same congruence, as the lemma proves.

## Exact ramps and the published one-value theorem

The published Vaananen--Wallisser 1991 Theorem 1 states the
one-value p-adic result for

    f(z)=sum_(i>=0)q^(i(i-1)/2)z^i,
    gamma=1+log|q|_2/log H(q)<(3-sqrt(5))/2.

For q=2/3, gamma=1-log(2)/log(3), and the window holds. An exact
certificate is 3^89<2^144 and 199^2<5*89^2, which give
log2(3)<144/89<(1+sqrt(5))/2. All points z in Q* are covered at D=1;
the point-ratio condition is empty. In particular the theorem makes
1 and f(z) linearly independent over Q. This is a published source,
read in the held transcription; its application is rederived here, not
a new proof of the general published theorem.

For D_i=D0+i, K_i=K0+i, C_i=C!=0, exact summation gives

    F(2)=C*3^(-D0)*f(2^K0/3^(D0+1)), q=2/3.

An infinite integer realization would force F(2)=-M in Q_2, impossible.
Finite prefixes before such a tail only change the seed by a nonzero
rational affine transformation, so eventual exact ramps are excluded too.
This recovers the existing exact-ramp class result. It neither
settles arbitrary H1 words nor refutes U-log.

The attempted extension to variable phase/toll sequences lacks the fixed
q-difference equation. Even a sum at two unrelated points is not licensed
by this theorem at q=2/3: Gamma(2)=(5-sqrt(17))/4<1/4, whereas
gamma>1/3 by 3^2>2^3. This only limits this particular published theorem,
not all multiple-value literature. The general-word extension remains
open at a uniform nonvanishing/height argument for its actual coefficients.

**Dependencies and verification.** The exact-ramp paragraph consumes
[[../library/vaananen_wallisser_1991_jnt/_index|the published one-value p-adic theorem]]
with its displayed parameter window; it is a rederived application, not a
proof of the external theorem. The existing
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/derivation|exact-ramp derivation]]
records this class separately from arbitrary words. The elementary
integrality proof is complete. Finite searches are replayed by the shared
evidence entry point, and confer no independent tier.
