---
name: library/vdp_shparlinski_1996_glasgow
title: "van der Poorten–Shparlinski (1996): polynomial-coefficient recurrences"
desc: |
  van der Poorten–Shparlinski (1996): a rational sequence satisfying a
  linear recurrence with polynomial coefficients and of bounded height is
  eventually periodic, so its generating function is rational (Lemma 1,
  page 148, by Carlson–Pólya and the absence of natural boundaries for
  D-finite series); the unnumbered THEOREM bounds the period in the bounded
  case and gives an effective height lower bound otherwise. Glasgow print
  read on page images; the paper has no "Theorem 1.2".
tags: []
sources: []
license: reserved
created: 2026-09-09T20:35:47Z
updated: 2026-09-09T20:35:47Z
---

# van der Poorten–Shparlinski (1996): polynomial-coefficient recurrences

[[library/_index|..]]

[[library/vdp_shparlinski_1996_glasgow/lemma_1|lemma_1]]: A sequence of rationals satisfying a linear homogeneous recurrence with
polynomial coefficients whose heights H_N(A) stay bounded is eventually
periodic, hence satisfies a constant-coefficient linear recurrence and has
a rational generating function (Glasgow Math. J. 38 (1996), page 148; the
proof runs through Carlson–Pólya and the absence of natural boundaries for
D-finite series).

[[library/vdp_shparlinski_1996_glasgow/vdp_shparlinski_1996_glasgow.pdf|vdp_shparlinski_1996_glasgow.pdf]]: ...

***

## Source and access

A. J. van der Poorten and I. E. Shparlinski, *On linear recurrence
sequences with polynomial coefficients*, Glasgow Mathematical Journal
**38** (1996), no. 2, 147–155, DOI
[10.1017/S0017089500031372](https://doi.org/10.1017/S0017089500031372)
(Crossref dates the issue May 1996; the print's footer reads "Glasgow
Math. J. 38 (1996) 147-155" and its head "(Received 4 October, 1994)").
The inspected copy is the Cambridge Core file for this DOI
(`https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0017089500031372`).
Held as
[vdp_shparlinski_1996_glasgow.pdf](vdp_shparlinski_1996_glasgow.pdf):
441,325 bytes, SHA-256
`0080c3365e01f03158c8792f27186fbfefe74d1863bf4379f76f7d7cd5d01e0e`. It has
9 page images (printed pages 147–155; PDF page n is printed page n + 146)
with an OCR text layer that garbles every display, so the statements below
were read on the page images. Every page carries the Cambridge Core
footer, quoted here with its per-download stamp elided: "Downloaded from
https://www.cambridge.org/core. IP address: […], on […], subject to the
Cambridge Core terms of use, available at
https://www.cambridge.org/core/terms.
https://doi.org/10.1017/S0017089500031372". The card infers nothing from
it.

## Digest and reading status

Setting (Section 1, page 147). The paper considers sequences (A_h) over Q
satisfying a linear homogeneous recurrence with polynomial coefficients,

    S_0(h) A_{h+n} = S_1(h) A_{h+n-1} + … + S_n(h) A_h,   h = 0, 1, …,   (1)

where without loss of generality the S_j are defined over Z and
A_0, …, A_{n-1} are integers, and S_0 and S_n have no non-negative integer
zero (any other case reduces to this by a shift h ↦ h − l − 1, with l an
effective bound for the zeros). Such (A_h) is always the Taylor
coefficient sequence of a power series satisfying a linear differential
equation with rational-function coefficients. The height of a = r/s in
lowest terms is H(a) = max(|r|, |s|); H_N(A) = max(H(A_0), …, H(A_{N-1}));
||A|| = H_n(A) bounds the heights of the initial values; the length L(S)
of S ∈ Z[h] is the sum of the absolute values of its coefficients,
L = max L(S_i) and d = max deg S_i. THEOREM (pages 147–148), for (A_h) a
sequence of rationals under the standing hypothesis (1): (1) if H_N(A) is
bounded then (A_h) is pure periodic with minimal period
τ ≤ exp((6n log n)^{1/2}), and thus
H_N(A) ≤ ||A|| exp(O(τ log L + dτ log τ)); (2) if H_N(A) → ∞ then there
exists an effective absolute constant C > 0 such that
H_N(A) > C (log N / (d log(L log N)))^{1/(2n+2)}. The two parts give an
effective test for whether H_N(A) is bounded, hence for periodicity,
generalizing Theorem 3 of Berstel–Mignotte [2] for constant coefficients;
Section 4 (pages 154–155) remarks that the N the test needs is
multi-exponential in the input size and poses three open questions.

Section 2, "Bounded H_N(A)" (page 148), introduces the generating function
f(X) = Σ_{h ≥ 0} A_h X^h and proves
[[library/vdp_shparlinski_1996_glasgow/lemma_1|Lemma 1]]: a sequence of
rationals with H_N(A) bounded is eventually periodic, and thus satisfies a
linear homogeneous recurrence with constant coefficients. Its proof clears
the finitely many denominators, invokes "a theorem of Carlson and Pólya"
(the comments on Problem 165, Part VIII of Pólya–Szegő [9], with Amice [1,
Chapter 5] for more general results) — an integer-coefficient f(X) is
either rational or has the unit circle as a natural boundary — and the
fact that f(X) satisfies a linear differential equation with polynomial
coefficients ([5], [17]; Lemma 2 gives the form
Σ_{i=0}^{d} R_i(X) f^{(i)}(X) = R_{-1}(X) with polynomials R_i of degree
at most n, not all zero), so that f has no natural boundary and is
rational; the bounded integer values then force the roots in the
generalized power sum (2) to be roots of unity and its coefficients to be
constants. The proof of part 1 of the THEOREM (page 149) bounds the period
through the degree of the field generated by those roots of unity.

The corpus consumes Lemma 1 as a literature observation on research pages
of the gf lane, always as tier-0 context and never as a claim of record.
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/parity_holonomic_rationality/_index|L172's
parity_holonomic_rationality lead]] states it as "a power series whose
coefficients come from a finite set and which is holonomic … is
rational", notes that the paper states it for bounded-height rational
sequences, records its Carlson–Pólya route through Pólya–Szegő, and cites
it as "quoted as Theorem 1.2 in Bell–Chen 2017" — Bell and Chen's
numbering, not this paper's, which prints the statement as Lemma 1 and
its main result as an unnumbered THEOREM; the lead's upgrade condition
asks for "the Glasgow paper's internal statement number pinned against
the held PDF", which this card supplies. The
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/lane_hardening_pass/_index|lane_hardening_pass
lead]] composes the same reading into its holonomic leg, and the folder
pages
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/_index|rational_genfun_periodicity_l172]]
and
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/_index|its
leads index]] summarize it.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/mahler_holonomic_pincer/_index|L528's
mahler_holonomic_pincer lead]] names the paper as one of the published
rationality dichotomies that supply the class of its second jaw. Two
other hits on the authors' names are a different work: Step 1 of
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof|L172's
proof]] and the
[[library/fatou_1906_series_trigonometriques/_index|Fatou (1906) card]]
cite Everest–van der Poorten–Shparlinski–Ward's *Recurrence Sequences*
(AMS 2003) as a modern reference for Fatou's normalization, not this
paper. Bell–Chen (J. Combin. Theory Ser. A 151 (2017) 241–253), Szegő
(1922) and Carlson (1921), named beside this paper on the lead, are not
held. The shelf neighbors are
[[library/bell_miles_ward_2013_polya_carlson_dichotomy/_index|Bell–Miles–Ward (2013)]]
and
[[library/bell_lagarias_2014_genfun_natural_boundaries/_index|Bell–Lagarias (2014)]]
on [[library/collatz_analytic|the analytic shelf]].

**Read status: claims checked.** The Section 1 setting, the THEOREM and
Lemmas 1 and 2 were read clause by clause on the page images of printed
pages 147–148; the reference list (page 155) and the opening of the
proof of part 1 (page 149) were read on the text layer. The proofs of the
THEOREM (Sections 2–3, pages 149–154) were not read, and nothing here
verifies a proof. The lead's paraphrase matches Lemma 1 with one
clarification: the lemma's hypothesis "a sequence of rationals" carries
Section 1's standing assumption that (A_h) satisfies (1), which is where
D-finiteness enters; and for rationals, bounded height and a finite set
of values are equivalent conditions, so the lead's "subsumes" is an
equivalence.

## Extracted result

- [[library/vdp_shparlinski_1996_glasgow/lemma_1|Lemma 1: bounded height forces eventual periodicity]].
