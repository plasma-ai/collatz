---
name: research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers
title: "Joint integer fibers at pd endpoints"
desc: |
  A whole-L527 sketch with exact full-kernel constructions, cofinal transfer failures, and the open aligned selected-price bound.
tags: []
sources: []
created: 2026-10-30T08:37:42Z
updated: 2026-10-30T12:21:46Z
---

# Joint integer fibers at pd endpoints

[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/clearance_tests|clearance_tests]]: Exact full graph prices, complete kernel replay and finite clearance gains on literal controls.

[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/finite_fibers|finite_fibers]]: Exact full coefficient witnesses, complete kernel certificates, critical-clock square comparisons and captured-pair controls.

[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/order_bases|order_bases]]: Native conic-defect selection, exact integer order transport and finite saturation repairs leave the aligned selected-price estimate open.

[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/second_evaluation|second_evaluation]]: The literal unit-point congruence, its small exact-zero threshold, and the scope of positive rational cycle controls.

***

The target is L527 for one unchanged ordinary positive shortcut orbit: exclude
divergence with checkpoint depths tending to infinity at all sufficiently late
pd times. The whole selected supplier is target-equivalent, not a strict
keystone. All closed results used here are at their recorded author standing.

Put rho=2/3, gamma=log2(4/3), d=m-1 and N=2d. The native lattice Lambda_m
contains every integral A=P0+P1X+P2X^2 with caps (m-1,m-2,m-2), contact
A(z,F)=O(z^N), and full price ||A||_w=sum|P_j[a]|rho^a. Point evaluation
does not pay for the integer coefficient lift.

## Complete implication chain

1. The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/source_chain|complete-source argument]] gives c_j>=0, 1+sum_(k<=j)c_k=2^E_j, F(rho)=-C in Q_2, and polynomial real prefix mass for the same positive ordinary C=x0+1 on a divergent orbit.
2. [[theory/g1_tower/L12586_quadratic_source_plateau/_index|The literal floor and full source plateau]] give I_m=-2^N t divisible by 2^(N+epsilon_2(m)), with epsilon_2(m)>=E_(ceil(m/2)-1). A nonzero value gives ||A||_w>=(4/3)^d 2^epsilon_2(m)/C^2. This uses one integer orbit, not a family of finite realizers.
3. [[theory/g1_tower/L12570_normal_order_replenishment/_index|The normal-order partition]] and [[theory/g1_tower/L12573_complete_integral_quadratic_lifts/_index|the saturated affine cap and head fibers]] preserve every new head and all integral costs. Missing selected classes have minimum infinity.
4. [[theory/g1_tower/L12576_pd_endpoint_deposit_budget/_index|The complete pd-run identity]] supplies D<=3N/7+O(1) at cofinal run endpoints U, with N=2 floor(U/2). The 9/17 pre-run control prevents using arbitrary cuts.
5. The half-prefix square has contact N and price (1+M_m)^2. Its P0 degree is at most2m-4; the cap-path allowance2m-3 merely includes an empty top slot. It is positive at the original negative source.
6. **[GAP 1]** Obtain at cofinally many of those SAME endpoints a selected native form with full price <=K_C m^k(1+M_m)^2(4/3)^D. **[GAP 2, inside GAP 1]** Its nonzero source class must be present at those endpoints. A different cofinal escape set cannot simply be intersected with the affordable cuts.
7. The proposed price has logarithm at most(6gamma/7)m+O_C(log m), contradicting step2. This implication is proved; its supplier remains open. More generally a cofinal bound 2^((gamma-epsilon)m+o(m)), with fixed epsilon>0, suffices. For a weaker allowance than the displayed supplier choose 0<epsilon<gamma/7.

## Where restricted constructions fail

[[theory/g1_tower/L12587_clock_zero_transfer/_index|Clock-compatible bounded-mass literal full-H1 words]] have zero old-cap transfer lattice at every pair of consecutive designated pd endpoints, while fresh native positive squares have uniformly bounded price. The broken link is a transfer through old caps alone; the target supplier is not refuted. In a window of width Delta the full form splits as

    A=H+z^Delta B,  deg H_j<Delta,
    ||A||_w=||H||_w+rho^Delta||B||_w.

The head and its entire affine fiber must be selected jointly, imposing point
signs and the original nonzero value on their sum. The low head cannot be
discarded in an amortized telescope. A less-than-one-bit extra-contact
acquisition rate would suffice for a finite zero-head telescope, but that
restricted class can be absent.

[[theory/g1_tower/L12581_two_point_nonliteral_source/_index|The two-evaluation countercontrol]] satisfies both F(1)=-1 and F(rho)=-3 in Q_2, finite real mass and long zero gaps. It defeats the supplier with the fine literal law omitted. Cheap captured quadratics can have a nonzero resultant, so capture does not force them onto one rational function. The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/second_evaluation|second-evaluation analysis]] gives the surviving congruence and explains why it is not an extra exact root.

[[theory/g1_tower/L12583_literal_odd_image_index/_index|The complete literal m4 family]] refutes a general pure-two point-image index assumption. It still has a cheap positive square, so its odd factors do not refute whole-block affordability.

## Paid point-image and source-value fibers

Let E_m be the entire image of 3^d(P0(rho),-P1(rho),P2(rho)) and Z_m
its full integral kernel. Then

    kappa(v)=min_(B in Z_m)||L(v)+B||_w

is the exact integer fiber price. The cone minimum ranges over all nonzero
v in E_m intersect R_+^3, with an empty minimum infinity. The
[[theory/g1_tower/L12582_quadratic_fiber_rounding/_index|complete-kernel identity and rounding certificate]] give

    Z_m=(3z-2)Lambda_(m-1)^(+2),
    kappa(v)<=J_m(v)
      =sum_j w_j sqrt(r_(v,j)^2+sum_i f_i(v)(1-f_i(v))Z_(i,j)^2).

Here r_v is a real orthogonal lift, and f_i are fractional corrections in
a complete integer kernel basis. Both images and heads may change. A true
uniform kernel covering radius can be forced large by divided ordinary
source values; the fractional corrections of a chosen fiber avoid paying
for unrelated worst fibers. The certificate is sufficient and can itself
overpay the true joint minimum by an unbounded factor in abstract lattices.

For the full selected alternative, fix the SAME C and use the complete
scalar image I_m(Lambda_m)=g_m Z and kernel S_m=ker I_m. If g_m=0,
selection is absent. Otherwise choose any positive multiple ell g_m and
pay its full affine fiber price; do not prescribe ell1. The
[[theory/g1_tower/L12584_selected_cycle_price_gap/_index|ordinary C4099 control]] has an empty positive cone but exact full selected minimum20/9, versus50/9 at the primitive value. The same rounding proof applies to this larger source-zero kernel.

[[theory/g1_tower/L12585_positive_source_kernel/_index|The positive integral source quotient]] gives G=(F+C)/(2-3z), with

    rho^j G_j=(C+F_<=j(rho))/2,
    ||G_<N||_w<=(N/2)(C+F_<N(rho)).

It reconstructs the ENTIRE S_m from the high contact rows of
G D0+(GF)D1, with D0,D1 of degree at mostm-2. Polynomial weighted input
mass does not bound the integral kernel solutions, nonzero scalar image or
affine correction price. The two-point countercontrol also has this
positive quotient. Every literal cumulative identity remains an essential
unused input to the quantitative estimate.

[[theory/g1_tower/L12594_fourfold_budget_disjunction/_index|The fourfold budget disjunction]] makes the sharpened deposit budget hold at m or 4m for large m. It supplies neither a selected form there nor an intersection with an unrelated cofinal selected set.

## Paid graph and cumulative clearance

[[theory/g1_tower/L12588_residue_graph_norm/_index|The complete residue graph]] uses an integral splitting by all low heads and either the entire point image or the original scalar value. Its cost

    B(A)=||r||_w+sum_i ||Z_i||_w |b_i-alpha_i|

charges every correction in the full native coefficient array. It satisfies
`||A||_w<=B(A)<=(sqrt(3m)+s Theta)||A||_w` and
`det(graph)=Theta det(native)`. A reduced kernel of bounded rank s has
polynomial Theta. This repairs unbounded second-moment overpayment; the
remaining head/image quotient still has growing dimension and generic
volume does not select a short nonzero source value.

[[theory/g1_tower/L12589_accumulated_pd_clearance/_index|The depth-clock identity]] bounds consecutive pd endpoint growth and gives `S_i/log m_i -> infinity`, where S_i is accumulated complete pd clearance. An alternative sufficient open premise is

    min_selected B <= K_C m_i^k (4/3)^(m_i-1) 2^(e_i-eta S_i),
    e_i=E_(ceil(m_i/2)-1), eta>0,

at cofinally many of those SAME endpoints, including finite presence.
[[theory/g1_tower/L12591_selected_clearance_price/_index|The conditional implication]] proves that this contradicts the sharpened original integer floor. B can be replaced by the original norm; with bounded s their minima differ by at most a polynomial factor. On actual H1 orbits this premise is target-equivalent, not a strict keystone.

[[theory/g1_tower/L12590_logarithmic_clearance_word/_index|The logarithmic-clearance word]] supplies a bounded-mass clock-compatible full-H1 control with S_i=o(U_i). Its first paid gain tests survive. [[theory/g1_tower/L12592_shifted_square_price_gap/_index|Complete shifted-square comparisons]] show why fresh rational squares cannot stand in for the full quadratic module. [[theory/g1_tower/L12593_native_head_balance_lower/_index|The head-area lower bound]] refutes only four bare finite last-minimum allowances; it does not refute a polynomial prefactor or selected cone-to-volume estimate.

## Exact remaining question

Prove a literal-specific selected-price gain over complete pd blocks, allowing
all heads and all original source multiples. Its total error must be at most
O(log m), not O(log m) per transition, since clearance can grow logarithmically.
The full cumulative powers-of-two law must control both the integer lift and
escape from the zero-source hyperplane. Finite presence on a different cofinal
set does not align the required endpoints. This estimate remains open.

The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/clearance_tests|complete graph and clearance tests]] retain exact full prices and rank/saturation certificates for dense, random and slow-clearance literal words, C28/m56, C4099/m4 and the captured native cycle. Their positive results are finite witnesses, not a uniform gain theorem. The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/finite_fibers|other finite constructions]] retain the cap paths, source-value minima and coprime captured pairs. The native, signed and quinary roots, negative quinary margin, C63 derivative cost and Delta(M)=9(M-7)/4096 remain controls.


The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/order_bases|native order-basis continuation]] supplies a conic-defect selection criterion and exact full-saturation repairs. Primitive rational bases miss integer classes, including odd corrections; a complete integral basis can instead miss the native caps. These tests preserve all heads and original source values but leave the cofinal selected-price estimate open.
