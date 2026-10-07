---
name: tijdeman_wang_1988_sums_products_prime_powers/theorem_4
desc: |
  Theorem 4: exceptional shape and four decompositions for large rational
  numbers with more than three prime-power representations.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T09:21:15Z
---

# tijdeman_wang_1988_sums_products_prime_powers/theorem_4

***

Source: [[tijdeman_wang_1988_sums_products_prime_powers/_index|Tijdeman–Wang (1988)]], p. 186; exponent convention on p. 185 and distinctness convention on p. 177. Read status: **claims checked**; proof not verified.

## Statement

All exponents below are integers, and two representations are distinct exactly when their unordered triples of numerical summands differ. There exists a real number $M$ such that, for every rational $m>M$, if $m$ has more than three distinct representations

$$
m=2^\alpha3^\beta+2^\gamma+3^\delta,
$$

then $m=2^a+3^b$ for integers $a,b$. For $m>M$ of this shape, its representations are the following decompositions:

$$
\begin{aligned}
m&=2^{a-1}3^0+2^{a-1}+3^b\\
 &=2^{a-2}3^1+2^{a-2}+3^b\\
 &=2^1 3^{b-1}+2^a+3^{b-1}\\
 &=2^3 3^{b-2}+2^a+3^{b-2}.
\end{aligned}
$$

The print's second sentence states the list for $m=2^a+3^b$ without repeating the threshold; the proof derives it for large $m$ (Case (a2), p. 189), so the large-$m$ restriction applies to this classification and must not be dropped when reusing the displayed identities as a complete list.

## Proof pointer and scope

The proof begins on p. 186 and concludes on p. 190. It uses the S-unit finiteness statement labeled Lemma 4 and the short-equation classifications developed earlier. These dependencies have not been independently verified here. No explicit value of $M$ is retained.

This counts representations of one rational number in one prescribed form. It neither bounds the number of terms in a Collatz affine numerator nor rules out a single representation. A consumer must establish the form and the unordered-summand convention before invoking the classification.
