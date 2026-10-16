---
name: roth_1964_remark_concerning_integer_sequences
title: "Roth (1964): Remark concerning integer sequences"
desc: |
  Shows every set of integers up to N of density eta has, at some m <= N and
  some modulus q <= N^{1/2}, mean squared discrepancy over the residue
  classes >> eta(1-eta)N^{1/2}; context for how a positive-density bad set
  can sit in residue classes, in the divergence area.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:41:06Z
updated: 2026-10-07T20:53:40Z
---

# Roth (1964): Remark concerning integer sequences

[[_index|..]]

[[roth_1964_remark_concerning_integer_sequences/roth_1964_remark_concerning_integer_sequences.pdf|roth_1964_remark_concerning_integer_sequences.pdf]]: ...

***

Roth, K. F., Remark concerning integer sequences. Acta Arith. 9 (1964),
257-260.

Roth remarks that a set of natural numbers is plausibly never well distributed
simultaneously among and within all congruence classes unless it is in some
sense nearly everything or nothing, and proves one limitation of this kind by a
simple argument. His Theorem, for a set N-script of distinct naturals not
exceeding N with density eta = N^{-1}|N-script|, bounds the sums of squared
discrepancies V_q(m) = sum_{h=1}^{q} (Phi_{q,h}(N-script;m) -
Phi*_{q,h}(N-script;m))^2 from below: for all Q, sum_{q<=Q} q^{-1} sum_{m<=N}
V_q(m) + Q sum_{q<=Q} V_q(N) >> eta(1-eta)Q^2 N with absolute implied constant
(inequality (3)). Taking Q = [N^{1/2}] yields (4), the existence of m_0 and q_0
<= N^{1/2} with q_0^{-1} V_{q_0}(m_0) >> eta(1-eta) N^{1/2}, so approximations
of the form Phi_{q,h} = eta q^{-1} m + Delta(q,m) cannot be uniformly accurate.
The proof is a short Fourier argument: with S(alpha) = sum (chi(n) - chi*(n))
e(n alpha) and F(beta) a partial geometric sum, upper and lower estimates for E
= int_0^1 sum_{q<=Q} |F(q alpha) S(alpha)|^2 d alpha are compared, the lower
bound using sum_q |F(q alpha)|^2 >= (2/pi Q_1)^2 and Dirichlet approximation.

Source:
<https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/9/3/95469/remark-concerning-integer-sequences>.
No notice is printed on the scan's pages; the journal's article page offers the
PDF as "Free download under CC-BY license", naming the Creative Commons
Attribution license without a version or URL
(https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/9/3/95469/remark-concerning-integer-sequences,
read 2026-10-02), while its site footer "Copyright © 2026 by IMPAN. All rights
reserved." speaks for the site, not the article.

**Results.**

- Theorem (p. 257): For a set of distinct naturals up to N with density eta,
  sum_{q<=Q} q^{-1} sum_{m<=N} V_q(m) + Q sum_{q<=Q} V_q(N) >> eta(1-eta) Q^2 N
  for all Q, where V_q(m) is the sum over the residue classes mod q of the
  squared deviations of the counts up to m from their expectations.
- Corollary (4): Choosing Q = [N^{1/2}] gives m_0 and q_0 <= N^{1/2} with
  q_0^{-1} V_{q_0}(m_0) >> eta(1-eta) N^{1/2}, so the counting functions cannot
  be uniformly well approximated by eta m/q.

## Bears on

**Bears on.** Context only, not a consumed result. In the divergence area
([[../wiki/theory/g2_divergence/_index|the g2_divergence chapter]]) the bad
set is the set of seeds whose orbits never reach 1, and the statistics no-go
program shows that Terras- and Korec-grade axioms allow a dense one:
[[../wiki/theory/g2_divergence/b2/L49_two_track_witness/_index|L49's two-track witness]]
is a member of the axiom class with bad-set lower density at least 1/5 and
O(1) itinerary discrepancy. Roth's theorem constrains how any set of density
eta in [1, N], a bad set included, sits in residue classes: at some modulus
q <= N^{1/2} and some cutoff m <= N, the mean over the q classes of the
squared deviations of its counts up to m from their expectations is at least
a constant times eta(1-eta)N^{1/2}. The modulus and the cutoff are not
controlled, the itinerary counts of L49 concern all seeds rather than the bad
set, and the theorem bounds no density, so it neither excludes a dense bad set
nor touches the witness. Residue-class sufficient sets, such as the arithmetic
progressions of
[[monks_2006_ap_sufficiency/_index|Monks (2006)]],
ask that every orbit merge with an orbit from the class, not how a set is
spread over the classes, and the theorem says nothing about them. No claim or
lead cites the source.
