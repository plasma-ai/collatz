---
name: theory/g1_tower/L12578_pd_endpoint_selected_block_supplier/construction
title: A whole positive-prefix-square rebalance
desc: |
  The exact positive seed and complete finite cap paths, with the cofinal price and endpoint escape explicitly open.
tags: []
sources: []
created: 2026-10-30T03:48:27Z
updated: 2026-12-09T06:46:49Z
---

# A whole positive-prefix-square rebalance

***

Put rho=2/3, d=m-1 and N=2m-2. For an integer series F=sum c_k z^k, write s_k=[z^k]F^2. The native lattice Lambda_m consists of integral A=P0+P1 X+P2 X^2 with deg P0<=m-1, deg P1,P2<=m-2 and A(z,F)=O(z^N). Its full weighted norm is sum_(j,a)|P_j[a]|rho^a. For an integer C put I_m(A)=3^(m-1)A(rho,-C). A form is selected when this value is nonzero; an absent selected minimum is infinity.

This gives a concrete replacement for the failed local price rule, retaining
the entire cap module and the original positive source.

Put gamma=log2(4/3). Here (E2)-(E3) refer to
[[theory/g1_tower/L12573_complete_integral_quadratic_lifts/_proof|the complete cap-fiber equations]],
(P5) to [[theory/g1_tower/L12574_unbounded_selected_cap_exchange/_proof|the unrestricted local-cost counterexample]],
and (P9)-(P13) to [[theory/g1_tower/L12576_pd_endpoint_deposit_budget/_proof|the endpoint budget and literal alignment control]].
In particular U is an odd ordinal immediately after a pd odd run,
N=2 floor(U/2), m=N/2+1, and D_<N counts complete nonzero deposits below N.

For a normal target m put

    P=F_<m-1,  M=P(rho),
    S=(X-P)^2.                                    (P14)

**Proved:** S is integral, has contact at least 2m-2, belongs to the old cap
module (2m-3,m-2,0), and has the exact full price and original value

    ||S||_w=(1+M)^2,
    S(rho,-C)=(C+M)^2>0                           (P15)

for ordinary positive C. P contains ALL complete deposits below m-1. The
contact follows from F-P=O(z^(m-1)); the norm is exact because P has
nonnegative coefficients. There is no tail-source discount or derivative
source factor removed in (P15).

The old module and the native module have the same total 3m-2 coefficient
slots. Use m-2 of the complete exchanges (E2)-(E3):

    (2m-3,m-2,0) -> ... -> (m-1,m-2,m-2).          (P16)

There are m-1 full lattices along this path. The first excess P0 slot happens
to be zero in S. Later exchanges may replace the source value, the head, or
the entire direction. Every source-zero correction and new nonzero class is
allowed. This is a joint balancing operation; (P5) prevents replacing it by
a universal bound on the ratio of adjacent selected minima.

Here is a precise sufficient target for the block price, NOT a theorem:
on cofinally many pd-endpoint cuts from (P9), construct a native A with
A(rho,-C)!=0 and

    ||A||_w <= K_C m^k (1+M)^2 (4/3)^(D_<N),       (P17)

for a fixed finite k and K_C, or any alternative allowance with the same
positive final margin. If proved on actual H1, the inherited polynomial real
mass bound and (P9) give

    log2 ||A||_w <= (6 gamma/7)m+O_C(log m),

contradicting the fixed-source integer floor gamma(m-1)-2log2 C. More
generally a cost of eta bits per deposit suffices if eta<7 gamma/6. The
number 4/3 in (P17) is a proposed quantitative target, not a price already
implied by the quadratic derivative or the integral update identities.

**Finite full-block certificates.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] uses
the literal word (P10), its first five blocks plus the following deep run,
and one ordinary finite realizer C of 295 bits, unchanged across every
lattice and all three endpoint cuts. It recomputes that actual integer's
complete coefficient prefix and checks it against the literal source. At
each stage of (P16) a selected integral representative was constructed in
the entire saturated contact lattice, with its actual full source integer
and all coefficients retained. The replay checks those representatives
directly without repeating their lattice search.

| m | pd-run endpoint U | D_<N | number of full lattices | log2 seed price | log2 terminal witness price | log2 allowance (1+M)^2(4/3)^D |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 8 | 0 | 4 | 0 | -1.754887502 | 0 |
| 14 | 27 | 8 | 13 | 0.921411448 | -7.019550009 | 4.241711442 |
| 26 | 51 | 17 | 25 | 2.074311325 | -1.180493636 | 9.129948813 |

The displayed logarithms are rounded; the evidence uses exact rational
prices for every comparison.

The maximum displayed witness log price along these paths is respectively
-1.754887502, -1.093532052 and -0.985499874. These are actual representative
prices and hence upper bounds only; no minimum or asymptotic rate is inferred.
The same finite C does NOT realize the entire infinite word. Its size means
these prices do not contradict its ordinary integer floor at the tested
orders. The data are [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]]; the explicit word rule is
in the accompanying scripts.

**Zero-image passage retained.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] runs the same entire
cap path on the mandatory rational roots: native F=1/(1-2z), C=3 at m=5;
signed F=1/(1-2z^2), C=-9 at m=7; quinary F=7z^2/(1-8z^2), rho=2/5,
C=4 at m=7. In all three, the unbalanced starting module escapes but the
last two stages have source image zero. Their selected minima are infinity,
not a missing basis vector silently discarded. Thus an H1-free claim that
the positive seed automatically survives balancing is false. The actual-H1
cofinal version of (P17), including survival or replenishment after an absent
class, remains unrefuted and unproved.

**Exact open input.** Complete integral
balancing has been constructed, tested through full blocks and priced at
every finite stage. It does not yet supply a bound on the weighted shortest
representative in the full source-nonzero cap-cokernel fibers. The cheap
ambient shear gives no such native bound; a fixed-value lift can be
arbitrarily expensive; the unrestricted local rule is false by (P5); the
joint mass-normalized block (P14)-(P17) survives its first test. Deriving its
price requires new control of the whole integer lift, using the literal
cumulative law 1+sum_(k<=j)c_k=2^(E_j). Row ranks, determinant content alone,
or a census do not give that control. Independently, a proof must supply a
nonzero class at affordable endpoints, allowing first passage through absent
orders. Equation (P12) prevents dropping this alignment requirement.

The next proof operation is to derive a weighted BLOCK
cap-cokernel inequality for the half-prefix square, charging primitive
integer lifts and new directions jointly to full mass and literal deposits,
and to track source-nonvanishing at its endpoint. It is not a claim that
every cap step has a small factor. A possible proof may replace the numeric
allowance in (P17), or choose a cofinal subset of endpoints. The whole actual
supplier remains target-equivalent, not an independently confirmed weaker K.

**Inputs.** [[theory/g1_tower/L12573_complete_integral_quadratic_lifts/_index|The full cap fibers]] and [[theory/g1_tower/L12576_pd_endpoint_deposit_budget/_index|the pd-endpoint deposit budget]] give the held algebraic and counting links. The fixed-source integer consumer, distinct-state mass bound and qualitative escape are proved on [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/source_chain|the source chain]]. The complete recurrence remains [[theory/g1_tower/L12570_normal_order_replenishment/_index|L12570]].


## Positive-cone selection

[[theory/g1_tower/L12579_positive_cone_normal_updates/_index|The fixed-axis cone]] guarantees nonzero evaluation for every positive C while preserving the exact normal-order partition. Its [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/positive_cones|full block construction]] retains 42 cone representatives at all the finite stages above, with their entire original prices. The quantitative cofinal cone version remains open. It is an optional stronger selection rule at a fixed order, not a consequence of qualitative escape or a replacement for the unrestricted supplier.
