---
name: library/diophantine/rational_approximation
desc: |
  Effective rational approximation beyond linear forms in logarithms:
  Zudilin's lower bound for the distance from (3/2)^k to the integers,
  the Calegari-Dimitrov-Tang arithmetic holonomy bounds program for
  effective irrationality (the 2024 full development and the 2025
  survey installment), and the Bugeaud-Yao Pade/Hankel method for
  p-adic transcendence and irrationality exponents of automatic and
  Mahler p-adic numbers.
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-07-25T02:49:47Z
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
Mahler-method transcendence step — the corpus's recorded Wang 2006
prior-art debt covers exactly that leg.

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
