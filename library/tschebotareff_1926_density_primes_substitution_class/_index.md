---
name: tschebotareff_1926_density_primes_substitution_class
title: "Tschebotareff (1926): Die Bestimmung der Dichtigkeit einer Menge von Primzahlen, welche zu einer gegebenen Substitutionsklasse gehören"
desc: |
  The Chebotarev density theorem: the primes belonging to one conjugacy
  class of the Galois group of a normal equation of degree n have density
  the class size over n, with prescribed power residue symbols as a
  consequence. Context for the primitive-root and Kummer-splitting
  densities of the Korec-Znam and primitive-roots cards and of L528.
tags: []
sources: []
license: reserved
created: 2026-09-06T00:03:55Z
updated: 2026-11-25T16:02:27Z
---

# Tschebotareff (1926): Die Bestimmung der Dichtigkeit einer Menge von Primzahlen, welche zu einer gegebenen Substitutionsklasse gehören

[[_index|..]]

[[tschebotareff_1926_density_primes_substitution_class/equation_99|equation_99]]: Tschebotareff's density theorem of 1926: for an irreducible normal
equation of degree n and a substitution S_lambda of its Galois group whose
class has n_lambda members, the primes belonging to that class have
Dirichlet density n_lambda/n.

[[tschebotareff_1926_density_primes_substitution_class/satz_p225|satz_p225]]: Tschebotareff's sharpening of Hilbert's Zahlbericht Satz 152: in a normal
field containing the l-th roots of unity, integers alpha_1, ..., alpha_t
multiplicatively independent modulo l-th powers have arbitrarily prescribed
l-th power residue symbols at infinitely many prime ideals.

***

N. Tschebotareff, “Die Bestimmung der Dichtigkeit einer Menge von
Primzahlen, welche zu einer gegebenen Substitutionsklasse gehören,”
*Mathematische Annalen* 95 (1926), 191–228,
[DOI 10.1007/BF01206606](https://doi.org/10.1007/BF01206606).  The article
is in German; the author line on the scan reads “N. Tschebotareff in Odessa.”

The rendered PDF pages 2–5 (printed pp. 191–194) set up an irreducible normal
equation of degree \(n\), its Galois substitution \(S\), and the congruence
conditions used to sort primes by substitution class.  The density quantity in
equation (3) is the source's limit
$$
\lim_{s\to 1^+}
\frac{\sum_p p^{-s}}{\lg(1/(s-1))}.
$$
The source writes the limit as \(\lim_{s=1}\).  The \(1/(s-1)\) logarithm
makes the modern analytic reading one-sided, as displayed above.  The early
statements include Satz 1 (printed p. 193) on the congruences (2a) and
definitions of the relevant substitution-class and density terminology.

The main result is equation (99) of § 5 (printed p. 225).  Let
\(S_\lambda\) lie in the Galois group \(G\) of the normal equation (1), a
group of order \(n\), and let \(n_\lambda\) be the number of distinct
substitutions in the class (conjugacy class) of \(S_\lambda\).  Then the
primes belonging to the class of \(S_\lambda\) have density
$$
\lim_{s\to 1^+}\frac{\sum_p p^{-s}}{\lg(1/(s-1))}=\frac{n_\lambda}{n},
$$
the liminf and limsup in (98) being equal.  Frobenius had proved only the
corresponding density \(k_\lambda n_\lambda/n\) for the union of the
\(k_\lambda\) classes making up the Abteilung (division) of
\(S_\lambda\) (§ 1, Hauptsatz and equation (20)).  § 6 proves a sharpened
form of a theorem of Hilbert on prime ideals with prescribed \(l\)-th power
residue symbols.

The Göttingen scan read for this card holds the digitizing library's terms
sheet followed by the article's printed pages 191 through 228, ending with
"(Eingegangen am 5. 9. 1924.)"; the article pages are images with no text
layer.  The terms sheet prints, in part, "are protected by copyright.
Publication and/or broadcast in any form (including electronic) requires prior
written permission" and "Reproductions of material on the web site may not be
made for or donated to other repositories, nor may be further reproduced
without written permission from the Goettingen State- and University
Library."

Sources: [EuDML bibliographic record](https://eudml.org/doc/159125) and
the Göttingen digital library record
<http://resolver.sub.uni-goettingen.de/purl?PPN235181684_0095>.

Read status: claims checked for the definitions on pp. 191--194, the
Hauptsatz of § 1 (p. 195) with (20) (p. 198), the result (99) of § 5 with
(93) to (98) (pp. 223--225) and the Satz of § 6 with its proof
(pp. 225--228), read clause by clause on the page images; the proofs of
§§ 2--5 were read for structure only. Nothing here is independently
reviewed.

**Results.**

- [[tschebotareff_1926_density_primes_substitution_class/equation_99|Equation (99)]]
  (§ 5, p. 225): the primes belonging to the class of $S_\lambda$ have
  density $n_\lambda/n$.
- [[tschebotareff_1926_density_primes_substitution_class/satz_p225|Satz of § 6]]
  (p. 225): in a normal field containing the $l$-th roots of unity,
  integers independent modulo $l$-th powers take arbitrarily prescribed
  $l$-th power residue symbols at infinitely many prime ideals.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context: the density theorem behind the primitive-root and
Kummer-splitting statistics the library and the L528 front meet.
[[korec_znam_1987_note_3x1/_index|Korec–Znám (1987)]] needs an odd prime
$p$ with 2 a primitive root modulo $p^2$, and
[[openai_2026_primitive_roots_every_admissible_integer_base/_index|the primitive-roots preprint]]
counts primes with primitive root $a$ by discarding, among other steps,
those that split completely in the Kummer fields $\mathbf Q(\mu_q,a^{1/q})$.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|The L528 orbit-cardinality lead]]
prices complete splitting in $\mathbf Q(\zeta_S,3^{1/S})$, for prime $S$, as
a Chebotarev class of density $1/(S(S-1))$, and records that this density
over all primes mis-conditions by a factor $S$ among the prime divisors of
$3^\Delta-2^S$.
[[tschebotareff_1926_density_primes_substitution_class/equation_99|Equation (99)]]
supplies such class densities over all primes; for complete splitting the
class is the identity, which is its own Abteilung, so Frobenius's density
already covers that case.
[[mccorvie_2026_lean_formalization_masullo_music_primes/tendsto_split_prime_ideal_zeta_sum_div|A theorem of a community Lean formalization]]
states the density of complete splitting formally, as a Dirichlet density:
for the field $\mathbf Q(3^{1/S})$, whose normal closure is
$\mathbf Q(\zeta_S,3^{1/S})$, the primes that split completely have density
$1/[\mathbf Q(\zeta_S,3^{1/S}):\mathbf Q]$, which is $1/(S(S-1))$ for prime
$S$ by a degree count supplied separately; it is an outside Lean proof, not
built here, it gives no error term and nothing uniform in $S$, it says
nothing about the prime divisors of $3^\Delta-2^S$, and it supports no claim.
Tschebotareff's paper says nothing about the prime divisors
of a prescribed integer, nor about primes with a given primitive root,
which impose infinitely many Kummer conditions at once; that density
remains Hooley's theorem under the Riemann hypothesis for the Dedekind zeta
functions of the Kummer fields $\mathbf Q(\mu_n,a^{1/n})$ with $n$
squarefree, as the primitive-roots card records. The Riemann hypothesis
for Dirichlet $L$-functions, a theorem
([[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean development whose theorems the corpus takes on the public verification record]]),
does not supply that hypothesis: once $n$ has an odd prime factor $q$ and
$a$ is not a $q$-th power, the field is not abelian over $\mathbf Q$, and
its zeta function carries factors that are not Dirichlet $L$-functions.
No lead or claim consumes it, and no verdict changes.
