---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/height_and_roots
title: "Height spikes, root removal, and quantitative nonresonance"
desc: "Why pointwise spanning and literal repeats fail, how sparse relations pay the source, and which useful-value estimate remains open."
tags: []
sources: []
created: 2026-10-28T20:54:43Z
updated: 2026-10-28T20:54:43Z
---

# Height spikes, root removal, and quantitative nonresonance

***

Fix qy_(j+1)=py_j+R epsilon_j, R=p-q>0, with one positive integer source and binary digits. Put r=p/q, beta=q/p, b=N+1 and L=floor(3N/4). The kernel K annihilates epsilon at k=b,...,b+L-1. The known source conductor is q^L dividing z_b=sum a_i y_(b-i). A full rational-spanning integer family below exp((kappa-delta)N), kappa=(3/4)log q-log r, on a sufficiently dense cofinal chain would kill all source evaluations and force eventual periodicity. This supplier is open.

## Exact height spikes

For a binary period word of length t with invertible circulant, take L=t-1 and t<=N+1<2t. After merging identical columns, the window is that circulant with one row deleted. Its primitive cofactor vector c forces every integer rational-spanning family to have height at least

    ||c||_infinity/ceil((N+1)/t).

The evidence reconstructs c by inversion modulo X^t-1, retaining every denominator before primitive reduction. At t=361,N=480 the exact inequality ||c||_infinity 9^N>2*8^(N+L) exceeds the pointwise 9/8 budget. Once L>=t in that same periodic word, the kernel is instead spanned by column differences of height one. This isolated spike does not refute a dense-cofinal supplier on one fixed infinite source.

Equal length-k blocks at i<j on a legal path imply

    q^k divides y_j-y_i,   0<y_j-y_i<r^j(y_0+1),
    k log q-j log r<log(y_0+1).

Thus early long repetitions pay a source bill. However, [[theory/models_computation/growing_burst_arithmetic/L8211_pointwise_height_repeat_dichotomy/_index|a pointwise short-span-or-paid-literal-repeat dichotomy is false]]. Explicit sums of binary period words with periods 361,367 at N=968, and 541,547 at N=1448, are binary on the whole tested prefix. Their primitive quotient inverse c and reduction norm J=4 give

    ||c||_infinity^4 9^(4N)2^N>J^4 8^(4(N+L)),
    8^(4(k+j))<9^(4j)2^N

for every literal repeat in the prefix. These are exact integer comparisons. Both prefixes have fully guarded ordinary 110/101 realizations, at different large original sources. No eventual or dense-cofinal fixed-source statement is refuted.

## A useful row pays these examples

For a finite endpoint m>=b+L put C_m=r^(-m)y_m and phi_j=C_m r^j-y_j. Direct expansion gives C_m>=y_0 and 0<=phi_j<1. Therefore

    z_b=C_m r^b A(beta)-sum a_i phi_(b-i).

Let H_beta=sum |a_i|beta^i and W_plus/minus be the sums of the positive/negative coefficient magnitudes. [[theory/models_computation/growing_burst_arithmetic/L8210_binary_directional_source_price/_index|L8210 proves nonzero source evaluation]] if y_0 r^b A(beta)>W_plus for positive A(beta), or its signed counterpart for negative A(beta). In that case

    q^L<=|z_b|<=(y_0+1)r^b H_beta.

The two-period polynomial A=(1-X^u)(1-X^v) has coefficient norm four, W_plus=2, and r^(u+v)A(beta)=(r^u-1)(r^v-1). It passes the finite sign test and pays the retained examples; even H_beta<=4 gives log(y_0+1)>1394.1565 and >2086.2196 respectively, with acceptance by exact rational inequalities. High full-span price does not imply an expensive useful direction. This repair does not prove that every expensive kernel contains such a factorized relation.

The fixed-threshold non-escape lemma also sharpens: if z_b=0 and max(W_plus,W_minus)<q, subsequent integrality forces each next digit convolution, a multiple of q, to be zero. A nonzero annihilator then makes an infinite binary tail eventually periodic, impossible for a positive expanding integer source. Equality is insufficient. At p=9,q=8 the legal path 7,8,9 has digits1,0; row(7,-8) has z_1=0, next digit convolution -8, and z_2=-1. Its ordinary block starts are 9,11,13. No infinite counterexample is claimed.

## Exact factors are removable; small values remain

[[theory/models_computation/growing_burst_arithmetic/L8209_binary_root_removal/_index|Exact root removal]] proves: if A in K is nonzero and ||A||_1<Rq^L, every pX-q factor can be divided out integrally while staying in K and decreasing its norm. If A=(pX-q)B, then R||B||_1<=||A||_1; the convolved digits satisfy q c_k=p c_(k-1). Thus q^L divides c_(b-1), which is too small to be nonzero. The quotient retains the kernel equations and one extra predecessor equation. A pigeonhole argument supplies an input with norm at most (N+1)(N+2)^3 for all sufficiently large N.

This gives A(beta)!=0, not a quantitative value. Uniformly bounded integer coefficients can achieve A_N(q/p)=p^(-N): choose a_i successively in a centered residue interval modulo p so that a_i q^i=m mod p, replace m by (m-a_iq^i)/p, and finish with a_0=m. Then |a_i|<=p/2 for i>=1 and |a_0|<=1+(p/2)q/(p-q). For example at 9/8,

    A=(-7,1,4,3,2,-4,2,1,1),   A(8/9)=1/43046721.

There is a fixed integer-path control too. The auxiliary ceiling map y_next=(3y+(y mod2))/2, y_0=1, grows on every step. Its even branch is 3y/2, so this is not an ordinary Collatz orbit. On sufficiently large windows a polynomial-size kernel row has ||A||_1 y_(N+1)<2^L and hence z_b=0. Removing exact roots preserves that bound but leaves A(2/3)!=0, forcing

    0<|A(2/3)|<||A||_1/[C_m(3/2)^(N+1)].

The retained exact rows at N=48,96,192,384 have norms76,450,2426,30065; their log(||A||_1/|A(2/3)|) values are approximately39.1563,71.7681,143.8470,279.1806. All have zero source evaluation. Exact rows and rational evaluations, not these diagnostics, are checked.

The remaining one-row supplier is precise: on cofinal prefixes of the required unchanged source, find A in K with log H_beta=o(N) and

    r^(N+1)|A(beta)|>||A||_1.

Then the finite source-price lemma contradicts fixed y_0 when kappa>0. All three required block ratios have kappa>0. Root removal alone fails this first test on the auxiliary ceiling control. A successful construction must use their actual restricted residue dynamics, cosets, and full earlier affine banks. That quantitative input is unknown.

## What scale gluing can prove

Suppose, as an additional input, that a cofinal chain N_j with N_(j+1)/N_j<=rho<4/3 has proper rational descriptions P_j/Q_j matching the prefix through M_j=N_j+floor(3N_j/4), with Q_j(0)!=0 and deg P_j<deg Q_j<=floor(3N_j/4)+1. At consecutive large scales, P_jQ_(j+1)-P_(j+1)Q_j vanishes to order at least M_j+1, above its degree. Thus all descriptions agree. A rational binary sequence is eventually periodic, since its finite-valued recurrence state eventually repeats.

If a positive integer carry path had eventual period h and nonnegative period bank C, then

    (p^h-q^h)y_(t+kh)+RC
      =(p/q)^(kh)[(p^h-q^h)y_t+RC]

would force arbitrarily high q^(kh) to divide one fixed positive integer. Hence the rational-description input would exclude the path. It is not inferred from large kernel height. Separated finite bad intervals also need not give the dense cofinal chain. The full-native transfer additionally fails at [[theory/models_computation/growing_burst_arithmetic/L8213_native_gamma_point_identification/_index|the identification of Gamma with a polynomial point]].

The next attack therefore keeps one useful direction and asks for quantitative nonresonance, rather than a uniformly cheap basis or literal repetition. The exact-root subproblem is proved; quantitative nonresonance and the full native joint direction remain open.
