---
name: axler_2018_new_estimates_some_functions_defined_over_primes
title: "Axler (2018): New estimates for some functions defined over primes"
desc: |
  Explicit bounds x ± 0.15x/log^3 x for Chebyshev's theta function, derived
  upper and lower bounds for pi(x), and two results on primes in short
  intervals. A possible source of explicit prime-counting constants for a
  computed validity threshold of an asymptotic joint measure for 1, ln 2,
  ln 3 on the G1 depth law's sharpening bench (Wu–Wang's 4.1163051, Wu's
  7.6155).
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-21T17:35:12Z
updated: 2026-11-25T09:55:16Z
---

# Axler (2018): New estimates for some functions defined over primes

[[_index|..]]

[[axler_2018_new_estimates_some_functions_defined_over_primes/axler_2018_new_estimates_some_functions_defined_over_primes.pdf|axler_2018_new_estimates_some_functions_defined_over_primes.pdf]]: ...

***

Christian Axler, *New estimates for some functions defined over primes*,
*Integers* 18 (2018), Paper A52. The first page records receipt on 16 May
2017, revision on 22 December 2017, acceptance on 31 May 2018 and publication
on 5 June 2018. The abstract announces explicit estimates for Chebyshev's
$\vartheta$-function, derived bounds for the prime counting function
$\pi(x)$, and two results on primes in short intervals.

## Source artifact and reading coverage

The canonical local artifact is
[axler_2018_new_estimates_some_functions_defined_over_primes.pdf](axler_2018_new_estimates_some_functions_defined_over_primes.pdf),
downloaded from
[the journal's copy](https://math.colgate.edu/~integers/s52/s52.pdf). Printed
and PDF page numbers coincide. Pages 1, 2 and 13–16 were read visually at
filing; the two statements checked below sit on pp. 13 and 16. No license line
or Zenodo DOI is printed in the file; the journal's site states "All works of
this journal are licensed under a Creative Commons Attribution 4.0 International
License" (https://math.colgate.edu/~integers/, read 2026-10-02): the Creative
Commons Attribution 4.0 license, by the journal's undated site-wide statement,
not confirmed at the record level for the 2018 volume.

## Statements checked

Neither of the two statements below is a theorem of Axler's own.

- **p. 13, §4 (On the Existence of Prime Numbers in Short Intervals).** In
  its survey of improvements of Bertrand's postulate, the section credits
  Dusart's thesis [9, Théorème 1] with a prime $p$, for each
  $x\ge3275$, satisfying
  $$
  x<p\le x\left(1+\frac1{2\log^2x}\right),
  $$
  and records that Dusart later shrank the interval to $1/(25\log^2x)$ for
  $x\ge396738$ in [10, Proposition 6.8]. The page is a locator and
  quotation, not a proof of the thesis result. The second statement is
  Proposition 6.8 of
  [[dusart_2010_estimates_some_functions_over_primes_without_r_h/_index|Dusart 2010]].
- **p. 16, equation (5.2).** The Meissel–Mertens constant is displayed as
  $$
  B=\gamma+\sum_p\left(\log\left(1-\frac1p\right)+\frac1p\right)
  =0.2614972128476427837554268386\ldots
  $$
  The same page quotes Rosser–Schoenfeld's error bound for the
  reciprocal-prime sum (an unnumbered display) and Dusart's bounds (5.4) and
  (5.5).

Axler's own results, Theorem 1 on p. 2 for $\vartheta(x)$, Theorem 4, whose
proof is on p. 14, and Proposition 6 on pp. 14–15 for short intervals, and
the refinements of (5.5) announced on p. 16, are not consumed by any page of
this corpus.

## Read status

**Claims checked** for the two statements above, against pp. 13 and 16 of
the PDF. The paper's own theorems and proofs are unread here, except that the
statement of Theorem 1 was read in the canonical transcription beside the PDF
for the note under Bears on, not checked against the PDF.

## Bears on

**Bears on.** A possible input, not a consumed result, for
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|the sharpening bench of L328's source ledger]].
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], the G1
tower's anchored depth law, rests on Rhin's measure
$|\log_23-p/q|>1/(360q^{14.3})$. The bench records two asymptotic measures:
$\nu(1,\ln2,\ln3)\le7.6155$ of
[[wu_2003_linear_independence_logs/_index|Wu (2003)]], which would give an
exponent near $8.62$ and lower the $u=1$ kill threshold from about $2^{295}$
to no less than about $2^{173}$, and the exponent $4.1163051$ of
[[wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014)]], which
would give an exponent near $5.12$ and no less than about $2^{103}$, both
figures before the constant and the $\varepsilon$. Each holds only beyond a
validity threshold that is effectively computable and not printed in any
source the ledger located, so
the bench reopens only with a computed $q_0$. Computing that threshold is new
derivation work. Padé-type irrationality proofs for logarithms usually
control their common denominators through
$\operatorname{lcm}(1,\ldots,n)=e^{\psi(n)}$, and an explicit threshold then
needs explicit Chebyshev bounds of the kind Theorem 1 (p. 2) gives:
$\vartheta(x)<x+0.15x/\log^3x$ for every $x>1$ and
$\vartheta(x)>x-0.15x/\log^3x$ for $x\ge19{,}035{,}709{,}163$. None of the
constructions of Rhin, Wu, and Wu and Wang was read here for the arithmetic
factors it needs, and
$\psi$ exceeds $\vartheta$ by the prime-power terms, so whether these bounds
are the ones a computation would use is open. No page consumes the paper, and
no claim changes.
