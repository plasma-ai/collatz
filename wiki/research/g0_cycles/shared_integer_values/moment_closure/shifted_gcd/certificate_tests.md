---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/certificate_tests
title: "Size certificates and their exact failures"
desc: "Closed counterexamples to the raw, normalized and union certificates, with exact limited repairs and zero-sum controls."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T14:38:35Z
---

# Size certificates and their exact failures

***

Use D,H,M,tau,T_i from [[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731]] and let strip remove factors two and
three from the absolute value of a nonzero integer. Since tau is prime to six,
every individual core, raw difference, and difference of individual cores is
still divisible by tau. Their least nonzero value B therefore proves the
desired bound for a word whenever MB<=D. The uniform assertion is
[[theory/g0_cycles/shifted_gcd/L2739_union_certificate/_index|refuted by L2739's retained full-cycle witness]].

The raw recipe fails on [[theory/g0_cycles/shifted_gcd/L2735_raw_difference_bound/_index|the first 41-letter cycle]], while its
normalized recipe succeeds with certificate 70257620263160203. The normalized
recipe fails on [[theory/g0_cycles/shifted_gcd/L2736_normalized_difference_bound/_index|the second 41-letter cycle]], while a raw
certificate 30050451933363223 succeeds. Both have (K,E,H)=(41,65,2),
D=420491770248316829 and tau=1. All rows and the return are exact; neither
is a target counterexample. A simultaneous two-defect gcd identity in
[[theory/g0_cycles/shifted_gcd/L2734_rotation_defects/_index|L2734]] repairs either individual word but only recovers the original tau;
it supplies no new uniform size estimate.

At an equal-exponent pair, stripped raw differences transport unchanged. For
a=e_i<=b=e_j the exact formula is

    2^b (T_(i+1)-T_(j+1))
      =3(2^(b-a)T_i-T_j)-D*(2^(b-a)-1)/M.

The quotient is integral, but there is no established comparison between the
scaled difference and the least candidate B. Its sign and magnitude can change
before the D term is subtracted. The proposed complementarity proof stops here.

[[theory/g0_cycles/shifted_gcd/L2740_pair_compression/_index|The exact pair compression]] checks every raw difference using
only (m-1)K-m(m-1)/2 cross-block representatives. Within-block differences
cannot improve on a block core, and normalized cores are constant within each
block. A successful early exit is a certificate, not a claim that every pair
was inspected.

The retained finite tests include 156 short block inputs comparing this
compression with exhaustive pairs, and 21 profiles with (K,E) in
{(41,65),(612,970),(15601,24727)} and initial block length a_1=4,...,10.
Their successive lengths are

    a_(i+1)=floor((log_2(3)-1)(a_1+...+a_i)+a_1-2i),

truncated when the remaining K must be used. The floor is evaluated exactly
by the bit length of 3^(a_1+...+a_i). Take b_i=2 except at the final block,
where b_i fixes E. All 21 words supply a union certificate. They are closed by
the exact rational numerator formula, not inferred closed from a permitted prefix.

Six additional retained 15601-letter profiles have normalized minima strictly
above D/M but each has a raw certificate below D/M. Their block vectors,
exact certificate phase indices and integer floor values are retained in
`evidence/assets/witnesses.json`. Verification rebuilds the ordinary integers
and tests every normalized core pair, then checks the recorded raw witness;
it need not replay the discovery search. The integer floors of one million
times their normalized scores are 1210076,1176467,1210078,1012727,1210078,1523668;
the corresponding successful raw floors are 674480,64749,14445,28890,14445,14623.
These are exact floor statements, not floating approximations.

A retained 41-letter test has union score
252949230182355825/420491770248316829. It is a difficult sampled word, not a
maximum over the cell. These successful certificates do not imply a uniform
bound. The primitive word in `evidence/assets/union_failure_word.json` has
K=15601,E=24727,H=2,tau=1 and every candidate strictly above D/M.
The proof of L2739's refutation gives the complete residue/window reduction
that verifies all pairs without a quadratic replay. Ordinary numerator rows,
closure, minimum and primitivity are checked from the retained word.

## Repairs and their exact limits

For the same union witness, take the least R distinct stripped cores and
form every sum of two distinct cores. The complete residue/window test
finds no nonzero stripped difference of these sums at most D/M for
R=40,80,160. There are respectively 780,3160,12720 sums, and the complete
cover checks 6626,17712,90579 exceptional pairs, possibly with duplicates.
This defeats this finite repair at those ranks. It does not rule out all
four-core expressions, adaptive arity or a larger family of coefficients.

[[theory/g0_cycles/shifted_gcd/L2747_balanced_subset_nonvanishing/_index|Balanced exact subset zeros survive in primitive closed words]],
including H=3 with the all-phase residue modulo seven. That witness has
q>7, so a nonvanishing theorem using q<7 is not refuted. A repair can
quotient the whole zero space, but needs a selection argument that still
uses the ordinary closed sequence.

[[theory/g0_cycles/shifted_gcd/L2746_large_prime_power_supplier/_index|A single large prime-power supplier also fails]]:
the one-block word 1^29,19 has every prime-power factor of d below M.
The combined uncancelled product could still be bounded, but no new
bound follows by calling that product d. The exact normalization remains
valid, while these proposed sufficient inputs are false at their stated scopes.
