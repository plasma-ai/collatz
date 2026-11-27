---
name: alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions
title: "Alpöge: Lean proof of the Riemann hypothesis and of GRH for Dirichlet L-functions"
desc: |
  A Lean 4 development released on 20 November 2026 with a short untitled
  announcement and no paper, proving the Riemann hypothesis and the
  generalized Riemann hypothesis for every Dirichlet L-function. Accepted on
  published kernel checks, an independent rebuild and a joint certification,
  without a rebuild here; it covers no other L-functions.
tags: []
sources: []
license: unstated
created: 2026-11-25T05:15:46Z
updated: 2026-11-26T20:22:34Z
---

# Alpöge: Lean proof of the Riemann hypothesis and of GRH for Dirichlet L-functions

[[_index|..]]

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/_index|evidence/]]: The statement-fidelity record of the five Lean theorems, with the
assignment and the frozen extraction the review read; no proof, build or
axiom report is held here.

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|l_function_eq_zero_re]]: For every modulus N >= 1 and every Dirichlet character chi mod N, primitive
or not, every zero of L(s, chi) with 0 < Re s < 1 has real part 1/2.

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re_of_is_primitive|l_function_eq_zero_re_of_is_primitive]]: For every modulus N >= 1 and every primitive Dirichlet character chi mod N,
every zero of L(s, chi) with 0 < Re s < 1 has real part 1/2: the primitive
case of LFunction_eq_zero_re.

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|l_function_ne_zero_of_half_lt_re]]: For every modulus N >= 1, every Dirichlet character chi mod N and every s
with Re s > 1/2, L(s, chi) is nonzero, except for the trivial character at
its pole s = 1; in particular no Dirichlet L-function has a real zero in
(1/2, 1).

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/linnik|linnik]]: A conditional premise, not accepted for use: an inner declaration of the
development, not one of the five theorems, whose statement was read at the
pinned commit and which no check of its own has accepted, so a result that
uses it holds only on the condition that it does. It states that there are
real C, L > 0 with p(a, q) <= C q^L whenever a, q >= 1 and gcd(a, q) = 1,
where p(a, q) is the least prime p = a mod q; no value of C or L is stated.

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|riemann_hypothesis]]: Every zero of the Riemann zeta function other than the trivial zeros
-2, -4, -6, ... has real part 1/2: Mathlib's RiemannHypothesis, proved.

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_zeta_eq_zero_re|riemann_zeta_eq_zero_re]]: Every zero s of the Riemann zeta function with s not equal to -2(n+1) for
any integer n >= 0 and s not equal to 1 has real part 1/2: the Riemann
hypothesis with Mathlib's definition unfolded.

[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/siegel_walfisz|siegel_walfisz]]: A conditional premise, not accepted for use, each of two inner declarations
of the development that are not among the five theorems: its statement was
read at the pinned commit, no check of its own has accepted it, and a result
that uses it holds only on the condition that it does. They state
|psi(x, chi) - delta_chi x| <= C x exp(-c sqrt(log x)) for every Dirichlet
character chi mod q with q <= (log x)^A, and |L(1, chi)| >= c q^(-eps) for
every real nonprincipal chi mod q.

***

Levent Alpöge, a Lean 4 development proving the Riemann hypothesis and the
generalized Riemann hypothesis for Dirichlet $L$-functions, released on 20
November 2026 as a fourteen-part archive,
<https://alpo.ge/lean.tar.gz.part01> to
<https://alpo.ge/lean.tar.gz.part14>, with a four-page announcement,
<https://alpo.ge/remark.pdf>. There is no paper: the announcement says its
author chose to present only the Lean development. No file of this source is
held: no license on record permits its redistribution, and the card cites
the versions it names below.

## Source and versions

**Authorship.** The announcement prints no title and no author line. It is
hosted on the author's domain, alpo.ge, and the joint statement of the Lean
FRO and the Mathlib Initiative cited below says that Levent Alpöge "released
a proof of the Riemann Hypothesis as a Lean library". The announcement's
author writes that he believes he discovered the proof "working with Claude"
and that "Claude and I have also formalized the arguments".

**Name of this card.** The work has no title. This card names it by what it
proves, the Riemann hypothesis and the generalized Riemann hypothesis for
Dirichlet $L$-functions, so that its name claims nothing beyond the five
theorems below.

**The unmodified archive.** Commit
`40e56bab026552e089d7afcfeff08d2defb9c005` of
[leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis),
the head of its branch `original` (20 November 2026), holds the submission's
175,187 Lean modules with their Lake configuration, pinned to Lean
`v4.33.1` and Mathlib `v4.33.1`; the repository's README calls it the
unmodified copy of the submission. Sutherland's verification page gives the
SHA-256 of the joined archive `lean.tar.gz` as
`9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`. The
verification records below examined this content.

**The cleanup.** The same repository's `main` at commit
`fcb6eac7534875d32d68030967e2deae6d686151` (25 November 2026) is a community
cleanup on Lean `v4.37.0-rc1` that merges and renames files. The five
theorems keep their names and types, and the four definitions in
`src/Statements.lean` that state them are unchanged from the archive.
Declaration names and paths cited in this library are read at this commit;
since paths differ between the two commits, every citation names a
declaration.

**Terms.** The announcement prints no license or rights notice
(<https://alpo.ge/remark.pdf>, read on 2026-11-25). The repository's README,
at the cleanup commit, section "License", says that the submission "belongs
to its author and was published without a license" and is mirrored so that
it can be checked, and that the declarations in its `comparator/` folder
copied from formal-conjectures are under the Apache License 2.0; this
library cites none of them. The term recorded is therefore `unstated`.
Result pages quote each theorem's header and the header of the definition its
type names, apart from Mathlib's `RiemannHypothesis`, quoted in full under
Mathlib's Apache License 2.0, and state each definition in mathematical words;
the pages on the development's inner declarations do the same.

## Standing

The five theorems are accepted in this library as the named exception of
`docs/anatomy.md` "Tiers": on the two public verification records below, in
place of a local rebuild and kernel replay, neither of which this repository has
made. The exception covers exactly these five theorems, not the development's
other declarations, and confers no tier. A declaration of the development other
than the five theorems is a conditional premise wherever a page uses it, its
statement read and its proof not, until a check of its own accepts it, under the
rule of `docs/anatomy.md` "Tiers".

- Andrew Sutherland's verification page, <https://math.mit.edu/~drew/grh/>
  (last updated 2026-11-24 05:25 UTC, read on 2026-11-25), reports for the
  archive that every module compiles; that Lean's default and paranoid
  kernels, nanoda, con-leche, con-ron and lean4lean accept it; that the five
  theorems depend only on the axioms `propext`, `Classical.choice` and
  `Quot.sound`; and that a sandboxed independent rebuild reproduced the
  kernel export byte for byte. It also records that the build step of its
  Comparator `v4.33.0` run was satisfied by a stub, and that the end-to-end
  `lake comparator` run had not finished its default-kernel stage. The page
  says its checks were run with Claude Code.
- The Lean FRO and the Mathlib Initiative, in their joint statement
  [Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
  (21 November 2026, read on 2026-11-25), certify "that both the statement
  and the proof of the Riemann Hypothesis are correct". The certification
  rests on four checks: the statement is Mathlib's `RiemannHypothesis`; the
  development compiles, as many have reproduced; Comparator and con-leche
  match the proved theorem to a statement file that imports only Mathlib;
  and several proof checkers, Lean's kernel among them, accept the exported
  proof. It does not discuss the Dirichlet theorems, whose standing here
  rests on the checks of Sutherland's page.

Read status: claims checked. The five theorems and the four definitions in
`src/Statements.lean` were read at both commits and against Mathlib's
definitions of `RiemannHypothesis`, `riemannZeta`,
`DirichletCharacter.LFunction` and `DirichletCharacter.IsPrimitive`; the
plain readings on the result pages are this library's own. No proof was read
and nothing was built here.

A statement-fidelity review of 2026-11-25 by a fresh-context reviewer charged to
refute compared the five theorems at both commits with the readings on the
result pages and with this card's account of what they are and what they
cover. Its verdict is refutation-failed for each, and a distinct fresh-context
grader passed it; reviewer and grader are each a fresh-context instance of
Claude Opus 5.5
([evidence/verify/statement_fidelity/](evidence/verify/statement_fidelity/_index.md)).
It assesses statements only, not any proof, build or axiom report. It found two
wording weaknesses, on the `riemannZeta_eq_zero_re` and
`LFunction_ne_zero_of_half_lt_re` pages, that need no correction, and one
overstated Scope sentence. The last two sentences of the Scope paragraph differ
from the reviewed text: the sentence beginning "For Dedekind zeta functions" is
the grade's replacement, and the sentence after it is a rewording that the grade
does not cover. The Statement sections of the four result pages other than
`riemannHypothesis` also differ from the reviewed text: their quoted Lean is cut
to the theorem's and the definition's headers, and the sentence introducing it
is reworded. The statements in words are unchanged apart from that of
`riemannZeta_eq_zero_re`, whose Statement section and description write "every
integer $n\ge0$" where the reviewed text wrote "every natural number $n$": the
review accepted that wording because the Lean the page quoted showed that $n$
ranges over Lean's natural numbers, which start at 0, and the page no longer
quotes that line. The grade does not cover the changed sentences. The record's
quotations of the bodies of the four definitions of `src/Statements.lean`, Lean
published without a license, are not reproduced: the record names each
definition with its file and the pinned commit, gives its header line and states
it in ordinary mathematics, and its full text is to be read at the source; the
record's index lists these edits. That review read neither of the two pages on
inner declarations, which quote header lines in the same way.

## Scope

The theorems concern the Riemann zeta function and the Dirichlet
$L$-functions $L(s,\chi)$ of every modulus and every character, primitive or
not, and nothing else. Through the classical factorization of the Dedekind
zeta function of an abelian number field into Dirichlet $L$-functions, they
also place the zeros of those zeta functions in the critical strip on
$\operatorname{Re}s=1/2$. For Dedekind zeta functions of non-abelian number
fields, Hecke $L$-functions of number fields other than $\mathbb Q$, and
Artin, Hasse--Weil and other automorphic $L$-functions, they place on
$\operatorname{Re}s=1/2$ only the zeros in the critical strip of such a
function's Dirichlet $L$-function factors, and so all its zeros there where
it is a product of Dirichlet $L$-functions. A result whose hypothesis concerns
any other zero of such a function stays conditional.

## The five theorems

All five are declared in `src/Main.lean`, with the propositions they prove
defined in `src/Statements.lean` or, for the first, in Mathlib.

- [[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|riemannHypothesis]]:
  every zero of $\zeta$ other than $-2,-4,-6,\ldots$ has real part $1/2$.
- [[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_zeta_eq_zero_re|riemannZeta_eq_zero_re]]:
  the same statement with Mathlib's definition written out.
- [[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|LFunction_ne_zero_of_half_lt_re]]:
  no Dirichlet $L$-function vanishes in $\operatorname{Re}s>1/2$, apart from
  the pole of the trivial character at $s=1$.
- [[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|LFunction_eq_zero_re]]:
  every zero of a Dirichlet $L$-function with $0<\operatorname{Re}s<1$ has
  real part $1/2$.
- [[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re_of_is_primitive|LFunction_eq_zero_re_of_isPrimitive]]:
  the same for primitive characters.

## Inner statements

Three inner statements of the development, read at the cleanup commit, are
recorded in this library as conditional premises. They are not among the five
theorems, and the exception confers nothing on them:

- [[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/linnik|linnik]]:
  Linnik's theorem on the least prime in a progression.
- [[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/siegel_walfisz|siegelWalfisz and siegelLower]]:
  the Siegel--Walfisz theorem for each Dirichlet character, and Siegel's lower
  bound for $L(1,\chi)$.

## Bears on

Each row says what the theorems change on the page it names. No claim's tier
and no problem's standing rests on them.

- [[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]]:
  its row for the Riemann hypothesis for Dirichlet $L$-functions is a theorem
  row, and no part of it reaches the deep regime, so the page's verdict is
  unchanged.
- [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|The conditional-routes market under L315]]:
  the hypothesis behind its GRH-ARTIN row concerns Kummer fields that are not
  abelian over $\mathbb Q$, which the theorems do not reach; the row's kill
  is unchanged.
- [[fan_2025_maximal_order_shifted_prime_divisor_function/_index|Fan and Pollack's bound for the shifted-prime divisor function]]:
  the golden-ratio constant, proved under the generalized Riemann hypothesis
  for Dirichlet $L$-functions, holds without the hypothesis on the paper's
  proof.
- [[cramer_1936_order_magnitude_difference_between_consecutive_prime/_index|Cramér's results on prime gaps]]:
  those proved under the Riemann hypothesis hold without it.
- [[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|The zero-free half-plane manuscript for 7/8]],
  [[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/_index|its companion for 11/12]]
  and
  [[openai_2026_uniform_exclusion_landau_siegel_zeros/_index|the Landau–Siegel manuscript]]:
  their conclusions for Dirichlet $L$-functions follow from the theorems;
  the half-plane manuscripts' conclusions for Hecke characters that do not
  factor through the norm do not.
- [[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|The hardness frontier register]]:
  each published encoding of the Riemann hypothesis as a non-halting
  statement is settled if its machine implements its program, and none gives
  leverage on the 3x+1 problem.

## Other declarations the corpus cites

These declarations of the development lie outside the five theorems this
card accepts. Each was read at statement level at the cleanup commit named
above; its proof was not read, nothing was built here, and no record cited
on this card covers it. A page that uses one as a premise states its
conclusion conditionally. Each is a conditional premise under the rule of
`docs/anatomy.md` "Tiers", as the three inner statements recorded above are;
those have pages of their own, and the declarations below are the ones this
corpus's pages cite.

- `Deduction.landau_window`: a windowed Landau-type criterion, which puts
  every pole of a Laplace transform meromorphic on $\operatorname{Re}s>0$ at
  real part at most $\theta$ when the function is bounded above on long
  windows by a majorant of small weighted integral. Cited by
  [[../wiki/research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|L269's operator and Fredholm door]],
  [[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/analytic_scope_tests|the analytic scope tests of L528's orbit resolvent trace]],
  [[../wiki/research/g2_divergence/zeta/_index|the zeta family's page]],
  [[../wiki/research/models_computation/tao_power_rate/_index|the research sketch for Tao's power rate, which uses it as a premise]]
  and
  [[../wiki/theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_proof|L1150's proof, through that sketch]].
- `GroundTheory.Global.Cyclotomic.padicUnitsLog`, with
  `continuous_padicUnitsLog`, `padicUnitsLog_surjective`,
  `ker_padicUnitsLog`, `mem_torsion_two_iff`, `padicUnitsLog_genPadicUnit`,
  `toZModPow_padicUnitsLog` and `logMod_eq_iff` in the same namespace: a
  discrete $l$-adic logarithm, a continuous homomorphism from
  $\mathbb Z_l^\times$ onto $\mathbb Z_l$ whose kernel is the torsion
  subgroup and which sends $l+1$ to $l-1$ at every odd prime $l$ and 3 to 1
  at $l=2$. Cited by
  [[../wiki/research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler/_index|the depth–dlog ruler]],
  [[../wiki/theory/g0_cycles/L10338_exact_run_valuation/_proof|L10338's proof]],
  [[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/lagarias_ternary_home/_index|the Lagarias ternary lead under L568]],
  [[../wiki/research/wall/adelic/adelic_dichotomy_void_l218/doors/two_three_adic_leverage/_index|the 2-3-adic leverage door under L218]]
  and
  [[../wiki/research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|the dlog linear-forms trichotomy]].
- `GroundTheory.LocalField.logSeries_sub_self_mem`,
  `GroundTheory.LocalField.logValBallEquiv`,
  `GroundTheory.LocalField.expSeries_logSeries` and
  `GroundTheory.LocalField.tendsto_logSeries`: on a characteristic-zero
  nonarchimedean local field, $\log(1+x)-x$ has higher valuation than a
  small enough $x$, the logarithm maps the units close enough to 1 onto the
  elements of matching valuation with the exponential series as inverse,
  and $((1+x)^{p^n}-1)/p^n$ tends to the logarithm series of $x$. Cited by
  [[../wiki/theory/g0_cycles/L10338_exact_run_valuation/_proof|L10338's proof]],
  [[../wiki/research/wall/adelic/adelic_dichotomy_void_l218/doors/two_three_adic_leverage/_index|the 2-3-adic leverage door under L218]]
  and
  [[../wiki/research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler/_index|the depth–dlog ruler]].
- `UpperTheory.V.FW.sinnott`: a form of Sinnott's lemma, a step of the
  development's proof of the Ferrero–Washington theorem: for a family of
  $l$-adic units no two of which have a rational ratio and $n$ large, a
  function on $\mathbb Z/l^n$ whose dilates by the inverse units sum to
  zero and whose differences of step $N$ record a function $P$ on
  $\{0,\ldots,N-1\}$ forces $P=0$. Cited by
  [[../wiki/research/g2_divergence/b1/bad_set_structure_l9/leads/furstenberg_slicing_import/_index|the Furstenberg slicing lead under L9]]
  and
  [[../wiki/research/wall/adelic/adelic_dichotomy_void_l218/doors/two_three_adic_leverage/_index|the 2-3-adic leverage door under L218]].
- `GroundTheory.Global.hasDirichletDensity_chebotarevSet`: the Chebotarev
  density theorem in Dirichlet-density form, for one Galois extension of
  number fields at a time. Cited by
  [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/source_notes|the source notes of the conditional-routes market]].
- `GlobalTheory.Hk.ZeroFree.zero_free_region`: a zero-free region of the
  classical shape in $\operatorname{Re}s\ge3/4$, uniform over an abstract
  family structure, real characters at real $s$ excepted. Cited by
  [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/source_notes|the source notes of the conditional-routes market]].
- `GlobalTheory.Hk.exists_lFam_ray`: for a prime $d\equiv3\pmod4$ with
  $d\ge100$, a family of that structure whose prime coefficients at the
  identity are supported on primes $p$ with $4p=A^2+dB'^2$ under congruence
  conditions. Cited by
  [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/source_notes|the source notes of the conditional-routes market]].
- `GlobalTheory.CompanionTheory.ExpSums.expSum_holds`: a finite sum
  $\sum_i c_i\lambda_i^k$ with constant coefficients that is
  $O(k^N\rho^k)$ has zero total coefficient at every base of modulus above
  $\rho$. Cited by
  [[../wiki/research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|L269's operator and Fredholm door]].
- `Formalism.HermitianLattices.Ext.PrimesInProgressions.T2.turan2Main`:
  Turán's second main theorem with unit weights. Cited by
  [[../wiki/research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|L269's operator and Fredholm door]].
- `GlobalTheory.NearZeroDeriv.power_sum_mult`: a positive-integer-weight
  form of a Turán-type bound, derived from any such bound with a constant
  $C\ge1$ in place of 1600. Cited by
  [[../wiki/research/g2_divergence/zeta/realized_zeta_atomicity_l269/doors/operator_fredholm_promotion/_index|L269's operator and Fredholm door]].

Searches of the development's source by name, at the same commit, found no
lower bound for linear forms in logarithms, no effective irrationality
measure, no Padé construction, no finiteness theorem for S-unit equations
and no counterpart of the exact rate of the depth–dlog ruler; a search by
name is not a proof of absence. They are recorded on
[[../wiki/research/frontiers|the frontiers map]],
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's sources and sharpening page]],
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|the dlog linear-forms trichotomy]],
[[../wiki/research/wall/adelic/adelic_dichotomy_void_l218/doors/two_three_adic_leverage/_index|the 2-3-adic leverage door under L218]]
and
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler/_index|the depth–dlog ruler]].
