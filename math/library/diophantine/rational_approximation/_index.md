---
name: library/diophantine/rational_approximation
desc: |
  Effective rational approximation beyond linear forms in logarithms:
  Zudilin's lower bound for the distance from (3/2)^k to the integers,
  the Calegari-Dimitrov-Tang arithmetic holonomy bounds program for
  effective irrationality (the 2024 full development and the 2025
  survey installment), the Bugeaud-Yao Pade/Hankel method for p-adic
  transcendence and irrationality exponents of automatic and Mahler
  p-adic numbers, and the two 2006 Wang papers on p-adic transcendence of
  values of Mahler-type functions (Wang-Xu's transcendence measures, the
  source under Bugeaud-Yao's transcendence step, and Wang's theorem it
  generalizes).
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-09-04T07:21:12Z
---

# library/diophantine/rational_approximation

[[library/diophantine/_index|..]]

[[library/diophantine/rational_approximation/bugeaud_yao_2017_padic_irrationality_exponents.pdf|bugeaud_yao_2017_padic_irrationality_exponents.pdf]]:
Bugeaud-Yao (2017): Hankel determinants and Pade approximations give
transcendence and exact irrationality exponent 2 for large classes of
automatic and Mahler p-adic numbers, Thue-Morse-Mahler p-adic numbers
included.

[[library/diophantine/rational_approximation/calegari_dimitrov_tang_2024_holonomy_bounds.pdf|calegari_dimitrov_tang_2024_holonomy_bounds.pdf]]:
Calegari-Dimitrov-Tang (2024): the full holonomy-bounds development
(irrationality of L(2, chi_-3)) whose effective irrationality machinery the
2025 survey trails.

[[library/diophantine/rational_approximation/calegari_dimitrov_tang_2025_holonomy_bounds.pdf|calegari_dimitrov_tang_2025_holonomy_bounds.pdf]]:
Calegari-Dimitrov-Tang (2025): arithmetic holonomy bounds for effective
Diophantine approximation -- the modern frontier for effectivity upgrades to
log 2 / log 3 irrationality measures.

[[library/diophantine/rational_approximation/mahler_1968_powers_three_halves.pdf|mahler_1968_powers_three_halves.pdf]]:
Mahler (1968): Z-numbers -- reals x with frac(x (3/2)^n) < 1/2 for every n --
number at most x^0.7 below x, reduced to carry-propagation dynamics on
base-(3/2) expansions.

[[library/diophantine/rational_approximation/wang_2006_padic_transcendence_mahler_values.pdf|wang_2006_padic_transcendence_mahler_values.pdf]]:
Wang (2006): p-adic transcendence of f(alpha) for algebraic alpha with
0 < |alpha|_p < min(1, R) when f satisfies a polynomial Mahler-type functional
equation in f(z^rho) -- the theorem under Bugeaud-Yao's transcendence step
(their first-order equation is its n_0 = 1 case) -- with transcendence
measures for the first-order rational case.

[[library/diophantine/rational_approximation/wang_xu_2006_padic_transcendence_measures_mahler.pdf|wang_xu_2006_padic_transcendence_measures_mahler.pdf]]:
Wang-Xu (2006): p-adic transcendence measures for f(alpha), algebraic alpha
with 0 < |alpha|_p < 1, when f satisfies P(z, f(z), f(z^d)) = 0 under two
degree conditions -- the source Bugeaud-Yao cite for their transcendence step
(first-order equations meet the conditions outright).

[[library/diophantine/rational_approximation/zudilin_2007_three_halves_power_bound.pdf|zudilin_2007_three_halves_power_bound.pdf]]:
Zudilin (2007): the lower bound ||(3/2)^k|| >= 0.5803^k for all large k -- the
state of the art on how close powers of 3/2 sit to integers.

***

## Card catalog

### bugeaud_yao_2017_padic_irrationality_exponents.pdf

Yann Bugeaud and Jia-Yan Yao, *Hankel determinants, Pade approximations, and
irrationality exponents for p-adic numbers*, Ann. Mat. Pura Appl. 196 (2017)
929-946 (author manuscript; the published version is a distinct file with a
different digest and is NOT this holding). Theorem 3.1 gives transcendence
(and irrationality exponent 2) for values f(b) of Mahler-type functional
equations f(z) = A/B + (C/D) f(z^d) at p-adic arguments b = p^w with
nonvanishing denominators along the orbit and a nonzero Hankel-determinant
subsequence; the Remark after its proof extends to rational arguments
b = r p^w / s (r, s coprime, p dividing neither). The proof of Theorem 1.1
displays the exact Thue-Morse functional equation
z - (1-z^2)F(z) + (1-z^2)(1-z)F(z^2) = 0, and Theorem 4.1's proof supplies
the nonzero Hankel subsequence from non-eventual-periodicity. Consumed by
[[g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/leads/w_tm_witness_kill/_index|w_tm_witness_kill]]
at (p, w, r, s) = (2, 7, 1, 243): F(128/243) transcendental in Q_2, hence
the W_TM corner word's 2-adic seed is transcendental — one countable
explicit word, no family conclusion. Also consumed by
[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/_index|carry_nonstabilisation_principle]]
at the same (2, 7, 1, 243) for G_{0,2} (their (4.6) at (alpha, beta) =
(0, 2)) through that page's proved affine transfer T_pf = 2G - 1/(1-z):
the Remark's hypotheses were read against this instance clause by clause
and admit it (coprimality and 2 not dividing rs; the (3.1) shape at d = 2
with B*C*D nonvanishing along the orbit (128/243)^{2^m} in (0,1); the
mod-2 Hankel rho = 1 route of Theorem 4.4/4.1(i); size condition
243 < 2^14) — closing that page's NSP open instance at the prior-art
rung. Scope caution: the paper attaches max(r p^w, s) < p^{2w} to the
irrationality-exponent bound, not to transcendence; the consuming cards'
hypothesis sets list it anyway (a harmless superset — it holds at
243 < 2^14). Dependency caution: both the Remark's transcendence clause
and Theorem 3.1's own proof lean on Wang-Xu [WX06, p. 464] for the final
Mahler-method transcendence step — the read of that source is a binding
prior-art debt (name caution: WX06 is Wang Tian-qin AND Xu Guang-shan,
Adv. Math. (China); a DISTINCT Wang solo paper, Acta Math. Sin. Engl.
Ser. 22 (2006) 187-194, Zbl 1110.11022, DOI 10.1007/s10114-005-0534-4,
is obtainable, its Theorem 1 stated in full in Bundschuh's signed zbMATH
review, and stands as a candidate ALTERNATIVE discharge for the same
transcendence leg — two papers, two debts, never conflated).
Standing of the WX06 debt: the primary text — Wang Tian-qin and Xu
Guang-shan, *p-adic transcendence measures for the values of functions
satisfying algebraic functional equation of Mahler type*, Adv. Math.
(China) 35 (2006), no. 4, 463-475 (issue-internal pages 81-93; written in
English); Zbl 1482.11142, MR2289669, ISSN 1000-0917, no DOI — is held
(the card below). Its p. 464 Theorem covers the consumed step directly,
and the held Wang 2006 paper's Theorem 1 covers it independently (its
`n_0 = 1` case); both reads are author-recorded. The citation chain is
bibliographically verified: WX06 is a zbMATH-indexed entry of the
published Bugeaud-Yao reference list, Bugeaud-Yao is its sole indexed
citing work, and both in-text leans at [WX06, p. 464] are exactly the
consumed step.

Read status: claims checked — Theorem 3.1 and the Remark after it read
clause by clause against the consumed instance `(p, w, r, s) = (2, 7, 1,
243)` (the hypothesis sets listed above); proofs not verified; the
Remark's transcendence clause rides [WX06, p. 464], read against the held
text (the card below) and independently against the held Wang 2006
paper's Theorem 1.

### wang_xu_2006_padic_transcendence_measures_mahler.pdf

Wang Tian-qin and Xu Guang-shan, *p-adic Transcendence Measures for the
Values of Functions Satisfying Algebraic Functional Equation of Mahler
Type*, Adv. Math. (China) 35 (2006), no. 4, 463-475 (publisher PDF, 13
pages; Zbl 1482.11142, MR2289669, ISSN 1000-0917, article ID
1000-0917(2006)04-0463-13; no DOI). The source Bugeaud-Yao cite as [WX06,
p. 464]: the p-adic analogue of Topfer's transcendence measures for
Mahler-type functional equations. Setting (p. 463): `p` a fixed prime,
`C_p` the completion of the algebraic closure of `Q_p`, `K ⊆ C_p` a number
field, `f : U → C_p` holomorphic on a neighbourhood `U ⊆ {|z|_p < 1}` of
`0`, transcendental over `C_p(z)`, with expansion coefficients in `K`. The
Theorem (p. 464): if `f` satisfies `P(z, f(z), f(z^d)) = 0` with
`P ∈ K[z, y, u]`, `deg_u P = m ≥ 1`, `d ≥ 2`, and the conditions (2)
`d^2 > m^2 · max{d, deg_y P}` and `d > m · deg_y P`, then for every
`α ∈ K ∩ U \ {0}` with `P(α^{d^k}, f(α^{d^k}), u) ≢ 0` for all `k ≥ 0`,
and for all polynomials `Q ∈ Z[y] \ {0}` with `deg Q ≤ D`, `H(Q) ≤ H`,
`|Q(f(α))|_p ≥ exp(−c D^2 (D^{μ_1} + (log H / D)^{μ_2}))` with `c`
depending on `f, α, ε, K` and explicit exponents `μ_1, μ_2` in `d, m,
deg_y P` — a transcendence measure, hence `f(α)` transcendental (a `Q`
vanishing at `f(α)` would violate the bound). Remark 1 recovers
Molchanov's measure; Remark 2 states that the held Wang 2006 paper's
Theorem 2 is a corollary up to a factor `D^ε`, so the two papers stand in
the relation general theorem / special case, two papers, two debts, never
conflated. Consumed by the Bugeaud-Yao card above for the transcendence
clause at `f(z) = A/B + (C/D)·f(z^d)`, `b = p^w` (or `r p^w / s`): here
`P(z, y, u) = B·D·y − A·D − B·C·u`, so `m = deg_y P = 1` and (2) reads
`d^2 > d`, `d > 1`; `α = b` lies in `K ∩ U \ {0}` since `|b|_p < 1`; and
`P(α^{d^k}, f(α^{d^k}), u) ≢ 0` in `u` whenever `B(α^{d^k}) C(α^{d^k}) ≠ 0`,
which Bugeaud-Yao's `B·C·D ≠ 0` along the orbit supplies.

Read status: claims checked — the p. 464 Theorem read clause by clause
against the consumed step (the reduction above), author-recorded and owed
a fresh-context check; proofs not verified.

### wang_2006_padic_transcendence_mahler_values.pdf

Tian Qin Wang, *p-adic Transcendence and p-adic Transcendence Measures for
the Values of Mahler Type Functions*, Acta Math. Sin. (Engl. Ser.) 22
(2006), no. 1, 187-194 (publisher PDF; Zbl 1110.11022, MR2200775, DOI
10.1007/s10114-005-0534-4). Sole author; a DISTINCT paper from the Wang-Xu
[WX06] above — two papers, two debts, never conflated. Setting (pp.
187-188): `p` a fixed prime, `C_p` the completion of the algebraic closure
of `Q_p`, `K ⊆ C_p` an algebraic number field, `f` holomorphic near 0 and
transcendental over `C_p(z)` with coefficients in `K` and radius of
convergence `R`. Theorem 1 (p. 188): if `f` satisfies
`Q_0(z, f(z))·f(z^ρ)^{n_0} + Q_1(z, f(z))·f(z^ρ)^{n_0 - 1} + … +
Q_{n_0}(z, f(z)) = 0` with `Q_i ∈ K[z, u]` relatively prime, `Q_0 ≢ 0`,
`n_0 ≥ 1`, `ρ ≥ 2`, `m_0 = max deg_u Q_i`, `M_0 = max{ρ, m_0}`, and
`M_0 · n_0^2 < ρ^2`, then for every algebraic `α` with `0 < |α|_p <
min{1, R}` and `g(α^{ρ^k}) ≠ 0` for all `k ≥ 0` (where `g ∈ K[z]`, `g ≢ 0`,
lies in the ideal the `Q_i` generate), `f(α)` is transcendental. Theorem 2
(p. 188) gives transcendence measures for the first-order rational case
`f(z^ρ) = Q_1(z, f(z)) / Q_2(z, f(z))`. Consumed by the Bugeaud-Yao card
above as the discharge of its Remark's transcendence clause: the step
`f(z) = A/B + (C/D)·f(z^d)` at `b = p^w` (or `r p^w / s`) is the `n_0 = 1`,
`ρ = d` case of Theorem 1 — `Q_0 = B·C`, `Q_1 = A·D − B·D·u`, `m_0 = 1`,
`M_0 = d < d^2`; integer coefficients give `R ≥ 1`; `g = B·C`, so the
nonvanishing condition is `B(b^{d^k})·C(b^{d^k}) ≠ 0` for all `k`, weaker
than the `B·C·D ≠ 0` Bugeaud-Yao assume along the orbit — with the
coprimality normalization of `A/B` and `C/D` as the one hypothesis to
carry.

Read status: claims checked — Theorem 1 read clause by clause against the
consumed step (the `n_0 = 1` reduction above), author-recorded and owed a
fresh-context check; proofs not verified.

### zudilin_2007_three_halves_power_bound.pdf

Wadim Zudilin, *A new lower bound for ||(3/2)^k||*, J. Theor. Nombres Bordeaux
19 (2007) 311-323. Proves ||(3/2)^k|| >= 0.5803^k for all k at or above an
effectively computable K0 (Theorem 1, p. 312), by hypergeometric (Pade-type)
constructions. The state of the art on how close powers of 3/2 can sit to
integers — the same 2-power-versus-3-power tension that cycle arithmetic lives
on, and sharper on this specific quantity than the general Baker machinery.
Consumed as a family: [[g0_cycles/L229_w92_window/obstruction_map|the m = 92
obstruction map prices exponential fractional-parts bounds ||(3/2)^k|| >= C^k
and declares that family dead forever for m >= 2 at the corner]] -- this paper
is the family's record specimen, unnamed there. Name caution: "Zudilin" in
corpus prose means Zudilin 2004, the digit-level cross-check on L328's
provenance chain, a different paper.

Read status: unread — Theorem 1 (p. 312), the bound `||(3/2)^k|| >=
0.5803^k` for `k >= K0`, is the one statement the corpus consumes, and
only as the record specimen of the exponential fractional-parts family
the m = 92 obstruction map prices dead and the L529 demand-law page
names as an unimproved published row; neither consumer reads the
theorem's hypotheses or its effective `K0` against the text — an open
prior-art debt; proofs not verified.

### calegari_dimitrov_tang_2025_holonomy_bounds.pdf

Frank Calegari, Vesselin Dimitrov, and Yunqing Tang, *Arithmetic
holonomy bounds and effective Diophantine approximation*,
arXiv:2510.04156v1 (2025; 20 pp.). Survey-and-extensions paper on the
holonomy-bound method behind the authors' recent irrationality results
(the Apery-limit program), aimed at effective Diophantine approximation.
Consumed as a named candidate:
[[g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
sources_and_sharpening ledger names this arXiv id in its holonomy
program row -- examined, excluded for now (no named (mu, kappa, q0)
for the (ln 2, ln 3) plane), and charged "re-check when the full
development lands"]]; any effective mu < 14.3 extracted from this
machinery would propagate through
[[g1_tower/L328_rhin87_effective_measure/_index|L328's anchored depth
law]] into the corpus's cycle bounds.

Read status: unread — no theorem of this survey is consumed; the
corpus consumes the paper only as a named candidate source on L328's
holonomy row (arXiv id and genre), excluded for want of a named
(mu, kappa, q0) in the (ln 2, ln 3) plane, and the holonomy ICM lead
records that re-check as an open reading task against the held texts —
an open prior-art debt named as such; proofs not verified.

### mahler_1968_powers_three_halves.pdf

Kurt Mahler, *An unsolved problem on the powers of 3/2*, J. Austral. Math. Soc.
8 (1968) 313-321 (scan from the CARMA Kurt Mahler Archive; 10 pp.). Defines
Z-numbers — reals x > 0 with frac(x (3/2)^n) < 1/2 for every n >= 0 — proves the
Z-numbers below x number at most x^0.7, and reduces their existence to a
carry-propagation dynamics on base-(3/2) expansions that is Collatz-like in
structure. Named in the corpus exactly once, as a fence:
[[spine_potential/L528_g2_prime_top_density_kill/doors/unexplored_leads_shallow_hover/_index|L528's
shallow-hover leads carry a base-3/2 numeration lead whose grading fence reads
"import structure, never export into Mahler's Z-number problem"]] -- this
holding is that problem's primary text. Prospective beyond the fence: the design
space the spine's certificate kills leave live -- positional and mixed
2-adic/3-adic potentials, [[spine_potential/L62_t_gauge_capstone/_index|stated
on L62's capstone as the untouched live design space]] -- is where this paper's
carry dynamics would enter; Mahler is unnamed there. Composes with the held
zudilin_2007_three_halves_power_bound.pdf.

Read status: unread — the statements the corpus consumes are the
Z-number count (at most `x^0.7` below `x`) and the reduction to
carry-propagation dynamics on base-(3/2) expansions, and it consumes
them only as a named published wall, difficulty gauge, and fence (the
sparse-decoupling lead, the AFS tape dichotomy's Z-number calibration,
L528's shallow-hover fence), never as a lemma; the decoupling map and
counting were read from Flatto-Lagarias-Pollington and AFS, not from
this text — an open prior-art debt named as such; proofs not verified.

### calegari_dimitrov_tang_2024_holonomy_bounds.pdf

Frank Calegari, Vesselin Dimitrov, and Yunqing Tang, *The linear
independence of 1, zeta(2), and L(2, chi_-3)*, arXiv:2408.15403v2
(2024; 218 pp.). The full development of the arithmetic holonomy
bounds program — the installment whose machinery the held 2025 survey
(calegari_dimitrov_tang_2025_holonomy_bounds.pdf) trails — proving
linear independence over Q of 1, zeta(2), and L(2, chi_-3) via
holonomy bounds for spaces of power series. Consumed as a named
candidate:
[[g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
sources_and_sharpening ledger names this arXiv id in the same
holonomy-program row as the held 2025 survey, with the charge
"re-check when the full development lands" -- this holding is that
full development]]; any effective mu < 14.3 for the (ln 2, ln 3)
plane extracted from this machinery propagates
[[g1_tower/L328_rhin87_effective_measure/_index|L328's u=1 kill
threshold]] below 2^295.

Read status: unread — no theorem of this development is consumed; the
corpus consumes the paper only as a named candidate source on L328's
holonomy row (arXiv id and genre), and the charge "re-check when the
full development lands" is now a reading task against this held text
(read it for a named (mu, kappa, q0) in the (ln 2, ln 3) plane) that
the holonomy ICM lead records as open — an open prior-art debt named
as such; proofs not verified.
