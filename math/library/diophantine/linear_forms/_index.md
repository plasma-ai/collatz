---
name: library/diophantine/linear_forms
desc: |
  Linear forms in logarithms: Evertse's textbook chapter (Baker's
  theorem with explicit bounds), Wu's explicit independence measures
  for logarithms of small primes (the printed source of Rhin's
  H^(-13.3) measure), Waldschmidt's lecture notes, the Simons-de
  Weger m-cycles application, a p-adic lower bound
  (Palojarvi-Seppala), and Yamada's refinement of Laurent's
  two-logarithm bound; Laurent 2008 itself is reference-only.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-07-25T22:20:38Z
---

# library/diophantine/linear_forms

[[library/diophantine/_index|..]]

[[library/diophantine/linear_forms/bennett_2001_pillai_exponential_equations.pdf|bennett_2001_pillai_exponential_equations.pdf]]:
Bennett (2001): Pillai's equation a^x - b^y = c has at most two solutions for
fixed a, b, c -- the sharpest published constants on the |2^a - 3^b| gap.

[[library/diophantine/linear_forms/bugeaud_laurent_1996_padic_distance_powers.pdf|bugeaud_laurent_1996_padic_distance_powers.pdf]]:
Bugeaud-Laurent (1996): effective lower bounds for the p-adic distance between
powers of algebraic numbers -- specialized two-variable constants sharper than
the general Yu-genre bounds.

[[library/diophantine/linear_forms/evertse_2014_linear_forms_logarithms.pdf|evertse_2014_linear_forms_logarithms.pdf]]:
Evertse (2014 edition): textbook chapter on Baker's lower bounds for linear
forms in logarithms, with explicit versions and applications.

[[library/diophantine/linear_forms/evertse_2023_linear_forms_logarithms.pdf|evertse_2023_linear_forms_logarithms.pdf]]:
Evertse (2023 edition): reworked later edition of the same chapter -- different
complex-logarithm setup and updated statements.

[[library/diophantine/linear_forms/mignotte_voutier_2022_three_logs_kit.pdf|mignotte_voutier_2022_three_logs_kit.pdf]]:
Mignotte-Voutier (2022, appendix by Laurent): a worked kit, with shared code,
for explicit lower bounds on linear forms in three logarithms.

[[library/diophantine/linear_forms/palojarvi_seppala_2022_padic_linear_form.pdf|palojarvi_seppala_2022_padic_linear_form.pdf]]:
Palojarvi-Seppala (2022): explicit p-adic Baker-type lower bound for a linear
form in logarithms -- the tool for 2-adic and 3-adic divisibility constraints.

[[library/diophantine/linear_forms/rhin_1987_pade_effective_measures.pdf|rhin_1987_pade_effective_measures.pdf]]:
Rhin (1987): effective irrationality measures for linear forms in the
logarithms of small rationals via Pade approximation -- the proposition
Simons-de Weger's Lemma 12 consumes, and the effectivity pattern behind
log 2 / log 3 measures.

[[library/diophantine/linear_forms/simons_de_weger_2010_mcycles_bounds.pdf|simons_de_weger_2010_mcycles_bounds.pdf]]:
Simons-de Weger (2010, v1.44): bounds for m-cycles of the 3n+1 problem -- the
refereed application whose Lemma 12 proof consumes Rhin's proposition with the
height-over-(u1, u2) convention.

[[library/diophantine/linear_forms/waldschmidt_2016_linear_independence_logs.pdf|waldschmidt_2016_linear_independence_logs.pdf]]: Waldschmidt (2016 version): lecture notes on linear independence
of logarithms of algebraic numbers; ch. 12 restates Rhin's
|b0 + b1 log 2 + b2 log 3| >= B^(-13.3) for B >= 2.

[[library/diophantine/linear_forms/wu_2000_linear_independence_thesis.pdf|wu_2000_linear_independence_thesis.pdf]]:
Wu (2000): doctoral thesis (dir. Rhin) with the complete formal statement of
Rhin's proposition (p. 82, Prop. III-1.1) -- the primary printed source for
the |Lambda| >= H^(-13.3) measure.

[[library/diophantine/linear_forms/wu_2003_linear_independence_logs.pdf|wu_2003_linear_independence_logs.pdf]]: Wu (2003): explicit linear independence measures for 1, log 2,
log 3, log 5 -- usable numeric exponents for lower-bounding
|a log 2 - b log 3|.

[[library/diophantine/linear_forms/yamada_2025_argument_algebraic_power.pdf|yamada_2025_argument_algebraic_power.pdf]]:
Yamada (2025): sharpening of Laurent's two-logarithm bound for the argument of
an algebraic power -- the two-variable shape of log 2 / log 3 questions.

***

## Card catalog

### evertse_2014_linear_forms_logarithms.pdf

Jan-Hendrik Evertse, *Linear forms in logarithms* (Chapter 5 of the
Leiden Diophantine approximation course notes), 2014 edition (20 pp.).
Textbook development of Baker's lower bounds for |b1 log a1 + ... +
bn log an|, with explicit versions and applications to Diophantine
equations. The corpus's teaching reference for the machinery behind
cycle-length bounds -- held for orientation, consumed nowhere: the
one consumed measure is Rhin's, with the Baker genre excluded by
shape on
[[g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger (two-log Baker-genre bounds are exp-quadratic in
log B, not the polynomial shape the consumption needs)]], and
[[g0_cycles/L116_sdw_ceiling_anatomy/_index|L116's pricing anatomy
proves a better Baker-grade constant cannot close the m-cycle
window -- the log is structural]].

### evertse_2023_linear_forms_logarithms.pdf

Jan-Hendrik Evertse, *Linear forms in logarithms* (Chapter 5 of the
Leiden Diophantine approximation course notes), 2023 edition (22 pp.).
Reworked later edition of the same chapter — different setup of the
complex logarithm and updated statements. Held alongside the 2014
edition because citations to "Evertse, Ch. 5" in working notes may
target either numbering. Same shelf role and same prospective
standing as the 2014 edition above; no corpus page cites either
edition.

### wu_2003_linear_independence_logs.pdf

Qiang Wu, *On the linear independence measure of logarithms of rational
numbers*, Math. Comp. 72 (2003) 901-911 (S 0025-5718(02)01442-4).
Explicit linear independence measures for 1, log 2, log 3, log 5 (and
with log 7), via integer polynomials of small norm on intervals. Directly
usable numeric exponents for lower-bounding |a log 2 - b log 3| — the
quantity that governs how close 2^a can come to 3^b in cycle equations.
Consumed as a digit-level cross-check by
[[g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger (p. 902 credits Rhin's 7.616 measure under the same
height convention; p. 911's 7.6155 asymptotic record is the ledger's
sharpening bench, with no printed validity threshold)]], which links
this PDF directly.

### palojarvi_seppala_2022_padic_linear_form.pdf

Neea Palojarvi and Louna Seppala, *A p-adic lower bound for a linear
form in logarithms*, arXiv:2107.00971v2 (2022; 30 pp.). Explicit p-adic
analogue of Baker-type lower bounds (the Yu line of results): bounds the
p-adic valuation of linear forms in logarithms. The modern explicit tool
of the Yu line that
[[g0_cycles/L75_ray_zsygmondy/doors/bhv_primitive_ladder/_index|L75's
bhv-primitive-ladder door names for its smoothness cap -- effective
p-adic linear-forms bounds at the pair (2, 3), where the
p-adic-logarithm bridge condition fails for every p >= 5 and the
power-product form must be consumed directly]]. Prospective: the door
names Yu's bound, not this paper, and nothing consumes it.

### yamada_2025_argument_algebraic_power.pdf

Tomohiro Yamada, *A note on Laurent's paper on linear forms in two logarithms:
the argument of an algebraic power*, arXiv:1906.00419v5 (2025; 10 pp.). Sharpens
Laurent's two-logarithm lower bound into an improved bound for the argument of a
power of an algebraic number on the unit circle. Two-variable forms are exactly
the shape of log 2 / log 3 questions, where specialized constants beat the
general theory. Prospective, on the same margin-side front as the reference-only
Laurent card below:
[[g0_cycles/L80_primitive_part_effectivity/doors/coprime_base_points/_index|L80's
coprime-base-points door instantiates Laurent's Corollary 2 literally and
records it consumed nowhere on the proof path]]; no corpus page names Yamada.

### wu_2000_linear_independence_thesis.pdf

Qiang Wu, *Mesure d'indépendance linéaire de logarithmes et diamètre
transfini entier*, doctoral thesis (dir. G. Rhin), Université de Metz,
2000, NNT 2000METZ011S. Page 82, Proposition III-1.1 is the complete
formal statement of Rhin's measure: for integers u0, u1, u2 with
H = max(|u1|, |u2|) >= 2, |u0 + u1 log 2 + u2 log 3| >= H^(-13.3),
with the H^(-7.616) companion only for H > H0. The primary printed
source consumed by the corpus's effective irrationality measure claim
([[g1_tower/L328_rhin87_effective_measure/_index|L328]]). Openly hosted
by the Université de Lorraine repository
(docnum.univ-lorraine.fr, record 2000METZ011S via theses.fr).

### waldschmidt_2016_linear_independence_logs.pdf

Michel Waldschmidt, *Linear Independence of Logarithms of Algebraic
Numbers* (IMSc lecture notes; version dated 29 August 2016). Chapter 12
restates Rhin's bound: for rational integers b0, b1, b2 with
B = max{|b1|, |b2|} >= 2, |b0 + b1 log 2 + b2 log 3| >= B^(-13.3),
with 7.616 only for sufficiently large B. An independent restatement
consumed by
[[g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger as one of its three agreeing restatements of Rhin's
Proposition]] (log = ln throughout the notes; the B >= 2 validity
condition explicit), which links this PDF directly.

### simons_de_weger_2010_mcycles_bounds.pdf

John Simons and Benne de Weger, *Theoretical and computational bounds
for m-cycles of the 3n+1 problem*, v1.44 (August 2010); published as
Acta Arith. 117 (2005) 51-70. Rules out nontrivial m-cycles for
m <= 75 via linear forms in logarithms and continued fractions. Held
for its proof of Lemma 12, which applies "the Proposition on p. 160 of
[Rh]" with free u0 and height over (u1, u2) -- a refereed published
application consumed by
[[g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger as its third agreeing source, confirming the page
number and height convention of Rhin's measure]], which links this
PDF directly. In g0 it is a consumed input, not
only a chain witness:
[[g0_cycles/L116_sdw_ceiling_anatomy/_index|L116's ceiling anatomy
dissects the printed chain -- Lemma 4/Corollary 5, Lemmas 6, 7, and
12, Theorem 3(d), the champion table -- at printed strength]], and
[[g0_cycles/L119_hercher_ladder_stall/_index|L119's stall certificate
consumes printed Theorem 3(d)'s entry bound and ceiling]].

### rhin_1987_pade_effective_measures.pdf

Georges Rhin, *Approximants de Padé et mesures effectives
d'irrationalité*, in Séminaire de Théorie des Nombres, Paris 1985-86
(C. Goldstein, ed.), Progr. Math. 71, Birkhäuser, Boston, 1987,
155-164. Held as a sponsor-purchased copy (the chapter is paywalled,
doi 10.1007/978-1-4757-4267-1_11; no open copy exists). The primary
printed source of the Proposition (p. 160): for integers u0, u1, u2
with H = max(|u1|, |u2|) >= 2, inequality (7)
|u0 + u1 log 2 + u2 log 3| >= H^(-13.3) with no threshold, the
effectively calculable H0 attaching only to the asymptotic companion
(8) at exponent 7.616 -- confirmed by direct read of the held pages,
settling exactly the seam
[[g1_tower/L328_rhin87_effective_measure/_index|L328's provenance
chain consumed through restatements until this copy arrived]].
[[g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|g0's L411
declares its UK-2 import unverified against this French original
(22x slack) -- the read is now possible from this card]];
[[g0_cycles/L116_sdw_ceiling_anatomy/_index|L116's two-log exponent
constant A = 13.3 is Rhin's measure, carried at printed strength]].
The held secondary chain remains beside it:
wu_2000_linear_independence_thesis.pdf (p. 82, Prop. III-1.1),
waldschmidt_2016_linear_independence_logs.pdf (ch. 12), and
simons_de_weger_2010_mcycles_bounds.pdf (Lemma 12).

### bugeaud_laurent_1996_padic_distance_powers.pdf

Yann Bugeaud and Michel Laurent, *Minoration effective de la distance
p-adique entre puissances de nombres algébriques*, J. Number Theory 61
(1996) 311-342 (author-hosted PostScript,
irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.ps, converted to PDF;
29 pp.). Effective lower bounds, via interpolation determinants, for
the p-adic distance between two integral powers of algebraic numbers --
the p-adic analogue of Laurent's two-logarithm papers, with numerical
constants roughly twenty times sharper than the prior p-adic record.
Named verbatim by
[[g0_cycles/L75_ray_zsygmondy/doors/bhv_primitive_ladder/_index|L75's
bhv-primitive-ladder door, whose smoothness cap wants exactly this
paper's 24 p/(log p)^2 quadratic bound at the pair (2, 3)]] --
candidate machinery on an open door, not yet consumed. Held also as
the specialized two-variable instrument for
[[g1_tower/L379_break_rewrite_dissolved/doors/break_ledger/_index|g1's
break-ledger door, whose deficit-funding object is a sum of
v_2(3^{d_i} m_i - 1) terms]] and
[[g1_tower/L428_shared_break_ledger/doors/demand_rate_law/_index|L428's
demand-rate-law door, which shares that object across the cycle and
divergence lanes]] -- two-variable p-adic forms where specialized
two-log constants beat the held Yu-genre bound
(palojarvi_seppala_2022); prospective there, neither door names a
supplier.

### bennett_2001_pillai_exponential_equations.pdf

Michael A. Bennett, *On Some Exponential Equations of S. S. Pillai*,
Canad. J. Math. 53 (2001) 897-922 (author copy from Bennett's UBC
page; 26 pp.). Sharp results on Pillai's equation a^x - b^y = c: at
most two solutions in positive integers x, y for fixed a, b >= 2 and
nonzero c, via lower bounds for linear forms in two logarithms
combined with continued-fraction gap arguments — the sharpest
published constants on the |2^a - 3^b| gap. No page consumes Bennett:
the corpus's dagger thresholds 80/662 are self-derived from the
in-tree measures (L376/L328), not from this paper. The honest hooks
are prospective:
[[g1_tower/L379_break_rewrite_dissolved/doors/break_ledger/_index|the
break-ledger door's extreme m = 1 corner IS the Catalan equation,
where the door expects no elementary closure -- exactly this paper's
subject]], and
[[g2_divergence/L568_coset_minimum_reduction/_index|L568's S-unit
conductor ladder D = |2^A - 3^K|, whose rung sizes are the Pillai
gaps this paper bounds]].

### mignotte_voutier_2022_three_logs_kit.pdf

Maurice Mignotte and Paul Voutier, with an appendix by Michel Laurent,
*A kit for linear forms in three logarithms*, arXiv:2205.08899v3
(2023; 44 pp.). A worked technique — with publicly shared code — for
extracting explicit lower bounds for problems reducible to linear
forms in three complex logarithms of algebraic numbers, producing
constants significantly sharper than the general Baker-Matveev
bounds, with worked examples. Held for
[[g1_tower/L427_recycling_funnel/doors/above_fence_boundary/_index|L427's
above-fence-boundary door, which records that an unfenced analogue
of PW-2 -- an inhomogeneous form of the L328 genre, the shape of the
collar O*L3 - log2(u) -- is nothing the corpus has]]: this kit
carries the sharpest explicit three-log constants published.
Prospective -- the door names no supplier and nothing consumes the
kit.

### laurent_2008_two_logs_interpolation_ii (reference only)

Michel Laurent, *Linear forms in two logarithms and interpolation
determinants II*, Acta Arith. 133 (2008) 325-348 (doi
10.4064/aa133-4-3). No file held: Acta Arithmetica's open digitized
archive ends before this volume (the impan download endpoint refuses
it), and no arXiv, HAL, or author-page copy could be located. The
sharpest general two-logarithm lower bounds: refines the 1994
interpolation-determinant method, its Corollary 2 carrying the
constant table (beta0 -> 1 uniformly) that sharpens theta(g) for
every g >= 2. Named by
[[g0_cycles/L80_primitive_part_effectivity/doors/coprime_base_points/_index|g0's
L80 coprime-base-points door, which instantiates Corollary 2
literally with its published constant table and records it consumed
nowhere on the proof path]] -- L80's Next list explicitly wants it
consumed -- and priced as the baseline genre by
[[g0_cycles/L116_sdw_ceiling_anatomy/doors/m_aware_margin_bound/_index|L116's
m-aware-margin-bound door: the shape of all current two-log
technology, whatever the constants, cannot close the residual
window]]. The held
yamada_2025_argument_algebraic_power.pdf sharpens this paper's bound
in the argument case and is the closest held text.
