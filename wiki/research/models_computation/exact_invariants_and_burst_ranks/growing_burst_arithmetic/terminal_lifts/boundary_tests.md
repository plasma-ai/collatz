---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/boundary_tests
title: "Boundary restrictions and alternative tests"
desc: "Sharp local limitations, complete quotient failures, and exact scope of repetition, balance and rational tests."
tags: []
sources: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# Boundary restrictions and alternative tests

***

[[theory/models_computation/growing_burst_arithmetic/L11601_binary_reciprocal_packet_bound/_index|L11601 the unit-packet theorem]] handles arbitrarily growing width, but a general window has terminal restrictions. If its first and last nonzero digits are h,k, its equations are

    sum_(r=0)^(k-h)e_(k-r)*a_(N+1-k+t+r)=0, 0<=t<L,

with a_i=0 outside[0,N]. The negative-index initial values are fixed to zero, and when h<L the propagated values at N+1,...,N+L-h must also vanish. Their integer kernel is the missing terminal lattice. Almost the entire original constraint count can survive at this boundary.

The packet embedding instead has support contained in [b-d,b] and a long initial zero word. A run of u zero digits on a fixed positive integer chart forces q^u to divide the original source. Such packets cannot be inserted cofinally for free on that source.

[[theory/models_computation/growing_burst_arithmetic/L11602_pade_height_proxy_counterexample/_index|L11602 the sparse counterfamily]] shows that primitive Pade heights do not measure a complete reduced basis. Repeated reciprocal extraction has a different limitation. For the binary polynomial with coefficients

    (1,1,0,1,1,0,0,1,0,1,0,0,0),

write F_i=1+c_i X^h_i/F_(i+1). Its first next quotient begins

    (1,0,-1,-1,1,2,-1,-3,-1).

Binary closure fails immediately. The successive nonzero pivots are 1,-1,-1,2,-3/2,1/6,4/3,3/2,-7/2,12/7,-1/21. Their raw denominator product is21168 while their signed product is-2/7. The evidence reconstructs every known coefficient at each step. A raw denominator product can overcount cancellations; the small signed determinant does not bound a lift norm. Neither gives the unpaid cumulative terminal estimate.

The fixed ceiling source 2 supplies the exact integer-dual counterexamples of [[theory/models_computation/growing_burst_arithmetic/L11603_terminal_lattice_charge_control/_index|L11603 the terminal-charge control]]. Its scalar image is saturated at N24,60,120, so this obstruction goes beyond an extra-prime objection. The GE-weight finite lower bound>300 does not refute GE's much larger exponential budget. The infinite positive rate in L11603 uses the control's own weight 2/3.

## Repetition and low complexity

Equal length-m parity blocks at i<j on a divergent ordinary orbit give

    2^m <= |n_j-n_i| < (3/2)^j(n_0+1).

The first inequality uses integer parity congruences and distinct states. A Sturmian word has at most m+1 length-m factors, since its rotation coding partitions the phase circle into at most m+1 intervals. Two of its first m+2 factors coincide, with j<=m+1. This contradicts the inequality for large m on one unchanged source. The same argument excludes factor complexity eventually bounded by c*m when c<log2/log(3/2). This is a low-complexity exclusion, not a reduction of arbitrary divergent words to that class.

The exact first test uses slope sqrt(2)/2, intercept 1/2, integer-square-root phase comparisons, and block lengths 16,32,64,128. The repeated pairs are respectively(6,13),(13,30),(0,58),(30,71). Their positive ordinary realizers and all affine banks are retained. The sources change with the word length. Positive 3x-1 cycles do not meet distinctness, while the 5x+1 growth rate 5/2 does not produce the displayed Sturmian contradiction.

## Balance and rational points

The periodic word 0011 is unbalanced. It has row image at N8,L6 on rational periodic paths with initial values-64/145,-16384/75433,-4194304/8977273 for the 9/8,243/128,2187/2048 charts. All states lie between-1 and 0. Thus row image alone does not imply balance. This is not a positive-integer counterexample.

Conversely, the GE word(0011)^5 has a positive guarded realizer

    y_0=77330035728451779390165013193022374963429376,
    x_0=24207663358471861374312525869120047814638759,
    115x_0+251=36y_0, y_0=106 mod 115.

Its 140 ordinary steps and original bank are checked. It has no row image at N8: the window and augmented ranks are 3 and 4. The two weakened counterexamples cannot be combined into a counterexample with positivity, integrality and row image all present. That stronger balance bridge remains unproved, and no narrower interval exclusion follows.

The rational census uses reduced a/D with odd D<=31 and |a|<=max(64,4q), for 64 steps. Every tested positive source in the three restricted charts escapes; every tested positive 3/2 ceiling source reaches the cutoff. The latter paths are infinite for the separate reason that two digits exhaust residues modulo 2. The census does not establish an unrestricted rational-point theorem.

The retained GE source y_0=42320696565383753730142410189463477631, corresponding to x_0=13248218055250566385088058841919001691, replays twenty blocks with digits 10110001001001011101 and then becomes illegal. The check makes no new minimality assertion and proves no64^n survivor-growth bound.

All chart equations here use c=p-q: the additive digits are{0,1},{0,115},{0,139}, not{0,q-1}. The proper cosets are 106 mod 115 for GE and 0 mod 139 for the eleven-step chart. Scaling a rational source by D changes the carry to cD, so the stronger rational exclusion cannot be identified with the native integer-coset target without a further implication.
