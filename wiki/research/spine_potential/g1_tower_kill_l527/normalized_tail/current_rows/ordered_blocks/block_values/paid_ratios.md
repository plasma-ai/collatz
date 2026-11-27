---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/paid_ratios
desc: "Full-price endpoint pinning and correctly initialized cumulative estimates, with exact arbitrary-scheme and fixed-gain counterexamples."
tags: []
sources: []
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T23:34:58Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/paid_ratios

***

The source and primitive-payment convention is that of
[[theory/g1_tower/L3360_direct_source_congruence/_index|L3360's independent full-source lifts]].
These bounds and counterexamples distinguish an optimized family from
an arbitrarily chosen certificate scheme. They do not prove a universal
bound on qualifying blocks or a source-dependent impossibility theorem.

## Exact endpoint pin

For positive endpoints A<B and Delta=B-A, an agreeing lattice at M=2^e
has nonroot value jM. The endpoint cost is

    D(k,jM)=(|kB-jM|+|jM-kA|)/Delta.

If [M/B,M/A] contains an integer, the global minimum is attained with
|j|=1 and k at floor(M/B) or ceil(M/B). Hence

    M<=B*D_min<M+B.

When M>=B, the displayed candidate beats every |j|>=2 by the value
bound. When M<B, the interval condition makes k=1 feasible with cost
one; every nonzero k costs at least one, and among k=0 the best is
|j|=1. This covers the small-M case too. The interval condition holds
whenever M>=AB/Delta.

With full source price Pi, replace the bounds by (Pi/B)M and
(Pi/B)(M+B). The signed17 cycle at bank16 has n=4,
A=1280/81,B=16,Pi=1312/81. Its support minimum is M but its full paid
minimum is (82/81)M. At e=16 this exceeds M+B. The signed control cannot
silently replace the full price with the smaller endpoint support price.

Raw pinning does not ensure increasing effective precision. At actual
seed27,n=6,e>=8 the exact optimum is 2^(e-8)(9,4). Its primitive image
is (9,4) and its effective precision remains eight.

## Correctly initialized cumulative estimates

Any positive paid ratios on an agreeing word satisfy

    product_j(r_j/r_(j-1))<=1/r_0.

The unrestricted optimum satisfies rho_0>=Delta_0/(2Pi_0), using the
vector (0,2^e0). A chosen scheme with r_0<=rho_0 need not have that
lower bound. If its own initialization is r_0>=1/H and every complete
block gains at least c>1, then the number of such consecutive blocks is
at most log_c H. All intervening losses
and any later starting cutoff must be paid.

There is an exact primitive counterexample to transferring that lower
bound to arbitrary schemes. At actual seed7, n=3, take
A=8,B=224/27,Delta=8/27. For any K and j=0,...,K, set

    e_j=8+j, M_j=2^e_j, h_j=4^(K-j),
    u_j=M_j h_j+1, v_j=M_j-8u_j.

These are primitive rows of Gamma_(e_j), with actual value M_j and
effective precision e_j. Their full source lifts have
c_3=v_j/Delta,c_0=u_j-c_3 and P=c_3/27+c_0 q^3/8. Their exact ratios are

    r_j=Delta/[B*((A+B)h_j-2+(A+B)/M_j)].

Every consecutive gain exceeds four while all r_j<1. Taking K=20
contradicts the claimed arbitrary-scheme bound log_4(2B/Delta)<3.
The small initial ratio pays every gain. This does not refute UBC for
the complete optimum or a properly initialized scheme.

The L3367 potential alpha/gamma2 is not a paid ratio: it is already
17689^2*256/1305 at actual bank58 while every paid ratio is at most one.
An unconditional fixed absolute or relative threshold is false by
[[theory/g1_tower/L3377_contact_threshold_failure/_index|L3377's full rank-two contact family, whose potential diverges while its paid ratio tends to zero]].
A bank-dependent or H1-conditioned quantitative conversion remains open.
Target equivalence and the integer ceiling do not prohibit such an estimate.


## Nested optimized families

The best mixed-window ratio r=M/(Pi*D_min) has the valid initialization

    r >= 1/(Pi*N_window(0,1)),                               (8)

because (0,M) is an eligible image. This is the bound for this
restricted family; an unrestricted endpoint optimum does not supply
a lower bound for a restricted family's ratio. It also does not
initialize an arbitrarily chosen, more expensive certificate.

For nested windows and nondecreasing precisions E' >= E, the embedding
of every old polynomial followed by multiplication by 2^(E'-E)
gives

    (r'*Pi') >= r*Pi, or r'/r >= Pi/Pi'.                     (9)

This controls the losses of the best family by the actual source
price growth. It does not force effective precision to grow, since
the inherited image may retain the same primitive direction.
It does not assert a fixed gain at deep blocks.

A factor 1.01 at every qualifying block is false even for nested,
optimally chosen mixed families. For seed 2^28-1, Y=2^28, block27
(zero based) starts at t=139 with d=6 and g=1. The anchor t=148,d=6
gives clearance 18-2*(148-139-6)=12>9, so this block qualifies at
threshold D0=3, retaining the intervening shallow block.
At its pre-update precision E=145, the first two complete block
filters alone supply a nonroot certificate of ratio at least

    41742027831190401398320185705363146742316798985505
    /41823794722191899720969027124095171417698383618794.

The whole old window can only improve that ratio. Any next actual
nonroot certificate has ratio at most one. Hence the gain of the
next optimum over the old optimum is less than 1.01, independently
of the choice of next precision. The old polynomial embeds at degree O_j,
the full odd count before the selected block; the independent precision
E=t_j+d_j uses the actual prefix through that block's odd run. Its source
price is Y+S_(O_j), including every preceding gap. The next family may
include the selected block and later complete blocks, with their own
full source prices.
The finite future anchor is a sufficient clearance witness; no
truncated future maximum is asserted to be the infinite maximum.

This refutes that specified uniform-gain repair, not every smaller
gain, an H1-conditioned eventual estimate, or the correctly scoped
qualifying-count conjecture. A repaired count argument must give
its own initialization, whole-source payments and a reason its
selected gains overcome saturation near the integer ceiling.

For causal completed-witness selection, even a strictly positive bonus
after charging all price growth is false:
[[theory/g1_tower/L3373_completed_witness_plateau/_index|L3373 attains equality in (9) at a pd anchor for every finite depth threshold]].
Forcing primitive unit values gives fresh precision but does not restore
local gain, by [[theory/g1_tower/L3374_unit_value_gain_failure/_index|L3374's exact seed1179740239 counterexample]].
The valid replacement is
[[theory/g1_tower/L3372_causal_primitive_transport/_index|L3372's fixed-root causal pin and summable inverse-quality loss, with initialization and full price retained]].


The restricted-family norm and width used here are proved by
[[theory/g1_tower/L3370_mixed_window_optimizer/_index|L3370 for complete mixed-window minimization]] and
[[theory/g1_tower/L3371_mixed_window_value_width/_index|L3371 for its initialization and nested price payment]].
The exact witnesses, including full prefix regeneration, root guards,
polynomial clearing and all gcd factors, are recomputed by the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/evidence/_index|shared author evidence]].
