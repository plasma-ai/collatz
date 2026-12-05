---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/core_recurrence
desc: |
  A quantitative value-tail bound sharpens the actual core/carry test.
  Positive whole-future pd completions defeat finite cofactor selection;
  actual nonlocal splicing can help only through core recurrence.
tags: []
sources: []
created: 2026-10-21T09:10:00Z
updated: 2026-12-05T07:02:38Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/core_recurrence

This develops the guaranteed-run alternative in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/_index|fixed-orbit
DEEP sketch]]. The derivations and controls are author work by Plasma AI.
No event supplier or DEEP exclusion is proved.

## The operation and its deciding test

Fix one positive orbit satisfying Div, H2_V and global NT, with unbounded
odd depths. Select the actual deep runs supplied by L882. For a pair use
the notation of the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/forward_carry|forward-carry
equations]]: H-D=Q>0, g=gcd(H,D), chi=Q/H and R(q)=q/3^v3(q).
The proposed operation normalizes the actual endpoints by g and compares
their prime-to-six cores with the actual carry charge. Put

\[
 \mathcal H=H/g,\qquad
 B=\frac{R(m)R(m')}{\gcd(R(m),R(m'))^2},\qquad
 M=\min_{a+d\le t<b}x_t.                            \tag{1}
\]

The starting sufficient target is B chi<=mathcal_H^(-delta) on a
cofinal set for one fixed delta>0. Evertse's lower bound with one
fixed epsilon<delta would exclude that set. Every factor must belong
to the same actual pair; separately chosen subsequences do not compose.

**Deciding test.** Can full forward evolution supply a quantitative
charge rate which, after primitive normalization, absorbs both core
factors? If the source rate is in another variable, determine the exact
comparison needed rather than changing the height in the lower bound.
Finite positive pd controls test any proposed use of finite words or
pd inequalities as the missing cofactor estimate.

Div supplies collision freedom of the whole orbit and M tending to
infinity along cofinal pairs. H2 and unbounded depths supply the pairs
and shallow checkpoints. Actual forward evolution supplies Q and the
product identity. Global NT gives no uniform threshold at moving bases
and is not a cofactor estimate. This attempt must use information beyond
the finite profile if its conclusion is to depend on the whole hypothesis.

## A stronger charge rate is available, in actual values

[[theory/g2_divergence/L926_actual_bridge_core_escape/_index|L926]]
uses the published Garcia--Tal spatial count behind FLOOR, not just
L683's summability statement. For some fixed gamma>0 and K>0,

\[
 \sum_{t:x_t\ge M}\frac1{x_t}\le KM^{-\gamma},
 \qquad \chi\le KM^{-\gamma}.                       \tag{2}
\]

The constants are independent of the divergent orbit. The full orbit's
collision freedom, which cannot be replaced by a finite prescribed word,
is the source input. The proof and its source boundaries are retained on
L926: Heppner's theorem read in print, its proof not independently
verified, and Schlickewei's proof unread. No numerical gamma or
effective onset is claimed.

Primitive normalization has a precise meaning. If r=gcd(R(m),R(m')),
the two coprime integers R(m)/r and R(m')/r have product B. Combining
(2) with the source small-sum estimate gives, for each fixed epsilon>0,

\[
 B\ge c_\epsilon M^\gamma\mathcal H^{-\epsilon}.     \tag{3}
\]

For any fixed A>0 and 0<beta<gamma, large actual pairs therefore obey

\[
 \mathcal H>M^A\quad\hbox{or}\quad B\ge M^\beta.      \tag{4}
\]

The consequence holds on L882's guaranteed inventory, including the
absent-mechanical-inventory complement. It is a necessary alternative,
not a contradiction. Bounded B would force mathcal_H beyond every
fixed power of M. Neither H2 nor NT has supplied an upper height bound
or a small-B cofinal family.

**Post-mortem.** The published count repairs the lack of a power rate
in the actual value variable. It does not repair the proposed coupling:
the arithmetic height includes the complete separator, and B records
uncancelled primes in both endpoints. Treating M as mathcal_H or
discarding B would be a false inference. The following test isolates
the cofactor failure even when the charge and height comparisons are
as favorable as possible.

## Positive pd controls with inverse-height charge and growing cost

Let v=1101001110, with length 10, weight 6 and carry 1837.
For every integer k>=0 put

\[
 N=28+2916k,\qquad
 n_k=\frac{499\,2^N-1837}{729}.                      \tag{5}
\]

These are positive integers. The identities
2^2916=1 modulo 3^7 and modulo 5 preserve the needed residues.
The actual word from n_k is v followed by N-10 zeros, ending at
499. This follows by the inverse-parity congruence, or by composing
the displayed affine word and checking each branch.

The starts at times 0 and 6 have depths 2 and 3. Their separator
0100 has (L,J,Q)=(4,1,15), and time 3 is pd of depth 1 against
the **whole actual future**. For this last assertion, the finite
profile through time 10 has its maximum future score from time 3
at time 3 and time 6, tied at -3. The padded points are even. At
the endpoint 499, the universal inequality

\[
 2^{3d(T^j(499))-2j}\le500^3(27/32)^j
\]

puts all later absolute scores below -20, since
500^3<2^(2(N-10)). This is an infinite-tail certificate, not a
finite lookahead assertion. The retained finite orbit of 499 reaches
1 after 33 steps, so these controls are also explicitly convergent.

Write m=(n_k+1)/4 and m'=(27m+15)/128. Direct modular arithmetic
gives 3 not dividing m, v_3(m')=1 and g=3. Hence

\[
 \mathcal H=9m+5,\quad
 B=\frac{m(9m+5)}{128},\quad
 \chi=\frac5{\mathcal H},\quad
 B\chi=\frac{5m}{128}\longrightarrow\infty.          \tag{6}
\]

The actual minimum is M=(27m-1)/8, with mathcal_H/3<=M<=mathcal_H.
Thus the carry has inverse primitive-height size, and primitive height
is comparable to the actual minimum. The weighted charge still grows.
At k=0 the exact seed is 183743883, m=45935971, m'=9689619,
mathcal_H=413423744 and B chi=229679855/128.

This refutes a supplier from actual finite branches, a genuine shallow
pd checkpoint and charge/height comparisons alone. It does **not**
refute the fixed Div/H2/global-NT conjunction: the seeds vary, and
their orbits converge. In particular it does not assert that the
whole-orbit Garcia--Tal hypothesis holds for these controls.

### The finite-prefix obstruction is not confined to small depths

For any d>=2 put z=ceil(3d/2)-1 and use

\[
 v_d=1^d\,0\,1\,0^z\,1^{d+1}\,0.                  \tag{7}
\]

The checkpoint at d+1 has depth 1. Its finite pd condition holds
because 3(d+1)-2(z+1)<=3, and scores decrease within each later
odd run. The selected depths are d,d+1 and the separator has
Q=2^(z+2)-1. Padding by zeros as below certifies that checkpoint
against the whole future. Thus arbitrarily large selected depths
are compatible with this failure, at different positive seeds.

More generally, fix a finite word v beginning in one, with weight
O>=3, and at least two selected maximal odd-run starts. Terminate the
last run by a zero. Suppose specified checkpoints satisfy the finite
pd score inequalities through that zero. Let L be the prefix length,
C its carry, N_0=L+3O, and take the integer q in [1,3^O) satisfying
q=C 2^(-N_0) modulo 3^O. The associated positive seed is
(q2^(N_0)-C)/3^O.

The last one in v contributes its power of two to C modulo 3,
so C is not divisible by 3 and q is nonzero. The elementary carry
bound C<2^L 3^O<2^(N_0) proves positivity of this seed.

For each selected core at that seed record its 3-adic valuation,
and let a_* be their maximum. For every selected pair let Q_ij be
its positive bridge deposit. Choose a positive period P with

\[
 2^P=1\pmod{3^{O+a_*+1}\prod_{i<j}Q_{ij}}.           \tag{8}
\]

Such a P exists since the modulus is odd. Set N_k=N_0+kP and
n_k=(q2^(N_k)-C)/3^O. The seeds realize v followed by N_k-L
zeros and end at the same q. The tail estimate of
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829's finite
pd-profile completion]], with at least 3O zeros, proves every specified
pd checkpoint against the whole future.

At each fixed prefix time, the value and its specified odd core are
positive affine functions of 2^(N_k). The difference n_k-n_0 is
divisible by 3^(a_*+1) times every Q_ij. Division by powers of two
preserves these odd divisibilities. All selected core 3-adic valuations
and all gcd(H_ij,D_ij)=gcd(Q_ij,D_ij) therefore stay fixed. For each
pair, as k tends to infinity,

\[
 M_{ij}\asymp\mathcal H_{ij}\asymp2^{N_k},\qquad
 B_{ij}\asymp2^{2N_k},\qquad
 \chi_{ij}\asymp2^{-N_k},\qquad
 B_{ij}\chi_{ij}\asymp2^{N_k}.                       \tag{9}
\]

The constants here depend on the fixed prefix and pair. Because its
pair set is finite, every pair simultaneously has large weighted
charge for all sufficiently large k. This is a construction of
finite positive controls, not an inverse-limit positive divergent orbit.
It rules out obtaining the desired cofactor bound from any such fixed
finite selection, even after arbitrary splicing within that prefix.

## Distinct replacement: splice actual bridges to return to a core

Take three selected actual runs with cores m_0,m_1,m_2 and depths
d_0,d_1,d_2. Write h_01 and h_12 for the two separators. The
nonlocal operation skips the middle selected event and uses
h_02=h_01 1^(d_1) h_12. It remains on the same orbit and keeps
both shallow pd checkpoints, if the two old bridges contained them.
There is no need for a new mechanical word or an alternative past.

**Implication and death test.** If actual splicing forces a cofinal
family with B bounded and mathcal_H<=M^A for one fixed A, L926
excludes that family. Test whether the new improvement comes from
cancellation of the charge or from a genuine recurrence of rough cores.
The former would offer an automatic selection rule; the latter needs
its own dynamical supplier.

Exact composition gives

\[
 Q_{02}=3^{d_1+J_{12}}Q_{01}
          +2^{L_{01}+d_1}Q_{12},\qquad
 \chi_{02}=\chi_{01}+\chi_{12}-\chi_{01}\chi_{12}
          \ge\max(\chi_{01},\chi_{12}).              \tag{10}
\]

There is no cancellation in the carry. Let r_i=R(m_i) and
B_ij=r_i r_j/gcd(r_i,r_j)^2. Prime by prime,

\[
 B_{02}\le B_{01}B_{12},                            \tag{11}
\]

since |v_p(r_0)-v_p(r_2)| is at most the sum of the two adjacent
differences. This upper bound gives no smallness. B_02 can nevertheless
be much smaller than both adjacent values when the endpoint cores return.

The actual orbit from 41 supplies a fully checked example, with
shallow pd checkpoints of depth 3 at times 4 and 13:

| Run starts | Values | Depths | Rough cores |
|---|---|---|---|
| 0, 10, 25 | 41, 91, 167 | 1, 2, 3 | 7, 23, 7 |

The adjacent primitive cofactor products both equal 161; the outer
one equals 1. Their weighted charges are respectively
8239/2048, 138989/65536 and 5077565/134217728. The outer pair
has primitive height 134217728 and minimum 31. It is an actual
nonlocal gain, although it is not an asymptotic or divergent example.
Treating weighted charge as monotone under splicing would be false.

Conversely, all 221 pairs among the selected deep runs in the five
retained positive pd completions have B chi>1. The adjacent-pair
census alone would not establish this. Equation (9) explains why no
finite-menu splicing theorem follows from that profile data. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/_index|exact
evidence]] checks both the beneficial splice and this complete finite
pair selection. Neither is counted as an independent-orbit sample.

**Post-mortem.** The operation is valid and sometimes beneficial. It
cannot improve the charge by averaging or cancellation; any benefit
must be paid by returning rough cores. Neither the multiplicative
triangle inequality nor bounded-depth pd checkpoints force that return.
Even if bounded cofactor returns were supplied, they would still need
polynomial primitive height relative to the minimum on the entire
same bridge. The positive control is evidence that the operation can
work, not a supplier of its recurrence or uniform bounds.

## Testing the autonomous run recurrence

There is a more specific way to ask whether full forward evolution
pays the height debt. List **consecutive** maximal odd runs, with
starts x_i=2^(d_i)m_i-1, and let e_i>=1 be the number of even
steps after run i. Their exact autonomous recurrence is

\[
 2^{e_i+d_{i+1}}m_{i+1}
   =3^{d_i}m_i+2^{e_i}-1.                         \tag{12}
\]

Here e_i=v_2(3^(d_i)m_i-1); d_(i+1) is then determined by the
next actual odd value. These are not freely chosen exponents.
For this bridge Q_i=2^(e_i)-1 and M_i=2x_(i+1).

**Operation and deciding test.** Select the actual rises
x_(i+1)>=x_i. Divergence forces cofinally many such indices:
otherwise the positive integer sequence of run starts would eventually
strictly decrease. Can this genuinely forced selection supply both
polynomial height and small primitive cofactors on the same pairs?

It does supply the height bound. Since 3^(d_i)m_i<=(x_i+1)^2,

\[
 H_i=(3^{d_i}m_i-1)(1+1/x_{i+1})
 \le 2(x_i+1)^2\le 2M_i^2\le M_i^3.                \tag{13}
\]

The primitive height is no larger than H_i. Hence L926 gives
B_i>=M_i^beta eventually on these rises, for each fixed
0<beta<gamma. This is an actual cofinal family supplied by Div,
but its forced conclusion is **large** cofactors. It is not a
bounded-cofactor return family. Its depths need not be unbounded,
and H2 has not been shown to put shallow pd checkpoints into the
required separators of a cofinal deep subfamily.

The same positive family (5) exhibits the cofactor problem at a rise.
Its consecutive runs at times 0 and 3 start at 4m-1 and (9m-1)/2,
have depths 2 and 1, and have one intervening even step. In this pair
g=1, H=9m+1, M=9m-1 and

\[
 B=m(9m+1)/4,\qquad \chi=1/(9m+1),\qquad
 B\chi=m/4\longrightarrow\infty.                  \tag{14}
\]

The second start is a whole-future pd checkpoint. Thus adding that
checkpoint to the height-producing operation still supplies no small
cofactor estimate from finite profile information. The exact driver
checks (12)--(14), as well as the splicing identities.

Taking logarithms of (12), with
eta_i=(2^(e_i)-1)/(3^(d_i)m_i), gives only

\[
 \log\frac{m_{i+1}}{m_i}
 =d_i\log3-(e_i+d_{i+1})\log2+\log(1+\eta_i).
                                                               \tag{15}
\]

After restoring 2^(d_i), its sum is the actual NT growth telescope.
The positive correction sum is finite on a divergent orbit by the
value-tail bound. It controls an archimedean magnitude, not the
prime valuations in the reduced ratio R(m_i)/R(m_j). Treating (15)
as a recurrence theorem for those valuations would add a premise.
The existing moving-base NT obstruction is not repaired by writing
the telescope at run boundaries.

**Post-mortem.** The full-orbit operation pays a polynomial height
bound on one actual cofinal family; it pays neither the cofactor return
nor the deep/pd selection on that family. Separately supplied depth,
height and return subsequences cannot be intersected without an
argument. Adjacent growth selection therefore fails as the proposed
DEEP supplier. Nonlocal splicing remains a legitimate operation, but
no forcing law for beneficial splices has been derived from the
autonomous recurrence. Another finite prefix test or scalar growth
telescope has no prospect of supplying its missing arithmetic input.

## Current choice and exact unresolved link

The charge-only route, including its strengthened quantitative source
input, does not close DEEP. Splicing is a distinct surviving operation,
but its forcing argument remains open. The finite-prefix family rules
out replacing that forcing argument by finite profile extraction.

One sufficient genuinely global selection theorem would give, on each
fixed Div/H2_V/NT orbit in DEEP, constants A>0 and B_0>=1 and a
cofinal set of actual selected run pairs with B<=B_0 and
mathcal_H<=M^A. More generally B<=M^beta for one beta<gamma
would suffice, using a slightly larger exponent below gamma in L926.
These conditions are sufficient, not equivalent reformulations of
DEEP, and no derivation of them is claimed. The potential operation
is selection of returns of the reduced rough-core ratio; (6) of
L926's proof identifies exactly which prime valuations must return.

The autonomous recurrence's scalar growth selection meets its
deciding test: it forces polynomial height and large cofactors on a
cofinal family, without the required common deep/pd selection. A return
theorem for the prime valuations on nonlocal splices would be a new
arithmetical input, not a consequence established here. Until such an
input has a concrete mechanism, the distinct next attack is the
quantitative actual parity/value return in the main sketch: equal
length-B parity blocks at times u and u+B, with
0<|x_u-x_(u+B)|<=C(n,V)2^B, and a proof that a growing eligible
mechanical family or another proved consumer accepts these words.
Its lag, eligibility and one fixed lift ceiling remain to be forced.
No compactness argument may change the positive seed. This is a
change of proposed supplier, not an exhaustion claim about DEEP.

The mechanical route still owes an eligible common-cofinal family and
one signed-lift ceiling. L887 covers its bounded-repetition part only;
L925 does not rule out arbitrarily sparse large-repetition events.
L886 still applies at its actual local-halo range. This operation
changes no mechanical address, source shift or lift and supplies no
replacement event in that halo. SAT and the combined CARRY conclusion
remain separate. No part of the unbounded-repetition, sparse-event or
absent-inventory complement is silently declared empty.
