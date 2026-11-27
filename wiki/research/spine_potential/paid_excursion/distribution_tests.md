---
name: research/spine_potential/paid_excursion/distribution_tests
desc: "Exact martingale countermodels, incomplete exponent periods and empirical-measure controls keep pointwise gaps visible."
tags: []
sources: []
created: 2026-10-28T04:56:08Z
updated: 2026-10-28T04:56:08Z
---

# research/spine_potential/paid_excursion/distribution_tests

***

[[theory/spine_potential/paid_excursion/L8994_residue_coefficient_maximal_bound/_index|The finite residue maximal law]]
is an average statement. The following first tests identify false generic
transfers and the native arithmetic that remains missing. They are not
counterexamples to the [[research/spine_potential/paid_excursion/source_budget|ordinary-source suppliers]].

## Fixed ordinary source does not upgrade a martingale average

For n>=1 put p_n=2^(-n), and define on residues modulo 2^u

    M_u(r)=2^u*sum_(n>=1,n=r mod 2^u) p_n.

These are nonnegative mean-one fair-bit martingales. For the canonical
residue r, put n0=r if r>0 and n0=2^u otherwise. Then
M_u(r)=2^(u-n0)/(1-2^(-2^u)). At every fixed ordinary m>0 and
2^u>m it exceeds 2^(u-m), despite the source's exhausted binary bits.
The exact mean and two-child identity are tested through depth eight.
Its one-step factors are not necessarily the native pair.

Even that pair can be retained in a generic countermodel:

    Z_u(r)=3^(u-popcount(r))/2^u.

A zero source bit multiplies Z by 3/2, a one by 1/2; the mean is one
and the letter coding is a compatible triangular bijection. At original
4 the prescribed word is 110111111..., all coefficient prefixes live,
and Z_u(4)=3^(u-1)/2^u for u>=3. The first native failure is time zero:
it prescribes odd at the even integer 4. Exact ratios are checked through
depth nine and this source through time 80. Thus the actual affine
parity coupling cannot be replaced by the factor pair and finite source
bits. These examples do not claim native integer survivors.

## Incomplete exponent periods

For k=6,8,10,12,14 and every 1<=n<=2^k, the evidence follows
3^n-1 modulo 2^(2k+3) for 2k native letters. The odd-count histogram
in positions [k,2k) has total variation distance from the fair binomial
histogram respectively

    5/32, 11/128, 43/1024, 25/1024, 141/8192.

This is a finite distributional test, not a uniform estimate for each n.
Even a square-root count error can leave exceptions when the predicted
count is below one. No exponential-sum theorem or pointwise transfer is
assumed. The smooth-source instance in source_budget remains open.

## Aperiodicity does not make the survivor empirical measure atomless

Concatenate blocks A=110, replacing A by B=1110 at block indices
1,4,16,... . This aperiodic word has limiting odd frequency 2/3 and
uniformly exponential coefficient growth. Windows meeting the exceptional
blocks have zero density; every fixed-length word frequency therefore
converges to the three rotations of (110)^infinity. The length-six
off-cycle fractions at 64,256,1024,4096 blocks are exactly

    6/95, 16/767, 5/768, 24/12289.

Its unique native 2-adic source is irrational. After the jth exceptional
block, at bit length N_j, complete the code by A forever. The resulting
rational source is z_j=(-5*2^N_j-B_(N_j))/3^(o_(N_j)). Its numerator
has absolute value at most 6*3^N_j, since B_N<=3^N. It agrees with the
infinite word through L_j letters, L_j/N_j ->4. If that source were
p/q with odd q, the nonzero difference numerator would be divisible by
2^L_j but bounded by (6|q|+|p|)3^N_j, impossible for large j.
It is nonzero because the eventually periodic and sparse-defect codes
are different and finite parity coding is injective in the limit.

Thus the native 2-adic orbit is nonrepeating although its empirical measure
limits to the negative periodic measure. The ordinary-positive-source
restriction is missing. Long periodic blocks are detected by the
original-source repetition toll when one tries to realize this code at
one positive integer; it gives no counterexample to an integer theorem.
