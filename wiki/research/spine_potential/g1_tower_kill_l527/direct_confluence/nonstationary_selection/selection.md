---
name: research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/selection
desc: Complete finite selection, nongeometric clocks, the fixed-layer shape obstruction and the unresolved integral phases.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T09:01:42Z
---

# research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/selection

***

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/_index|whole argument]] requires a cofinal original-source price, not rank acquisition alone.
All finite results here retain the full coefficient lattice and the
full image kernel. They have author standing only.

## Full class selection before weighting

For each of three forcing sources and four cuts, the entire class is
enumerated both at its lowest value-ideal order and at the natural first
omitted pulse order. All 24 classes have completed primal AND dual
enumerations. G=n and the coefficient weight is2^n. At the natural
levels, the entries below are guaranteed full-joint bit margin / actual
primitive image bit margin:

| n,N,t | Rank | Zero forcing | Powers of two | Thue-Morse |
|---|---:|---:|---:|---:|
| 79,154,216 | 5 | 58 / 61 | 48 / 53 | 48 / 53 |
| 82,154,216 | 11 | 92 / 94 | 87 / 89 | 87 / 89 |
| 134,264,332 | 5 | 34 / 39 | 22 / 28 | 16 / 18 |
| 137,264,332 | 11 | 109 / 111 | 104 / 118 | 101 / 109 |

The minimizing full dual is nonzero on the image kernel in all twelve
displayed classes. The pure Schur image quotient gives a strictly larger
minimum in every case. Deleting the kernel branch would give the wrong
lower bound. The two nonstationary sources share the relevant early
prefix at the first order; their equal rows are not independent tests.

A cheaper full-basis certificate uses
[[theory/g1_tower/L12402_weighted_complete_prefix_transport/_index|L12402's inequality mu>=1/max||b_i||]], also valid in this old metric.
For stage i let k_i=5i(i+1)/2+8i, and use the three orders
k_i+1, k_i+4(i+1)+8, k_i+4(i+1)+9, with n=ceil(N/2)+5 and
t the first omitted pulse valuation. The 27 complete certificates are:

| Stage | Zero forcing | Powers of two | Thue-Morse |
|---:|---|---|---|
| 4 | 54,41,43 | 54,38,40 | 54,38,40 |
| 6 | 93,68,67 | 88,65,63 | 88,65,63 |
| 8 | 130,88,95 | 126,82,89 | 123,79,86 |

The larger exact reset counterexample in
[[theory/g1_tower/L12403_complete_class_window_counterexample/_index|L12403]] rules out extending that fixed narrow rule as a uniform positive estimate. Its paid grade and weighted repairs survive.
Only the largest norm of a complete basis is used for a lower bound;
rank and determinant average do not replace it.

## A nongeometric clock

Replace each deep length 4i+8 by d_i=i^2+12 while retaining
E(OE)^(i-1) and the final optional swap. This is also formal H1.
For absolute score 3d(t)-2t, consecutive scheduled deep starts have
score drop 5d_i-3d_(i+1)+4i+2=2i^2-2i+23. These scores tend to minus
infinity, so their tail maxima are attained. Every shallow position is dominated by the next deep
start; a possibly swapped final O joins that next deep run. A
present-dominated offset r inside the ith deep run must satisfy
5r<=2i^2-2i+23, so its remaining depth is at least
(3i^2+2i+37)/5, which tends to infinity. The full tending-depth
condition holds for every swap sequence.

This uses the same score/depth convention as the
[[theory/g1_tower/L12397_fixed_order_hankel_obstruction/_index|geometric clock's literal H1 comparison]].
The normalized multipliers are not geometric. No q-moment formula is
used in the tests: coefficients and residues come directly from the word.
At the analogous three cuts with n=ceil(N/2)+5, the 18 full-basis
certificates are:

| Stage | Zero forcing | Powers of two | Thue-Morse |
|---:|---|---|---|
| 4 | 60,46,46 | 60,43,43 | 60,43,43 |
| 6 | 116,78,75 | 116,76,72 | 116,76,72 |

This is a first test outside the fixed geometric clock, not a theorem
that all formal or actual H1 sources have cheap bases.

## Fixed-layer anisotropy is an exact integer obstruction

For a full difference basis let B=max||b_i||, V its intrinsic covolume
and r its rank. Hadamard gives B>=V^(1/r). Thus

    t+1-log2 B <= A_t:=t+1-(log2 V)/r.

A negative A_t obstructs EVERY full basis certificate. It is only a
necessary ceiling; a positive value does not bound B above.

Fix a complete contact lattice K of rank r>1 whose value ideal at one
ordinary C is nonzero, and put nu=v2(delta), V0=covol(J(K)). Its
level-t difference lattice has index 2^(t+1-nu), hence

    V_t=2^(t+1-nu)V0,
    A_t=(1-1/r)(t+1)+nu/r-(log2 V0)/r.

The Riesz projection p of the actual image functional(C,1) is nonzero,
has norm at most sqrt(C^2+1), and is independent of t because the span
does not change. Some vector of every full basis has p.b a nonzero
multiple of2^(t+1). Therefore its shape defect obeys

    sigma_t=log2 B-(log2 V_t)/r >= A_t-log2||p||.

It grows linearly with t at a fixed cut. This is the geometric reason
that a high valuation layer does not force a new price; it is consistent
with [[theory/g1_tower/L12394_odd_ideal_layer_saturation/_index|L12394's exact layer stabilization]].

The actual seed 27, C=28, is tested at four cuts and at nu,nu+40,nu+100.
At n=25,N=40, r=11,nu=50, the covolume allowances are approximately
13.62,49.99,104.53 bits while the full-basis bit bound remains 4.
The exact projected integer dual has Theta^2<=785. The required shape
defects are approximately 8.94,45.31,99.85 bits. This refutes a generic
roundness inference, not an actual-H1 selection theorem.

## Full weighted prefix and order transport

[[theory/g1_tower/L12402_weighted_complete_prefix_transport/_index|The weighted prefix theorem]] pays the complete matrix
M with rows (3^a,0) and (3^a P(2/3),2^(a+E)). The first test uses one positive
1024-bit residue for all three prefix cuts of each forcing source,
a=20,83,154 with E=2,14,27. Every vector of the full local
grade 22/order 35 basis is lifted: ranks 10,15,23, totaling 144 vectors.
Every original contact, complete image, value identity and weighted norm
inequality holds. The safe logarithmic prefix debit after its binary
credit is approximately 9.70,34.55,63.08 bits. It is not zero, and
the final image gcd is computed separately for every lift.

For an additional complete contact row r(U)=[QF]_N, evaluate it on
EVERY old difference basis vector to obtain v and gcd g. If G0 is
the complete Gram matrix, the Riesz vector of this row satisfies
||h||^2=v G0^(-1)v', and its quotient Schur complement is
S=g^2/||h||^2. The class survives exactly when g divides r(tau).
[[theory/g1_tower/L12393_paid_order_transport/_index|The full integral-phase restriction formula]] then gives

    max(0,mu_old^2-1/(4S))<=mu_new^2<=mu_old^2.

In the weighted metric there are nine exact tests: each source at
(n,N)=(47,83),(61,110),(61,111), appending respectively a zero-wall
equation and the two reset equations. All old/new enumerations complete
and all classes survive. In EVERY case 1/(4S)>mu_old^2, by factors
with binary logarithms between 34.42 and 50.50. The uniform debit is
vacuous, even though the complete class minima remain large:

| Source | Zero-wall equation | First reset equation | Next reset equation |
|---|---:|---:|---:|
| zero | 60 -> 59 | 57 -> 56 | 57 -> 55 |
| powers of two | 58 -> 58 | 54 -> 52 | 54 -> 52 |
| Thue-Morse | 58 -> 58 | 54 -> 52 | 54 -> 52 |

The entries are exact integer lower bounds for log2 Theta. The two
perturbed sources share these early prefixes. The failure concerns the
uniform scalar covering debit. The full integral phases and direct
endpoint selection remain distinct, tested possibilities.

## Open selected estimate

For every one hypothetical positive integer H1 orbit, choose cofinal
complete original-source n_j,N_j,t_j and a complete basis in the
weighted metric. The whole-basis maximum gives a sufficient price,
while [[theory/g1_tower/L12406_complete_character_height/_index|L12406 refines it to the support of the complete odd character]]. The open estimate is t_j+1-log2(Bchi_j) tending to infinity, with the entire integral completion and metric paid. A short-span construction must also price its lift through each new row.

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images/_index|completed-module continuation]] retains its exact phase obstructions and a distinct positive-image supplier. Bounded real source mass, rank, determinant average and separate finite realizers prove neither supplier. Both would contradict one fixed ordinary integer, so no strictly weaker status relative to L527 is claimed.

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/_index|shared entry point]] rebuilds every displayed finite case and checks exact-completion flags before treating a search as a minimum.
The proofs of the general inequalities are separate from those finite
computations. A refusal or an interrupted search supplies no bound.
