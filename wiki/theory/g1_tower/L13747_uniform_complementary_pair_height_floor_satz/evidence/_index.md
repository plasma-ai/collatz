---
name: theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/evidence
desc: |
  Zero-assert exact Fraction and 256-bit flint.arb verification suite for
  L13747 checking all four Satz points and non-commensurability, window
  gamma < Gamma(4, 0) and measure exponent < 16, and exact back-substitution
  plus forward hop replay across all 126 oriented prefixes of lengths
  1 <= n <= 6.
tags: []
sources: []
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/evidence

[[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_index|..]]

[[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/evidence/main.py|main.py]]: Exact Fraction and flint.arb verification driver for L13747.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/evidence/main.py
```

Exit status 0 means every check passed. Both default (full) and `--quick` modes
finish in under two seconds using exact Python `int`/`Fraction` arithmetic and
256-bit `flint.arb` ball arithmetic (zero bare `assert`s, zero uncertified
float comparisons).

**What is checked.**

1. **Clause `(a)` — Exact back-substitution, sum/difference identities, and forward hop replay.**
   For every binary orientation $b \in \{0, 1\}^n$ with $1 \le n \le 6$ (all
   $126 = 2 + 4 + 8 + 16 + 32 + 64$ oriented prefixes in full mode; all $30$
   prefixes for $1 \le n \le 4$ in `--quick`), back-substitutes all $2 n$
   literal single hops from terminal banks $0$ and $1$, verifies both the
   $b$-independent complementary sum identity $p_1 + p_2 = \Phi_n$ and the
   exact signed difference $p_1 - p_2 = \Psi_{b, n}$, lifts a positive odd
   integer $M \equiv -\text{partial}(b, 1) \pmod{2^{K_n + 1}}$, and replays
   all $2 n$ ordinary all-even-gap hops forward confirming exact divisibility
   and odd terminal banks at every step.
2. **Clause `(b)` — Exact Satz parameter and exponent verification.**
   Checks $3^{41} c_\ell \in \mathbb{Z} \setminus \{0\}$ for all four slots and
   $c_0 = 3^{41} > \max_\ell |3^{41} c_\ell|$; verifies pairwise
   non-commensurability $\alpha_u / \alpha_v \notin Q^{\mathbb{Z}}$ via exact
   $3$-adic valuations and ratio tests; certifies the rational inequalities
   $3^{17} < 2^{27}$, $65 < (81/10)^2$, $1/18 < (9 - 81/10)/8$, and
   $1 + 1/4 + (7 + 81/10)/(2 - (9 + 81/10)/18) < 16$; and cross-checks
   $\gamma \in (0, 1/18)$, $\gamma < \Gamma(4, 0)$, and
   $1 + \theta(4, 0, \gamma) + 1/4 < 16$ in 256-bit `flint.arb`.

**What the run cannot show.** The published $2$-adic linear independence
measure of Väänänen–Wallisser (1989), Satz (pp. 200–201) is an external input
(read status *claims checked; proof not read*) and is not re-proved by this
driver; the universal conclusion over all infinite sequences $b$ and all $n$
rests on [the proof page](../_proof.md).
