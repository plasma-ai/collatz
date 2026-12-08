---
name: theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law
desc: |
  Log-free four-density equivalence between tilted-head mass and uniform
  all-X natural density D(B), zero-Subspace-Theorem zero-external-paper
  effective elementary power law D(B) <<_d B^(-0.056032) (> 15,980x
  Nashida's recorded exponent), and all-shell permanent-root escape in
  O_(d,C)(sqrt(z)) steps for every C < 9/2 (3x+1, 3x-1, 3x+5) and every
  C < 5^31 / 2^69 (5x+1, including C = 63/8).
tags: []
sources: []
id: L13707
statement: |
  Use the shortcut map T(x) = x/2 (x even), (m x + d)/2 (x odd) on Z_(>= 1),
  F(x) = min_(j >= 0) T^j(x), I_h = [2^(h-1), 2^h) cap N, and
  D(B) = sup_(X >= 1) X^(-1) #{x <= X : F(x) > B}. A c-tilted head
  (0 < c <= 1/16) satisfies T^j(z) >= 2^(-c j) z for all j >= 0 with
  3 nmid z (m = 3), and S_c(B) = sum_(z c-tilted head, z > B) 1/z.
  A permanent root satisfies F(z) = z.
  (a) LOG-FREE FOUR-DENSITY EQUIVALENCE: For (m, d) in {(3, 1), (3, -1), (3, 5)}
  and every fixed 0 < c <= 1/16, relative to the author-recorded Vandehey-free
  entropy-route sections s02, s04, s14, the lower natural density d_under(B),
  upper natural density d_over(B), logarithmic density e_log(B), uniform
  all-X density D(B), and tilted-head reciprocal mass S_c(B) are comparable
  up to multiplicative constants depending only on (d, c):
      d_under(B) asymp_(d,c) d_over(B) asymp_(d,c) e_log(B) asymp_(d,c) D(B) asymp_(d,c) S_c(B).
  In particular, any tilted-head count #{z in I_h : z is a c-tilted head}
  <<_d 2^((1 - eta) h) transfers directly to D(B) <<_d B^(-eta) with zero
  logarithmic loss.
  (b) EFFECTIVE ELEMENTARY POWER LAW (ZERO SUBSPACE THEOREM, ZERO EXTERNAL
  PAPERS): For (m, d) in {(3, 1), (3, -1), (3, 5)} and c = 2^(-50), with
  completely effective constants and zero external Diophantine or analytic
  papers,
      #{x in I_h : x is a c-tilted head} <<_d 2^((1 - 0.056032) h),
  and hence by (a)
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
updated: 2026-12-08T15:00:00Z
---

# theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof|_proof]]: Complete proof of L13707: log-free four-density equivalence via entropy-route s02/s04/s14, self-contained Selberg elementary PNT, odd-prime Pade good-cut elimination at K = 37/8, binary/ternary cubic pair-correlation energy H_3(f) yielding D(B) <<_d B^(-0.056032), and k_*-fold Eisenstein multiset uniqueness plus occupied-sum binomial entropy for permanent-root escape.

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence/_index|evidence/]]: Pure-Python 60-digit mpmath.iv and exact integer/rational verification suite for L13707 checking 1/ln 2 bounds, Pade nonvanishing determinant and Lucas odd-prime divisibility, small-depth H_3(f) submultiplicativity, saving > 0.056032, escape entropy inequalities for 3x+d and 5x+1, and 4-map control counts.

***

**Proves the log-free four-density equivalence
$\underline{d}(B) \asymp \overline{d}(B) \asymp e_{\log}(B) \asymp D(B) \asymp S_c(B)$,
delivers an effective zero-Subspace-Theorem, zero-external-paper elementary
power-law natural-density bound $D(B) \ll_d B^{-0.056032}$ (boosting the
recorded power-law natural-density exponent by $> 15{,}980\times$ over
Nashida's recorded $c' = 3.5061397667... \times 10^{-6}$), and proves
all-shell permanent-root escape in $O_{d, C}(\sqrt{z})$ steps for every
$C < 9/2$ (`3x+1, 3x-1, 3x+5`) and every $C < 5^{31}/2^{69}$ (`5x+1`,
including $C = 63/8$).**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(m x + d)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$, $F(x) = \min_{j \ge 0} T^j(x)$,
$I_h = [2^{h-1}, 2^h) \cap \mathbb{N}$, and
$D(B) = \sup_{X \ge 1} X^{-1}\#\{x \le X : F(x) > B\}$. A **$c$-tilted head**
($0 < c \le 1/16$) satisfies $T^j(z) \ge 2^{-c j} z$ for all $j \ge 0$ with
$3 \nmid z$ (for $m = 3$), with reciprocal mass
$S_c(B) = \sum_{z \text{ } c\text{-tilted head},\, z > B} 1/z$. A
**permanent root** satisfies $F(z) = z$.

- **(a) Log-free four-density equivalence.** For
  $(m, d) \in \{(3, 1), (3, -1), (3, 5)\}$ and every fixed $0 < c \le 1/16$,
  relative to the author-recorded Vandehey-free entropy-route sections
  [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
  and
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]],
  the lower natural density $\underline{d}(B)$, upper natural density
  $\overline{d}(B)$, logarithmic density $e_{\log}(B)$, uniform all-$X$
  density $D(B)$, and tilted-head mass $S_c(B)$ satisfy

  $$
  \underline{d}(B) \asymp_{d, c} \overline{d}(B) \asymp_{d, c} e_{\log}(B)
  \asymp_{d, c} D(B) \asymp_{d, c} S_c(B).
  $$

  In particular, any shell bound
  $\#\{z \in I_h : z \text{ is a } c\text{-tilted head}\} \ll_d 2^{(1 - \eta) h}$
  transfers directly to $D(B) \ll_d B^{-\eta}$ with zero logarithmic loss.

- **(b) Effective zero-Subspace-Theorem elementary power law.** For
  $(m, d) \in \{(3, 1), (3, -1), (3, 5)\}$ and $c = 2^{-50}$, with completely
  effective constants and zero external papers or Diophantine black boxes,

  $$
  \#\{x \in I_h : x \text{ is a } c\text{-tilted head}\} \ll_d 2^{(1 - 0.056032) h},
  \qquad D(B) \ll_d B^{-0.056032}.
  $$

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

**Prior-art context.** Tao (2019, Remark 1.16) proved logarithmic density $1$
for almost all Collatz orbits; four unrefereed 2026 preprints catalogued in
`wiki/problems/collatz/collatz_conjecture/claims/` (Allikvere 2026-07-13,
Mazur 2026-07-21, al-Jammas–Kolpakov–Luo 2026-09-15, and Nashida 2026-09-27
with $c' = 3.5061397667... \times 10^{-6}$ and ineffective constant $K$)
also address natural density $1$. This card does not claim priority for
natural density $1$; its contribution is a self-contained corpus-only
inverse-packing equivalence (Clause (a)) paired with an effective,
zero-Subspace-Theorem, zero-external-paper elementary power law
$D(B) \ll_d B^{-0.056032}$ (Clause (b), boosting the power-law natural-density
exponent by $> 15{,}980\times$ over Nashida's recorded $c'$), plus all-shell
permanent-root escape up to $9/2$ (`3x+d`) and $5^{31}/2^{69}$ (`5x+1`) via
$k_*$-fold Eisenstein multiset uniqueness and occupied-sum binomial entropy
(Clause (c)).

## What it does not give

- Does not prove $D(B) \ll B^{-\gamma}$ with $\gamma > 1$ (which would
  imply `L529`).
- Clause (c) stops at $9/2$ (`3x+d`, where $A/Q = 53/84$ obstructs the
  one-step launch factor) and $5^{31}/2^{69}$ (`5x+1`, returning carry path
  at $H = 2817$); $5 z$ and $8 z$ remain open.

## What was on file and what is new

- **On file:**
  [[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] and
  [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] provided the
  2-adic parity bijection and local cylinder structure, while the
  Vandehey-free entropy-route sections `s02`, `s04`, `s14` provided the
  offset-law and adaptive entropy machinery.
- **New here:** log-free four-density equivalence with tilted-head mass;
  effective zero-external-paper elementary power law $B^{-0.056032}$ via
  in-report Selberg PNT + odd-prime Padé divisor + binary/ternary cubic
  pair-correlation energy $H_3(f)$; and all-shell permanent-root escape
  $< 9/2$ (`3x+d`) and $< 5^{31}/2^{69}$ (`5x+1`).

## Standing

Proved, tier 0 (author-recorded). Zero Alpöge premises, zero Subspace
Theorem, zero Vandehey imports (`L13548`/`L13549` are NOT used; only the
Vandehey-free author-recorded sections `s02`, `s04`, `s14` under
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
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Push the zero-Subspace-Theorem elementary power-law exponent past
  $0.06$ via deeper Base-3 cubic-energy certificates.
