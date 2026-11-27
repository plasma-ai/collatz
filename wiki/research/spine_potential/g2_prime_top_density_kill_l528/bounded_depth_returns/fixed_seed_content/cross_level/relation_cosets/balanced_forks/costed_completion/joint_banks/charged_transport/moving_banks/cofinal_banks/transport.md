---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/transport
title: Transport, far-exit dominance and four-exit price tests
desc: |
  Exact exchange identities and scoped height failures with complete finite improvements.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Transport, far-exit dominance and four-exit price tests

***

**Standing: exact transport proved; useful-height inference open.**

For four exits put

    D_ij=n_i*n_j*(n_i*a_j-a_i*n_j).

Let P_ijk be the signed two-moment maximal-minor vector supported on
i,j,k, embedded in four coordinates. Before any normalization,

    D_13 P_012 = D_12 P_013 - D_01 P_123.            (9)

Expanding each coordinate proves (9), with the middle coordinate the
ordinary Pluecker relation. If P_ijk=h_ijk*w_ijk, all three h factors
remain in (9). Applying any common-shift original-prefix row matrix
gives the same identity for BOTH output coordinates and for evaluation.
It transports the raw vectors, genuine multiplier and their charged
price. Taking primitive contents separately does not remove the h
factors or preserve the price norm.

The transport is not an identity on Q. For z=10, the consecutive banks
(1,5,7) and (5,7,10), both with first shift one, have

    Q = 512/29419531,       price 192144710,
    Q = 65536/7277063,      price 89997330.

For z=28, banks (2,8,10) and (8,10,13) instead decrease:

    Q = 4096/3439258785383,
    Q = 65536/77567799180551.

These are exact finite controls, not DIV examples. They refute a
literal frozen-ratio interpretation of the moving constrained family.

### First height attempt: take the third exit far enough to force escape

**Standing: scoped failure proved.** Assume additionally C_t->sigma with
0<sigma<infinity, as supplied on the ternary DIV class by the held
reciprocal-sum result and the product identity

    z+C_t=z*product_(zero branches s<t)(1+1/z_s).

Fix the first two same-k exits and take the third to infinity in that
subsequence. Let p be the unnormalized vector in L4334. Then
p_0,p_1=O(a_2^2), while p_2=n_0*n_1*W_01 is a fixed nonzero number.
As y_2->infinity,

    b_2/a_2->sigma,
    c_2/(a_2*y_2)->-sigma,
    2^u_2/a_2=2^k*(z+C_T2)/y_2->0.

All fixed-front terms, and the hypothetical all-zero square row at
the third exit, are O(a_2^2). Its changed-branch correction dominates:

    F_k(p)/(a_2^2*y_2) -> -2*sigma*p_2*(1,sigma).

Dividing p by its gcd does not change this direction or the ratio
|F(z)|/||F||. Consequently

    limsup Q(F_k) <= (z+sigma)/(1+sigma) < z.       (10)

This specific far-third selection closes nonvanishing but does not
supply unbounded useful height. It is not a barrier for jointly moving
all exits or for combinations cancelling that dominant direction.

### Second height attempt: a saturated fourth exit

The fourth exit allows two independent outputs under the same genuine
double-root constraint. Its full numerical content and price must be
optimized together. The finite first test uses K=ker_Z C, the raw
price sum rho_i*abs(w_i), and a budget equal to the least affordable nonzero triple
row among the four embedded triples. Weighted Gauss reduction gives
a complete ellipse enclosing the price ball; primitive coefficient
directions suffice because multiples have identical Q and greater price.

Of 77 prescribed banks, 32 envelopes were fully enumerated; 45 larger
envelopes were explicitly skipped, not declared negative. All 32 had
rank-two image. Ten had a strict improvement over every triple direction
affordable at that same budget.

One complete example is z=28, exits (2,8,10,13), k=1. At budget
14271004351380, the best affordable triple has Q=65536/77567799180551.
The complete four-exit optimum has

    w=(11832459264,1905904,-433668,2465),
    A=1247095197,
    F=(-686424557394180,-552809933980560),
    content=393660,
    F_primitive=(-1743699023,-1404282716),
    primitive precision=14,
    Q=16384/3147981739,
    actual prefix price=4619182852780.

Both rows have zero evaluations before shift one and a genuine initial
polynomial. This gain uses full odd content; it is not a gain in raw
precision alone. The result is still tiny and is not a supplier.

**Exact remaining failure point:** the rank-selection proof gives no
bound connecting the valuation L4334's dyadic threshold, the full odd determinant
L4334's image-index quotient or its tied version, and the same coefficients' output
height and price. The triangle inequality on (9) only controls a sum
of full heights; primitive division introduces the content factors
again. Optimizing the unrestricted rank-two image merely reproduces
the supremum z. No DIV+H2 quantitative estimate closing this gap is held.

**Post-mortem and repair:** selecting a far third exit proves occurrence
by a dominant term, which also fixes the unfavorable real direction.
The fourth exit is a tested repair of that particular dominance: it
permits charged cancellation while preserving a genuine initial kernel.
L4337 carries this transport through the full integer lattices; its unchanged-price counterexample motivates adaptive joint kernels. The price-improving example and
the valuation-controlled rank construction are concrete inputs to that
attempt, not an assumed dynamical bound. Merely enlarging the census
would not address it.
