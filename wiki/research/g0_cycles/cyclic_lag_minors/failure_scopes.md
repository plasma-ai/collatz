---
name: research/g0_cycles/cyclic_lag_minors/failure_scopes
desc: >-
  Exact failures of minimum selection, local signatures, separate tail bounds and seed cancellation.
tags: []
sources: []
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T22:15:54Z
---

# research/g0_cycles/cyclic_lag_minors/failure_scopes

***


## Algebra that survives the failures

For one block \(\beta\) of length \(\lambda\), weight \(E_\beta\) and
translation \(C_\beta\), define
\(R_\beta(i)=2^{E_\beta}x_{i+\lambda}-3^\lambda x_i-C_\beta\).
Replacing a lag column by this residual changes a determinant by a power of
two. These column operations are invertible over \(\mathbb Z[1/6]\), so
have norm one. A basis change of this kind, by itself, cannot improve the
norm. Changing the selected rows, the column span, or an arithmetically
justified fixed divisor can improve it.

For consecutive lag columns, fixing an exponent \(a\) gives residual
entries \((2^a-2^{a_i})x_{i+1}\). Their coefficients can be large; they must
be included in any Hadamard bound. For a common block weight \(E\),

\[
\det[1,x_i,x_{i+\lambda}]_{r,s,t}
=2^{-E}\big((C_s-C_t)x_r+(C_t-C_r)x_s+(C_r-C_s)x_t\big).
\]

This can reduce the apparent denominator on a unit-offset rational source,
but does not reduce the homogeneous clearing degree: changing forcing to
\(q\) also multiplies the translations by \(q\).

If two phases share \(L\) immediately preceding exponents and a forward
block of total weight \(B\), subtracting their affine rows in both directions
shows that their ordinary difference is divisible by \(3^L2^B\). At reduced
common denominator \(q\), it applies to \(q(x_i-x_j)\). For native
multiplier five the past factor is \(5^L\), not \(3^L\). Pair bounds on
dependent differences cannot simply be multiplied into a determinant bound.
The shared-block factorization in
[[theory/g0_cycles/L2953_local_minor_obstructions/_index|L2953]] specifies
exactly when such multiplication is legitimate.

## Failure log

| Proposed link | Exact failure or missing input | Standing | What would reopen it |
| --- | --- | --- | --- |
| Minimum-local nonzero triangle has subunit norm | Its explicit factorization has norm at least the minimum | False for the L2950 selector | Different rows or normalization with a proved gain |
| Every shared-block triangle loses one whole label | A 21-state positive rational word has residual norm below one after several switches | False; L2953 | Retain the full residual sum and prove its joint estimate |
| Rotation position and common-past signature forces an extra 3-adic digit | Rows (261,262,266) have actual valuation equal to their elementary bound | False; L2953 | Deeper joint context information with a quantitative height bound |
| Separate past-tail bounds certify the lag-five witness | The best of the declared global-range bounds is still above one | Fails on that test, not a universal impossibility | A correlated bound retaining cancellation |
| The first three lags with one-cut normalization suffice on the 306-state control | Every one of 4,728,720 triples at each lag has normalized norm at least one | False for that finite family | Other lags, cyclic cuts or different columns |
| Full canonical cuts give an adequate gain in the declared degree-one/two windows | Some divisors grow, but all 8,951 tested windows fail the strict bound | Finite coverage fails | A uniform lower bound on divisors compatible with nonvanishing and height |
| Equal-weight structural digits plus a row-span bound suffice in the declared cofactor search | Best bound is 1.4781863119... | Finite estimate fails | Longer finite-prefix divisibility; this repair succeeds conditionally |
| Unequal-weight structural digits plus a row-span bound suffice | Best bound is 1.6165137572... | Finite estimate fails | Exact affine real cancellation; this repair succeeds conditionally |
| The successful finite contexts and local minimality force the necessary upper height | Arbitrarily large ordinary open realizations of both contexts | False; L2953 | A global cyclic-closure height/selection theorem |
| Adding a row to cancel all seed dependence leaves a strict nonzero certificate | The constant lies in Z[1/6] and has norm at least one | False for complete seed cancellation | Partial cancellation or a new arithmetic normalization, with full charges |
| Every ordinary closed source supplies a certified family containing its minimum | No uniform coverage and height relation has been proved | Unknown; equivalent to L526 on ordinary-source quantifiers | A new global input, not further finite successes alone |

The [[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/failure_scopes|sparse-minor continuation's failure account]]
retains the closed-source/full-context quantifier counterexample, the
lost algebraic component on the word $(1,3)$, and the exact scope of the
quartic and carry-only failures. Its positive ordinary offset excursion
obeys even the unit carry bounds. A source-conditioned theorem using
the full unit rows remains open; none of these controls refutes all
selected minors or the closed-source guarded cover.

## Past-series estimate and its scope

The exact backward identity is
\(x_i=P_i(h)+3^h2^{-F_i(h)}x_{i-h}\). A common past cancels the prefixes
in a coefficient sum with zero total coefficient. The transported tail is
multiplied by a norm-one factor, so this cancellation alone gives no gain.
For rows \((256,262,266)\), lag five, the coefficient vector is
\((130,-76,-54)\), common future weight six and common preceding length
three. The raw triangle has norm \(0.7820550003\ldots\).

The separate tail bound uses the actual global minimum and maximum of the
rational control, a favorable diagnostic unavailable as a uniform ordinary
height theorem. It still gives a normalized bound about \(1.05\cdot10^{11}\)
at the common past, about \(6.5\cdot10^8\) at length nine, and about
\(3535.36\) at length 64. None of the declared lengths
\(0,1,2,3,4,8,9,10,16,32,64,128,306,612,1224\) gives a strict bound.
This failure motivated retaining the full affine coefficient sum, as in
[[theory/g0_cycles/L2952_two_sided_context_certificates/_index|L2952]],
rather than treating tails independently.

## Why fixed local precision cannot settle the source

The calibrations \((1,1,3)\) and \((1,3)\) give \((D,S)=(5,19)\)
and \((7,5)\). Their raw norms \(19/25\) and \(1/7\) become 19 and 1
under their offset clearings. Perturbing the final exponent of the first
word to \(3+2\cdot3^{N-1}\), \(N=1,2,3,4\), gives denominators
101, 2021, 8388581 and 576460752303423461. The labels agree with the original
ones modulo \(3^N\), while their denominators and global heights differ.
The integer trajectory \(695\to1043\to1565\to587\) has the original
exponents and return defect \(-108\). Its modular return is not closure.
These witnesses refute local-precision inferences about the ordinary source;
they do not forbid a correctly charged global argument.

## Source qualifications

The affine cycle equation is rederived here, consistent with
[[../library/lagarias_1990_rational_cycles/theorem_2_1|Lagarias 1990,
Theorem 2.1]]. No external theorem is needed for the new identities.
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent
1996, Theorem 3]] bounds valuations above for specified multiplicatively
independent p-adic units; it does not give the required forced lower
valuation. A word-dependent label used as an input would also charge its
height. No application of that theorem is made.

[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition]]
retains its printed strength and threshold qualifications; neither an
unprinted asymptotic threshold nor a stronger exponent is imported.
The author-recorded
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 minimum
estimate]] is only a possible separate input. Its bound
\((2^{18433}/3)K^{17/3}\) is far too large for the demonstrated intervals,
and no result here depends on it. Fixed-polynomial gcd estimates also do
not become uniform bounds for polynomials moving with the cycle word.
