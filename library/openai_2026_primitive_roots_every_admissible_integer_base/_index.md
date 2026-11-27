---
name: openai_2026_primitive_roots_every_admissible_integer_base
title: "OpenAI (2026): Primitive roots for every admissible integer base"
desc: |
  Claims at least c_a x/(log x)^2 primes in every large open dyadic interval
  (x, 2x) with primitive root a, for every integer a other than -1 and the
  squares (Theorem 1.1; absolute, undisplayed constants for a = 2), from a
  common zero-free width 10^-6 for finite-order Hecke L-functions of
  cyclotomic fields containing the 12th roots of unity (Theorem 1.2). No
  Riemann hypothesis assumed; one input comes from a companion release
  preprint. Claims checked, proofs not verified; no density is claimed.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-11-25T16:02:27Z
---

# OpenAI (2026): Primitive roots for every admissible integer base

[[_index|..]]

[[openai_2026_primitive_roots_every_admissible_integer_base/openai_2026_primitive_roots_every_admissible_integer_base.pdf|openai_2026_primitive_roots_every_admissible_integer_base.pdf]]: ...

[[openai_2026_primitive_roots_every_admissible_integer_base/theorem_1_1|theorem_1_1]]: For every integer a other than -1 and the squares there are c_a > 0 and
x_a >= 2 such that, for every real x >= x_a, at least c_a x/(log x)^2
primes p in the open interval (x, 2x), p not dividing a, have a as a
primitive root; for a = 2 the paper states that the constants are
absolute but displays no value. No Riemann hypothesis is assumed; the
prime construction takes an input from a companion release preprint.
Claims checked; proof not verified; no density is claimed.

***

OpenAI, *Primitive roots for every admissible integer base*, OpenAI Math Release
preprint, October 4, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026`;
the held PDF, `primitive-roots-all-integer-bases.pdf` in the release, is
retained as
[openai_2026_primitive_roots_every_admissible_integer_base.pdf](openai_2026_primitive_roots_every_admissible_integer_base.pdf),
and the release's TeX bundle is not held. The
term was read in the release's root LICENSE file (Apache License 2.0) on
2026-10-06; the PDF prints no license notice; the PDF and the TeX bundle were
copied from the release at that revision.

```bibtex
@misc{OAI:Primitive-roots-for-every-admissible-integer-base-October-4-2026,
  author = {{OpenAI}},
  title = {{Primitive roots for every admissible integer base}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/primitive-roots-all-integer-bases.pdf}{OAI:Primitive-roots-for-every-admissible-integer-base-October-4-2026}},
  year = {2026}
}
```

The held copy has 92 pages and prints "October 4, 2026" under the title on
page 1. Result labels here follow the PDF, which numbers by section (Theorem
1.1, Theorem 1.2, Proposition 2.1, Proposition 2.2, Lemma 2.3, Lemma 2.4,
Remark 2.5, Lemma 9.1), and the converter's reading copy beside it prints the
same labels.

**Read status: claims checked** for Theorem 1.1, Theorem 1.2,
Proposition 2.1, Proposition 2.2, Lemma 2.3, Lemma 2.4, the base-2 remark
after the proof of Theorem 1.1, and Remark 2.5: their hypotheses and
statements were read clause by clause in the converter's reading copy and
checked against the page images of pages 1-8 of the held PDF. Read, not
verified: the proofs of Lemmas 2.3 and 2.4 and the proof of Theorem 1.1
(pages 6-7), and the statement of Lemma 9.1 (page 60) with the part of
its proof that transfers the zero-free region, (9.3) and (9.4), read in
the reading copy only. Not read beyond their headings and the sentences
naming the companion preprints: Sections 3-8 and Appendix A (pages 8-60 and
84-90). Sections 2 and 9-12 (pages 5-8 and 60-84) were read only for the
inputs they use, in the reading recorded on
[[openai_2026_uniform_exclusion_landau_siegel_zeros/_index|the Landau-Siegel card]].
No proof is verified here; Theorem 1.2, Proposition 2.1 and Proposition 2.2
are consumed as claimed, and so are the companion preprints' inputs.

## Contents

Objects (Section 1, pages 2 and 5). For an integer a and a prime p not
dividing a, ord_p(a) is the least positive k with a^k = 1 (mod p); a is a
primitive root modulo p when ord_p(a) = p - 1; and a is admissible when a is
neither -1 nor the square of an integer, the two conditions necessary for
primitive-root behavior at infinitely many primes. In the prime-counting
arguments log is the natural logarithm and L = log x.

Results.
[[openai_2026_primitive_roots_every_admissible_integer_base/theorem_1_1|Theorem 1.1]]
(page 2): for every admissible integer a there are constants c_a > 0 and
x_a >= 2 such that, for every real x >= x_a, the primes p with x < p < 2x,
p not dividing a and ord_p(a) = p - 1 number at least c_a x/(log x)^2. The
interval is open at both ends, the constants and the threshold may depend
on a and are not displayed, and the count sits one logarithm below the
x/log x scale of Artin's conjectured asymptotic: the paper claims
infinitude with this lower bound, not a density. For a = 2 it states
(page 8) that the constants are absolute, through the choice
(M, c, u) = (8, 4, 5) in Proposition 2.1: the primes are p = 5 (mod 8)
with p - 1 = 4rQ, and the class gives (2|p) = -1 directly; the base-2
clause of Proposition 2.2 (page 6) adds an absolute threshold for x. No
numerical value of c_2 or x_2 is given. Theorem 1.2 (page 3) is the
analytic input: for every cyclotomic number field F containing the 12th
roots of unity and every finite-order Hecke character eta of F, the
meromorphic continuation of L_F(s, eta) has no zeros in Re s > 1 - 10^-6;
the principal character is included with its pole at s = 1 permitted, and
the width is common to every such F and eta, with no conductor or height
cutoff.

Proof architecture (Section 2, pages 5-8; Sections 3-12, pages 8-84).
Proposition 2.1 (page 5): for a fixed positive multiple M of 8, c in {2, 4}
and an integer u with (u, M) = 1, c | u - 1 and ((u - 1)/c, M/c) = 1, every
sufficiently large x has >>_{M,c,u} x/L^2 primes p in (x, 2x) with
p = u (mod M) and p - 1 = crQ, where Q > x^{0.9} is prime and every prime
divisor of r lies in (exp(L^{0.1}), exp(L^{0.3})). Proposition 2.2
(page 6): for a fixed integer a with |a| > 1 and delta_0 = 10^-6, for all
sufficiently large x and all primes q sufficiently large in terms of a with
q <= exp(L^{0.3}), the primes p in (x, 2x] that split completely in
Q(mu_q, a^{1/q}) number <<_a x/(q(q - 1)L) + x^{1 - delta_0}, the implied
constant and the x threshold independent of q; for a = 2 every prime
q >= 5 is allowed, with absolute constants. Lemma 2.3 (page 6) is the
splitting test (for a nonzero integer a and primes p, q with p not dividing
aq, p splits completely iff p = 1 (mod q) and a^{(p - 1)/q} = 1 (mod p)),
and Lemma 2.4 (page 6) chooses, with M eight times the product of the odd
primes dividing a, a class u (mod M) meeting Proposition 2.1's conditions on
which every prime has (a|p) = -1. The
proof of Theorem 1.1 (page 7) takes Proposition 2.1's primes on
Lemma 2.4's class; Euler's criterion makes the index (p - 1)/ord_p(a) odd;
an index divisor equal to Q forces p to divide the product of |a^j - 1|
over j <= 2x^{0.1}, which loses O_a(x^{0.2}/L) primes; an index divisor
dividing r is a complete splitting in a Kummer field, and Proposition 2.2
summed over q loses o(x/L^2). Sections 3-8 argue Theorem 1.2 over a fixed
F through cubic theta coefficients under sextic Kummer twists: a
reflection step whose quadratic interaction is controlled by the quadratic
large sieve (Heath-Brown; Goldmakher and Louvel over number fields), a
Poisson probe whose principal frequency carries the reciprocal of the
target L-function, a conductor large sieve with zero detection, and a
Mellin continuation across Re s = 1. Section 9 transfers the region to the
Dedekind zeta function of Q(mu_q, a^{1/q}) through the cyclotomic field
Q(mu_{12q}) (Lemma 9.1, page 60) and derives Proposition 2.2 by a smooth
explicit formula. Sections 10-12 argue Proposition 2.1 by a marked Type II
estimate, a Brun-Hooley block sieve, Bombieri-Vinogradov distribution and
Buchstab's least-prime-factor identity.

What the proof rests on, and what the paper does not claim (pages 4-5 and
8; Sections 10-12). The marked Type II estimate behind Proposition 2.1 is
taken from a companion release preprint (*The Poisson-Dirichlet law for the
prime factors of p - 1* as the text names it, *The Poisson-Dirichlet law for
prime predecessors* in the bibliography, Theorem 3.1, with further results
of that preprint cited in Section 10); two more companion preprints supply
lemmas there (*Prime Predecessors with an Even Number of Prime Factors*,
Section 3;
*Weighted dilation graphs, smooth shifted primes and totient fibers*,
Lemmas 2.9 and 7.4, argued again in this paper); and Sections 3-8 construct
over each fixed F the coefficient reflection and additive probe that the
companion *Quasi-Riemann Hypothesis* preprint develops over Q(sqrt(-3))
(page 3).
"Unconditional" means that no Riemann hypothesis or other unproved hypothesis is
assumed, not that the argument stands apart from the rest of the release, every
part of which is unrefereed. The paper does not prove Artin's conjectured
asymptotic or any positive density of primes with a given primitive root; the
density of primes with primitive root 2 remains Hooley's theorem under the
Riemann hypothesis for the Kummer fields' Dedekind zeta functions. It says
nothing about which primes divide a prescribed integer, about the order of 2
modulo a composite modulus, or about two bases being primitive roots at the same
prime.

- [[openai_2026_primitive_roots_every_admissible_integer_base/theorem_1_1|Theorem 1.1: at least c_a x/(log x)^2 primes in (x, 2x) with primitive root a]].

Which part of the Hecke input is a theorem. The Riemann hypothesis for Dirichlet
L-functions, every modulus and every character, is a theorem
([[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean development whose theorems the corpus takes on the public verification record]]).
It gives Theorem 1.2, in the stronger half-plane Re s > 1/2, for the
finite-order Hecke characters eta of F whose field is abelian over Q, and
directly for no other: these are the characters eta = chi o N_{F/Q} with chi a
Dirichlet character, and for them L_F(s, eta) is, up to finitely many Euler
factors whose zeros lie on Re s = 0, the product of the L(s, chi psi) over the
Dirichlet characters psi of the cyclotomic field F. It does not give the
q - 1 nonprincipal Kummer characters that the proof of Theorem 1.1 uses. The proof of Lemma 9.1 (page 60; read
in the reading copy, not verified) places K_q = Q(mu_q, a^{1/q}) under K_q F_q
with F_q = Q(mu_{12q}) and factors the Dedekind zeta function of K_q F_q, in
(9.3), as the product of L_{F_q}(s, eta) over the q characters eta of
Gal(K_q F_q/F_q). Only the principal factor, the Dedekind zeta function of F_q, is a
product of Dirichlet L-functions, so it has no zeros in Re s > 1/2 for every q.
The other q - 1 factors belong to Kummer characters, whose field K_q F_q is not
abelian over Q, since it contains Q(a^{1/q}), which is not normal over Q once a
is not a q-th power and q is odd. For them Theorem 1.2 keeps the paper's
standing, and so do Proposition 2.2 and Theorem 1.1, which rest on it at every
large q. This deduction is the corpus's own and is not independently reviewed.
A reference Lean form of the hypothesis that would place the zeros of those
q - 1 factors with 0 < Re s < 1 on Re s = 1/2 is
[[mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|the definition DedekindZetaZerosOnLine of a community Lean formalization of Masullo's manuscript]],
a statement and not a proved result, taken at the fields K_q F_q, whose
Dedekind zeta function factors, by (9.3), into those L-functions and the
Dedekind zeta function of F_q, for which the theorem above already gives the
hypothesis. The same formalization's
[[mccorvie_2026_lean_formalization_masullo_music_primes/hecke_l_zeros_on_line|definition HeckeLZerosOnLine]]
states it for each factor, at the field F_q and the finite-order, hence
unitary, Hecke characters that class field theory attaches to the Kummer
characters eta. Both identifications are the corpus's reading, not
independently reviewed.

## Bears on

**Bears on.** The corpus consumes Theorem 1.1 at a = 2 in one place, the
GRH-ARTIN row of
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|the conditional-routes market under L315, whose Artin row assumed Hooley's Riemann hypothesis for the Kummer fields only to obtain a reservoir of primes with 2 a primitive root]];
its
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/bridge_obligations|bridge obligations]]
state the reservoir as a thin supply the preprint claims unconditionally
(claims checked, proof not verified) and keep Hooley's Kummer-field
hypothesis only for positive density; the market's row is killed for L568's every-rung target
by L73 (vi), since that target needs rungs with E odd and k even, none of
whose prime divisors has primitive root 2, so the three bridges THIN-ARTIN,
CRT-ORDER and DL-POSITION no longer serve it. The row's target,
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count/_index|L568's dlog-avoidance lead, which needs primes of large base-2 order dividing specific conductors 2^E - 3^k]],
is a prospective hook: a count of primes in dyadic intervals says nothing
about the prime divisors of a prescribed thin sequence. The corpus's own
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73, whose clause (vi) reads (2|p)^E = (3|p)^k for every prime p dividing 2^E - 3^k]]
narrows that bridge: on a rung with E odd and k even, 2 is a quadratic
residue modulo every prime divisor, so no divisor has primitive root 2.
Background only:
[[../wiki/research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/conductor_cyclotomic_barrenness/_index|the conductor barrenness lead, whose power-residue law says the same at the corner cell]],
[[../wiki/research/g1_tower/consecutive_germ_empty_l378/doors/v3_all_m_closure/_index|the v3 closure door's unpursued order-floor route]],
and
[[../wiki/research/wall/wallk/anchored_census_transport_l273/leads/hasse_even_order_density/_index|the Hasse even-order lead, whose unconditional density 17/24 already contains every prime with primitive root 2]].
No claim card consumes this paper, and no claim's standing changes.
