---
name: research/spine_potential/paid_excursion/source_budget
desc: "Exact refutation of the two-thirds source price and the remaining calibrated uniform estimates."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/paid_excursion/source_budget
***

Use the [[research/spine_potential/paid_excursion/_index|fixed-original notation]]. For
m+1=2^a*3^b*d, gcd(d,6)=1, put

    K_beta(m)=(3/2)^a*(b+1)^beta*(d+1).

The assertion lambda_u/(u+1)<=K_(2/3)(m) is
[[theory/spine_potential/paid_excursion/L8988_original_source_core_price/_index|false]]. The retained eight
counterexamples occur at seven exact symbolic originals, with the first
at (a,b,d,u,o)=(4,100634785,1,164,122). Every prefix is live and the
exact integer cube comparison fails. The price belongs to that original,
not the residue used to compute its letters. None of these witnesses
refutes 2*K_(2/3), because every cubed ratio lies below eight.

## Open suppliers and their consumer

For a fixed 0<eps<1/39 the tested replacements are

    S_eps: lambda_u<=C_eps*(3/2)^a*[(b+1)(d+1)(u+1)]^(1+eps),
    SC_eps: lambda_u<=C_eps*(m+1)*(u+1)^(1+eps).

Each constant is uniform over positive originals and aligned live times.
The specific eps=1/40 assertions are
[[theory/spine_potential/paid_excursion/L8995_calibrated_source_core_price/_index|L8995]] and
[[theory/spine_potential/paid_excursion/L8996_calibrated_linear_source_price/_index|L8996]]. Each would imply
Pi_m(H)<=O_m(1)+eps log(H+1) and close the qualified whole-target
gap. No converse from L529 to these quantitative suppliers is known.

S_(1/40) with C=1 passes every aligned live endpoint of the eleven
finite-optimum examples and every retained L8988 witness. The comparisons
are exact fortieth powers, not floating-point estimates. This price
dominates K_(2/3), so finite passes of that price transfer to it. L8989's
clock-one source-linear estimate remains open and implies SC_(1/40)
where it holds. L8989, L8995 and L8996 each imply the
[[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|clock-free price L9002]], by
[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002 (tier 0), which removes the clock from a uniform price]].
There is no general original-source upper certificate.

The [[theory/spine_potential/paid_excursion/L9015_calibrated_cofactor_constant_lower_bound/_index|cofactor witness]]
requires C>28.977338 for S_(1/40): its original is 2^3988*407-1 and
its aligned live time is 4084. This refutes C=1 while preserving every
old endpoint above and leaving the existential constant open. The exact
ratio and three further witnesses retain full original admission; each
also satisfies lambda_u*2^600<m+1, so these endpoints do not refute
SC_(1/40) or the clock-free linear-source bound.

Taking m=2^n-1 gives x_n=3^n-1. If lambda'_s is the coefficient along
this post-run orbit, S_eps would give

    lambda'_s<=C'_eps*(n+s+1)^(1+eps),

under the *original* admission (3/2)^n lambda'_j>=1 for all j<=s.
For aligned n+s the constant is 2^(1+eps)C_eps; arbitrary endpoints
cost at most another (3/2)^3 by the preceding alignment. If that alignment
precedes n, the forced initial run supplies the same harmless bound.
This is a minimal hard instance, not a fresh source at 3^n-1. Its
pointwise estimate beyond about log_2 n exponent bits remains open.

## Arithmetic motivation and finite scope

At an odd input the coordinates become (a-1,b+1,d). The two-power
price cancels the coefficient's 3/2 gain. At an even input a=0,

    2^(a'+1)*3^b'*d'=3^b*d+1.

If b>0, then b'=0; otherwise generated three-factors must be retained.
[[theory/spine_potential/paid_excursion/L8987_necessary_original_three_exponent/_index|The literal lift family]]
forces beta>=log_2(3/2) in its stated setting. It does not prove beta>=1.
The local current-state charge fails at
[[theory/spine_potential/paid_excursion/L8990_local_core_price_monotonicity/_index|primitive-core creation]],
and prepaying newly generated three-factors fails at
[[theory/spine_potential/paid_excursion/L8991_prepaid_current_three_valuation/_index|source 319804831, time 88]].
Those failures do not by themselves refute the replacement prices.

The smaller retained finite domain has 31,107 actual originals and
786,430 live pairs; no K_(2/3) failure occurs there. Four symbolic
slices (a,d)=(2,5),(5,1),(3,7),(4,1), through b=1000000, contain
4,000,004 originals and 42,614,503 live pairs, also with no failure.
Every source in these finite domains dips before cap 2000. Seven lift
endpoints at lengths 14,32,64,96,128,192,256 pass too. The larger
retained explicit witnesses refute the universal price without any need
to reproduce the discovery search. The exact domains and witnesses are
replayed by the [[research/spine_potential/paid_excursion/evidence/_index|evidence owner]].

## Martingale calibration is a heuristic for choosing a price

[[theory/spine_potential/paid_excursion/L8994_residue_coefficient_maximal_bound/_index|The residue maximal law]]
is exact. It does not make different exponent slices independent, or
bound one fixed original. A random model assigning a 1/R maximal tail
independently to post-run pairs (n,d), n=a+b, predicts a critical
source exponent near one. The expected failures of a product price
with exponents beta,gamma,theta are modeled by the series

    sum_(n,d) c/[(d+1)^gamma * min_(0<=a<=n)
                    (n-a+1)^beta*(a+s+1)^theta],

where s is modeled as a logarithmic rise time. This predicts failures
for several subcritical exponent choices and motivates positive epsilon
in the repaired price. It proves neither infinitely many failures nor
any uniform constant C_eps. The finite witnesses refute only the stated
constant-one inequality. The [[research/spine_potential/paid_excursion/distribution_tests|pointwise transfer tests]]
expose the arithmetic information that such a model omits.
