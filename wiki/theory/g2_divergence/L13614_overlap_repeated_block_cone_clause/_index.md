---
name: theory/g2_divergence/L13614_overlap_repeated_block_cone_clause
desc: |
  Sharp r >= 4 and overlap r = 3 (V^2 v_0) repeated-block cone-clause height
  floors at general modulus P' via L328 carry distinctness (no Case-2
  fallback), term-level local carry-restart immune to shared boundary columns,
  and piecewise-periodic s-block upgrade down to r_min = 3 and r_min = 4.
  Effective.
tags: []
sources: []
id: L13614
statement: |
  Put q = 2/3, alpha = log2 3, delta = alpha - 1, alpha_+ = 485/306 > alpha,
  and delta_+ = 179/306 > delta. Fix 0 < w <= 1/10 and integers d, d', M >= 100
  with M <= 5 d' <= w d (so d >= 5000, beta = w d <= d/10, P = d M >= 500000,
  and B' = beta + 2 + log2(M + 1) satisfies B'/P <= 11/10000). A cone-clause
  candidate without height at integer modulus P' >= 1 consists of an integer
  Z >= 1 (z = log2 Z) and a polynomial S(X, Y) = sum_(j=1)^K c_j X^(l_j) Y^(u_j)
  with integers 0 < c_j <= 2^beta, nondecreasing 0 <= l_j <= M, strictly
  increasing u_j >= 0, cone condition d' u_j <= delta d l_j + z, and
  Z + S(q^d, 2^(d')) in 2^(P') Z_(2); term (l_j, u_j) has weight d l_j + d' u_j.
  For any integer r >= 3, set
    c_0(r) = 1 + alpha_+ r / (r - 1 - alpha_+),
    c_1(r) = 1 + alpha_+ + alpha_+^2 r / (r - 1 - alpha_+),
    c_0^+(r) = 1 + r / (r - 2),
    c_1^+(r) = 1 + alpha_+ + r alpha_+ / (r - 2).
  (a) Sharp r >= 4 and overlap r = 3 repeated-block floor: let B be a nonempty
  block of terms with minimum term (a, u) in B, first exponents in [a, a + f]
  (f >= 1), and second exponents in [u, u + q') (q' >= 1). Put A = d a,
  s = d' u, k = d f, t = d' q', v = 2^t q^k. Suppose (Z, S) has modulus P' >= 1
  and consists of copies 0, ..., r - 2 of B shifted by i(f, q') plus a nonempty
  part of copy r - 1 shifted by (r - 1)(f, q') (r >= 3), such that copy r - 1
  contains a term of weight < P', and when r = 3 copy 2 contains the shifted
  leading term (a + 2 f, u + 2 q') of weight A + s + 2(k + t) < P'. Then:
  (1) All v: P' < c_1(r) z + c_0(r) B' (arbitrary A, s >= 0), and
      P' < c_0(r) (z + B') when A = s = 0 (at P' = P: z > 0.0475 P gen /
      0.0791 P at A = s = 0 for r = 3; z > 0.1026 P gen / 0.1813 P at A = s = 0
      for r = 4);
  (2) Critical/supercritical v >= 1 (t >= delta k): P' < c_1^+(r) z + c_0^+(r) B'
      (arbitrary A, s >= 0), and P' < c_0^+(r) (z + B') when A = s = 0
      (at P' = P: z > 0.1356 P gen / 0.2488 P at A = s = 0 for r = 3;
      z > 0.1731 P gen / 0.3322 P at A = s = 0 for r = 4).
  (b) Term-level local carry-restart: for any candidate (Z, S) of modulus P
  and any contiguous term slice 1 <= t_0 <= t_1 <= K with weights
  W_0 = d l_(t_0) + d' u_(t_0) < P and d l_(t_1) + d' u_(t_1) < P, put
  W_after = min(P, d l_(t_1 + 1) + d' u_(t_1 + 1)) (or P if t_1 = K),
  Delta = W_after - W_0 >= 1, and Sigma_before = Z + sum_(j < t_0) c_j q^(d l_j) 2^(d' u_j).
  Then Z_tilde = 3^(d l_(t_0)) Sigma_before / 2^(W_0) is a positive integer with
  z + delta d l_(t_0) - d' u_(t_0) <= log2 Z_tilde < z + delta d l_(t_0) - d' u_(t_0) + B',
  shifting slice t_0..t_1 by (-l_(t_0), -u_(t_0)) gives a valid candidate
  (Z_tilde, S_tilde) of modulus Delta with a' = u' = 0 and all weights < Delta,
  and if t_0..t_1 is an r-copy repeated block as in (a) (r >= 3),
    Delta < c_0 (z + delta d l_(t_0) - d' u_(t_0)) + 2 c_0 B'
  (with c_0 = c_0(r) in general and c_0 = c_0^+(r) when v >= 1).
  (c) Piecewise-periodic s-block upgrade: if the kept terms (weight < P) of
  (Z, S) partition into s >= 1 consecutive repeated-block segments of copy
  counts r_m >= r_min >= 3 (each r_m = 3 segment containing copy 2's leading
  term), put c_0 = c_0(r_min), c_1 = c_1(r_min), and lambda = 1 + c_0 delta_+.
  Then P < (lambda^(s - 1) c_1 + (lambda^(s - 1) - 1)/delta_+) z +
  (lambda^(s - 1) + 2(lambda^(s - 1) - 1)/(c_0 delta_+)) c_0 B' in general
  (z > 0.0205 P at r_min = 4, s = 2), and under critical segment boundaries
  d' u_(t_0^(m)) >= delta d l_(t_0^(m)) (m >= 2),
  P < (c_1 + (s - 1) c_0) z + (2 s - 1) c_0 B' (z > 0.0647 P at r_min = 4,
  s = 2; z > 0.0870 P for v_m >= 1 at r_min = 3, s = 2).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L328
created: 2026-12-07T10:35:00Z
updated: 2026-12-07T10:35:00Z
---

# theory/g2_divergence/L13614_overlap_repeated_block_cone_clause

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_proof|_proof]]: Complete proof of L13614: inline carry-distinctness lemma via L328,
unconditional elimination of L_0 = 0 for all r >= 3 across all three block
geometries, sharp all-v and v >= 1 bounds, term-level local carry-restart,
and piecewise-periodic s-block recurrence.

[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/evidence/_index|evidence/]]: Exact Python int, Fraction, and 60-digit mpmath verification for L13614:
carry-distinctness thresholds at d = 5000, B'/P <= 11/10000, all r-table
constants, piecewise s-block floors, and synthetic integer checks of overlap
r = 3 across all four subcases plus shared-column term-level carry-restart.

***

**Sharp repeated-block cone-clause height floors hold all the way down to
overlap $r = 3$ ($V^2 \cdot v_0$) and $r = 4$ copies at arbitrary modulus $P'$
with zero Case-2 fallback, paired with a term-level local carry-restart
immune to shared boundary columns and an $r_{\min} \in \{3, 4\}$
piecewise-periodic $s$-block floor — depending solely on `L328` (tier 1).**

## Statement

Put $q = 2/3$, $\alpha = \log_2 3$, $\delta = \alpha - 1 = \log_2(3/2)$, and
let $\mathbb{Z}_{(2)}$ be the ring of rationals with odd denominator. From
$2^{1054} < 3^{665}$ and $3^{306} < 2^{485}$,

$$
\alpha_- := \frac{1054}{665} < \alpha < \frac{485}{306} =: \alpha_+,
\qquad
\delta_- := \frac{389}{665} < \delta < \frac{179}{306} =: \delta_+.
$$

Fix $0 < w \le 1/10$ and integers $d, d', M \ge 100$ with
$M \le 5 d' \le w d$ (hence $d \ge 50 d' \ge 5000$, $\beta := w d \le d/10$,
$P := d M \ge 500{,}000$, and $B' := \beta + 2 + \log_2(M + 1)$, which
satisfies $B'/P \le 11/10000$ and $(M + 2) 2^{\beta + 1} \le 2^{B'}$). A
**cone-clause candidate without height** at integer modulus $P' \ge 1$
consists of an integer $Z \ge 1$ ($z := \log_2 Z$) and a polynomial
$S(X, Y) = \sum_{j=1}^K c_j X^{l_j} Y^{u_j}$ with integers
$0 < c_j \le 2^\beta$, nondecreasing first exponents $0 \le l_j \le M$,
strictly increasing second exponents $u_j \ge 0$, the **cone condition**
$d' u_j \le \delta d l_j + z$ for every term, and
$Z + S(q^d, 2^{d'}) \in 2^{P'} \mathbb{Z}_{(2)}$. The **weight** of term
$(l_j, u_j)$ is $d l_j + d' u_j$.

For every integer $r \ge 3$, define

$$
c_0(r) := 1 + \frac{\alpha_+ r}{r - 1 - \alpha_+},
\qquad
c_1(r) := 1 + \alpha_+ + \frac{\alpha_+^2 r}{r - 1 - \alpha_+},
$$

$$
c_0^+(r) := 1 + \frac{r}{r - 2},
\qquad
c_1^+(r) := 1 + \alpha_+ + \frac{r \alpha_+}{r - 2}.
$$

**Claim.**

- **(a) Sharp $r \ge 4$ and overlap $r = 3$ repeated-block floor (general
  modulus $P' \ge 1$).** Let $\mathcal{B}$ be a nonempty block of terms with
  minimum first exponent $a = a_{\min} \ge 0$, minimum second exponent
  $u = u_{\min} \ge 0$ (hence $(a_{\min}, u_{\min}) \in \mathcal{B}$), all
  first exponents in $[a, a + f]$ ($f \ge 1$), and all second exponents in
  $[u, u + q')$ ($q' \ge 1$). Put $A := d a$, $s := d' u$, $k := d f$,
  $t := d' q'$, and $v := 2^t q^k = 2^{t - \delta k}$. Let $(Z, S)$ be a
  cone-clause candidate of modulus $P' \ge 1$ consisting of copies
  $0, 1, \dots, r - 2$ of $\mathcal{B}$ shifted by $i(f, q')$ plus a nonempty
  part of copy $r - 1$ shifted by $(r - 1)(f, q')$ ($r \ge 3$). Assume that:
  1. copy $r - 1$ contains at least one term of weight $< P'$, and
  2. when $r = 3$, copy $2$ contains the shifted leading term
     $(a_{\min} + 2 f, u_{\min} + 2 q')$ of weight $A + s + 2(k + t) < P'$
     (automatic for all $r \ge 4$, where copy $2$ is a full copy).

  Then:
  1. *(All $v$):* $P' < c_1(r) z + c_0(r) B'$ for arbitrary $A, s \ge 0$, and
     $P' < c_0(r)(z + B')$ when $A = s = 0$.
  2. *(Critical/supercritical $v \ge 1$, i.e. $t \ge \delta k$):*
     $P' < c_1^+(r) z + c_0^+(r) B'$ for arbitrary $A, s \ge 0$, and
     $P' < c_0^+(r)(z + B')$ when $A = s = 0$.

  At the standard modulus $P' = P = d M \ge 500{,}000$ ($B'/P \le 11/10000$),
  this certifies:

  | $r$ | $c_0(r)$ ($\le$) | $c_1(r)$ ($\le$) | All-$v$ $z/P >$ (gen / $A = 0$) | $c_0^+(r)$ (exact) | $c_1^+(r)$ ($\le$) | $v \ge 1$ $z/P >$ (gen / $A = 0$) |
  | ---: | ---: | ---: | :---: | ---: | ---: | :---: |
  | $3$ (overlap) | $12.457$ | $20.744$ | $0.0475$ / $0.0791$ | $4$ | $7.340$ | $0.1356$ / $0.2488$ |
  | $4$ | $5.481$ | $9.687$ | $0.1026$ / $0.1813$ | $3$ | $5.755$ | $0.1731$ / $0.3322$ |
  | $5$ | $4.282$ | $7.786$ | $0.1278$ / $0.2324$ | $8/3$ | $5.227$ | $0.1907$ / $0.3738$ |
  | $9$ | $3.224$ | $6.110$ | $0.1631$ / $0.3091$ | $16/7$ | $4.623$ | $0.2157$ / $0.4363$ |
  | $17$ | $2.870$ | $5.548$ | $0.1796$ / $0.3474$ | $32/15$ | $4.382$ | $0.2277$ / $0.4676$ |
  | $\to \infty$ ($B'/P \to 0$) | $1 + \alpha$ | $1 + \alpha + \alpha^2$ | $0.1961$ / $0.3868$ | $2$ | $1 + 2\alpha$ | $0.2398$ / $0.5000$ |

- **(b) Term-level local carry-restart (immune to shared boundary columns).**
  Let $(Z, S)$ be any candidate of modulus $P$ with terms ordered by strictly
  increasing second exponent as $(l_1, u_1), \dots, (l_K, u_K)$. Pick any
  contiguous term slice $1 \le t_0 \le t_1 \le K$ with
  $W_0 := d l_{t_0} + d' u_{t_0} < P$ and $d l_{t_1} + d' u_{t_1} < P$. Put
  $W_{\mathrm{after}} := \min(P, d l_{t_1 + 1} + d' u_{t_1 + 1})$ (or $P$ if
  $t_1 = K$), $\Delta := W_{\mathrm{after}} - W_0 \ge 1$, and
  $\Sigma_{\mathrm{before}} := Z + \sum_{j < t_0} c_j q^{d l_j} 2^{d' u_j}$.
  Then:
  1. $\widetilde{Z} := 3^{d l_{t_0}} \Sigma_{\mathrm{before}} / 2^{W_0}$ is a
     positive integer satisfying

     $$
     z + \delta d l_{t_0} - d' u_{t_0}
     \le \log_2 \widetilde{Z}
     < z + \delta d l_{t_0} - d' u_{t_0} + B'.
     $$

  2. Shifting every term $(l_j, u_j)$ ($t_0 \le j \le t_1$) to
     $(l_j - l_{t_0}, u_j - u_{t_0})$ defines a valid cone-clause candidate
     $(\widetilde{Z}, \widetilde{S})$ of modulus $\Delta$ with $a' = u' = 0$
     and every term of $\widetilde{S}$ of weight $< \Delta$.
  3. Whenever the slice $t_0 \dots t_1$ forms an $r$-copy repeated block as
     in (a) ($r \ge 3$, with copy $2$'s leading term present if $r = 3$),

     $$
     \Delta < c_0\bigl(z + \delta d l_{t_0} - d' u_{t_0}\bigr) + 2 c_0 B',
     $$

     with $c_0 = c_0(r)$ in general and $c_0 = c_0^+(r)$ when $v \ge 1$.

- **(c) Piecewise-periodic $s$-block upgrade to $r_{\min} = 4$ (and
  $r_{\min} = 3$ overlaps).** If the kept terms of $(Z, S)$ (weight $< P$)
  partition into $s \ge 1$ consecutive repeated-block segments of copy counts
  $r_m \ge r_{\min} \ge 3$ (with copy $2$'s leading term present whenever
  $r_m = 3$), put $c_0 := c_0(r_{\min})$, $c_1 := c_1(r_{\min})$, and
  $\lambda := 1 + c_0 \delta_+$. Then:
  - *(General density):*
    $P < \bigl(\lambda^{s - 1} c_1 + \frac{\lambda^{s - 1} - 1}{\delta_+}\bigr) z + \bigl(\lambda^{s - 1} + 2 \frac{\lambda^{s - 1} - 1}{c_0 \delta_+}\bigr) c_0 B'$
    (at $r_{\min} = 4, s = 2$: $\lambda < 4.2059$, $z > 0.0205 P$).
  - *(Critical/supercritical segment boundaries
    $d' u_{t_0^{(m)}} \ge \delta d l_{t_0^{(m)}}$ for $m \ge 2$):*
    $P < \bigl(c_1 + (s - 1) c_0\bigr) z + (2 s - 1) c_0 B'$ (at
    $r_{\min} = 4, s = 2$: $z > 0.0647 P$; with $v_m \ge 1$ at
    $r_{\min} = 3, s = 2$: $z > 0.0870 P$).

## What it says

**Unlocks overlap $r = 3$ and $r = 4$ with zero Case-2 blowup.** Because
copy $r - 1$ carries a kept term of weight $< P'$, the truncation weight
$W = A + s + (r - 1)(k + t)$ automatically satisfies $W < P'$, leaving all of
copies $0, \dots, r - 2$ plus copy $2$'s leading term intact below $P'$. That
single leading term suffices to construct two equal carries $H_{\mathrm{end}}$
whenever $L_0 = Z(1 - v) + U = 0$, contradicting carry distinctness from
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] across all
three block-column geometries (1-column, disjoint multi-column, and
overlapping-boundary multi-column) for every $r \ge 3$.

**Term-level carry-restart removes boundary-column friction.** Slicing by
term index $t_0$ rather than column boundary works even when a periodic factor
begins mid-column, while preserving every shifted term strictly below modulus
$\Delta = W_{\mathrm{after}} - W_0$. Together with overlap $r = 3$, this
supplies the exact engine behind
[[theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/_index|L13615]]'s
universal Sturmian, $k$-bonacci, and Baum–Sweet cone-clause exclusions.

## What it does not give

- **Requires $r \ge 3$ (at least $V^2 \cdot v_0$).** Two full copies ($V^2$,
  without copy $2$'s leading term) do not supply the third-copy carry needed
  to rule out $L_0 = 0$ via carry distinctness.
- **Structured blocks only.** Covers repeated blocks and piecewise-periodic
  $s$-block candidates, not arbitrary unstructured cone-clause candidates.
- **Positivity premise.** Requires $c_j > 0$ and $Z \ge 1$ ($z = \log_2 Z$),
  so $n = -1$ ($Z = 0$) and negative cycles are excluded at the premise.

## What was on file and what is new

- **On file:**
  [[research/g2_divergence/growth_ceiling_l984/cone_clause_repeated_columns|the repeated-column cone-clause report]]
  treated repeated columns via a Case-2 fallback bound.
- **New here:** unconditional elimination of $L_0 = 0$ all the way down to
  overlap $r = 3$ ($V^2 \cdot v_0$) and $r = 4$ at general modulus $P'$
  (sharp constants $c_0(r), c_1(r), c_0^+(r), c_1^+(r)$ with zero Case-2
  blowup), term-level local carry-restart immune to shared boundary columns,
  and the $r_{\min} \in \{3, 4\}$ piecewise-periodic $s$-block upgrade,
  depending solely on `L328` (tier 1).

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is filed
in the corpus, and no Lean proof covers this claim. An independent second
reader audited every step (including the $k_0 = 0$ carry-distinctness edge
case and the $d = 5000$ threshold $720(d + 1) d^{26.6} < 2^{349} \ll 2^{4500}$,
`refutation-failed`).

**Dependency roles.**

- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]:
  supplies Rhin's effective linear-form bound
  $|s_0 - \alpha k_0| > 1/(360 k_0^{13.3})$ used in the inline carry
  distinctness lemma and in Subcase 1 ($1$-column block) of clause (a).

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/evidence/main.py

## Roadmap

- [ ] File an independent verification record under `docs/verification.md` to
  promote to tier 1 (all dependencies are already tier 1).
- [ ] Combine with non-overlap obstructions to test whether $V^2$ (squares
  without a leading third-copy overlap) admits an independent height floor.
