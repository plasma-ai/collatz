---
name: openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8
title: "OpenAI (2026): The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s)>7/8"
desc: |
  A 199-page unrefereed manuscript claiming that every finite-order Hecke
  L-function over Q(sqrt(-3)) and every Dirichlet L-function has no zero in
  Re s > 7/8, with a polylogarithmic least-nonresidue bound as consequence.
  The Riemann hypothesis for Dirichlet L-functions, a theorem, gives the
  Dirichlet claims and the Hecke claims for characters chi o N, with
  Re s > 1/2; the other Hecke claims stay the manuscript's. Context for L568's
  import-triviality frontier.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:57:54Z
updated: 2026-11-25T14:39:13Z
---

# OpenAI (2026): The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s)>7/8

[[_index|..]]

[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/corollary_1_2|corollary_1_2]]: The manuscript's stated arithmetic consequence of its Dirichlet half-plane:
n(p) <= C (log p)^A for every odd prime p, hence Vinogradov's conjecture,
and deterministic polynomial-time square roots over F_p. Claims checked
only. It holds with A = 2, C = 2, from the Riemann hypothesis for
Dirichlet L-functions, a theorem.

[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8.pdf|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8.pdf]]: ...

[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|theorem_1_1]]: The manuscript's main claim: a zero-free half-plane Re s > 7/8, uniform in
character, conductor and height, for finite-order Hecke L-functions over
Q(sqrt(-3)) and for all Dirichlet L-functions. Claims checked only. The
Dirichlet part and the Hecke characters chi o N hold at Re s > 1/2 by
the Riemann hypothesis for Dirichlet L-functions, a theorem.

[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_3_1|theorem_3_1]]: Part I's claim: no finite-order Hecke L-function over Q(sqrt(-3)) and no
Dirichlet L-function has a zero in Re s > 11/12, the starting hypothesis
of Part II. Claims checked only. Its Dirichlet part holds at
Re s > 1/2 by the Riemann hypothesis for Dirichlet L-functions.

***

OpenAI, *The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s)>7/8*, OpenAI
Math Release preprint, September 30, 2026. Released under the Apache License 2.0
at <https://github.com/openai/math> (revision adc7f1241), folder
`preprints/The-Quasi-Riemann-Hypothesis-September-30-2026`; the held PDF,
`paper.pdf` in the release, is retained as
[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8.pdf](openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8.pdf),
and the release's TeX bundle in that folder is the TeX source cited on this
card. The license term was read in the release's root `LICENSE` file at that
revision on 2026-10-13.

```bibtex
@misc{OAI:The-Quasi-Riemann-Hypothesis-September-30-2026,
  author = {{OpenAI}},
  title = {{The Quasi-Riemann Hypothesis:
            A Zero-Free Half-Plane $\mathrm{Re}(s)>7/8$}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/paper.pdf}{OAI:The-Quasi-Riemann-Hypothesis-September-30-2026}},
  year = {2026}
}
```

The held PDF has 199 pages with a text layer; its title page is dated 30
September 2026 and its metadata records a creation date of 5 October 2026.
The TeX source (`paper.tex`, 16,677 lines, one file) is the text read here.

**Attestation.** The release README states that the manuscripts were
"produced by an internal OpenAI model", that the collection "includes results
at different stages of verification", that "Not all have accompanying Lean
formalizations" and that "Some of the unformalized results could have issues".
Its account of the method says the results were obtained by one fixed
procedure, then adds: "Exceptions to this fixed procedure include work on a
zero-free region for the Riemann zeta function", which describes this
family's subject; the README does not say which manuscripts the exception
covers or what it consisted of. The manuscript's own
README carries only the title, author, date and citation block and adds no
sentence about authorship or assistance (the October 5 companion's README does).
The title page names OpenAI as the sole author. These are the source's own
statements, recorded as attestations and not as this corpus's review. No
refereed publication, arXiv version or independent review of the manuscript is
recorded here, and nothing on this card is independently
reviewed.

**Formalization.** The release's catalog `lean/formalization.yaml` lists,
under its `status.main_results`, three comparator entries for this family's
half-plane: `OAI.riemannZeta_ne_zero_of_seven_eighths_lt_re` and
`OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re` in
`OAI/NumberTheory/DirichletL/Nonvanishing.lean`, and
`OAI.SevenEighths.HeckeFamily.LFunction_ne_zero_of_seven_eighths_lt_re` in
`OAI/NumberTheory/DirichletL/Hecke/Nonvanishing.lean`, with the comparator
statement files `ComparatorChallenges/QuasiRiemannHypothesis.lean`,
`DirichletSevenEighths.lean` and `HeckeSevenEighths.lean`. The release's page
`lean/docs/003.md` says the formalization gives the boundary $7/8$ for the
Riemann zeta function and for every Dirichlet $L$-function uniformly over all
moduli and characters, and for finite-order Hecke $L$-functions over
$\mathbb Q(\sqrt{-3})$, with the principal poles at $s=1$ excluded from the
statements, and that "The paper's later applications are not included" (so
Corollary 1.2 is outside it); the same page lists the companion's Siegel-zero
gap (`SiegelZeros.lean`). The zeta comparator statement reads, in words, that
$\zeta(s)\ne0$ whenever $\operatorname{Re}s>7/8$; the Dirichlet one adds the
hypothesis that not both $\chi=1$ and $s=1$. The `review` field of the release's
catalog reads `status: unchecked`. All of this is read statically from the
release's catalog; not built, replayed or audited for fidelity in this
repository.

**Companions.** The release groups this manuscript with *The Quasi-Riemann
Hypothesis* (October 5, 2026; its README adds "This paper was written with
human assistance"), filed at
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/_index|the 11/12 card]],
which the release describes as a different proof of the zero-free half-plane
$\operatorname{Re}s>11/12$, the boundary this manuscript reaches in its Part I
(Theorem 3.1) before sharpening to $7/8$; and with *Uniform exclusion of
Landau--Siegel zeros* (October 1, 2026), filed at
[[openai_2026_uniform_exclusion_landau_siegel_zeros/_index|the Siegel-zero card]],
whose result, as the release's Lean page states it, is a gap
$1-\beta\ge c/\log q$ for every real zero $0<\beta<1$ of every primitive
nonprincipal real Dirichlet character of conductor $q\ge3$; Theorem
1.1 here, if correct, would exclude every real zero in $(7/8,1)$ outright,
which contains that gap for all large conductors. The Riemann hypothesis for
Dirichlet $L$-functions, a theorem, excludes every real zero in $(1/2,1)$
and so settles both claims. The companions' arguments were not read for this
card.

Read status: claims checked for Theorem 1.1, Corollary 1.2 and Theorem 3.1,
together with the statements of Proposition 2.1 (the continuation criterion)
and Proposition 11.3 (the transfer from Hecke to Dirichlet $L$-functions),
read clause by clause in the release's TeX source (`paper.tex`, labels
`thm:main` at lines 106--110, `cor:nonresidues-square-roots` at lines
325--337, `thm:eleven-twelfths` at lines 532--537, `lem:continuation-criterion`
at lines 400--432 and `prop:hecke-dirichlet-transfer` at lines 6705--6713);
the proofs were read for their structure only and no step was checked;
nothing here is independently reviewed.

**What the Riemann hypothesis for Dirichlet $L$-functions settles.** That
hypothesis is a theorem:
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the 2026 Lean proof]]
proves that $L(s,\chi)\ne0$ for $\operatorname{Re}s>1/2$, for every modulus
and every Dirichlet character, the trivial character at $s=1$ excepted, and
the Riemann hypothesis for $\zeta$. It settles part of this manuscript with a
better boundary and leaves the rest as the manuscript's own claim:

- The Dirichlet and zeta claims of Theorem 1.1 and Theorem 3.1 hold with
  $\operatorname{Re}s>1/2$ in place of $7/8$ and $11/12$.
- The Hecke claims hold, with the same boundary $1/2$, for the characters
  $\chi\circ N$ of $F$ obtained from Dirichlet characters through the norm,
  by the factorization that Proposition 11.3 uses.
- Corollary 1.2 holds with $A=2$: every odd prime $p$ has
  $n(p)\le2(\log p)^2$, and square roots modulo $p$ are found in
  deterministic polynomial time by the manuscript's own algorithm.
- Not covered are the Hecke characters of $F$ not of the form $\chi\circ N$.
  Their $L$-functions are those of irreducible two-dimensional
  representations and are not products of Dirichlet $L$-functions. For them
  the half-plane $\operatorname{Re}s>7/8$ remains the manuscript's unreviewed
  claim; through a cubic character it would reach the two-dimensional factor
  of the Dedekind zeta function of $\mathbb Q(\zeta_3,2^{1/3})$, and only by a
  half-plane, which is not the Riemann hypothesis for that Kummer field.

The
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|Theorem 1.1 page]]
and the
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/corollary_1_2|Corollary 1.2 page]]
give each step; the deductions are made here and are not independently
reviewed.

## Contents

The numbering below is the PDF's (theorems are numbered within sections), and
the converter's reading copy beside the PDF numbers them the same way.

- Section 1, Introduction (pp. 4--8). Sets $F=\mathbb Q(\sqrt{-3})$, defines
  a finite-order Hecke character modulo an ideal $\mathfrak f$ as a ray class
  character extended by zero off the coprime ideals (cited to Milne's class
  field theory notes), its $L$-function $L_F(s,\eta)$, and $L(s,\chi)$ for a
  Dirichlet character, with $\zeta$ the case of the character modulo $1$.
  Names the problem: one $\sigma_0<1$, independent of character, conductor
  and height, beyond which none of these functions vanishes; calls the
  $\zeta$ case the quasi-Riemann hypothesis (cited to Billington, Cheng,
  Schettler and Suriajaya, Section 1) and the uniform Dirichlet form to
  Friedlander and Goldston (p. 288). Reviews Dirichlet, Riemann, Hadamard, de
  la Vallée Poussin and Hecke, then says why classical zero-free regions
  (Thorner--Zaman, Theorem 3.1) and zero-density estimates (Guth--Maynard,
  Theorem 1.2) do not give a fixed half-plane. States
  [[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|Theorem 1.1]]
  (p. 4) and remarks that it does not touch the Riemann hypothesis. Lists
  the inputs: Kubota's and Patterson's cubic theta setting; the unconditional
  explicit cusp expansions of Dunn and Radziwiłł (their Section 5 and
  Appendix A; their GRH-conditional asymptotic is not used); the quadratic
  large sieve of Goldmakher and Louvel, the higher-order recursion of Blomer,
  Goldmakher and Louvel, Heath-Brown's cubic large sieve (Theorem 2 of the
  Kummer paper), the Hecke functional equation in Gao--Zhao's form and prime
  counting in a fixed ray class (Thorner--Zaman, Theorem 1.1). A release
  manuscript on the first moment of cubic Gauss sums (OpenAI (2026), *An
  unconditional first moment for cubic Gauss sums*) is cited and declared not
  used. The proof overview (pp. 5--7) describes two stages that compare a
  reflected and a Poisson representation of one completed cubic-theta sum and
  feed a common continuation criterion with the affine powers
  $C_{\mathrm I}(s)=s-2/3$ and $C_{\mathrm{II}}(s)=s-11/16$. The closing
  subsection states
  [[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/corollary_1_2|Corollary 1.2]]
  (p. 7) on the least quadratic nonresidue and deterministic square roots,
  with its two-paragraph proof (pp. 7--8).
- Section 2, continuation criterion (pp. 8--9). Defines $\beta_*$ as $1/2$
  or, if larger, the supremum of the real parts of zeros in
  $1/2\le\operatorname{Re}s\le1$ of all primitive finite-order Hecke
  $L$-functions over $F$, poles excluded, and the Euler-factor deletion
  $L_F^{\mathcal S}$. Proposition 2.1
  (p. 8): fix $\sigma_0\in(1/2,1)$ with $\beta_*>\sigma_0$ and $C(s)=s+c$;
  if, with margins $0<\omega<\beta_*-\sigma_0$ and $\sigma>0$ chosen
  independently of the character, every primitive target $\eta$ has a finite
  set $\mathcal S$, a holomorphic $H_\eta$ within $1/2$ of $1$ on
  $\operatorname{Re}s>\sigma_0$, and a function $J_\eta(Z)$ with
  $|J_\eta(Z)|\ll_\eta Z^{C(\sigma_0)+\omega}$ and
  $|J_\eta(Z)-f_\eta(Z)|\ll_\eta Z^{C(\beta_*)-\sigma}$, where $f_\eta$ is a
  Mellin integral of
  $Z^{C(s)}e^{(s-5/6)^2}H_\eta(s)/L_F^{\mathcal S}(s,\eta)$ on
  $\operatorname{Re}s=2$, then a contradiction follows. The proof is a Mellin
  inversion giving a holomorphic continuation of $1/L_F^{\mathcal S}$ past a
  zero.
- Part I, Sections 3--11 (pp. 10--85), the $11/12$ boundary. Section 3 states
  [[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_3_1|Theorem 3.1]]
  (p. 10). Section 4 (pp. 10--23) fixes the arithmetic of
  $\mathcal O=\mathbb Z[\omega]$ (primary generators, a fixed finite prime set
  $S$ containing the primes above $6$), the cubic and sextic residue symbols
  with their zero values on nonunits, Gauss-sum and reciprocity identities
  (Lemmas 4.2--4.4), a calculus of smooth norm profiles and kernel seminorms
  (Lemmas 4.5--4.7), growth of Hecke $L$-functions in strips (Lemma 4.8),
  logarithmic control on a zero-free disk (Lemma 4.9) and deleted Euler
  factors (Lemma 4.10). Section 5 (pp. 24--44) argues the completed cubic
  reflection, Proposition 5.1, from the Dunn--Radziwiłł cusp expansions, and
  the unmarked reflected energy bounds (Lemmas 5.7--5.8) through the
  Goldmakher--Louvel quadratic large sieve. Section 6 (pp. 45--49) defines
  the base probe $I_\eta(X,Y,Z)$, an average of smoothed cubic-theta
  coefficients at completed indices $cn^3$ against sextic characters and the
  target, argues a planar additive large sieve over the Eisenstein lattice
  (Lemma 6.1) and the balanced low estimate, Proposition 6.3:
  $|I_\eta(Z^{1/2},Z^{1/2},Z)|\ll Z^{1/4+\epsilon}$. Section 7 (pp. 50--54)
  gives the exact Poisson representation of the probe, whose nonzero
  frequencies are $ua^6$ with $u$ sixth-power-free, and the local Euler
  identity (Lemma 7.1) expressing each row through quotients of Hecke
  $L$-functions; the row $u=1$ carries $1/L_F^S(s,\eta)$. Section 8
  (pp. 55--60), assuming $\beta_*>51/100$, assigns each nonprincipal row a
  buffered zero-free rectangle and, when its bin lies above the floor
  $51/100$, produces two large Dirichlet polynomials (an inverse one with
  ideal Möbius coefficients and a plain one) for a common row character
  (Proposition 8.3). Section 9 (pp. 61--69) argues the sextic large sieve in
  the primary convention (Lemma 9.1, with the bound
  $(KD)^\epsilon\{K+D+(KD)^{2/3}\}$, following the Blomer--Goldmakher--Louvel
  recursion) and the row envelope, Proposition 9.2, with exponent
  $R(\delta)=\min\{1,\max(1-\delta/2,4/3-\delta)\}$. Section 10
  (pp. 70--81) isolates the principal row, fixes the normalizer $H_\eta$ and
  the scalar $c_S$, moves contours, applies the row envelope and bounds small
  and large row norms. Section 11 (pp. 82--85) tabulates the margins (the
  smallest, $1/1200$, from the principal remainder), argues the late choice
  of height (Lemma 11.1) and the balanced high estimate, Proposition 11.2,
  with saving $1/4800$; Proposition 11.3 (p. 84) transfers a strict
  half-plane for primitive Hecke characters over $F$ to all finite-order
  Hecke and all Dirichlet $L$-functions by the factorization of
  $L_F(s,\chi\circ N)$, after deleting the primes above $3q$, as
  $L(s,\chi)L(s,\chi\chi_{-3})$, and by $L(1,\chi_{-3})=\pi/(3\sqrt3)$.
  The proof of Theorem 3.1 (p. 85) applies Proposition 2.1 with
  $\sigma_0=11/12$, $\omega=\Delta_1/2$ and $\sigma=1/4800$.
- Part II, Sections 12--20 (pp. 85--197), the $7/8$ boundary. Section 12
  (pp. 85--86) starts from $\beta_*\le11/12$, supposes $\beta_*>7/8$ with
  $\Delta=\beta_*-7/8\le1/24$, sets $C_{\mathrm{II}}(s)=s-11/16$ and the
  asymmetric geometry $X=Z^{17/48}$, $Y=Z^{23/48}$ with prime slots of total
  length $1/6$, and defines the compensated probe: for each tuple of slot
  primes, an inclusion--exclusion over marked and rescaled terms designed to
  cancel a scalar prime contribution on the Poisson side. Section 13
  (pp. 87--90) adds coefficient conventions, a fixed-ray prime normalizer
  (Chebotarev in a fixed extension, Thorner--Zaman) and finite Fourier
  correlations. Section 14 (pp. 91--100) extends the reflection to
  whole-index marks (Corollary 14.1) and argues the reflected energy bound
  (Lemma 14.3) through a quadratic--cubic norm estimate. Section 15
  (pp. 101--107) argues the additive Gram bound (Proposition 15.2) and the
  compensated low estimate, Proposition 15.3:
  $|I_{\eta,\mathrm{modified}}(Z)|\ll Z^{3/16+\epsilon}$. Section 16
  (pp. 108--113) argues the local compensation identity and a bound on its
  errors (Proposition 16.1). Section 17 (pp. 114--151) argues the marked
  inverse moment, Lemma 17.1, a second-moment bound for an inverse polynomial
  times disjoint prime-slot sums, by an induction using two masked Poisson
  transformations with reflected energy as terminal bound. Section 18
  (pp. 152--179) argues the fourth-moment bound with short prime factors,
  Lemma 18.1, for products of two plain polynomials, by an induction over
  row ranges with ordinary Hecke reflection and separate treatment of rows
  whose inducing character lies in the fixed finite group $\Theta$.
  Section 19 (pp. 180--185) combines both moments with prime amplitudes into
  the refined row counts, Proposition 19.2. Section 20 (pp. 186--197) fixes
  the principal normalizer, argues the compensated high exponent for one
  bin (Lemma 20.1), the endpoint inequality (Lemma 20.2), and the order of
  choices, Proposition 20.3 (p. 194): margins $\omega=\Delta/2$ and
  $\sigma=m/2$ fixed before the target, then target-dependent heights and
  thresholds. The last paragraph (p. 197) applies Proposition 2.1 at $7/8$
  and Proposition 11.3 to conclude Theorem 1.1.
- References (pp. 198--199), 28 items, most with DOIs or arXiv numbers.

The manuscript flags nothing as numerical, computer-assisted or conditional:
all exponent choices are explicit rationals written into the text, and the
cited inputs are presented as unconditional. The release folder for this
manuscript holds only the PDF, the TeX build directory and the README; there
is no `verification/` folder.

## Bears on

**Bears on.** Context for
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]],
not a consumed result. Row 7 of that lead's table cites this manuscript by name
for its Dirichlet half-plane and for Corollary 1.2, the least quadratic
nonresidue modulo a prime with the unoptimized $A=32$. Both follow, in
stronger form, from the Riemann hypothesis for Dirichlet $L$-functions, a
theorem, so nothing the lead takes from the manuscript depends on it; its
Hecke claims for characters not of the form $\chi\circ N$, the only part
that stays its own, are not used there. The lead keeps the deep regime beyond
every analytic row: its row 3 puts the existence onset and fill-in ceiling it
draws from that theorem above the deep cut at every recorded rung, and by the
lead's own orthogonality barrier no coset count
that bounds its character terms one at a time reaches the deep regime, so no
verdict changes. The held
[[openai_2026_primitive_roots_every_admissible_integer_base/_index|primitive-roots preprint]],
which
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|the conditional-routes market under L315]]
consumes at $a=2$, cites this manuscript as its reference [23] and follows the
reflection and additive-probe method of Part I (Sections 5–7), rebuilt over
each fixed cyclotomic field containing the 12th roots of unity; it names the
manuscript's zero-free theorem but does not use it. The claims are unverified
here, and no claim or lead consumes the manuscript.
