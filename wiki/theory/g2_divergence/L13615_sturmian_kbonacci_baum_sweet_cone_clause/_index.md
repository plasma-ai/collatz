---
name: theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause
desc: |
  Universal single-overlap stammering criterion and cone-clause height floors
  over arbitrary multi-block bases of arbitrary strides for: all characteristic
  Sturmian words (all irrational slopes, all densities, plus finite shifts),
  all Sturmian words of arbitrary slope and intercept at critical/supercritical
  base blocks, all k-bonacci morphic words (k >= 3, all densities), and the
  Baum-Sweet sequence at critical/supercritical base blocks. Effective.
tags: []
sources: []
id: L13615
statement: |
  Keep the cone-clause parameters of L13614: 0 < w <= 1/10, d, d', M >= 100
  with M <= 5 d' <= w d, P = d M >= 500000, B' = beta + 2 + log2(M + 1)
  (B'/P <= 11/10000), alpha_+ = 485/306, delta_+ = 179/306, and c_0(r), c_1(r),
  c_0^+(r), c_1^+(r). Fix a finite alphabet Sigma = {0, ..., m - 1} (m >= 2)
  and nonempty base blocks B_c (c in Sigma) with minimum term (0, 0) in B_c,
  first exponents in [0, f_c] (f_c >= 1), second exponents in [0, q'_c)
  (q'_c >= 1), weight stride lambda_c = d f_c + d' q'_c, v_c = 2^(d' q'_c)
  (2/3)^(d f_c), lambda_max = max_c lambda_c, lambda_min = min_c lambda_c,
  kappa = lambda_max/lambda_min >= 1, and weight homomorphism W(x) = sum_i
  lambda_(x_i). A candidate (Z, S) realizes an infinite word w in Sigma^N at
  modulus P' with origin (a, u) (A = d a, s = d' u) when its terms of weight
  < P' are obtained by shifting B_(w_j) by (F_j, Q_j) = (a + sum_(i < j) f_(w_i),
  u + sum_(i < j) q'_(w_i)) for j >= 0 and retaining all terms of weight < P'.
  (a) Universal single-overlap stammering criterion: if (Z, S) realizes w at
  modulus P and w contains a single overlap V^(r - 1) V' (r >= 3, V' a
  nonempty prefix of V, 1 <= |V'| <= |V|) starting at block j_0 (weight
  W_0 = A + s + W(w[0:j_0])) with copy-(r - 1) start < P and weight span
  Delta = W_after - W_0, then:
  (1) when v_c >= 1 for every c in Sigma,
      Delta < c_0^+(r) alpha_+ z + 2 c_0^+(r) B';
  (2) at arbitrary density (with c_0 = c_0(r), or c_0^+(r) if v_V >= 1),
      Delta - c_0 delta_+ W_0 < c_0 z + 2 c_0 B'.
  (b) Universal characteristic Sturmian cone-clause theorem: for every
  irrational theta in (0, 1) \ Q, its characteristic Sturmian word
  c_theta[m] = floor((m + 2) theta) - floor((m + 1) theta), arbitrary two base
  blocks B_0, B_1 of weights lambda_0, lambda_1, and any integer modulus
  P' >= 40(lambda_0 + lambda_1), every candidate realizing c_theta at modulus
  P' satisfies P' < 2 c_1(3) z + 2 c_0(3) B' (arbitrary a, u) and
  P' < 2 c_0(3)(z + B') (a = u = 0) at all densities, and
  P' < 2 c_1^+(3) z + 8 B' (arbitrary a, u) and P' < 8(z + B') (a = u = 0)
  when v_0, v_1 >= 1. At P' = P >= max(500000, 40(lambda_0 + lambda_1)), this
  certifies z > 0.0234 P (gen) and z > 0.0390 P (a = u = 0) for all v, and
  z > 0.0675 P (gen) and z > 0.1238 P (a = u = 0) for v_0, v_1 >= 1, uniformly
  in theta, lambda_0, lambda_1. For any finite prefix u_pre with
  W_pre = W(u_pre) <= P/32 and P >= max(500000, 80(lambda_0 + lambda_1)),
  every candidate realizing u_pre * c_theta satisfies
  P - (1 + 2 c_0(3) delta_+) W_pre < (1 + 2 c_0(3) alpha_+) z + 4 c_0(3) B',
  certifying z > 0.0113 P at all densities.
  (c) Universal all-Sturmian critical-density theorem: for every irrational
  theta in (0, 1) \ Q, every intercept gamma in R, every lower or upper
  Sturmian word s_(theta, gamma), any two critical/supercritical base blocks
  (v_0, v_1 >= 1), and P >= max(500000, 60 lambda_max), every candidate
  realizing s_(theta, gamma) satisfies
  (4 alpha_+ + 7/(29 kappa)) z > (7/(29 kappa))(P - lambda_max) - 8 B',
  certifying z > 0.0347 P uniformly at kappa = 1.
  (d) Morphic index-0 overlaps (all k-bonacci words, k >= 3) and Baum-Sweet:
  if a non-erasing morphism tau on Sigma* with tau(0) = 0... has fixed point
  u = tau^infinity(0) starting with T_(n_0)^2 * 0 (T_n = tau^n(0), w_n = W(T_n))
  and R_tau = sup_(n >= n_0) w_(n+1)/w_n < infinity, then for
  P >= max(500000, 4 w_(n_0)), every candidate realizing u satisfies
  P < R_tau c_1(3) z + R_tau c_0(3) B' (and P < R_tau c_1^+(3) z + 4 R_tau B'
  if all v_c >= 1). For every k >= 3, the k-bonacci morphism tau_k(i) = 0(i+1)
  (0 <= i <= k - 2), tau_k(k - 1) = 0 satisfies T_(k+1)^2 * 0 < tau_k^infinity(0)
  and w_(n+1) < 2 w_n (n >= k + 1) for every choice of positive weights
  lambda_0, ..., lambda_(k-1), giving R_(tau_k) <= 2 and z > 0.0234 P (all v),
  z > 0.0675 P (all v_c >= 1) once P >= max(500000, 4 w_(k+1)). For the
  Baum-Sweet sequence w_BS over any two critical/supercritical base blocks
  (v_0, v_1 >= 1) and P >= max(500000, 48 lambda_max), every candidate
  satisfies (3 alpha_+ + lambda_0/(12 lambda_max)) z > (lambda_0/(12 lambda_max)) P
  - 6 B', certifying z > 0.0158 P at lambda_0 = lambda_1.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L328
  - L13614
created: 2026-12-07T10:40:00Z
updated: 2026-12-07T10:40:00Z
---

# theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/_proof|_proof]]: Complete proof of L13615: single-overlap stammering criterion, Sturmian
almost-commutativity and universal Branch 1/2 characteristic floor plus
finite shifts, best-approximation all-Sturmian 7/29 overlap lemma, morphic
index-0 overlap criterion for all k-bonacci words, and Baum-Sweet dyadic
zero-run exclusion.

[[theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/evidence/_index|evidence/]]: Exact Python int and Fraction verification for L13615: Sturmian
almost-commutation across 7 CF families, certified numerical floors and
unequal-weight branch stress tests, exhaustive all-Sturmian overlap lemma
verification, synthetic unequal-stride Fibonacci cone candidate, k-bonacci
and Baum-Sweet checks, and Rudin-Shapiro bounded-overlap control.

***

**Every characteristic Sturmian word (all irrational slopes, all densities,
arbitrary two-block strides, plus finite shifts), every Sturmian word of
arbitrary slope and intercept at critical/supercritical base blocks, every
$k$-bonacci morphic word ($k \ge 3$, all densities), and Baum–Sweet at
critical/supercritical base blocks obey explicit linear cone-clause height
floors — pushing far beyond periodic and $b$-Mahler equal-stride languages.**

## Statement

Keep the cone-clause parameters of
[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_index|L13614]]:
$0 < w \le 1/10$, integers $d, d', M \ge 100$ with $M \le 5 d' \le w d$,
$P = d M \ge 500{,}000$, $B' = \beta + 2 + \log_2(M + 1)$
($B'/P \le 11/10000$), $\alpha_+ = 485/306$, $\delta_+ = 179/306$, and
$c_0(r), c_1(r), c_0^+(r), c_1^+(r)$.

**Multi-block cone-clause realization.** Fix a finite alphabet
$\Sigma = \{0, 1, \dots, m - 1\}$ ($m \ge 2$). For each letter $c \in \Sigma$,
fix a nonempty **base block** $\mathcal{B}_c$ of terms $(l, u, c_{\mathrm{coeff}})$
with $0 < c_{\mathrm{coeff}} \le 2^\beta$, minimum term
$(0, 0) \in \mathcal{B}_c$, all first exponents in $[0, f_c]$ ($f_c \ge 1$),
and all second exponents in $[0, q'_c)$ ($q'_c \ge 1$). Put
$\lambda_c := d f_c + d' q'_c$, $v_c := 2^{d' q'_c} q^{d f_c}$,
$\lambda_{\min} := \min_c \lambda_c$, $\lambda_{\max} := \max_c \lambda_c$,
and $\kappa := \lambda_{\max}/\lambda_{\min} \ge 1$. For any finite word
$x \in \Sigma^*$, define the weight homomorphism
$W(x) := \sum_i \lambda_{x_i}$. Given an infinite word
$w = w_0 w_1 \cdots \in \Sigma^{\mathbb{N}}$ and an origin
$(a, u) \in \mathbb{Z}_{\ge 0}^2$ ($A := d a$, $s := d' u$), the candidate
$(Z, S)$ **realizes $w$ over $(\mathcal{B}_0, \dots, \mathcal{B}_{m-1})$**
at modulus $P'$ if the kept terms of $S$ (weight $< P'$) are obtained by
shifting block $\mathcal{B}_{w_j}$ by
$(F_j, Q_j) := \bigl(a + \sum_{i < j} f_{w_i}, u + \sum_{i < j} q'_{w_i}\bigr)$
for every $j \ge 0$ and retaining all terms of weight $< P'$.

**Claim.**

- **(a) Universal single-overlap stammering criterion (arbitrary alphabet
  and arbitrary strides).** Let $(Z, S)$ realize $w \in \Sigma^{\mathbb{N}}$
  over $(\mathcal{B}_0, \dots, \mathcal{B}_{m-1})$ at modulus $P$, and
  suppose $w$ contains a single overlap $V^{r - 1} \cdot V'$ ($r \ge 3$, $V'$
  a nonempty prefix of $V$, $1 \le |V'| \le |V|$) starting at block $j_0$
  (weight $W_0 = A + s + W(w[0 : j_0])$) with copy-$(r - 1)$ start $< P$ and
  weight span $\Delta = W_{\mathrm{after}} - W_0$.
  1. *(All base blocks critical/supercritical: $v_c \ge 1$ for every
     $c \in \Sigma$):* Then
     $\delta d F_{j_0} - d' Q_{j_0} \le \delta A \le \delta z$ automatically
     for every origin $(a, u)$, giving

     $$
     \Delta < c_0^+(r) \alpha_+ z + 2 c_0^+(r) B'. \tag{1}
     $$

  2. *(Arbitrary density):* Putting $c_0 = c_0(r)$ (or $c_0^+(r)$ if
     $v_V \ge 1$),

     $$
     \Delta - c_0 \delta_+ W_0 < c_0 z + 2 c_0 B'
     \qquad (\text{a linear floor whenever } \Delta / W_0 > c_0 \delta_+). \tag{2}
     $$

- **(b) Universal characteristic Sturmian cone-clause theorem (all
  irrational slopes, all densities, arbitrary two blocks, plus finite
  shifts).** Let $\theta \in (0, 1) \setminus \mathbb{Q}$ be any irrational
  slope (bounded or unbounded partial quotients), let
  $c_\theta[m] := \lfloor (m + 2)\theta \rfloor - \lfloor (m + 1)\theta \rfloor$
  ($m \ge 0$) be its characteristic Sturmian word, and let
  $\mathcal{B}_0, \mathcal{B}_1$ be any two base blocks of arbitrary strides
  and weights $\lambda_0, \lambda_1$. For any integer modulus
  $P' \ge 40(\lambda_0 + \lambda_1)$, every candidate $(Z, S)$ realizing
  $c_\theta$ over $(\mathcal{B}_0, \mathcal{B}_1)$ at modulus $P'$ satisfies
  the symbolic additive-$B'$ inequalities below (uniformly in $\theta$,
  $\lambda_0$, $\lambda_1$), and at
  $P' = P \ge \max\bigl(500{,}000, 40(\lambda_0 + \lambda_1)\bigr)$
  ($B'/P \le 11/10000$) these certify:
  - *(All $v$):* $P' < 2 c_1(3) z + 2 c_0(3) B'$ (arbitrary $a, u$) and
    $P' < 2 c_0(3)(z + B')$ ($a = u = 0$), certifying at $P' = P$:

    $$
    z > 0.0234\, P \quad (\text{arbitrary } a, u),
    \qquad
    z > 0.0390\, P \quad (a = u = 0).
    $$

  - *(Critical/supercritical base blocks $v_0, v_1 \ge 1$):*
    $P' < 2 c_1^+(3) z + 8 B'$ (arbitrary $a, u$) and $P' < 8(z + B')$
    ($a = u = 0$), certifying at $P' = P$:

    $$
    z > 0.0675\, P \quad (\text{arbitrary } a, u),
    \qquad
    z > 0.1238\, P \quad (a = u = 0).
    $$

  - *(Finite shifts $u_{\mathrm{pre}} \cdot c_\theta$):* For any finite
    prefix $u_{\mathrm{pre}} \in \{0, 1\}^*$ of weight
    $W_{\mathrm{pre}} := W(u_{\mathrm{pre}}) \le P/32$ and
    $P \ge \max\bigl(500{,}000, 80(\lambda_0 + \lambda_1)\bigr)$, every
    candidate realizing $u_{\mathrm{pre}} \cdot c_\theta$ satisfies
    $P - (1 + 2 c_0(3)\delta_+) W_{\mathrm{pre}} < (1 + 2 c_0(3)\alpha_+) z + 4 c_0(3) B'$,
    certifying $z > 0.0113\, P$ at all densities.

- **(c) Universal all-Sturmian critical-density theorem (all irrational
  slopes and all intercepts).** Let $\theta \in (0, 1) \setminus \mathbb{Q}$
  be any irrational slope, $\gamma \in \mathbb{R}$ any intercept, and
  $s_{\theta, \gamma}[m] := \lfloor (m + 1)\theta + \gamma \rfloor - \lfloor m\theta + \gamma \rfloor$
  ($m \ge 0$, or the upper Sturmian word with $\lceil \cdot \rceil$). Let
  $\mathcal{B}_0, \mathcal{B}_1$ be any two critical/supercritical base
  blocks ($v_0, v_1 \ge 1$) of weight ratio
  $\kappa = \max(\lambda_0, \lambda_1)/\min(\lambda_0, \lambda_1)$. If
  $P \ge \max\bigl(500{,}000, 60\lambda_{\max}\bigr)$, then every candidate
  $(Z, S)$ realizing $s_{\theta, \gamma}$ over
  $(\mathcal{B}_0, \mathcal{B}_1)$ satisfies

  $$
  \left(4 \alpha_+ + \frac{7}{29 \kappa}\right) z
  > \frac{7}{29 \kappa}(P - \lambda_{\max}) - 8 B'. \tag{3}
  $$

  In particular, for equal-weight blocks ($\kappa = 1$), $z > 0.0347\, P$
  uniformly over all $\theta \in (0, 1) \setminus \mathbb{Q}$ and all
  $\gamma \in \mathbb{R}$.

- **(d) Morphic index-$0$ overlaps (all $k$-bonacci words, $k \ge 3$) and
  Baum–Sweet.**
  - *(General morphic criterion):* Let $\tau: \Sigma^* \to \Sigma^*$ be any
    non-erasing morphism with $\tau(0) = 0 \cdots$, fixed point
    $u = \tau^\infty(0)$, and iterates $T_n := \tau^n(0)$
    ($w_n := W(T_n)$). Suppose there exists $n_0 \ge 0$ such that $u$ starts
    with $T_{n_0}^2 \cdot 0$, and put
    $R_\tau := \sup_{n \ge n_0} w_{n+1}/w_n \le \max_{c \in \Sigma} W(\tau(c))/\lambda_c < \infty$.
    Then for every $P \ge \max(500{,}000, 4 w_{n_0})$, every candidate
    realizing $u$ over $(\mathcal{B}_0, \dots, \mathcal{B}_{m-1})$ satisfies
    $P < R_\tau c_1(3) z + R_\tau c_0(3) B'$ (and
    $P < R_\tau c_1^+(3) z + 4 R_\tau B'$ if all $v_c \ge 1$).
  - *(All $k$-bonacci words, $k \ge 3$):* For every integer $k \ge 3$, the
    $k$-bonacci morphism $\tau_k(i) = 0(i + 1)$ ($0 \le i \le k - 2$),
    $\tau_k(k - 1) = 0$ (including 3-letter Arnoux–Rauzy Tribonacci at
    $k = 3$) satisfies $T_{k+1}^2 \cdot 0 \prec \tau_k^\infty(0)$ and
    $w_{n+1} < 2 w_n$ for all $n \ge k + 1$ for every choice of positive
    weights $\lambda_0, \dots, \lambda_{k-1}$, giving $R_{\tau_k} \le 2$ and
    the exact uniform floors of clause (b) ($z > 0.0234\, P$ all $v$,
    $z > 0.0675\, P$ at $v_c \ge 1$) once
    $P \ge \max(500{,}000, 4 w_{k+1})$.
  - *(Baum–Sweet at critical/supercritical base blocks):* Let
    $w_{\mathrm{BS}}[n] \in \{0, 1\}$ ($n \ge 0$) be the Baum–Sweet sequence
    ($1$ iff the binary expansion of $n$ contains no maximal run of zeros of
    odd length; $w_{\mathrm{BS}}[0] = 1$). For any two critical/supercritical
    base blocks ($v_0, v_1 \ge 1$) and
    $P \ge \max(500{,}000, 48\lambda_{\max})$, every candidate realizing
    $w_{\mathrm{BS}}$ satisfies

    $$
    \left(3 \alpha_+ + \frac{\lambda_0}{12 \lambda_{\max}}\right) z
    > \frac{\lambda_0}{12 \lambda_{\max}} P - 6 B', \tag{4}
    $$

    certifying $z > 0.0158\, P$ when $\lambda_0 = \lambda_1$.

## What it says

**Extends cone-clause exclusions to uncountably many aperiodic non-Mahler
languages over arbitrary multi-block strides.** Combining
[[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_index|L13614]]'s
overlap $r = 3$ floor with term-level local carry-restart converts a single
large overlap factor $V^2 \cdot V'$ inside any multi-block realization into
an explicit linear height floor — without equal-stride assumptions, without
periodicity, and without Mahler functional equations. Characteristic Sturmian
words (uncountably many irrational slopes $\theta$, bounded or unbounded
partial quotients) and all $k$-bonacci morphic words ($k \ge 3$) possess
index-$0$ overlaps at every weight scale with growth ratio $\le 2$, giving
uniform floors independent of both the word and the block weights. For
arbitrary-intercept Sturmian words and Baum–Sweet, interior overlaps of
linear length supply uniform floors for every critical/supercritical block
pair.

## What it does not give

- **Rudin–Shapiro bounded-overlap boundary.** Unlike Sturmian, $k$-bonacci,
  and Baum–Sweet words, the Rudin–Shapiro sequence has bounded maximum
  overlap length $11$ (verified on the first $1500$ symbols, so
  $\mathrm{cov}/L \le 11/L \to 0$). Rudin–Shapiro lies genuinely outside this
  theorem, marking an exact boundary of overlap-based cone-clause exclusions.
- **Arbitrary-intercept Sturmian and Baum–Sweet require $v_c \ge 1$.** An
  interior overlap starting at weight $W_0$ incurs the prefix penalty
  $-c_0 \delta_+ W_0$ in (2) when base blocks can be subcritical ($v_c < 1$).
- **Does not exclude unstructured words.** Covers prescribed overlap-rich
  symbolic languages, not arbitrary cone-clause candidates or the open gap
  floor.

## What was on file and what is new

- **On file:** cone-clause exclusions in the corpus covered periodic blocks
  and equal-stride algebraic/automatic sequences.
- **New here:** universal single-overlap stammering criterion over arbitrary
  alphabets and strides, universal characteristic Sturmian floor for all
  irrational slopes and all densities (plus finite shifts), universal
  all-Sturmian critical-density floor via a self-contained $7/29$
  best-approximation overlap lemma, morphic index-$0$ overlap theorem for all
  $k$-bonacci words ($k \ge 3$), and Baum–Sweet critical-density floor.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is filed
in the corpus, and no Lean proof covers this claim. An independent second
reader audited every step (including the $n = 0$ truncation branch in clause
(b), general modulus $P' \ge 40(\lambda_0 + \lambda_1)$, $q_n \ge 4$ in
clause (c), and $R_{\tau_k} \le 2$ in clause (d), `refutation-failed`).

**Dependency roles.**

- [[theory/g2_divergence/L13614_overlap_repeated_block_cone_clause/_index|L13614 (tier 0)]]:
  supplies the overlap $r = 3$ repeated-block height floor at general modulus
  $P'$ and term-level local carry-restart.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]:
  underlying Diophantine measure consumed through `L13614`.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13615_sturmian_kbonacci_baum_sweet_cone_clause/evidence/main.py

## Roadmap

- [ ] File an independent verification record under `docs/verification.md` to
  promote alongside `L13614`.
- [ ] Investigate whether overlap-free or bounded-overlap sequences such as
  Rudin–Shapiro admit a multi-block cone-clause floor via non-overlap
  methods.
