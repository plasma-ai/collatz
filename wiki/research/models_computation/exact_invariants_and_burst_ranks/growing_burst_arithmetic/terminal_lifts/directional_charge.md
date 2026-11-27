---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge
title: "The directional lift and its cumulative price"
desc: "Joint-zero native companions, exact whole-kernel optima, and the unpaid unchanged-source budget."
tags: []
sources: []
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# The directional lift and its cumulative price

***

The finite native extension is now explicit: [[theory/models_computation/growing_burst_arithmetic/L11606_joint_zero_native_lift/_index|L11606]] preserves both Gamma and the source value, or gives the existing low-rank alternative. Its charge has no Gamma-cancellation denominator. This moves the finite construction; the unbounded source-price estimate remains open. [[theory/models_computation/growing_burst_arithmetic/L11607_native_price_increase/_index|L11607]] rules out universal pointwise nonincrease even after optimizing the complete new direction and adding the actual new columns.

## Native definitions and complete source custody

For one unchanged positive ordinary source n0, put eps_j=n_j mod2, S_j=sum_(t<j)eps_t, g_j=3^(j-S_j), Y_j=g_j n_j and d_j=eps_j g_j. At b=N+1,L=floor(3N/4), T has b columns and L rows d_(b+t-i). Retain

    2^j n_j=3^S_j n0+B_j,
    2Y_(j+1)=3Y_j+d_j,       g_(j+1)=3g_j-2d_j.

For a in K=ker_Z T, set s=sum a_i Y_(b-i), Gamma=sum a_i g_(b-i), B=sum |a_i|Y_(b-i), and P=B/(2^L|Gamma|) when Gamma!=0. The old conductor is 2^L|s. The full original lift is

    2^b s = (sum_i a_i 3^(b-i)2^i)n0
                 +sum_i a_i g_(b-i)2^i B_(b-i).

The checker reconstructs both coefficients from the original steps, including every offset. All denominator primes and primitive content remain present. Rational normalization Gamma=1 is a device for homogeneous optimization; it is not assumed to be an integer row in a prescribed source-value coset.

The original companion (-255,9,3,162,-201,27,94) has ratio 255/94 and fails at its seventh window. Primes 5,17,47 are retained. That first obstruction is insufficient to settle the direction question, which is why the entire affine fiber and both functionals are optimized below.

## Repairs and exact first tests

A source-preserving correction uses K0=K intersect ker s and the next digit residual R. If R(K0)=tZ, choose an integer v with residual t and use ell=t/gcd(t,R(a)). Its price includes the cancellation factor |1-R(a)Gamma(v)/(t Gamma(a))|. Exact generators t at original 27,N24 and 837799,N80 are respectively 118098 and 2701703435345984178. Selected reduced preimages have large price losses; those are not lower bounds on all representatives.

Optimizing the entire next source-zero direction and adding a sufficiently large integer multiple to the first lift repairs those particular losses while preserving the exact source value. The proof and explicit epsilon bound are in L11606. Exact source-zero minima, supporting forms, integer multiples and repaired fixed-value rows are retained in `assets/source_zero_optima.json`. This solves finite representative existence and pays it relative to the useful source-zero direction. It does not pay that direction uniformly.

The stronger construction uses

    J=K intersect ker Gamma intersect ker s,
    Q_R=min {B(v):v in J tensor Q,R(v)=1},
    alpha=|R(a)|Q_R/B(a).

If the next joint rank is two and R is nonzero, J contains a companion with nonzero residual. Clearing an optimal rational companion and applying the exact integral correction gives

    P_new/P_old <= (1+alpha)/2.

Both Gamma and s are multiplied by the same positive integer before primitive reduction. The image-generator multiplier is minimal only for its chosen companion; a norm-optimal primitive companion can have larger residual than the image generator.

The complete pair-ray optimization imposes Gamma(a)s(v)-s(a)Gamma(v)=0; it preserves the homogeneous pair, not a literal unscaled integer pair. Actual width growth then appends the new original coordinates. Finally the unrestricted optimization drops that pair equation altogether. All three are tested, so failure is not attributed to a selected representative alone.

| original and old N | next N,L | minimum on pair ray / old witness price | unrestricted minimum / old witness price |
|---|---|---|---|
| 27,24 | 26,19 | greater than 1 | 282992122007327369867/278466648885709849950 |
| 27,24 | 28,21 | greater than 1 | 183572856544015894688407/130296784021211837242140 |
| 837799,80 | 82,61 | greater than 1 | less than 1 |
| 837799,80 | 84,63 | greater than 1 | greater than 1 |

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|certificate checker]] validates every table comparison from integer primal rows and rational supporting forms on whole kernels. It also certifies fixed-width companion and pair optima. It checks 15 optimum certificates in that family, plus the two earlier source-zero optima. No floating-point optimum value is accepted as evidence.

Long Mersenne and primitive L5198 short-chain rows pass their first free conductor extension. Their changing-source family does not control a single infinite trajectory. Positive 3x-1 cycles at sources 5 and17 and 5x+1 cycles at1 and13 use the actual affine constants and take the low-rank alternative. The finite 5x+1 source7 test has a positive correction charge. It establishes neither infinite escape nor an obstruction specific to the positive-one native map.

## The exact missing input

On each continuation segment I, including its initial direction a_I, the sought inequality is

    log2 P(a_I)+sum_j [log2(1+alpha_j)-1] <= C(n0)

uniformly over every segment prefix used by the dense cofinal chain. A new segment can be needed when width growth restores rank two after an exceptional interval. Its initial price must be bounded in the same source-dependent sense. Unrelated restart costs need not be added to each other. If low-rank scales themselves form the required dense chain, the exceptional consumer applies instead.

This accumulated bound is **unknown**. The pointwise version is false by L11607, and a bounded per-step factor normally gives exponential price, which is insufficient against arbitrarily slow divergent orbit minima. A polynomial or subexponential native upper price is also insufficient without an additional growth theorem for the same source. The exact lower floor of [[theory/models_computation/growing_burst_arithmetic/L11605_native_price_factorization/_index|L11605]] remains in force; it is not an impossibility theorem for every source-aware upper construction.

A successful cumulative estimate would provide the bound required by [[theory/models_computation/growing_burst_arithmetic/L8200_native_bounded_directional_price/_index|L8200]]. The L529 consumer keeps [[theory/models_computation/growing_burst_arithmetic/L8203_cyclicity_and_bounded_price/_index|L8203]] and its L6000 qualification. No strictly weaker keystone classification is claimed. The joint-zero construction uses actual integer source data, but its finite algebra also works for other odd multipliers and odd carries. The missing amortization must use more native arithmetic than finite rank or scalar saturation.

## Burst drift as a separate sufficient route

For complete ordinary bursts put A_r=sum k_i and E_r=sum e_i. A sufficient source estimate would be

    A_r <= log2(n0+1)+theta E_r+o(r),
    theta < 1/(log2(3)-1).

Because E_r>=r, the exact drift (log2(3)-1)A_r-E_r tends to minus infinity under this hypothesis. L6000 bounds the additive reciprocal error on distinct prefixes at its author standing. The strict threshold is essential: 3^171>2^271, so theta=1.71 has the wrong sign.

At original27 after six bursts, A=17,E=6 and the endpoint is445. The exact inequality 2^(100*17-171*6)>28^100 already refutes a zero-slack finite bound with theta=1.71; it does not refute an asymptotic bound with a paid transient. The native837799, Mersenne, primitive short-chain, negative-carry cycle and actual five-map tests retain every intermediate parity. The five-map source7 is checked only through256 bursts; finite growth is not an infinite conclusion.

For general odd multiplier m and actual odd carry c, the identity is

    (m-2)2^(k+e)n'=m^k((m-2)n+c)-c2^k.

The original source cylinder n0=-B m^(-A) mod2^(A+E) and endpoint guard n_r=B 2^(-A-E) mod m^A are exact. Combining the binary cylinder with the already known source residue mod m^A by CRT gives no new independent source constraint. The positive least source atom survives after the modulus exceeds n0; its source price is not thereby paid.

L5196 remains fixed-dimensional. Choosing the burst count after seeing the current height assumes the missing control of its constants. Fixing it first does not force descent against an arbitrarily slow divergent path. This route and the cumulative Gamma-price route remain open at their actual sufficient inequalities. No content_crosslevel, variable_gap, pair_trace_r5 or positive-boundary occupation interface follows.
