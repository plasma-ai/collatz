---
name: theory/g1_tower/L13691_effective_t23_spacing_lemma
desc: |
  Complete effective T = {2, 3} spacing lemma for log-depth Collatz towers
  from L13653, closing L13682's deferred Remark 1.4 with closed-form recursive
  threshold d_sp(c) and zero rad(m) dependence via place-3 substitution and
  v_3-floor-preserving inner {2, 3}-unit descent.
tags: []
sources: []
id: L13691
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653).
  Let alpha := log_2 3 = 1.5849625007..., let B_Sub(r, R, 1, n) denote the
  L13653 singleBound threshold, and for any real c > 0 set
  t := floor(c / alpha) + 3 >= 3, M(c, t) := c + 2*alpha*(t - 1),
  n_pure := ceil(M(c, t) / alpha), n_out := ceil(M(c, t) / 4), and
  Y_r(B) := exp(4^r * (r + 1)^2 * (1 + ln B)). In the change-of-depth plateau
  setup (depth d -> e := d + 1, M = 2^(d - 6), L = ceil(2*M / d), D = 3^e,
  C = 3^e - 2^e, a = floor(alpha*e) - 2), suppose two distinct weights h and
  h + k (1 <= k <= c*e) pass the plateau test for the same target head Y with
  integers X_1, X_2 each preceded by L true blocks of depth e, yielding
  m := (X_2 - 2^k*X_1) / C in Z with 1 <= m < 2^(c*e + 1) / 3^e,
  S := a*t + max(g_{1, t}, g_{2, t}), z_0 := 2^S * m, and pure {2, 3}-units
  z_i := 3^((i - 1)*e) * 2^(k + S - a*i - g_{1, i}) and
  z_{t + i} := -3^((i - 1)*e) * 2^(S - a*i - g_{2, i}) (1 <= i <= t) obeying
  z_0 + sum_{j=1}^{2*t} z_j = 0 (mod 3^(t*e)).
  (a) POSITIVITY AND UNIFORM HEIGHT BOUNDS: For every e >= 2*t + 2,
  sum_{i=1}^t x_{2, i} < 1/7 < 1 <= m, so z_0 + sum_{j=1}^{2*t} z_j > (6/7)*2^S > 0.
  Moreover, for every nonempty J subset {1, ..., 2*t} with pure {2, 3}-unit
  g_J := gcd_{j in J} |z_j| and every nonempty I subset {1, ..., 2*t} with pure
  {2, 3}-unit g := gcd(z_0, (z_j)_{j in I}), one has v_3(g_J), v_3(g) <= (t - 1)*e
  and log_2 H((z_j / g_J)_{j in J}), log_2 H((z_0 / g, (z_j / g)_{j in I})) <= M(c, t)*e.
  (b) INNER PURE {2, 3}-UNIT CONGRUENCE DESCENT: Define recursively for
  s in {1, ..., 2*t} and B >= 1: e_pure(1, B) := (ln B) / ln 3 and
  e_pure(s, B) := max(e_pure(s - 1, B),
  (ln(s*B) + B_Sub(s, s + 1, 1, n_pure)*(1 + ln B + ln 6)) / ln 3,
  e_pure(s - 1, 2*B*Y_s(B))). Whenever a nonempty J subset {1, ..., 2*t} with
  |J| <= s and nonzero integers |b_j| <= B satisfy W := sum_{j in J} b_j*z_j != 0
  and 3^(t*e) | W, necessarily e <= e_pure(s, B) (via T = {2, 3} only,
  preserving 3^e | (W / g_J) != 0 at every level).
  (c) COMPLETE EFFECTIVE SPACING LEMMA (CLOSING L13682 REMARK 1.4): Define
  recursively for s in {0, ..., 2*t} and A >= 1 (putting r := s + 1):
  e_out(0, A) := max(2*t + 2, (log_2(2*A)) / ((t + 1)*alpha - c)) and
  e_out(s, A) := max(e_out(s - 1, A), e_pure(2*t, 2*A),
  (ln(r*A) + B_Sub(r, r + 1, 1, n_out)*(1 + ln A + ln 6)) / ln 3,
  e_pure(2*t, 2*Y_r(A)), e_out(s - 1, 2*A*Y_r(A))). Put
  d_sp(c) := max(20 + 2*ceil(log_2 t), ceil(e_out(2*t, 1))).
  Then for every depth d >= d_sp(c), no two distinct weights h and h + k with
  1 <= k <= c*(d + 1) can pass the change-of-depth plateau test for the same
  target head Y, with zero dependence on rad(m). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13653, L13677, L13682]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g1_tower/L13691_effective_t23_spacing_lemma

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13691_effective_t23_spacing_lemma/_proof|_proof]]: Complete proof of L13691: positivity and uniform height bounds, inner pure
{2, 3}-unit congruence descent preserving 3^e | (W / g_J) != 0, and outer
place-3 substitution with two-way hyperplane branching yielding explicit
d_sp(c) with zero rad(m) dependence.

[[theory/g1_tower/L13691_effective_t23_spacing_lemma/evidence/_index|evidence/]]: Verification suite for L13691 checking exact block-law congruences in Z_(3),
positivity sum x_{2,i} < 1/7 for e >= 2t + 2, uniform height and v_3(g) <= (t-1)e
invariants, exact Fraction Schmidt products Lambda(u) and Lambda(x) with wild m,
hyperplane branching identities, and concrete parameter recursion for c in {1, 2, 5}.

***

## Significance and scope

`L13682` Clause (c) discharged Displays (4)–(5) of the change-of-depth plateau framework with explicit $d_0 \le 2^{567}$, but explicitly deferred the Spacing Lemma (Remark 1.4 in `L13682`'s Roadmap) because its congruence $m + \sum_{i=1}^t 2^k x_{1,i} - \sum_{i=1}^t x_{2,i} \equiv 0 \pmod{3^{te}}$ contains a non-$\{2, 3\}$-unit positive integer $m < 2^{ce+1}/3^e$ whose radical $\operatorname{rad}(m)$ cannot be absorbed into $T = \{2, 3\}$.

This card completely closes `L13682`'s deferred Remark 1.4 with an explicit closed-form recursive threshold $d_{\mathrm{sp}}(c)$ from `L13653` using **only $T = \{2, 3\}$**:

- **Zero $\operatorname{rad}(m)$ dependence via place-3 substitution:** Replacing coordinate $e_0$ by the congruence form $L_r$ at $v = 3$ makes $|z_0|_\infty |z_0|_2 |L_r(z)|_3 \le (2^S m)\cdot 2^{-S}\cdot 3^{-te} = m\cdot 3^{-te}$, cancelling $2^S$ identically and costing only a single archimedean factor $m$.
- **Exact $v_3$-floor invariant across all descent levels:** Every pure $\{2, 3\}$-unit coordinate $z_j$ satisfies $v_3(z_j) \le (t - 1) e$, so dividing any subset by its gcd preserves $3^e \mid (W / g_J) \ne 0$ at every level $1 \le |J| \le 2t$.
- **Complete two-way hyperplane branching:** Both $y_0 = 0$ (inducting outer size $s \to s - 1$) and $y_0 \ne 0$ (or exact vanishing, substituting into the strictly positive original congruence to enter inner pure $\{2, 3\}$-unit descent) terminate in closed form.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] ([[../library/alpoge_2026_diophantine_statements/effective_subspace|library result page]]) and [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] supply the `singleBound` threshold `B_Sub(r, R, 1, n)` and hyperplane height ceiling `Y_r(B)`.
- [[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_index|L13682]] established the companion explicit threshold `d_0 <= 2^567` for Displays (4)–(5) and recorded the Spacing Lemma as its deferred Remark 1.4, which this card resolves.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13691_effective_t23_spacing_lemma/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only import `L13653`, treated as proved for conditional research while its proof remains unreleased.

## Roadmap

- [ ] Upgrade standing if and when the proof of `L13653` is released and independently verified.
