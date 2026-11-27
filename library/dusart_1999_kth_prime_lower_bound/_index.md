---
name: dusart_1999_kth_prime_lower_bound
title: "Dusart (1999): The kth prime is greater than k(ln k + ln ln k − 1) for k ≥ 2"
desc: |
  The kth prime satisfies p_k >= k(log k + log log k - 1) for every k >= 2,
  through the new bound |psi(x) - x| <= 0.905e-7 x for x >= e^50, both
  completed here relative to the external explicit formula, zero
  verification and prime estimates. The psi bound is an explicit Chebyshev
  input for effective irrationality measures of log2(3) on G1.
tags: []
sources: []
license: reserved
created: 2026-09-05T11:12:36Z
updated: 2026-11-25T09:55:16Z
---

# Dusart (1999): The kth prime is greater than k(ln k + ln ln k − 1) for k ≥ 2

[[_index|..]]

[[dusart_1999_kth_prime_lower_bound/calculus_bounds|calculus_bounds]]: Supplies the omitted uniform endpoint arguments and corrects the printed overextended range.

[[dusart_1999_kth_prime_lower_bound/certificate_parameters.json|certificate_parameters.json]]: ...

[[dusart_1999_kth_prime_lower_bound/evidence/_index|evidence/]]: Integer interval replay of the finite analytic bounds behind the 1999
kth-prime estimate, with no numerical quadrature.

[[dusart_1999_kth_prime_lower_bound/external_estimates|external_estimates]]: Separates the cited zero computations and finite-prime range from the complete same-paper deductions.

[[dusart_1999_kth_prime_lower_bound/further_results|further_results]]: Records the additional prime and Chebyshev estimates at the source's explicitly unproved scope.

[[dusart_1999_kth_prime_lower_bound/incomplete_bessel_bounds|incomplete_bessel_bounds]]: Bounds the full positive integrals by convexity, avoiding numerical quadrature.

[[dusart_1999_kth_prime_lower_bound/lemma_1|lemma_1]]: Records the four earlier prime bounds used by the 1999 paper at their exact ranges.

[[dusart_1999_kth_prime_lower_bound/numerical_certificate|numerical_certificate]]: Completes the finite analytic evaluation with directed integer intervals and proved series remainders.

[[dusart_1999_kth_prime_lower_bound/theorem_1|theorem_1]]: States the precise Rosser–Schoenfeld formula used by Dusart, with its external zero-verification input.

[[dusart_1999_kth_prime_lower_bound/theorem_2|theorem_2]]: Fully proves the published specialization relative to the exact external explicit formula and zero verification.

[[dusart_1999_kth_prime_lower_bound/theorem_3|theorem_3]]: Gives the complete three-range deduction of the published weak inequality, with precise external boundaries.

***

Pierre Dusart, *The kth prime is greater than k(ln k + ln ln k − 1)
for k ≥ 2*, Mathematics of Computation **68**, no. 225 (January 1999),
411–415, [DOI 10.1090/S0025-5718-99-01037-6](https://doi.org/10.1090/S0025-5718-99-01037-6).
The article records receipt on 17 June 1996.

## Source and acquisition

The copy read for this card is the five-page published PDF, the exact
AMS article bytes, from a
[public archive capture of the publisher URL](https://web.archive.org/web/20090916193706/http://www.ams.org/mcom/1999-68-225/S0025-5718-99-01037-6/S0025-5718-99-01037-6.pdf),
177595 bytes. PDF pages 1–5 are printed pages 411–415. The PDF's 1998
production timestamp is not its publication year. The PDF prints "©1999
American Mathematical Society" in the footer of its first page and states
no license.

The [author's publication list](https://www.unilim.fr/pages_perso/pierre.dusart/Publications.html)
and the publisher-deposited DOI metadata confirm the journal, volume,
issue and pagination. The direct AMS endpoint returned an access error
on 5 September 2026; the copy read comes from its ordinary public
archive record. It is not a new author manuscript or a retypesetting.
No byte identity with the inaccessible current endpoint or with every
archived capture is claimed.

All five pages were read visually. No OCR or downloaded code was run.
The copy read was the publisher's PDF unaltered, including its original PDF
permissions.

## Complete proof chain and exact boundaries

[[dusart_1999_kth_prime_lower_bound/theorem_3|Theorem 3]] proves the displayed source statement

$$
p_k\ge k(\log k+\log\log k-1)\qquad(k\ge2).
$$

Its complete three-range deduction uses Robin's finite-range and
$\theta(p_k)$ estimates, Schoenfeld's two error estimates, and the
four [[dusart_1999_kth_prime_lower_bound/lemma_1|imported prime bounds]]. Those external estimates
are stated with all ranges in [[dusart_1999_kth_prime_lower_bound/external_estimates|External estimates]].
The title's wording is stronger than the displayed weak sign:
strict margins are proved here for $p_k\ge10^{11}$, while the smaller
range remains the exact weak imported statement. The weak all-$k$
bound is sufficient for the compiled BBMST termination argument.

The new same-paper ingredient is [[dusart_1999_kth_prime_lower_bound/theorem_2|Theorem 2]], giving
$|\psi(x)-x|\le0.905\cdot10^{-7}x$ for all $x\ge e^{50}$.
Its analytic starting point is [[dusart_1999_kth_prime_lower_bound/theorem_1|the exact external Rosser–Schoenfeld formula]], together with the cited finite verification
of zeta zeros through height $A$. This compilation does not repeat that
large zero computation or enumerate primes through $10^{11}$.

The originally reported Maple/GP-PARI calculation is completed by a
different transparent route: [[dusart_1999_kth_prime_lower_bound/incomplete_bessel_bounds|elementary convexity bounds]] control the two entire integrals, and the
[[dusart_1999_kth_prime_lower_bound/numerical_certificate|rational certificate]] isolates $A$ and
verifies every expression and endpoint with directed integer arithmetic.
The [[dusart_1999_kth_prime_lower_bound/calculus_bounds|calculus page]] supplies all uniform
monotonicity and range arguments used in the main theorem.
These five complete components are relative to the precise external
estimates; they do not claim a self-contained proof of those estimates.

## Source precision and replay

The source's first branch stops at $p_k=e^{500}$, but a later minimum
sentence mistakenly extends that branch's numerical claim to $e^{1800}$.
The complete proof keeps the first branch's correct range and handles
the intermediate region separately, using Theorem 2. It also supplies
endpoint arguments rather than assuming monotonicity over a range where
the function first increases.

The [checker](evidence/verify_dusart1999.py) and
[parameters](certificate_parameters.json) check the finite analytic
steps with no numerical quadrature. From the repository root:

```bash
uv run --no-sync python library/dusart_1999_kth_prime_lower_bound/evidence/verify_dusart1999.py --output library/dusart_1999_kth_prime_lower_bound/evidence/output/dusart1999_replay.json
```

The source's [[dusart_1999_kth_prime_lower_bound/further_results|Section 4 refinements]] are retained
as explicitly unproved statements; their omitted computations have not
been silently included in the certificate. The finite certificate is an
ordinary rational computation, not a Lean or kernel build. No new record,
present-day optimality or independent reproduction of every older
analytic input is asserted.

## Use in the corpus

The main bound is an exact input to
[[balister_2018_erdos_covering_problem_density_uncovered_set/theorem_6_1|the BBMST density termination induction]],
which also supports the
[[balister_2021_erdos_selfridge_problem_square_free_moduli/_index|squarefree covering obstruction]].

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible input, not a consumed result.
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328, the anchored depth law]],
is the effective measure $|\log_2 3-p/q|>1/(360q^{14.3})$ for all $q\ge1$,
derived from Rhin's 1987 Proposition, and
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|its sharpening bench]]
records that the asymptotic exponents of
[[wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014)]] and
[[wu_2003_linear_independence_logs/_index|Wu (2003)]] have no printed
validity threshold, to be reopened only with a computed $q_0$. Integral
constructions of this kind clear their denominators with least common
multiples of $1,\dots,n$, whose logarithm is the Chebyshev function
$\psi(n)$, so an explicit estimate for $\psi$ is one input such a
computation would need (an observation of this card; the bench names no such
input, and the Rhin, Wu and Wu–Wang constructions were not read for it).
[[dusart_1999_kth_prime_lower_bound/theorem_2|Theorem 2]] supplies one for
$x\ge e^{50}$, $|\psi(x)-x|\le0.905\cdot10^{-7}x$, proved here relative to the
external Rosser–Schoenfeld formula and zero verification; smaller $x$ need
other explicit bounds. The paper says nothing about logarithms or
irrationality measures, and no threshold has been computed from it. No claim
or lead cites the source.
