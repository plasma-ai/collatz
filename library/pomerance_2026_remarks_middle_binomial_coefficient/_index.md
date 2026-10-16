---
name: pomerance_2026_remarks_middle_binomial_coefficient
title: "Pomerance (2026): Remarks on the middle binomial coefficient"
desc: |
  For almost all m, (m+1)...(m+k) divides C(2m,m) for every k up to eta log m
  with eta < 1/log 4, and C(m+k,k) divides it for k up to exp(0.8 sqrt(log m)),
  by counting the base-p carries in doubling m over density-one sets of m.
  Context for the Kummer carry ledger of the divergence area.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Pomerance (2026): Remarks on the middle binomial coefficient

[[_index|..]]

[[pomerance_2026_remarks_middle_binomial_coefficient/pomerance_2026_remarks_middle_binomial_coefficient.pdf|pomerance_2026_remarks_middle_binomial_coefficient.pdf]]: ...

***

Carl Pomerance, Remarks on the middle binomial coefficient. Integers 26 (2026),
#A47. doi:10.5281/zenodo.19403814. No license line is printed in the file (p. 1
carries "#A47 INTEGERS 26 (2026)" and "DOI: 10.5281/zenodo.19403814"); the
journal's home page states "All works of this journal are licensed under a
Creative Commons Attribution 4.0 International License"
(https://math.colgate.edu/~integers/, read 2026-10-02), the Creative Commons
Attribution 4.0 license; the Zenodo deposit was not consulted.

Theorem 1 proves that for any fixed eta < 1/log 4 = 0.721..., a density-one set
of integers m has (m+k)!/m! = (m+1)(m+2)...(m+k) dividing C(2m,m) for every
positive k <= eta log m, strengthening an exercise following Theorem 2 of the
author's earlier paper (where only fixed k was handled). Theorem 2 shows that
with the product replaced by the binomial coefficient C(m+k,k), divisibility by
C(2m,m) holds for a density-one set of m and all k <= exp(0.8 sqrt(log m)). The
method is elementary: prime-by-prime valuation comparison via
Kummer/Legendre-type carry counting, combined with a density argument excluding
the sparse m whose binary or p-adic digits misbehave. The note situates itself
against recent AI-assisted work on an Erdos problem (pointing to Sothanaphan's
write-up) and recalls the work of Sanna and of Ford-Konyagin on when m divides
C(2m,m).

Source: <https://math.colgate.edu/~integers/aa47/aa47.pdf>.

**Results.**

- Theorem 1: For any fixed eta < 1/log 4 = 0.721..., a density-one set of m has
  (m+k)!/m! dividing C(2m,m) for all positive k <= eta log m.
- Theorem 2: For a density-one set of m, C(m+k,k) divides C(2m,m) for all
  positive k <= exp(0.8 sqrt(log m)).
- Context (earlier Theorem 2): The author's earlier result: for each fixed
  positive k, m+k divides C(2m,m) for a set of m of density 1.
- Context (Ford-Konyagin): The set of m with m | C(2m,m) has a density, slightly
  larger than 1/11, after Sanna's upper-density bound below 1/4 and the
  earlier paper's upper-density bound 1 - log 2.

## Bears on

**Bears on.**
[[../wiki/theory/g2_divergence/L541_saturation_ledger_and_dfa/_index|L541]] in
the [[../wiki/theory/g2_divergence/_index|divergence area chapter]] proves an
exact Kummer carry ledger along a Collatz orbit: the binary digit sum of the
next odd point is fixed by the digit sum, the trailing depth and the number of
binary carries in the addition $2x+(x+1)=3x+1$, and its Cesàro bound on digit
sum minus carries along an orbit of bounded depth stays open there. This note
runs the same kind of count on a different addition: its Lemma 1 (p. 2) bounds,
for a density-one set of $m$, the base-$p$ carries in doubling $m$, which give
$v_p\binom{2m}{m}$, by counting the base-$p$ digits of $m$ that are at least
$p/2$, with half the binary digits carrying ($\alpha_2(m)=1/2+o(1)$) and the
base-3 count read on base-27 blocks. It is context and a possible technique for
digit and carry statistics, not a consumed result: its counts hold for almost
all $m$ in one addition, while the ledger tracks carries along a single
deterministic orbit, which a density-one statement cannot reach.
