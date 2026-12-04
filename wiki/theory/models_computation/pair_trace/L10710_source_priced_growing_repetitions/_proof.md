---
name: theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/_proof
desc: "Positive primitive pole forms pay actual repetitions, including periods growing with the horizon."
tags: []
sources: []
created: 2026-10-29T01:23:39Z
updated: 2026-10-29T01:23:39Z
---

# theory/models_computation/pair_trace/L10710_source_priced_growing_repetitions/_proof

## Positive source and primitive repeated-word price

Put A=P/Q>1 and S=C_max/(P-Q). Every allowed edge satisfies

\[
x_{i+1}+S\le A(x_i+S),\qquad x_k+S\le A^k(m+S).
\]

A word V of s carries has affine map

\[
F_V(x)=\frac{P^s x+C_V}{Q^s},\qquad
C_V=\sum_{j=0}^{s-1}P^{s-1-j}Q^j C_{k+j}.
\]

The geometric sum and positivity give

\[
0<C_V\le S(P^s-Q^s).
\]

Let g=gcd(C_V,P^s-Q^s), a=C_V/g and b=(P^s-Q^s)/g.
The pole a/b is positive and at most S. All these quantities come from the
one word actually repeated on the one positive integer history. Its shifted
integer satisfies

\[
bF_V(x)+a=\frac{P^s}{Q^s}(bx+a).
\]

After r repetitions the actual endpoint is an integer. Coprimality of P and
Q therefore implies Q^(rs) divides bx_k+a. The latter is a strictly positive
integer, so

\[
Q^{rs}\le bx_k+a\le b(x_k+S)
\le\frac{P^s-Q^s}{g}A^k(m+S).
\]

This is the first asserted bound. Multiplying by Q^k and weakening
(P^s-Q^s)/g to P^s gives the second. The weakening discards a favorable
factor; it does not treat the primitive content as a source of free precision.
No negative rational periodic point is substituted for x_k.

## Thue–Morse switching

For s=2^n and 0<=i<s, binary digit sums give

\[
\tau_{s+i}=1-\tau_i,\qquad \tau_{2s+i}=1-\tau_i.
\]

Thus the initial 3s symbols are U, the complement of U, and the complement
of U. The last two words repeat at k=s with r=2. The same statement holds
after complementing the entire tape. The source bound gives

\[
\left(\frac{Q^3}{P^2}\right)^s\le m+S.
\]

If Q^3>P^2 this fails for sufficiently large powers s=2^n at every fixed
positive m. For a tail starting after K actual blocks, the same proof at
x_K, or the original-source estimate x_K+S<=A^K(m+S), gives

\[
\left(\frac{Q^3}{P^2}\right)^s\le A^K(m+S).
\]

Here an eventual tail means a copy of tau starting at tau_0, or its
complement, after a finite initial history. No arbitrary shifted infinite
word or arbitrary switching tape is included without the stated repetitions.

## Shortcut specializations

A symbol 1 means one odd shortcut step (3x+1)/2 and a symbol 0 one even
shortcut step x/2. Direct affine composition gives:

| Words | P | Q | Carries in the displayed order | S |
| --- | --- | --- | --- | --- |
| 110, 101 | 9 | 8 | 5, 7 | 7 |
| 1101110, 1110110 | 243 | 128 | 287, 251 | 287/115 |
| 11110111000, 11110110100 | 2187 | 2048 | 2363, 2491 | 2491/139 |

The respective values of P^2/Q^3 are 81/512, 59049/2097152 and
4782969/8589934592, all strictly less than one. Actual concatenated shortcut
words meet every native parity guard; the claim assumes these actual integer
histories and does not infer an infinite one from finite residue realizers.

## Controls and limits

For the 3x-1 cycle through 5, the word 110 has carry -5 and pole -5.
Its shifted source is x-5=0, so the strict positive integer lower bound fails.
For the cycle through 17, the word 11110111000 has carry -2363 and pole
-17, and the same zero occurs. These are genuine zero forms, not finite
positive clock reserves.

The 5x+1 cycles through 13 and 17 have complete-period multiplier 125/128.
They fail P>Q, and their repeated cycle words are not Thue–Morse switching
between distinct carries. The fair fourth-root factor for the quinary map is
also greater than one; no fair-reference decay or divergent quinary orbit is
used here.

The result restricts repetitions of arbitrary growing words with an explicit
initial-source price. It does not show that every binary switching sequence
must have repetitions that violate this bound. In particular it proves no
unrestricted exclusion for any of the three block families and no new
generalized-Z or Mahler 3/2 implication.
