---
name: library/rozier_terracol_2026_paradoxical_behavior/theorem_3_2
title: "Theorem 3.2: infinite stopping time yields paradoxical segments"
desc: |
  Infinite stopping time forces infinitely many paradoxical segments at power-of-two multiples of the start.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# Theorem 3.2: infinite stopping time yields paradoxical segments

[[library/rozier_terracol_2026_paradoxical_behavior/_index|Source digest]]

***

## Conventions and statement

Use the shortcut map `T(n)=n/2` for even n and `T(n)=(3n+1)/2` for odd n. Its stopping time is the least j with `T^j(n)<n`, or infinity if there is no such j.

For a positive integer j and start m>2, let q count odd terms among `m,T(m),...,T^(j-1)(m)`. The segment ending at `T^j(m)` is paradoxical precisely when both `3^q/2^j < 1` and `T^j(m) >= m`.

If an integer n>=2 has infinite stopping time, there are infinitely many paradoxical segments whose starting integers have the form `2^k n`, with k a nonnegative integer.

The quantified objects are finite segments, with length part of the object. The statement does not require infinitely many distinct starts. As the source notes, in the cycle case the starts may form a finite set while segment lengths increase by repeated traversals.

## Proof and role

**Read status: claims checked; proof not verified.** Definitions 1.1–1.2 and Theorem 3.2 were read in [arXiv v5](https://arxiv.org/pdf/2502.00948v5), pages 2–3 and 9. The proof uses approximations of powers of three by powers of two and preceding remainder bounds; these dependencies have not been independently checked here.

The useful direction is conditional: an infinite stopping time forces infinitely many such exceptional segments. It does not prove those segments finite or rule out the premise. Its consequence for universal convergence is recorded separately in [[library/rozier_terracol_2026_paradoxical_behavior/corollary_3_3|Corollary 3.3]].
