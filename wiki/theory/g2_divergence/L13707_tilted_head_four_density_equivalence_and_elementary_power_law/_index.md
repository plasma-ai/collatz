---
name: theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law
desc: |
  Four-density equivalence between survivor-filtered tilted-head mass S_c(B)
  and uniform natural density D(B), relative to entropy-route sections s02,
  s04, s08, s14.1-14.3; via it, D(B) <<_d B^(-0.056032) from an effective
  shell count (> 15,980x Nashida's exponent); all-shell permanent-root escape
  in O_(d,C)(sqrt(z)) steps for every C < 9/2 (3x+1, 3x-1, 3x+5) and every
  C < 5^31 / 2^69 (5x+1, including C = 63/8).
tags: []
sources: []
id: L13707
statement: |
  Use the shortcut map T(x) = x/2 (x even), (m x + d)/2 (x odd) on Z_(>= 1),
  F(x) = min_(j >= 0) T^j(x), E_B = {x >= 1 : F(x) > B},
  I_h = [2^(h-1), 2^h) cap N, and D(B) = sup_(X >= 1) X^(-1) #(E_B cap [1, X]).
  A c-tilted head (0 < c <= 1/16) is an odd positive integer z with 3 nmid z
  (for m = 3) satisfying T^j(z) >= 2^(-c j) z for all j >= 0; write R_c for
  the set of odd c-tilted heads,
  S_c(B; Y) = sum_(z <= Y, z in R_c, 3 nmid z, F(z) > B) 1/z, and
  S_c(B) = S_c(B; infinity). A permanent root satisfies F(z) = z.
  Write d_under(B), d_over(B) for the lower and upper natural densities of E_B,
  and e_log_under(B) = liminf_(X -> infinity) (ln X)^(-1) sum_(x <= X, x in E_B) 1/x,
  e_log_over(B) = limsup_(X -> infinity) (ln X)^(-1) sum_(x <= X, x in E_B) 1/x
  for its lower and upper logarithmic densities.
  (a) LOG-FREE FOUR-DENSITY EQUIVALENCE: For (m, d) in {(3, 1), (3, -1), (3, 5)}
  and every fixed 0 < c <= 1/16, relative to the author-recorded Vandehey-free
  entropy-route sections s02, s04, s08, and s14 Sections 14.1-14.3 (equations
  (74)-(76) and (83); Sections 14.4-14.8 and Theorem 9.1 / L13549 / Vandehey
  are NOT used), there exist K, C_1, C_2 > 0 depending only on (d, c) such
  that for all real B, X >= 1,
      C_1 S_c(B; X/K) <= #(E_B cap [1, X]) / X <= C_2 S_c(B; 4 X),
  and consequently uniformly in B >= 1,
      d_under(B) asymp_(d,c) e_log_under(B) asymp_(d,c) e_log_over(B) asymp_(d,c) d_over(B) asymp_(d,c) D(B) asymp_(d,c) S_c(B).
  In particular, any tilted-head shell count #{z in I_h : z in R_c, 3 nmid z}
  <<_d 2^((1 - eta) h) transfers directly to D(B) <<_d B^(-eta) with zero
  logarithmic loss.
  (b) EFFECTIVE ELEMENTARY POWER LAW (ZERO SUBSPACE THEOREM, ZERO EXTERNAL
  PAPERS): For (m, d) in {(3, 1), (3, -1), (3, 5)} and c = 2^(-50), with
  completely effective constants and zero external Diophantine or analytic
  papers,
      #{x in I_h : x is a c-tilted head} <<_d 2^((1 - 0.056032) h),
  and hence by (a), relative to the sections named there,
      D(B) <<_d B^(-0.056032).
  (c) ALL-SHELL PERMANENT-ROOT ESCAPE IN O_(d, C)(sqrt(z)) STEPS:
  (c1) For (m, d) in {(3, 1), (3, -1), (3, 5)} and every fixed C < 9/2,
  every sufficiently large permanent root z satisfies
  max_(0 <= j <= O_(d, C)(sqrt(z))) T^j(z) > C z.
  (c2) For (m, d) = (5, 1) and every fixed C < 5^31 / 2^69 (in particular
  C = 63/8, since 5^31 > 63 * 2^66), every sufficiently large permanent root
  z satisfies max_(0 <= j <= O_C(sqrt(z))) T^j(z) > C z.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L30
  - L118
created: 2026-12-08T15:00:00Z
updated: 2026-12-10T20:15:39Z
---

# theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof|_proof]]: Complete proof of L13707: log-free four-density equivalence via Vandehey-free entropy-route s02/s04/s08/s14.1-14.3 and elementary two-parent routing, self-contained Selberg elementary PNT, odd-prime Pade good-cut elimination at K = 37/8 with exact 4-D cell certificate, binary/ternary cubic pair-correlation energy H_3(f) yielding D(B) <<_d B^(-0.056032), and k_*-fold Eisenstein multiset uniqueness plus occupied-sum binomial entropy for permanent-root escape.

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence/_index|evidence/]]: Exact integer, 60-digit mpmath.iv, and archived zero-float C verification
suite for L13707 checking Clause (a) F(z) > B counterexamples and s08/rotation
controls, the complete 4-D Pade cell certificate (1,874 vertices, 873 cells),
exact depth-12 binary H_3(f), archived Base-3 cubic gap operator
(48372880 at depth 8), 32-term rational log saving > 0.056032, live
carry-automaton replays and obstructions for 3x+d and 5x+1, and 4-map
control counts.

***

**Proves, relative to the entropy-route sections `s02`, `s04`, `s08` and `s14`
Sections 14.1–14.3, the log-free four-density equivalence
$\underline{d}(B) \asymp \underline{e}_{\log}(B) \asymp \overline{e}_{\log}(B) \asymp \overline{d}(B) \asymp D(B) \asymp S_c(B)$
with survivor-filtered tilted-head mass $S_c(B)$, delivers through it a
zero-Subspace-Theorem elementary power-law natural-density bound
$D(B) \ll_d B^{-0.056032}$ from an effective zero-external-paper shell count
(boosting the recorded power-law
natural-density exponent by $> 15{,}980\times$ over Nashida's recorded
$c' = 3.5061397667\dots \times 10^{-6}$), and proves all-shell permanent-root
escape in $O_{d, C}(\sqrt{z})$ steps for every $C < 9/2$ (`3x+1, 3x-1, 3x+5`)
and every $C < 5^{31}/2^{69}$ (`5x+1`, including $C = 63/8$).**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(m x + d)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$, $F(x) = \min_{j \ge 0} T^j(x)$,
$E_B = \{x \ge 1 : F(x) > B\}$, $I_h = [2^{h-1}, 2^h) \cap \mathbb{N}$, and
$D(B) = \sup_{X \ge 1} X^{-1}\#(E_B \cap [1, X])$. A **$c$-tilted head**
($0 < c \le 1/16$) is an odd positive integer $z$ with $3 \nmid z$ (for $m = 3$)
satisfying $T^j(z) \ge 2^{-c j} z$ for all $j \ge 0$; write $\mathcal{R}_c$
for the set of odd $c$-tilted heads and

$$
S_c(B; Y) := \sum_{\substack{z \le Y,\; z \in \mathcal{R}_c,\; 3 \nmid z \\ F(z) > B}} \frac{1}{z},
\qquad S_c(B) := S_c(B; \infty).
$$

A **permanent root** satisfies $F(z) = z$. Write $\underline{d}(B)$ and
$\overline{d}(B)$ for the lower and upper natural densities of $E_B$, and
$\underline{e}_{\log}(B) = \liminf_{X \to \infty} (\ln X)^{-1}\sum_{x \le X,\, x \in E_B} 1/x$,
$\overline{e}_{\log}(B) = \limsup_{X \to \infty} (\ln X)^{-1}\sum_{x \le X,\, x \in E_B} 1/x$
for its lower and upper logarithmic densities.

- **(a) Log-free four-density equivalence.** For
  $(m, d) \in \{(3, 1), (3, -1), (3, 5)\}$ and every fixed $0 < c \le 1/16$,
  relative to the author-recorded Vandehey-free entropy-route sections
  [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
  and
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
  Sections 14.1–14.3 (equations (74)–(76) and (83); Sections 14.4–14.8 and
  Theorem 9.1 / `L13549` / Vandehey are **not** used), there exist
  $K, C_1, C_2 > 0$ depending only on $(d, c)$ such that for all real
  $B, X \ge 1$,

  $$
  C_1 S_c(B; X / K) \le \frac{\#(E_B \cap [1, X])}{X} \le C_2 S_c(B; 4 X),
  $$

  and consequently uniformly in $B \ge 1$,

  $$
  \underline{d}(B) \asymp_{d, c} \underline{e}_{\log}(B)
  \asymp_{d, c} \overline{e}_{\log}(B) \asymp_{d, c} \overline{d}(B)
  \asymp_{d, c} D(B) \asymp_{d, c} S_c(B).
  $$

  In particular, since $F(z) > B \implies z > B$, any shell bound
  $\#\{z \in I_h : z \in \mathcal{R}_c,\; 3 \nmid z\} \ll_d 2^{(1 - \eta) h}$
  transfers directly to $D(B) \ll_d B^{-\eta}$ with zero logarithmic loss.

- **(b) Effective zero-Subspace-Theorem elementary power law.** For
  $(m, d) \in \{(3, 1), (3, -1), (3, 5)\}$ and $c = 2^{-50}$, with completely
  effective constants and zero external papers or Diophantine black boxes,

  $$
  \#\{x \in I_h : x \text{ is a } c\text{-tilted head}\} \ll_d 2^{(1 - 0.056032) h},
  $$

  and hence by (a), relative to the sections named there,
  $D(B) \ll_d B^{-0.056032}$.

- **(c) All-shell permanent-root escape in $O_{d, C}(\sqrt{z})$ steps.**
  - *(c1)* For $(m, d) \in \{(3, 1), (3, -1), (3, 5)\}$ and every fixed
    $C < 9/2$, every sufficiently large permanent root $z$ satisfies
    $\max_{0 \le j \le O_{d, C}(\sqrt{z})} T^j(z) > C z$.
  - *(c2)* For $(m, d) = (5, 1)$ and every fixed $C < 5^{31}/2^{69}$
    (in particular $C = 63/8$, since $5^{31} > 63\cdot 2^{66}$), every
    sufficiently large permanent root $z$ satisfies
    $\max_{0 \le j \le O_C(\sqrt{z})} T^j(z) > C z$.

The complete proof is on [the proof page](_proof.md).

## What it says

**Prior-art context.** Tao (2019, Theorem 1.3) proved $F(n) < f(n)$ on a set of
logarithmic density $1$ for every function $f(n) \to \infty$ (Remark 1.16
discusses the natural-density upgrade); four unrefereed 2026 preprints
catalogued in `wiki/problems/collatz/collatz_conjecture/claims/` (Allikvere
2026-07-13, Mazur 2026-07-21, al-Jammas–Kolpakov–Luo 2026-09-15, and Nashida
2026-09-27 with $c' = 3.5061397667\dots \times 10^{-6}$ and ineffective
constant $K$) also address natural density $1$. This card does not claim
priority for natural density $1$; its contribution is a self-contained
corpus-only inverse-packing equivalence (Clause (a)) paired with a
zero-Subspace-Theorem elementary power law $D(B) \ll_d B^{-0.056032}$
(Clause (b), an effective zero-external-paper shell count transferred through
Clause (a), boosting the power-law natural-density
exponent by $> 15{,}980\times$ over Nashida's recorded $c'$), plus all-shell
permanent-root escape up to $9/2$ (`3x+d`) and $5^{31}/2^{69}$ (`5x+1`) via
$k_*$-fold Eisenstein multiset uniqueness and occupied-sum binomial entropy
(Clause (c)).

The survivor filter $F(z) > B$ in $S_c(B)$ is mandatory: dropping it to $z > B$
admits fertile $c$-tilted heads whose orbits later fall to $F(z) \le B$ (for
$c = 1/16$: $z = 704623$ and $z = 837799$ on `3x+1` with $F(z) = 1$; $z = 25$
on `3x-1` with $F(25) = 17$; $z = 251$ on `3x+5` with $F(251) = 187$), none of
whose predecessors enter $E_B$.

## What it does not give

- Does not prove $D(B) \ll B^{-\gamma}$ with $\gamma > 1$ (which would
  imply `L529`).
- Does not prove existence of a single natural or logarithmic density limit
  $\underline{d}(B) = \overline{d}(B)$ or $\underline{e}_{\log}(B) = \overline{e}_{\log}(B)$
  (it proves uniform two-sided comparability $\asymp_{d, c}$ of all four).
- Clause (c) stops at $9/2$ (`3x+d`, where $A/Q = 53/84$ obstructs the
  one-step launch factor) and $5^{31}/2^{69}$ (`5x+1`, returning carry path
  at $H = 2817$); $5 z$ and $8 z$ remain open.

## What was on file and what is new

- **On file:**
  [[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] and
  [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] provided the
  2-adic parity bijection and local cylinder structure, while the
  Vandehey-free entropy-route sections `s02`, `s04`, `s08`, and `s14`
  Sections 14.1–14.3 provided the offset-law mixing, selected depth-$q_0$
  cylinder, and joint local lower bound.
- **New here:** log-free four-density equivalence with survivor-filtered
  tilted-head mass via elementary two-parent routing (avoiding `s14.4` and
  Vandehey entirely); elementary power law $B^{-0.056032}$ through Clause (a)
  from an effective zero-external-paper shell count via in-card Selberg PNT +
  odd-prime Padé divisor + exact 4-D cell certificate + binary/ternary cubic
  pair-correlation energy $H_3(f)$;
  and all-shell permanent-root escape $< 9/2$ (`3x+d`) and $< 5^{31}/2^{69}$
  (`5x+1`).

## Standing

Proved, tier 0 (author-recorded). Zero Alpöge premises, zero Subspace
Theorem, zero Vandehey imports (`L13548`/`L13549` and `s14.4–14.8` are **not**
used; only the Vandehey-free author-recorded sections `s02`, `s04`, `s08`, and
`s14` Sections 14.1–14.3 equations (74)–(76) and (83) under
`wiki/research/g2_divergence/positive_density_constant/entropy_route/` are
invoked in Clause (a)).

**External literature and dependency roles.**

- **Clause (b) forward count:** 100% zero-import (zero external papers).
- [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014), Theorem 1]]
  (carded in `library/`): supplies the irrationality measure bound
  $< 41/8$ for $\log_3 2$ used in Clause (c1).
- **Luchin–Salikhov–Zolotukhina (2019, *Chebyshevskii Sbornik* 20(4),
  226–235, Theorem 1):** published peer-reviewed journal citation (no
  dedicated `library/` card yet), supplying the irrationality measure bound
  $15.5640221 < 16$ for $\log_5 2$ used in Clause (c2) for `5x+1` only.
- [[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] and
  [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]: supply the
  cylinder bijection and parity-word offset structure.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root (runs all pure-Python and archived C certificates live in
$\approx 6\text{s}$; pass `--quick` for a $< 1.5\text{s}$ depth-6 Base-3
smoke run):

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Push the zero-Subspace-Theorem elementary power-law exponent past
  $0.06$ via deeper Base-3 cubic-energy certificates.
