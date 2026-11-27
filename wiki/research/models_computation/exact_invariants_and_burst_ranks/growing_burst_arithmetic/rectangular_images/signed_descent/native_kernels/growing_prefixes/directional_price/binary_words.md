---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/binary_words
title: "Binary words, signed arcs and the source congruence"
desc: "Exact restricted-ceiling and arc dictionaries, failed independent-conductor and local-filter shortcuts, and published stopping-problem implications."
tags: []
sources: []
created: 2026-10-28T18:30:22Z
updated: 2026-11-25T07:28:20Z
---

# Binary words, signed arcs and the source congruence

***

## Exact chart and affine controls

[[theory/models_computation/growing_burst_arithmetic/L8205_binary_arc_dictionary/_index|L8205 proves the source-retaining dictionary]] for p=243,q=128,R=115, r=p/q:

    q y_(j+1)=p y_j+R epsilon_j, y_0=106 mod115,
    x_j=(36y_j-251)/115,
    epsilon=1 for 1101110, epsilon=0 for 1110110.

The allowed residues of y are 0 and 127 modulo128. Since 0<R<q, the update is exactly ceil(243y/128) on those residues. An initial ordinary source outside the paired chart enters it after one guarded block, whose complete affine bank must stay in every source estimate.

The signed control has the different literal laws 128x'=243x-251-36epsilon and, after the guarded entry, x=36v+5, y_minus=115v+9:

    128 y_minus'=243 y_minus-115epsilon,
    y_minus=9 mod115, y_minus=epsilon mod128.

This is the restricted floor map. The quinary control has offsets 1087+100epsilon and chart x=100v+29, y_5=2997v+880:

    128y_5'=3125y_5+2997epsilon.

As 2997=53+23*128, its update is ceil(3125y_5/128)+23epsilon, not the same ceiling map. All 16 four-block words in each affine map are checked with a fifth guarded block to retain the final endpoint normalization. The actual signed and quinary cycle checks are separate; no finite quinary trace establishes divergence.

## The two signed arcs and the retained coset

For C=lim r^(-j)y_j, eta=C/q, M_j=(y_j+epsilon_j)/q and delta_j=eta r^j-M_j, the exact equivalence is

    0<|delta_j|<1/243, epsilon_j=1[delta_j<0],
    M_0>=1, 128M_0-epsilon_0=106 mod115.

The nearest integer obeys M_j=17 mod115 for epsilon=0 and 79 mod115 for epsilon=1. Thus, setting zeta=13eta/115 and h_j=(13M_j-106-epsilon_j)/115, the fractional parts of zeta r^j lie in

    I_0=(106/115, 106/115+13/(115*243)),
    I_1=(107/115-13/(115*243), 107/115),

and the exact integer lift is

    128h_(j+1)-243h_j=106+2epsilon_j-epsilon_(j+1).

The two-component total length is 26/27945, less than 1/243, but the smallest containing torus interval has width 1/115, greater than 1/243. All four binary transitions persist. Every length-six word is tested with a positive ordinary realizer and a rational finite real shadow.

No nonzero integer scaling eta -> h eta/115 puts the entire permitted set in one interval of width 1/243. For 0<|h|<115 the two component endpoints, 17h/115 and 79h/115 modulo1, have circular separation at least 1/115, since gcd(62,115)=1. For |h|>115 one component alone is longer than 1/243 or covers the circle. At |h|=115 the union has width 2/243. Exact interval arithmetic also checks h=1,...,244. This is a scope-specific obstruction to scalar normalization, not to every possible source-sensitive restriction.

Dubickas's 2009 Acta Arithmetica theorem concerns one closed interval of width 1/p; see [the published source](https://doi.org/10.4064/aa137-3-4). Applying it to a disconnected set's total length would drop a hypothesis. A theorem for this particular two-component set, with its positive integer lift, remains open here.

For comparison, p/q=3/2,R=1 admits an infinite positive ceiling path from every positive integer. Its digit is y mod2, so the same signed-arc construction works forever. This is a genuine infinite control on a generic arc argument, not an ordinary Collatz orbit.

## Two-sided congruences do not pay twice

For a word w of length k define A(w)=sum epsilon_i p^(k-1-i)q^i. Split a 2k-letter path into u,v. Its central value satisfies

    y_k=R q^(-k)A(u) mod p^k,
    y_k=-R p^(-k)A(v) mod q^k,
    y_k=106 modR.

This single class modulo R(pq)^k is exactly the image of the original source class modulo Rq^(2k) under q^k y_k=p^k y_0+RA(u). Also RA(u)/p^k<1. Hence a least positive central lift cannot correspond to a negative integral y_0, and the coset excludes zero; increasing one central period increases y_0 by exactly one source period. This is a bijection of least positive lifts, not an independent conductor condition. The apparent density factor 4^k r^k/(pq)^k is just 4^k/q^(2k).

All 1364 words at split lengths 1 through 5 are replayed exactly. Let h(k) be the least positive source in coset106 surviving k blocks. The source sets are nested, so h(k) is nondecreasing and GE_bin is empty if and only if h(k) tends to infinity. A bounded nondecreasing integer sequence would eventually be one unchanged source surviving every length. Finite values are

    h(1)=2176, h(2)=311296, h(3)=29744511,
    h(6)=26164011319296,
    h(12)=335884062876954230381951.

No asymptotic lower bound follows from that finite list or from the congruence bijection. The proposed independent past/future charge is false at this scope; a stronger global source estimate is not ruled out.

## Local filters and early repeats

The nearest integers satisfy (qS-p)M=(S-1)epsilon. For a nonzero integer polynomial G, the exponential-annihilating filter (qX-p)G has output ((X-1)G)(S)epsilon. The nonzero integer coefficient vector of (X-1)G has sum zero, so over binary words its maximum is at least 1 and its minimum at most -1. Therefore the local allowed alphabet cannot force that integer output strictly into (-1,1). Every finite binary word has a positive original realizer in the native coset; the obstruction is at the actual finite arithmetic scope.

For example y_0=972081580374789222856375425641275694514176 realizes 0000100110101111000, containing all length-four binary blocks. This disproves any missing local restriction on those blocks. A source-aware filter with globally controlled length and coefficients is outside this obstruction.

If identical length-k blocks occur at i<j, subtracting their exact recurrences gives

    q^k divides y_j-y_i,
    0<y_j-y_i<r^j(y_0+1),
    k log q<j log r+log(y_0+1).

Thus a fixed source cannot have cofinal repeats with j/k<=log(q)/log(r)-epsilon; the threshold is 7.5691018154... . A theorem forcing those repeats would exclude GE_bin, but the binary alphabet does not supply it. As a first structured test, Thue--Morse has equal length-2^m blocks at positions 0 and 3*2^m by the digit-sum formula, and q>r^3. The displayed inequality excludes that word for an infinite paired path. The finite identities through m=6 are checked; the formula proves them for all m.

Likewise a word generated by a most-significant-digit DFAO with at most seven states, whose output is unchanged by adding leading zero digits has two equal states among padded representations of 0,...,7. Appending all t-digit suffixes gives equal blocks of length B^t at aB^t<bB^t, b<=7. Hence such a word is excluded. Invariance under leading-zero padding is an explicit hypothesis of this finite-state test. No automaticity, bound on a hypothetical word's state count, or general early-repeat supply is established.

## Published open-problem implications

The conjecture on printed p.246 of Dubickas, *On integer sequences generated by linear maps*, Glasgow Math. J. 51 (2009), asserts full complexity P(w,k)=q^k for every positive integer ceiling orbit, where w_j=qy_(j+1)-py_j. At p/q=243/128 this conjecture implies GE_bin exclusion: a GE_bin path would have only digits 0 and 115, already contradicting the k=1 assertion. Equivalently a GE_bin path would refute that published conjecture. The published Theorem 3 gives only a lower complexity slope; the full-complexity conjecture is not used as a premise. The [[../library/dubickas_2009_integer_sequences_linear_maps/_index|source card identifies the conjecture and its distinction from Theorem 3]]; [published article](https://doi.org/10.1017/S0017089508004655).

Dubickas--Mossinghoff, *Lower bounds for Z-numbers*, Math. Comp. 78 (2009), pp.1837--1838, Section1 equation(1.1), asks whether a positive-integer ceiling map restricted to a proper residue set always stops. Specializing p/q=243/128 and S={0,127}, then restricting starts to 106 mod115, gives exactly the paired GE_bin stopping problem. Termination for all starts in that parameter case implies GE_bin exclusion, and a GE_bin path would refute that case. The [[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|source card states the general restricted-ceiling stopping question]]; [published article](https://doi.org/10.1090/S0025-5718-09-02211-X).

No converse from one-coset GE_bin exclusion to all starting residues, to the full-complexity conjecture, or to the separate 4/3 problem is established. No implication to or from classical Mahler 3/2 or twin primes is established. The Riemann hypothesis, a theorem, implies GE_bin exclusion by no argument recorded here. L529 implies GE_bin exclusion because a positive binary-block orbit grows exponentially, but this alone gives no strictly weaker keystone classification.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/arc_labels|An exact two-component folding test]] shows why the component label cannot be discarded; retaining it leaves the global integer-lift stopping question. [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/block_classes|The additional three- and eleven-letter charts]] retain their original banks, guards, cosets and Z-number implications.
