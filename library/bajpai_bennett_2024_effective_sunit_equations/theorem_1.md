---
name: bajpai_bennett_2024_effective_sunit_equations/theorem_1
desc: |
  Theorem 1 effectively bounds projective heights of nondegenerate solutions of a fixed five-term S-unit equation when S has at most three places, all infinite places among them.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T19:21:23Z
---

# bajpai_bennett_2024_effective_sunit_equations/theorem_1

[[bajpai_bennett_2024_effective_sunit_equations/_index|Source card]]

***

## Theorem 1

Fix a number field \(K\), a finite set \(S\) of its places containing
all infinite places with \(|S|\le3\), and coefficients
\(a_1,\ldots,a_5\in K^*\). There is an effectively computable upper
bound, for these fixed data, on the heights of nondegenerate S-unit solutions
\[
a_1u_1+a_2u_2+a_3u_3+a_4u_4+a_5u_5=0.
\]
An S-unit has \(\|u\|_v=1\) for every place outside \(S\).
Nondegenerate means that no \(a_iu_i+a_ju_j\) vanishes for \(i<j\);
with five nonzero terms this excludes every nonempty proper vanishing subsum.

The height in Section 2.1 is projective:
\[
H([u_1:\cdots:u_5])=\prod_v\max_i\|u_i\|_v,\qquad h=\log H.
\]
The absolute values obey the product formula: real embeddings use ordinary
absolute value, complex embeddings its square, and at finite \(v\mid p\),
\(\|p\|_v=p^{-[K_v:\mathbb Q_p]}\).
No bound on a freely chosen common S-unit multiple of all coordinates is
asserted.

**Read status: claims checked.** Theorem 1, page 2, and Section 2.1 height
definitions, page 3, in arXiv:2308.05162v1. Proof not verified.

Over \(\mathbb Q\), \(S=\{\infty,2,3\}\) meets the place restriction.
A Collatz application must fix its five coefficients, remove common scaling,
and address degenerate subsums separately. The theorem supplies no
coefficient-independent cutoff for a growing family of word equations.


## Proof location

Section 2.2, “Proof of Theorem 1,” begins on preprint page 5 of arXiv:2308.05162v1. Proof not verified.
