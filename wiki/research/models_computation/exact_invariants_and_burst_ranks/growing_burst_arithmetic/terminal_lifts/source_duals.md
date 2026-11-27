---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/source_duals
title: "Source duals and literal residue admission"
desc: "Intrinsic source norms, corrected scale quantifiers, nonlinear wraps and the surviving native source direction."
tags: []
sources: []
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# Source duals and literal residue admission

***

The binary reformulation exposes one unpaid direction. It does not remove it. [[theory/models_computation/growing_burst_arithmetic/L11610_source_dual_minimum_control/_index|L11610]] gives the integral source functional and exact finite shortest-direction certificates. [[theory/models_computation/growing_burst_arithmetic/L11609_coherent_dual_not_path/_index|L11609]] refutes the proposed local inverse-coherence inference. [[theory/models_computation/growing_burst_arithmetic/L11608_residue_wrap_source_ray/_index|L11608]] identifies the same direction in all charged high-precision residue wraps.

## Actual chart scope

The three required normalized equations are qy'=py+(p-q)e with literal e in{0,1}:

| p,q,c | ordinary source chart | required blocks | proper coset |
|---|---|---|---|
| 9,8,1 | y=(x+5)/2 | 110 /101 | integral y |
| 243,128,115 | y=(115x+251)/36 | 1110110 /1101110 | y=106 mod115 |
| 2187,2048,139 | y=139(x+17)/128 | 11110111000 /11110110100 | y=0 mod139 |

Every finite retained test also checks the original block parities and full affine bank. The common20-bit word10110001001001011101 is realized from y0=200292285648229767 in the first chart, y0=42320696565383753730142410189463477631 in GE, and y0=144996739490645548089556890177356853232224432267274485256805368272895 in the last chart. These are three finite original sources; they do not define one infinite path.

## Intrinsic norm and transference at its actual scope

At b=N+1,L=floor(3N/4), K_N has b coordinates and annihilates the L digit windows. Set H(a)=sum|a_i|(q/p)^i and f_N(a)=sum a_i y_(b-i)/q^L. The intrinsic dual norm satisfies

    ||f_N||_* <= U_N=(y0+1)(p/q)^b/q^L.

The ambient coordinate maximum is merely an upper bound on this quotient norm. If f_N!=0, then lambda_last>=1/U_N directly; that is a lower price, not an upper estimate.

For dimension k=rank K_N, a safe transference comparison is

    1 <= lambda_k(K_N,H) lambda_1(K_N*,H*) <= k sqrt(b).

The imported premise is Banaszczyk's Euclidean Theorem2.1, *New bounds in some transference theorems in the geometry of numbers*, Math. Ann.296 (1993),625-635: the corresponding Euclidean product is at most k. The [publisher record](https://doi.org/10.1007/BF01445125) identifies the article; the [original text reproduced online](https://paperzz.com/doc/7332762/new-bounds-in-some-transference-theorems-in-the-geometry-of) states its Euclidean conventions. The theorem is used at fixed dimension here; no uniform arithmetic height assertion is imported. After scaling coordinates by (q/p)^i, use ||v||_2<=||v||_1<=sqrt(b)||v||_2 and the induced dual comparison. The stronger constant k for this weighted l1 section is not established here. Polynomial factors can be absorbed only by shrinking a positive exponential margin; exact threshold equivalence is not asserted.

All later obstructions use the direct lower bound and exact finite certificates, so none depends on that imported transference upper bound. On ceiling3/2,source2, the seven N24 through72 certificates show that the shortest dual is precisely the source ray. On the large finite GE witness at N4,8,10 an independent coordinate dual is shorter. Thus neither universal finite uniqueness nor a coordinate-norm identification is valid.

## Coherence and the surviving source ray

An actual source functional is already represented by the actual path. An inverse theorem from local dual conditions needs additional content. L11609 preserves positive coordinate bounds, integrality, literal overlap, the actual next residual alignment and the dense-scale condition while failing rational-path representation. Its perturbation is u5=y5-128^8 on the proper GE source. This is an exact finite counterexample, not a refutation of an unformulated all-scale absolute-smallness theorem.

Restricting to the cheap corank-one space ker f_N makes source vanishing tautological. Row-space duality then gives only Y in rowspace(T)+QY, not a recurrence for the word. A second-dual-minimum bound would still leave this first ray. The genuine positive ceiling path realizes that problem.

[[theory/models_computation/growing_burst_arithmetic/L11611_binary_zero_scale_scope/_index|L11611]] gives the correct quantifiers. An infinite positive chart path has no unbounded dense chain of zero functionals, and consequently has arbitrarily large intervals(N,4N/3] consisting entirely of nonzero scales. This does not prove nonvanishing at every large scale or in every large interval. A consecutive zero interval[N0,M] satisfies the finite bound r^(M+1-h)<=2h^(2+h/2), h=floor(3N0/4).

Universal word-only spanning would exclude growing paths at the same ratio for all nonzero carries, including fixed-denominator rational versions. A source-conditioned theorem may use carry115 and coset106 without changing the formula for K_N. No converse preserving those native restrictions or strict implication separation is known. The stronger all-carry target is not substituted for GE.

## Residues keep their wraps and quotients

At depth h, the literal future digits determine the least residue

    rho_h(j)=[-(p-q)sum_(u<h)q^u p^(-u-1)e_(j+u)]_(q^h).

At h1 this is(q-1)e_j, so adding that row is redundant. The first nonlinear wrap for9/8 and GE occurs at h3 and is the majority polynomial

    e_j e_(j+1)+e_j e_(j+2)+e_(j+1)e_(j+2)
        -2e_j e_(j+1)e_(j+2).

It multiplies q^3 when subtracted from the unreduced linear residue sum. For2187/2048 the first tested nonlinear depth is h4. At N8 the original rank is6 on9 columns; adjoining all charged residue windows at h1,2,3,4 gives ranks6,6,7,7 for the first two charts and6,6,6,7 for the last. On ceiling3/2,source2,N24, depth3 exhausts the kernel, raising rank18 to25. These exact tests do not supply a low-cost intersection lattice.

Every finite word has a legal residue and can be combined by CRT with each proper coset. Thus a source-independent finite forbidden-block argument cannot exclude the native path. A fixed source across growing depths retains more information, but its norm still needs to be bounded.

L11608 keeps the entire bounded wrap W_h and the source quotient Q_h. On K_N their difference is exactly p^t q^(L-h-t)f_N at every charged h,t. At high precision Q_h vanishes, so **all** wraps reduce to multiples of the same source ray. At low precision the quotient remains and cannot be omitted. At every precision, dividing the source by q^h also divides the guaranteed conductor by q^h; it gives no free margin.

The quotient carry is a signed sliding function of h+1 actual bits. It is not a free alphabet and is not the old binary alphabet. The proper GE witness has Q18(0),Q18(1),Q18(2)=0,0,1 with carries0,128. It refutes restarting the original binary chart at the zero quotient. All h<=6 literal transition tables in the three charts and the ceiling control are checked exhaustively; no infinite conclusion comes from that finite enumeration.

The independent115 layer also has a limited gain. With y=106+115t,

    128t'=243t+106+e,
    t_n=t0+17n+62sum_(j<n)e_j mod115.

On A(1)=0 the source values divide by115, a constant improvement. The increments17 and79 are nonzero mod115, so there is no invariant second coset of the same form. Further residue states introduce varying streams whose dimension and norm must be paid.

## Unresolved source-conditioned statement

For each required chart put kappa=(3/4)log2 q-log2(p/q)>0. The source-conditioned terminal-lattice supplier must give a last minimum below2^((kappa-delta)N) on a suitable cofinal chain, for some delta>0, or one genuinely source-nonzero row below the full conductor. The finite spanning consumer is available in L11600. Nonlinear residue rank, scalar saturation, first-dual uniqueness and a zero quotient provide none of the missing nonvanishing or norm theorem.

This is unknown for GE and for the two other required block classes. No reduction from every divergent ordinary source to these classes has been established. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|native cumulative estimate]] remains a separate sufficient route to L529. The tests here preserve literal admission and proper cosets rather than replacing them with a scalar congruence or an all-rational exclusion.
