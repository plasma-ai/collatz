---
name: openai_2026_uniform_exclusion_landau_siegel_zeros
title: "OpenAI (2026): Uniform exclusion of Landau–Siegel zeros"
desc: |
  Claims an absolute constant c>0 with (1-beta) log q >= c for every real zero
  beta of every primitive nonprincipal real Dirichlet L-function of conductor
  q>=3, by comparing Hadamard and prime-divisibility bounds for an interpolation
  determinant. Unrefereed, and superseded: the Riemann hypothesis for Dirichlet
  L-functions, a theorem, gives the bound with c = (log 3)/2. A weak link to
  the Siegel-Walfisz inputs of the held primitive-roots preprint behind L315's
  conditional-routes market.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:57:54Z
updated: 2026-11-27T03:02:09Z
---

# OpenAI (2026): Uniform exclusion of Landau–Siegel zeros

[[_index|..]]

[[openai_2026_uniform_exclusion_landau_siegel_zeros/openai_2026_uniform_exclusion_landau_siegel_zeros.pdf|openai_2026_uniform_exclusion_landau_siegel_zeros.pdf]]: ...

[[openai_2026_uniform_exclusion_landau_siegel_zeros/theorem_1|theorem_1]]: An absolute constant c>0 such that every real zero beta of every primitive
nonprincipal real Dirichlet L-function of conductor q>=3 has (1-beta) log q
at least c, by an interpolation-determinant comparison; claims checked only.
It holds with c = (log 3)/2 by the Riemann hypothesis for Dirichlet
L-functions, a theorem.

***

OpenAI, *Uniform exclusion of Landau–Siegel zeros*, OpenAI Math Release
preprint, October 1, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026`; the held
PDF, `paper.pdf` in the release, is retained as
[openai_2026_uniform_exclusion_landau_siegel_zeros.pdf](openai_2026_uniform_exclusion_landau_siegel_zeros.pdf),
and the release's TeX bundle sits in the same release folder. The license term
was read in the release's root `LICENSE` file at that revision on 2026-10-13.

```bibtex
@misc{OAI:Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026,
  author = {{OpenAI}},
  title = {{Uniform exclusion of Landau--Siegel zeros}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/paper.pdf}{OAI:Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026}},
  year = {2026}
}
```

Attestation as the release states it. The release README says the collection
holds manuscripts "produced by an internal OpenAI model", that it "includes
results at different stages of verification", that not all of them have Lean
formalizations, and that "Some of the unformalized results could have
issues". Its account of how the results were produced names "work on a
zero-free region for the Riemann zeta function" as an exception to its fixed
procedure; whether that sentence covers this manuscript is not stated. The
manuscript's own README carries the title, the author line "OpenAI", the date
1 October 2026 and the citation block, and adds no further statement. The TeX
source names no author beyond OpenAI, no affiliation, no arXiv identifier and
no journal. These are the source's own statements, recorded as attestations
and not as this corpus's review. No refereed publication, arXiv version or
independent review of the manuscript is recorded here, and
nothing on this card is independently reviewed.

Formalization, read statically. The release's `lean/formalization.yaml` lists
this manuscript among its sources and, among its main results, the comparator
configuration `ComparatorChallenges/SiegelZeros.json`, whose declaration
`OAI.SiegelZeros.WeightedTorusJets.exists_absolute_real_zero_gap` lives in
`OAI/NumberTheory/SiegelZeros/Conclusions/Theorem.lean`; the yaml ties neither
entry to the other. The release's own Lean page places the comparator
with this manuscript and describes the formalized result as
the same bound as Theorem 1, for both parities of the character, with no
explicit constant and no statement about real zeros elsewhere in $(0,1)$;
the same page lists the $7/8$ half-plane results of the companion
manuscript. The comparator statement file it names,
`lean/ComparatorChallenges/SiegelZeros.lean`, read at revision `adc7f124`,
states two challenge theorems with `sorry` placeholders, quantified over
`DirichletCharacter ℂ q` with `χ.IsPrimitive`, `χ ≠ 1`, every value of zero
imaginary part, and, for real $\beta$ with $0<\beta<1$,
`χ.LFunction (β : ℂ) = 0` (the first theorem's form; the second writes
`DirichletCharacter.LFunction χ (β : ℂ) = 0`), concluding
`c ≤ (1 - β) * Real.log (q : ℝ)`; its configuration permits the axioms `propext`,
`Classical.choice` and `Quot.sound`. All of this is read statically from the
release's catalog; not built, replayed or audited for fidelity in this
repository. The release presents this comparator statement as its
formalization of Theorem 1; no fidelity is asserted here.

Companions. The release groups this manuscript under the title "The
quasi-Riemann hypothesis", with
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s)>7/8]]
(30 September 2026), the family's principal manuscript, and
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/_index|The Quasi-Riemann Hypothesis]]
(5 October 2026), which the release describes as a different proof of the
half-plane $\operatorname{Re}s>11/12$. This manuscript cites neither and its
argument uses no zero-free half-plane; the grouping is the release's.

Read status: claims checked for Theorem 1, Lemma 2, Lemma 3, Corollary 4,
Lemma 6 and Lemma 7, read clause by clause in the TeX source
(the release's `paper.tex`, labels
`thm:main`, `lem:primebias`, `lem:interpolation`, `cor:rectangle`,
`lem:exponents` and `lem:divisibility`, with the displays `eq:upper`,
`eq:lower` and `eq:master` of Sections 5 and 6); the proofs were read for their
structure only and no step was checked; nothing here is independently reviewed.

**Superseded by the Riemann hypothesis for Dirichlet $L$-functions.** That
hypothesis is a theorem:
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the 2026 Lean proof]]
proves that every zero of every Dirichlet $L$-function with
$0<\operatorname{Re}s<1$ has real part $1/2$. A real zero $\beta\in(0,1)$ of
a primitive nonprincipal real character of conductor $q\ge3$ is therefore
$\beta=1/2$, and $(1-\beta)\log q=(\log q)/2\ge(\log3)/2=0.5493\ldots$
(computed here). So
[[openai_2026_uniform_exclusion_landau_siegel_zeros/theorem_1|Theorem 1]]
holds with the explicit constant $c=(\log3)/2$, without the manuscript; the
theorem says nothing about whether $L(1/2,\chi)$ can vanish. This
deduction is made here and is not independently reviewed. Nothing of the
manuscript is left that the theorem does not give: its one result concerns
Dirichlet $L$-functions only.

## Contents

The manuscript has one theorem, numbered with its lemmas in a single
sequence: Theorem 1, Lemma 2, Lemma 3, Corollary 4, Remark 5, Lemma 6 and
Lemma 7. Nine PDF pages; the manuscript presents its whole argument in the
text, defers to no companion, and rests on the classical inputs named below.
Nothing is flagged as numerical, computer-assisted or conditional; the
constant $c$ is not explicit, since the argument is a contradiction along a
sequence of conductors. Siegel's theorem is cited for context and not used in
the proof. The release folder holds the PDF, the TeX build and the README,
and no verification folder.

- Abstract and Section 1, Introduction (TeX `sec:intro`, PDF pp. 1--2):
  defines $L(s,\chi)$ for a primitive character of conductor $q$, recalls the
  classical zero-free region
  $\operatorname{Re}s\ge1-c_1/\log(q(|\operatorname{Im}s|+2))$ with its one
  possible real exception (Davenport, Section 14), and states
  [[openai_2026_uniform_exclusion_landau_siegel_zeros/theorem_1|Theorem 1]]:
  "There is an absolute constant $c>0$ such that every real zero
  $\beta\in(0,1)$ of every primitive nonprincipal real Dirichlet
  $L$-function of conductor $q\ge3$ satisfies $(1-\beta)\log q\ge c$"
  (abstract, p. 1). Context cited: Siegel's ineffective
  $L(1,\chi)\gg_\varepsilon q^{-\varepsilon}$, Page's theorem (for each
  $Q\ge3$, no more than one primitive real character with conductor up to
  $Q$ can have a real zero above $1-c_2/\log Q$, a window depending on $Q$
  and not on each conductor),
  the Deuring--Heilbronn phenomenon (Linnik, Heath-Brown, and the explicit
  form of Benli, Goel, Twiss and Zaman) and Friedlander--Iwaniec's discussion
  of the logarithmic zero-gap conjecture. Two subsections outline the route:
  a real zero close to $1$ forces primes with $\chi(p)=1$ to be rare, so the
  primes with $\chi(p)=-1$ carry most of the logarithmic mass; an
  interpolation determinant over the biquadratic field
  $\mathbb Q(\sqrt d,\sqrt2)$ is bounded above by Hadamard's inequality and
  below by divisibility at those primes, and the gap between the divisibility
  scale $\log U$ and the size scale $\log N=\tfrac34\log U$ gives the
  contradiction. The algebraic context cited is Philippon's multiplicity
  estimates, Fischler's interpolation on algebraic groups, Laurent's
  interpolation determinants and Bost's algebraicity criteria; the manuscript
  says every algebraic estimate it uses is proved in the paper.
- Section 2, the prime bias forced by a real zero (`sec:analytic`,
  pp. 2--3): with $\ell=\log q$ and $\delta=(1-\beta)\ell$, Lemma 2
  (`lem:primebias`) states for $X\ge3$ that
  $\sum_{p\le X,\ \chi(p)=1}(\log p)/p\ll\ell+\delta(\log X)^2/\ell$, and
  consequently, for each integer $H\ge2$, that
  $\sum_{H<p\le X,\ p\nmid2q,\ \chi(p)=-1}(\log p)/p$ is at least
  $\log X-C\ell-C\delta(\log X)^2/\ell-C_H$, with $C$ absolute and $C_H$
  depending only on $H$. The proof puts the Hadamard product and functional
  equation of the completed $L$-function into the logarithmic-derivative
  identity (Davenport, Sections 12 and 14), keeps only the zero $\beta$,
  takes $s=1+1/\log X$, and finishes with $-\zeta'/\zeta(s)=1/(s-1)+O(1)$,
  Mertens' estimate and $\sum_{p\mid q}(\log p)/p\le\log q$.
- Section 3, interpolation on a projected integer box (`sec:interpolation`,
  pp. 3--5): Lemma 3 (`lem:interpolation`), purely algebraic: for a
  surjective linear map $A:\mathbb C^4\to\mathbb C^3$ whose kernel is spanned
  by a vector with $\mathbb Q$-linearly independent coordinates, an integer
  $N\ge1$, and integer separate-degree bounds $t_1,t_2,t_3$ with
  $t_j\ge3(N-1)$ and $\prod_j(t_j-3(N-1)+1)>(4N-3)^4$, evaluation at the
  points $An$ for $n\in E_N=\{0,\ldots,N-1\}^4$ maps the polynomials of
  separate degrees at most $t_j$ onto $\mathbb C^{E_N}$. The proof uses a
  dimension count giving a polynomial vanishing at the lattice points of
  $4P$, where $P$ is the convex hull of the support of a hypothetical linear
  relation, a nearest-lattice-point argument selecting a supporting face of
  $P$ (Figure 1), and Lagrange interpolation on that face. Corollary 4
  (`cor:rectangle`): for integers $1\le H\le N$, with $U=N^{4/3}$,
  $T_1=32H^{2/3}U$ and $T_2=T_3=32H^{-1/3}U$, the rows
  $((An)_1^{\alpha_1}(An)_2^{\alpha_2}(An)_3^{\alpha_3})_{n\in E_N}$ with
  $\alpha_j\le T_j$ span $\mathbb C^{E_N}$, the constant $32$ independent of
  $A$ and $H$. Remark 5 reads the corollary as a rectangular multiplicity
  estimate on $(\mathbb C^\times)^4$.
- Section 4, a weighted determinant of conjugates (`sec:determinant`,
  pp. 5--6): the character corresponds to a fundamental discriminant $D$
  with $|D|=q$ and $\mathbb Q(\sqrt D)=\mathbb Q(\sqrt d)$, $d$ squarefree,
  $|d|\le q$, $\chi(p)=(d/p)$ for odd $p\nmid q$ (Davenport). Excluding
  $d=2$, the field $K=\mathbb Q(a,b)$ with $a=\sqrt d$ and $b=\sqrt2$ has
  degree four, Galois group generated by $\sigma$ ($a\mapsto-a$) and $\tau$
  ($b\mapsto-b$), and order $\mathcal R=\mathbb Z[a,b]$. For
  $\theta_n=n_1+n_2a+n_3b+n_4ab$ the $3\times4$ matrix $A$ sending $n$ to
  $(\theta_n,\sigma(\theta_n),\sigma\tau(\theta_n))$ has kernel spanned by
  $(ab,b,-a,-1)$, so Corollary 4 applies. The rows $R_\alpha$ (`eq:rows`)
  are ordered by the weight $\alpha_1+H\alpha_2+H\alpha_3$ and retained
  greedily when they enlarge the $K$-span; $M=N^4=U^3$ rows are retained,
  each of weight at most $96H^{2/3}U$, giving a nonzero determinant
  $\Delta\in\mathcal R$ and the exponent sums $S_1=\sum\alpha_1$ and
  $S_2=\sum(\alpha_2+\alpha_3)$ over retained indices (`eq:det`). Lemma 6
  (`lem:exponents`): for fixed $H\ge1$ and $N$ large in terms of $H$,
  $S_1\ge c_0MH^{2/3}U$ and $S_2\le C_0MH^{-1/3}U$ for absolute
  $c_0,C_0>0$, so $S_2/S_1\le(C_0/c_0)/H$; its proof takes
  $c_0=(4\cdot97^2)^{-1}$ and $C_0=192$.
- Section 5, two bounds for the determinant (`sec:comparison`, pp. 6--8):
  the norm $\mathrm N(\Delta)=\Delta\,\sigma(\Delta)\tau(\Delta)\sigma\tau(\Delta)$
  is a nonzero integer. The Archimedean bound: $|\nu(\theta_n)|\le8N\sqrt q$
  at every embedding $\nu$, and Hadamard's inequality gives
  $\tfrac14\log|\mathrm N(\Delta)|\le\tfrac M2\log M+(S_1+S_2)(\log N+\tfrac12\ell+\log8)$
  (`eq:upper`). The prime divisibility: a prime is admissible when $p>H$,
  $p\nmid2q$ and $\chi(p)=-1$; Euler's criterion gives the Frobenius relation
  $\theta^p\equiv g_p(\theta)\pmod{p\mathcal R}$ with $g_p=\sigma$ or
  $\sigma\tau$ according to $(2/p)$ (`eq:frobenius`); Lemma 7
  (`lem:divisibility`) states $\Delta\in p^{E_p}\mathcal R$ with
  $E_p=\sum_\alpha\lfloor\alpha_1/p\rfloor$, argued by replacing
  $\theta_n^{\alpha_1}$ with $\theta_n^r(\theta_n^p-g_p(\theta_n))^k$, a row
  change by a unitriangular matrix over $K$ because every correction row has
  smaller weight. Summing over admissible $p\le U$, with Chebyshev's bound
  and Lemma 2, gives
  $\tfrac14\log|\mathrm N(\Delta)|\ge S_1(\log U-C\ell-C\delta(\log U)^2/\ell-C_H)-CMU$
  (`eq:lower`).
- Section 6, completion of the proof (`sec:conclusion`, p. 8): argues by
  contradiction from real zeros of primitive nonprincipal real characters
  taken along a sequence with $q\to\infty$ and $\delta\to0$ (finitely many
  characters of bounded conductor and $L(1,\chi)\ne0$ justify
  $q\to\infty$, which also removes $d=2$), divides the two bounds by
  $S_1\log U$ to reach the master inequality (`eq:master`), fixes $H$ with
  $(C_0/c_0)/H\le1/12$ so that its first term is at most $13/16$, sets
  $N=\lceil q^\gamma\rceil$ with $\gamma$ fixed and large so that the
  $\ell/\log U$ term is below $1/16$, and lets $q\to\infty$; the remaining
  terms vanish and $1\le7/8$ is the contradiction.
- References (pp. 8--9): eleven entries, Benli--Goel--Twiss--Zaman 2026,
  Bost 2001, Davenport 1980, Fischler 2005, Friedlander--Iwaniec 2018,
  Heath-Brown 1992, Laurent 1991, Linnik 1944, Page 1935, Philippon 1986 and
  Siegel 1935; the inputs actually used are listed under Dependencies on the
  theorem page.

## Bears on

**Bears on.** A weak link, through a companion of the same release. The
release preprint carded at
[[openai_2026_primitive_roots_every_admissible_integer_base/_index|OpenAI (2026), primitive roots for every admissible integer base]]
supplies the thin reservoir of primes with primitive root 2 in the GRH-ARTIN
row of
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|the conditional-routes market under L315]],
with absolute base-2 constants that it does not display. Its prime
construction, the proof of its Proposition 2.1 in Sections 10--12, rests on
three inputs whose proofs, as given, do not yield computable constants: the
Siegel–Walfisz estimate for characters of modulus at most a power of
$\log x$ (display (10.16), p. 68), the Bombieri–Vinogradov theorem (display
(12.16), p. 77), and a marked Type II estimate imported from the release's
Poisson–Dirichlet preprint (Theorem 10.1, p. 64), whose source states its
own Siegel–Walfisz input with constants that "need not be effective" (its
Lemma 2.1, p. 6). The first two, and that Siegel–Walfisz input, concern
Dirichlet $L$-functions. For the Siegel–Walfisz estimate, and for the
Siegel–Walfisz input that the Type II estimate's source states, the only
obstruction is a possible real zero near $1$ of the $L$-function of a real
character, which Siegel's theorem bounds ineffectively. The
Bombieri–Vinogradov estimate (12.16) needs no reading of its classical
proof: with no zero of a Dirichlet $L$-function in $\operatorname{Re}s>1/2$,
the conditional bound
$\pi(Y;q,v)=\operatorname{Li}(Y)/\varphi(q)+O(Y^{1/2}\log Y)$, whose
constant is absolute and computable, summed over $q<Y^{1/2-\eta}$, gives it
with computable constants; this deduction is the corpus's own and not
independently reviewed.
Theorem 1 claims to exclude every real zero in $(1-c/\log q,1)$; with an
explicit $c$ this would make such inputs effective, but the manuscript's $c$
is not explicit, since its proof argues by contradiction along a sequence of
conductors, so even granted it yields no computable constant for that
preprint.

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|The Lean proof of the Riemann hypothesis for Dirichlet L-functions]]
excludes every real zero in $(1/2,1)$, so the Siegel–Walfisz estimate, the
Bombieri–Vinogradov theorem and the Siegel–Walfisz input of the Type II
estimate hold with constants that are effectively computable in principle;
whether the Type II estimate as a whole does is the open question set out
below. The preprint's other analytic input, its Theorem 1.2, a common
zero-free width for Hecke $L$-functions of cyclotomic fields, does not gain
this way. The splitting bound (Proposition 2.2) needs it for Kummer
characters, whose fields are not abelian over $\mathbb Q$; the Lean proof
gives nothing for them, as the primitive-roots card explains, and Theorem
1.2 keeps the preprint's unrefereed standing. That input adds no ineffective
constant: Section 9 (pp. 60--63) uses only the absence of zeros in
$\operatorname{Re}s>1-10^{-6}$, through an explicit formula whose constants
depend on the field only through its degree and discriminant, with the zero
count of Hasanalizade, Shen and Wong. These effectivity verdicts are the
corpus's reading, not independently reviewed; no value is computed.

Whether the base-2 constants are effectively computable in principle cannot
be told from what was read. Sections 2 and 9--12 of the preprint (pp. 5--8
and 60--84) were read only for the inputs they use, and show no other
ineffective step. The arguments it imports from two companions were read
only for the inputs they cite. The proof of the marked Type II estimate
(Sections 3--5 of the Poisson–Dirichlet preprint) cites no analytic input
but that preprint's Lemmas 2.1--2.5, of which only Lemma 2.1 is stated as
ineffective. Of the long prime polynomial and logarithmic-phase estimates
that Section 10 cites (Lemmas 3.1 and 3.3 of the release's
prime-predecessors preprint), only the zero-free strip and contour shift
behind Lemma 3.1 were read (its Lemmas 3.4--3.6 and the end of its Section
3, pp. 8--11); that strip lies at heights at least $1$ and involves no real
zero. Settling the question needs those companion proofs read step by step
for any other ineffective argument: the Poisson–Dirichlet preprint's
Sections 3--5 and its Appendix A, which argues its Lemmas 2.3 and 2.4, and
the prime-predecessors preprint's mean-value and logarithmic-phase lemmas
(Lemmas 3.2 and 3.3). No explicit value is computed here, and
this is the corpus's reading of the proofs, not independently reviewed.

The row's name recalls Hooley's theorem on Artin's conjecture, which assumes
the Riemann hypothesis for the Dedekind zeta functions of the Kummer fields
$\mathbb Q(\mu_n,2^{1/n})$, $n$ squarefree, as the preprint's introduction
reports it; those fields are not abelian once $n$ has an odd prime factor,
and neither Theorem 1 nor the Lean proof supplies that hypothesis. The
manuscript is grouped with
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|the quasi-Riemann hypothesis manuscript]]
whose method the primitive-roots preprint adapts, but it uses no zero-free
half-plane. The GRH-ARTIN row is killed for L568's every-rung target by
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73 (vi)]]
whatever the constants, and nothing here is verified: no lead or claim
consumes the manuscript, and no verdict changes.
