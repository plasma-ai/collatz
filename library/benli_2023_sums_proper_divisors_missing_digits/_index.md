---
name: benli_2023_sums_proper_divisors_missing_digits
title: "Benli–Cesana–Dartyge–Dombrowsky–Thompson (2023): Sums of Proper Divisors with Missing Digits"
desc: |
  Proves the Erdős--Granville--Pomerance--Spiro preimage conjecture for
  sets defined by restricting the allowed base-g digits, when g is at least
  three. Context for the digit-restricted fiber counts of L568, beside the
  library's other missing-digit sources.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-07T13:19:31Z
updated: 2026-10-15T23:40:39Z
---

# Benli–Cesana–Dartyge–Dombrowsky–Thompson (2023): Sums of Proper Divisors with Missing Digits

[[_index|..]]

[[benli_2023_sums_proper_divisors_missing_digits/benli_2023_sums_proper_divisors_missing_digits.pdf|benli_2023_sums_proper_divisors_missing_digits.pdf]]: ...

[[benli_2023_sums_proper_divisors_missing_digits/theorem_1_8|theorem_1_8]]: Gives a quantitative density-zero bound for inputs whose sum of proper
divisors uses only digits from a fixed proper subset in base g at least
three.

***

Kübra Benli, Giulia Cesana, Cécile Dartyge, Charlotte Dombrowsky, and
Lola Thompson, *Sums of Proper Divisors with Missing Digits*,
arXiv:2307.12859v1 (24 July 2023). The work was subsequently published in
*Research Directions in Number Theory*, Association for Women in Mathematics
Series **32** (Springer, 2024), 93--110; those publication details do not
identify the bytes selected here as the published edition.

**Local artifact.** The selected
[14-page arXiv v1 PDF](benli_2023_sums_proper_divisors_missing_digits.pdf) was
supplied by the reviewer. The arXiv record (https://arxiv.org/abs/2307.12859,
read 2026-10-02) names the Creative Commons Attribution 4.0 license.

The paper studies the preimage under the sum-of-proper-divisors function
$s(n)=\sigma(n)-n$ of sets whose members use only a prescribed proper subset
of the base-$g$ digits. [[benli_2023_sums_proper_divisors_missing_digits/theorem_1_8|Theorem 1.8]] fixes $g\geq3$,
$\gamma\in(0,1)$, and a nonempty proper digit set
$D\subsetneq\{0,1,\ldots,g-1\}$, and proves

$$
\#\{n\leq x:\text{ every base-}g\text{ digit of }s(n)\text{ lies in }D\}
=O\!\left(x\exp\bigl(-(\log\log x)^\gamma\bigr)\right).
$$

Because the target digit set has asymptotic density zero, this verifies the
EGPS preimage conjecture for this structured class. It does not settle the
conjecture for an arbitrary density-zero target set. The authors note that
when $1\in D$, prime inputs give a lower bound $\pi(x)$ because $s(p)=1$.
Thus digit sets containing $1$ show that the logarithmic exponent cannot be
uniformly improved over the full class of fixed $g$ and $D$; this is not a
matching lower bound for every fixed digit set $D$.

Section 4 proves Theorem 1.8. The main split is according to whether a chosen
power $g^k$ divides $\sigma(n)$: Lemma 1.9 controls the nondivisible case, and
in the divisible case the digit restriction confines $n$ to at most $|D|^k$
residue classes modulo $g^k$. This is a proof pointer, not a complete proof.

**Results.**

- [[benli_2023_sums_proper_divisors_missing_digits/theorem_1_8|Theorem 1.8]]: the quantitative missing-digit preimage bound
  for $g\geq3$.

**Living verification.** Needs review. The identity, selected version,
Theorem 1.8 statement, special-case transfer, and proof route were checked
against the selected arXiv v1 PDF. No complete proof is supplied,
reconstructed, or independently certified here.

## Bears on

**Bears on.** Context, not a consumed result, for the digit leads of the
coset-minimum reduction on L568.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate/_index|The digit-fiber count lead]]
needs a constant-factor upper bound on how many digit-restricted integers a
fixed unit multiplication sends into a short interval modulo a power of the
digit base, and its degeneracy caveat notes that modulo such a power a
digit-restricted set is perfectly structured, not equidistributed. Section 4
of the paper uses exactly that structure: when $g^k\mid\sigma(n)$, one has
$n\equiv-s(n)\pmod{g^k}$, and the $k$ lowest digits of $s(n)$ lie in $D$, so
$n$ lies in at most $|D|^k$ classes modulo $g^k$. Section 2 surveys the
equidistribution of missing-digit integers in residue classes modulo $q$
coprime to $g(g-1)$, the theorem of
[[erdos_mauduit_sarkozy_1998_missing_digits_residue_classes/_index|Erdős, Mauduit and Sárközy (1998)]]
and its improvements by Konyagin and by Col. The library's other digit source
on this lane is
[[lagarias_2009_ternary_expansions_powers_2/_index|Lagarias (2009)]], which
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/lagarias_ternary_home/_index|the Lagarias ternary lead on L568]]
takes as the published home of its question on powers of $2$ entering
shallow $3$-adic neighborhoods of small integers. The paper bounds preimages
under $s(n)=\sigma(n)-n$ and says nothing about unit multiplication or about
the ternary digits of powers of $2$: it supplies the low-digit residue count,
not the short-interval estimate the lead asks for, and no lead or claim
consumes it.
