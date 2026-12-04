---
name: matveev_2000_linear_forms
title: "Matveev (2000): An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II"
desc: |
  Matveev (2000), Izv. Math. 64: explicit lower bound for
  Λ = b_1 ln α_1 + ⋯ + b_n ln α_n over a number field of degree D, exponential
  in n. Theorems 2.1–2.2 and Corollary 2.3 (ln|Λ| > −C_1(n) D² Ω ln(eD) ln(eB),
  C_1(n, 1) = min{(e/2) 30^{n+3} n^{4.5}, 2^{6n+20}}) with their conventions
  and the height definition claims checked against the print; the corpus
  carrier's multiplicative form, constant 1.4 and "positive integers" wording
  are the carrier's, not the print's; proofs unread.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-30T00:23:12Z
---

# Matveev (2000): An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II

[[_index|..]]

***

## Source and access

E. M. Matveev, *An explicit lower bound for a homogeneous rational linear form
in the logarithms of algebraic numbers. II*, Izvestiya Mathematics **64**(6)
(2000), 1217–1269. [DOI](https://doi.org/10.1070/im2000v064n06ABEH000314). The
[Math-Net primary record](https://www.mathnet.ru/eng/im314) identifies the
English translation and links its [full
text](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=314&what=fullteng).
The original language is Russian. No arXiv identifier or explicit redistribution
license was established. The copy read is the English translation's PDF,
Math-Net.Ru's file at that full-text link, fetched 2026-09-21: 53 PDF pages
carrying the printed pages 1217–1269 of the translation, with a text layer, the
first page also giving the Russian original's pagination, Izvestiya RAN: Ser.
Mat. 64:6, 125–180. The copy read was `matveev_2000_linear_forms.pdf` (526,302
bytes). Page 1 prints "© 2000 RAS(DoM) and LMS"; no license is stated.

## Digest and reading status

The paper is the second part of Matveev's explicit lower bound for a
homogeneous rational linear form in logarithms,
Λ = b_1 ln α_1 + ⋯ + b_n ln α_n (display (1.1), page 1217), with
b_1, …, b_n ∈ Z and α_1, …, α_n non-zero elements of an algebraic number
field K ⊆ C, each ln α_j an arbitrary fixed non-zero value of the logarithm.
Section 1 (pages 1217–1218) states what is new against part I: the estimate
carries no factor n^n in any case, and once that factor is gone the main
term in n is the exponential C^n; it carries no factor ln(A_1 ⋯ A_{n−1});
as in part I it imposes no individual lower bound on the A_j, and it
drops part I's lower bound on their product Ω; and the parameter B of (1.3)
is kept in the general case. Section 2 (pages 1219–1220) states the results.
Sections 3–19 (pages 1220–1259) build the machinery, in this order: vector
conventions, lattices, heights, Liouville inequalities, the inductive
assumption, generalized binomial polynomials, auxiliary functions,
multipowers, arithmetic-analytic continuation, the choice of parameters,
Siegel's lemma, the discriminant, the initial auxiliary function, an
interpolation formula, extrapolation of zeros, division of the argument and
the zero estimate. Section 20 (pages 1259–1262) proves the main theorem,
Section 21 (pages 1263–1266) the corollaries, Section 22 (pages 1266–1268) is
a geometric appendix, and the bibliography fills pages 1268–1269. The PDF read
carries the printed pages 1217–1269 on 53 pages, so printed page p is PDF page p
− 1216.

**Conventions (pages 1217–1219).** K has degree D over Q; κ = 1 when K ⊆ R
and κ = 2 otherwise. h is the absolute logarithmic height of Section 5
(below). Each A_j is a real number with A_j ≥ max{D h(α_j), |ln α_j|}
(display (2.1)); α_j = 1 is allowed, with h(α_j) = 0 and a non-zero value
of its logarithm. Ω = A_1 ⋯ A_n. Two coefficient parameters: B (display
(1.3), page 1218) is max{1, max_j |b_j| A_j / A_n}, and B* (display (1.4))
is max_j |b_j|. Display (2.2) sets
C(n) = C(n, κ) = (16 / (n! κ)) e^n (2n + 1 + 2κ)(n + 2)(4(n + 1))^{n+1} (en/2)^κ,
C_0 = ln(e^{4.4n+7} n^{5.5} D² ln(eD)) and W_0 = ln(1.5 e B D ln(eD)).
Strong independence (display (1.2), page 1217) means
[K(√α_1, …, √α_n) : K] = 2^n; the introduction names it as the case the
earlier estimates reduced to, and no result of Section 2 assumes it.
Remark 2.1 (page 1219) explains that the factor D is folded into the A_j on
purpose.

**Theorem 2.1, the main theorem (page 1219).** The theorem takes the n
logarithms ln α_1, …, ln α_n linearly independent over Z, b_n non-zero and
the A_j as in (2.1), and gives ln|Λ| > −C(n) C_0 W_0 D² Ω (display (2.3)).

**Theorem 2.2 (page 1219).** The theorem assumes Z-linear independence of
the first r logarithms ln α_1, …, ln α_r for some r with 1 ≤ r ≤ n, with
(2.1) for j ≤ r and, for j > r, the floor
A_j ≥ max{D h(α_j), |ln α_j|, 0.16} (display (2.4)), which is also required
for j = n when b_n = 0. For Λ ≠ 0 it gives
ln|Λ| > −C(n) max{1, n/6} C_0 W_0 D² Ω (display (2.5)). Remark 2.2
(pages 1219–1220) says the floor 0.16 is met by every known algebraic
number except roots of unity, that some floor is needed when nothing is
known about the independence of the logarithms, and that adjoining a root
of unity of large degree, when the field contains one that is not among
the α_j, with coefficient 0 can improve the estimate.

**Corollary 2.3 (page 1219).** If Λ ≠ 0, every A_j satisfies (2.4), and B is
given by (1.3), then ln|Λ| > −C_1(n) D² Ω ln(eD) ln(eB), with
C_1(n) = C_1(n, κ) = min{(1/κ)(en/2)^κ 30^{n+3} n^{3.5}, 2^{6n+20}}
(display (2.6)), and B may be replaced by B*. In the real case κ = 1 the
first branch is (e/2) 30^{n+3} n^{4.5} with e/2 ≈ 1.359; by a comparison
made here, not printed, it is the minimum for n = 2, 3, 4
(C_1(2, 1) ≈ 7.47·10^8, C_1(3, 1) ≈ 1.39·10^11) and for every n ≥ 8, and
the second branch 2^{6n+20} is the smaller one only for n = 5, 6, 7. The
coefficient bound enters only through ln(eB) = 1 + ln B, to the first
power. Remark 2.3 (page 1220) says the corollary is stated for rough
applications and for comparison with earlier papers, and that much sharper
bounds exist when n = 2. Section 21 (pages 1263–1266, read for structure in
the text layer only) reduces Theorem 2.2 to Theorem 2.1 by removing the
logarithms that are Z-dependent on the first r, derives (2.6) from (2.5)
through the numerical inequality (21.7), and obtains the B* form by ordering
the α_j so that A_n is the largest A_j, which makes B ≤ B*; none of this is
verified here.

**Heights (pages 1225–1226).** Section 5 opens on page 1225 by enumerating
the D complex embeddings of K as Archimedean valuations |α|_σ = |α^{(σ)}|,
conjugate pairs counted separately, and the prime ideals as
|α|_σ = (Norm p)^{−ord_p α}, with the product formula ∏_σ |α|_σ = 1 for
α ≠ 0. Page 1226 defines the absolute logarithmic height
h(α) = (1/D) Σ_σ max{0, ln|α|_σ} = (1/(2D)) Σ_σ |ln|α|_σ|,
the second equality by the product formula, and states that it is
independent of the field containing α and that h(α) = ln|α| for a non-zero
rational integer. For coprime integers p, q the definition gives
h(p/q) = ln max{|p|, |q|}, a consequence read off the definition here and
not printed. The carrier card's minimal-polynomial expression
(1/d)(ln|a_0| + Σ ln max{|η^{(i)}|, 1}) is the other standard form of the
same height; the identity between the two forms is standard and is not
proved in either source.

**Hooks.** The corpus uses the following specializations and comparisons.

[[../wiki/theory/models_computation/source_elimination/L10366_odd_power_three_odd_terminals/_index|The three-odd terminal classification]]
and [[../wiki/theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness/_index|the fixed-odd-count finiteness theorem]]
apply Corollary 2.3 directly to n log 2-K log 3 over Q. They take
A_1=log 2, A_2=log 3, D=1, the B-star option and
C_1(2,1)<=2^32. The positive terminal carry proves nonvanishing
and the native numerator bound gives max(n,K)<2K. This is the
additive logarithmic form in the printed corollary, not a carrier's
multiplicative restatement. The statement and (2.4) were checked on
printed page 1219; neither application reconstructs the source proof.

The [[../wiki/theory/g0_cycles/unit_support/L10650_positive_conductor_gap/_index|positive conductor-gap proof]]
uses Theorem 2.1 directly at n=2, K=Q, alpha_1=2, alpha_2=3,
b_1=A,b_2=-k, and height parameters log 2 and log 3. Its nonzero form
and independent logarithms follow from unique factorization. It specializes
C(2,1)=387072 e^3 and derives a strict ceiling k<10^12 under a gap
failure, then uses one exact rational logarithm certificate and 44 integer
cases. This is an application of the published theorem, not a new
verification grade for its proof. Its conductor gap applies to all positive
2^A-3^k with k>=2; its cycle corollary additionally uses positive ordinary
states and literal unit offset.

[[../wiki/theory/g0_cycles/unit_support/L10642_matched_exponent_one_separation/_index|L10642's matched exponent-one separation]]
uses the additive real Corollary 2.3 with degree at most four, heights
32,32,8 and C_1(3)<=2^38 to bound both odd indices below 10^22 for
5<=g<100000. Exact continued-fraction certificates close that finite range;
a separate integer divided-difference construction handles larger g.
This consumption adds no independent verification of Matveev's proof.

[[../wiki/theory/g0_cycles/unit_support/L10643_proportional_junction_finite_bound/_index|L10643's uniform proportional-junction bound]]
uses three nonzero additive forms: one in a field of degree at most four,
one over Q, and one in a quadratic field. The forms control the indices,
both core exponents and the dyadic exponent, respectively, using
C_1(3)<=2^38 and C_1(4)<=2^44. The integer prime-to-3 core and
proper-index hypotheses supply the rational form's nonvanishing.
[[../wiki/theory/g0_cycles/unit_support/L10644_two_pell_calibrations/_index|L10644's two complete numerical classifications]]
use degree at most four and height bounds 18,18,12 to obtain a global
index ceiling before exact rational reduction. Both are author-recorded
specializations of the published theorem, without reconstructing or
independently verifying its internal proof.

[[../wiki/theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays/_index|L9753 uses Corollary 2.3 to separate the first native power crossing from its carry allowance]].
Its specialization is n=2,D=1,kappa=1, logarithms ln2,ln3, coefficients
A,-T, height parameters 1,2 and B*=max(A,T). It uses
ln|A ln2-T ln3|>-2^33(1+ln B*), together with a separate exact finite
height bridge. The application checks the printed coefficient parameter,
corollary hypotheses and rational-integer height conventions on pages
1218,1219,1226. It imports the published theorem and does not reconstruct
its proof or claim independent verification of the application.

[[../wiki/theory/models_computation/tao_power_rate/L1170_effective_entry_bound/_index|The two-entry depth inequality]]
applies Corollary 2.3 over Q to D log 2-N log 3+log(q/h), omitting the
third logarithm when q=h. It uses the B-star option and the bound
C_1(3)<=2^38 to obtain an explicit inequality whose cumulative core-height
term remains uncontrolled. This is a statement-level source use, not a
reconstruction of Matveev's proof.

[[../wiki/research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/cofactor_height|The adjacent-cofactor height comparison]]
uses the same additive Corollary 2.3 and B-star bound for
A ln2-B ln3+ln(m'/m). It retains the reduced rational height
ln max(m/gcd(m,m'),m'/gcd(m,m')), giving only a small-cofactor
exclusion on short-gap pairs. Binary saturation alone supplies
no such height bound. This is another statement-level specialization;
it does not reconstruct the source's proofs.

[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/_index|L528's band_escape_entropy_pinch route]]
also cites the print by label: link 2 of its chain (II)
takes from Corollary 2.3 that |A ln 2 + B ln 3| ≥ C_0 max(|A|, |B|)^{−κ} for
some C_0, κ > 0 and all integers A, B not both zero. The print supports
this: with K = Q, D = 1, the print's κ = 1, A_1 = ln 2 and A_2 = ln 3 (each
meets (2.4)) and B* = max(|A|, |B|), Corollary 2.3 gives
|Λ| > (e max(|A|, |B|))^{−C_1(2, 1) ln 2 ln 3}, so the route's exponent may
be taken as C_1(2, 1) ln 2 ln 3 ≈ 5.7·10^8, and the corollary needs only
Λ ≠ 0, which the route supplies by unique factorization. The route's letter
κ is a Diophantine exponent, not the print's real/complex flag. Its
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/band_escape_entropy_pinch/evidence/verify/_index|retained verification record]]
reports the Matveev quotation checked faithful against the primary source;
this reading agrees.

The second kind consumes the bound in the form printed by the carrier
[[ddamulira_luca_rakotomalala_2017_matveev_carrier/theorem_2|Ddamulira–Luca–Rakotomalala (2017), Theorem 2]]:
[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591's import row]]
(its archimedean statement (A.1) and corollaries (A.2)–(A.4)), its research
copy
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/linear_forms_import_row/_index|linear_forms_import_row]],
[[../wiki/theory/g1_tower/L595_pd_pair_three_log_exclusion/_index|L595]] and its
copy
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/pd_pair_three_log_exclusion/_index|pd_pair_three_log_exclusion]]
(the n = 3, D = 1 shape through L591's interface C1),
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|dlog_linear_forms_trichotomy]],
[[../wiki/research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|bounded_type_hop_ceiling]],
[[../wiki/research/g1_tower/recycling_funnel_l427/routes/moving_threshold_bridge_height/_index|moving_threshold_bridge_height]]
and
[[../wiki/research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/_index|pillai_source_pass]].
The carrier's Theorem 2 differs from the print in these respects, each a
fact about two records:

- The print's Λ is the additive form (1.1); the carrier's Λ is the
  multiplicative ∏ η_i^{d_i} − 1. Section 2 states no multiplicative
  result; |e^Λ − 1| appears only inside the proof (Lemma 6.1, page 1230).
  For real Λ the passage from the print's form to the carrier's is the
  elementary inequality |e^Λ − 1| ≥ |Λ|/e when |Λ| < 1; neither source
  carries it out.
- The print's real-case constant is
  C_1(n, 1) = min{(e/2) 30^{n+3} n^{4.5}, 2^{6n+20}}; the carrier's
  1.4·30^{l+3} l^{4.5} rounds e/2 up to 1.4 and drops the second branch, so
  it exceeds C_1(n, 1) by the factor 2.8/e ≈ 1.03 at n = 2 and n = 3. L591's
  K_2 and K_3 are the carrier's constants at d_L = 1.
- The print's factor ln(eD) ln(eB) is (1 + ln D)(1 + ln B) with B from (1.3)
  or B* = max|b_j|; the carrier's (1 + log d_L)(1 + log D) uses
  D = max{|d_1|, …, |d_l|, 3}. The floor 3 is not in the print; it can only
  enlarge the coefficient factor.
- The print's A_j are real numbers bounded below by (2.1) or (2.4); no
  display of Section 2 asks them to be integers. The "positive integers"
  wording is the carrier's alone. L591's integer choices A_1 = 2, A_2 = 1 and
  A_3 = ⌈log max(a, b)⌉ are permitted by the print but not required by it;
  the print admits A_1 = ln 3, A_2 = ln 2 and A_3 = max{ln max(a, b), 0.16}
  directly, which is the shape L595 and the pd_pair route transcribe.
- The print allows α_j = 1, with a non-zero value of its logarithm; the
  carrier excludes η = 1. The print covers any K ⊆ C, with κ = 2 and a
  different constant off the real line; the carrier's L ⊂ R is the κ = 1
  case.
- Because the print is already additive with ln(eB*) to the first power,
  L591's additive corollary (A.2), which pays a factor 4 to leave the
  carrier's multiplicative form, is a step the print does not need.

The carrier's statement is therefore a weakened multiplicative restatement
of the real case of Corollary 2.3, not the print's wording, and nothing read
in the print contradicts it. Each of these consumers still reaches the bound
through the carrier; L591's sentence that the statement was checked against
the carrier only stands on that claim card, while its research copy,
bounded_type_hop_ceiling and pillai_source_pass carry this card's read
status.

The third kind names the paper as a genre or a shelf neighbour and consumes
no statement.
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's source ledger]]
excludes two-logarithm bounds of the Baker genre, naming
Laurent–Mignotte–Nesterenko and Matveev; it gives the exp-quadratic shape
exp(−C (log B)²) to Laurent–Mignotte–Nesterenko alone and excludes
Corollary 2.3, display (2.6), page 1219, as first power in ln(eB), by
constants, not shape, and
[[../wiki/research/g2_divergence/div/twin_dwell_cap_l413/leads/two_log_second_measure/_index|the two_log_second_measure lead]]
follows it. The print supports that reading: Corollary 2.3 depends on the
coefficient bound through ln(eB) to the first power, so for A ln 2 + B ln 3
it is a polynomial lower bound, (e max(|A|, |B|))^{−κ} with κ ≈ 5.7·10^8,
and L328's exclusion of this print rests on the size of the exponent, not
on its shape. Genre mentions with
nothing to compare: L136's proof, L239's provenance fence, L381, its
collar map and its fiber_condition_is_the_telescope_error lead (which
names a Matveev-class three-log table), L527's break_ledger_rate door and
band_return_seed_floors route, L372's demand_set_published_frontier lead,
L119's margin_route_uniformity door, L427's diagonal_return_ceiling route,
and L528's complexity_deficiency_band_kill route and routes index. On the shelf,
[[gyory_yu_2006_s_unit_decomposable_form_bounds/_index|Győry–Yu (2006)]]
derives its Proposition 4 from this paper's Corollary 2.3,
[[gouillon_2006_two_logarithms/_index|Gouillon (2006)]] compares its
constants with Matveev's,
[[pink_ziegler_2018_monatsh/_index|Pink–Ziegler (2018)]] restates
Matveev's theorem as its unread Theorem 3,
[[yu_2007_padic_logarithmic_forms_iii/_index|Yu (2007)]] cites the
paper as its reference [14],
[[mignotte_voutier_2022_three_logs_kit/_index|Mignotte–Voutier (2022)]]
points to a general estimate of Matveev, and the
[[diophantine_linear_forms|linear-forms subject guide]] lists the
card with this read status.

The ordinary sparse-order exclusion in
[[../wiki/theory/g0_cycles/L12165_sparse_nonfour_exclusion/_index|L12165 consumes the additive Corollary 2.3, display (2.6), page 1219, with its B-star clause]].
Its form is $a\log2-t\log3>0$ over $\mathbb Q$, with $n=2$,
$A_1=1$, $A_2=2$, $\Omega=2$, and $B^*=a$. The second printed
constant branch gives $\log\Lambda>-2^{33}(1+\log a)$.
This is a specialization of the checked statement, not a new proof
review of the source. The separate repeated-macro result L12166 uses
no logarithmic bound.

**Read status: claims checked** for the linear form (1.1) and strong
independence (1.2) (page 1217), the parameters B (1.3) and B* (1.4)
(page 1218), the conventions of Section 2 with displays (2.1) and (2.2),
Theorem 2.1 with (2.3), Theorem 2.2 with (2.4) and (2.5), Corollary 2.3 with
(2.6) and its B* clause, and Remarks 2.1–2.3 (pages 1219–1220), and the
valuations and product formula (page 1225) and the absolute logarithmic
height (page 1226) of Section 5; each was read clause by clause on the page
images of the print, with the text layer as a check. **Unread**:
everything else. No proof grade is claimed: Sections 3–20 were not read
beyond their headings and the statement of Lemma 6.1 in the text layer;
Section 21 was read in the text layer for its structure only, to locate
where the corollaries are derived, and its inequalities were not checked;
the appendix and the bibliography were not read.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

This is a primary-source anchor for effective linear-forms methods relevant to
cycle equations. Such an application would need an exact nonzero logarithmic
form, specified algebraic numbers and logarithm choices, the correct degree and
height normalization, and a faithful substitution into a selected theorem.
Those are mathematical inputs to be supplied, not conclusions established by
this card. Before quoting a constant from a secondary source, compare its
hypotheses and normalization with the original result.

The [[diophantine_linear_forms|linear-forms subject guide]] organizes
related sources, including more specialized estimates. Their practical
strength can depend sharply on the number of logarithms. A bound useful for a
fixed collection of terms need not remain strong enough when that collection
grows. Nor does an Archimedean logarithmic estimate automatically give a p-adic
valuation bound or the phase information needed for an orbit-level argument.
This entry records the reference and its applicability questions without
claiming a new effective Collatz estimate.

[[../wiki/theory/g2_divergence/L12989_fixed_prime_exchange_price/_index|L12989 uses Corollary 2.3]]
on a nonzero linear form in the logarithms of a fixed finite prime set, then
converts its real bound to a complete exchange-price bound. The conventions
and equation (2.6) on printed page 1219 were checked on the page image for
this specialization on 2026-10-30; the imported proof remains unverified.
The [[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/price_constraints|source-exchange price discussion]]
also uses Corollary 2.3 with one variable rational base to bound the necessary
relative nonnative core. Neither application supplies an orbit recurrence.

[[../wiki/theory/g0_cycles/L10887_strongly_separated_three_cluster_projection/_index|The strongly separated three-cluster deduction]]
uses Corollary 2.3 (2.6) directly at this card's statement-level qualification.
It specifies the real logarithms of 2,3,R over Q, proves nonvanishing by
ternary valuation, and uses B*=max(|p|,q,1); R=1 uses two logarithms.
Its conclusion is conditional on that bound, and does not accept or
reconstruct the source proof or use the secondary multiplicative carrier.

[[../wiki/theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_index|The conditional long mixed-word exclusion]]
uses the rational real specialization of Corollary 2.3 with its B-star option
and the weaker constant 2^(6k+20), for k=2 or 3. The nonzero form is
(r+j)log 3-d log 2+log((2^e-1)/(2^f-1)). Primitive exponents are bounded
logarithmically in r, giving a finite cutoff followed by an exact interval
and congruence reduction. This is a conditional statement-level use, with
no source-proof acceptance or reconstruction.
