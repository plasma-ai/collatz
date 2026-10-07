---
name: fatou_1906_series_trigonometriques/integer_coefficients_lemma
title: "Fatou's normalization (pp. 369–370): denominator constant term ±1"
desc: |
  Fatou's unnumbered argument of pages 369-370: a rational fraction A/B in
  lowest terms with integer coefficients that expands in a power series with
  integer coefficients has, up to a constant factor, B = 1 + beta z + ... +
  lambda z^q with integer beta, ..., lambda.
tags: []
sources: []
created: 2026-09-09T15:23:06Z
updated: 2026-10-07T19:30:14Z
---

# Fatou's normalization (pp. 369–370): denominator constant term ±1

[[fatou_1906_series_trigonometriques/_index|Source digest]]

***

## Statement

The source prints no labeled lemma. The statement is a sentence inside
the determination of "toutes les fractions rationnelles A(z)/B(z)
développables en série entière en z, à coefficients entiers, de rayon de
convergence égal à un" (page 369). With A and B assumed to have integer
coefficients and no common divisor, Fatou chooses integer polynomials
A_1, B_1 with AA_1 + BB_1 = N, N a non-zero integer; if A/B expands in a
power series with integer coefficients, so does
A_1 A/B + B_1 = N/B = ν/(α + βz + ⋯ + λz^q), the integers (α, β, …, λ, ν)
being taken coprime as a set. Writing

    ν/(α + βz + ⋯ + λz^q) = a_0 + a_1 z + ⋯                        (7)

he has ν = a_0 α and, for a prime p dividing α, may assume that not all
a_n are divisible by p; if a_n is the first coefficient not divisible by
p, the product (α + βz + ⋯ + λz^q)(a_n z^n + a_{n+1} z^{n+1} + ⋯) has all
its coefficients divisible by p, and from α a_n ≡ 0,
α a_{n+1} + β a_n ≡ 0, α a_{n+2} + β a_{n+1} + γ a_n ≡ 0, … (mod p) with
α ≡ 0 and a_n ≢ 0 it follows step by step that β ≡ γ ≡ ⋯ ≡ 0 (mod p),
against the coprimality of (α, β, …, λ, ν). Conclusion, as printed on
page 370: "Il faut donc que l'on ait p = 1, et par suite α doit être égal
à l'unité. Autrement dit B(z) est égal à un facteur constant près à:
1 + βz + γz² + … + λz^q où β, γ, …, λ sont des entiers." (So p = 1 is
forced, hence α equals unity; in other words B(z) equals, up to a
constant factor, 1 + βz + γz² + ⋯ + λz^q with integers β, γ, …, λ.)

In modern terms: if a power series with integer coefficients is a
rational function, it can be written P(z)/Q(z) with P, Q ∈ Z[z] coprime
and Q(0) = 1 (Fatou's α "égal à l'unité", that is ±1, the sign absorbed
into P). The radius hypothesis of the surrounding determination is not
used up to this point; it enters afterwards (λ = ±1, zeros on the unit
circle, Kronecker's theorem) to reach display (8), P(z)/(1 − z^k)^h, and the
conclusion of page 371 that these are the only rational fractions with
an integer-coefficient expansion of radius one.

## Proof and use

**Read status: claims checked; argument read, not independently
verified.** Pages 369–370 (PDF pages 35–36 of the Project Euclid scan)
were read on the page images; the transcription above follows the print,
including Fatou's "p = 1" for the non-existence of the prime p.

[[../wiki/theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof|L172's
proof]] consumes the modern form as its Step 1, cited and not re-derived,
for a forward-orbit generating function F_n of positive radius of
convergence, and then reads the integer recurrence with leading
coefficient 1 off Q F_n = P. A consumer that cites this page for the
general statement should note that Fatou states it only inside the
radius-one setting; the general form is what the congruence argument
proves, and L172's modern references state it in that generality. The
skeleton of the argument, clearing denominators to N/B and reading
divisibility off the coefficients, is what L172's Lean kernel route
performs directly mod 2 without the citation, as its claim page records.
