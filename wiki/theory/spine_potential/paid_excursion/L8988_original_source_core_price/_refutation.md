---
name: theory/spine_potential/paid_excursion/L8988_original_source_core_price/_refutation
desc: "Eight exact aligned counterexamples to the original source-core price."
tags: []
sources: []
created: 2026-10-28T04:56:08Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L8988_original_source_core_price/_refutation

***

For each row below let m=2^a*3^b*d-1, P=3^o and Q=2^u.

| a | b | d | u | o |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 100634785 | 1 | 164 | 122 |
| 5 | 100634784 | 1 | 164 | 122 |
| 6 | 100634783 | 1 | 168 | 125 |
| 5 | 329866502 | 1 | 152 | 115 |
| 5 | 329866502 | 1 | 156 | 118 |
| 6 | 329866501 | 1 | 156 | 118 |
| 5 | 4373065256 | 1 | 156 | 119 |
| 4 | 19422774585 | 1 | 152 | 117 |

The evidence computes r=m mod 2^600 by modular exponentiation and follows
the native shortcut map from r through u. Equal integers modulo 2^k have
the same first k parity letters: one common branch divides their difference
by two and multiplies it by either one or three. Induction therefore makes
this a certificate for the first u letters of the stated positive m.
Every intermediate coefficient is checked at least one, and the total odd
count is o. All u are divisible by four.

For each row the exact comparison is

    P^3 2^(3a) > [Q(u+1)]^3 3^(3a) (b+1)^2 (d+1)^3.

This is the cube of lambda_u/(u+1)>K(m). All terms are positive, so cubing
preserves the comparison. In the first row it reduces to

    3^354 > 2^483 * 165^3 * 100634786^2.

The retained executable checks this inequality and every other row using
integers only. The original is fixed for each witness; r is used only to
determine the finite letters, never to replace its source price. The
eight rows represent seven originals and four shared post-run orbits.
No discovery scan or probabilistic assumption is needed for refutation.

Each violation ratio cubed is less than eight. In particular these rows
do not refute a constant-two repair. No universal exponent obstruction
beyond the separate stated lift-family result follows from them.
