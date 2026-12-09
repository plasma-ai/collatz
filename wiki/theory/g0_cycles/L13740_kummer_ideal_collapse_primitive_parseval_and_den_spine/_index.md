---
name: theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine
desc: |
  Four cycle-denominator theorems: inhomogeneous Kummer ideal collapse
  I = (F, beta) = (d, beta) and |Nm(f*)| = d [I : fR] (with 187/5 witness
  pi = 1 + alpha^2); primitive deep-cell vacuity, Mobius primitive reduction,
  and unsigned Parseval floor >= 2^((0.05004... - o(1)) n); binomial germ
  denominator detector with Eisenstein degree q and rank-1 integer collapse;
  and the 29,318x reduced-cell DEN spine upgrade (C/c < 2.1828e8 under (H68),
  < 95.19 / < 465.1 unconditionally).
tags: []
sources: []
id: L13740
statement: |
  Use the shortcut map T(x) = x/2 (even numerator), (3x + 1)/2 (odd numerator)
  on positive rationals with odd denominator, and put theta := log_2 3. For a
  binary word w of length n >= 1 and odd-step weight K >= 1 with nonzero
  conductor Delta := 2^n - 3^K and D := |Delta|, write rho(w) for its cycle
  numerator, d := gcd(D, rho(w)), q(w) := D / d, eta := n - K theta, and
  g := gcd(n, K). Let (H68) (resp. (H71)) denote the hypothesis that every
  positive integer below 2^68 (resp. 2^71) reaches 1 under T.
  (a) INHOMOGENEOUS KUMMER IDEAL COLLAPSE AND 187/5 WITNESS: Assume
  gcd(n, K) = 1, rotate w to begin with 1 with odd positions
  0 = E_0 < ... < E_(K-1) < n, set alpha := 2^(1/K) > 0, R := Z[1/2][alpha],
  beta := alpha^n - 3 in R, and F := sum_(i=0)^(K-1) alpha^(K E_i - n i) in R.
  Then the evaluation map phi : R -> Z/D Z (alpha |-> 3^u 2^v mod D for
  u n + v K = 1) induces an isomorphism R / beta R ~= Z/D Z sending F to
  3^(1 - K) rho(w) mod D, so the inhomogeneous ideal collapses to
    I := F R + beta R = d R + beta R.
  For every nonzero f = sum_(j=0)^(K-1) f_j alpha^j in I (including every
  nonzero h F + beta G with h, G in R), normalizing f* := alpha^(-v(f)) f
  with v(f) := min_j(K v_2(f_j) + j) yields f* in Z[alpha] with odd constant
  term and exact norm-index identity
    |Nm_(Q(alpha)/Q)(f*)| = d [I : f R].
  Hence |Nm(f*)| < D iff [I : f R] < q(w) (impossible when q(w) = 1), and a
  nonzero f in R lies in I iff the additive order of phi(f) in Z/D Z divides
  q(w). Concretely, on the 187/5 cycle in cell (27, 17) (D = 5077565 =
  5 * 1015513, q = 5, d = 1015513), pi := 1 + alpha^2 has Nm(pi) = 5 and
  divides beta in Z[alpha], and f := beta / pi in Z[alpha] has odd constant
  term 1, |Nm(f*)| = 1015513 = D/5, and f R = (D/5, beta), so f in I_w iff
  5 | q(w) across cell (27, 17) (certifying 5 | q on 187/5).
  (b) PRIMITIVE DEEP-CELL VACUITY, MOBIUS REDUCTION, AND PARSEVAL FLOOR:
  (b1) By L13628(1a) (eta < 0.99254 < 1 unconditionally), no primitive parity
  word of any nontrivial positive integer T-cycle lies in a deep cell
  (D = 2^n - 3^K >= 2^(n-1), equivalently eta >= 1).
  (b2) For all integers n > K >= 1 with D = 2^n - 3^K > 0, let H(n, K) and
  H_p(n, K) count closing words (D | rho(w)) in W(n, K) and in its primitive
  subset W_p(n, K) (N_p := |W_p(n, K)| in [n, binom(n, K)]). Then
    H_p(n, K) = sum_(r | g) mu(r) H(n/r, K/r)
              = n * #{positive integer T-cycles of least period n and weight K}.
  (b3) Putting mu_hat_p(h) := N_p^(-1) sum_(w in W_p(n, K)) exp(2 pi i h rho(w) / D),
  every cell (n, K) with 1 <= K < n and D = 2^n - 3^K > 0 satisfies
    sum_(h=1)^(D-1) |mu_hat_p(h)| >= sum_(h=0)^(D-1) |mu_hat_p(h)|^2 - 1
                                  >= D / N_p - 1 >= D / binom(n, K) - 1.
  In every positive-window cell (0 < n - K theta < 1, K >= 1), L328 gives
    sum_(h=1)^(D-1) |mu_hat_p(h)| > 2^((1 - h_2(1/theta)) n) / (1440 n^(133/10)) - 1,
  where h_2(p) = -p log_2 p - (1 - p) log_2(1 - p) and
  1 - h_2(1/theta) = 0.050044... > 0.05004 > 0.014771... = 1 - h_2(4/7).
  (c) BINOMIAL GERM DENOMINATOR DETECTOR AND RANK-1 INTEGER COLLAPSE: On any
  positive rational T-cycle with odd states x_i = a_i / q (0 <= i < K,
  gcd(a_i, q) = 1, gcd(q, 6) = 1) and halving exponents e_i >= 1
  (2^(e_i) x_(i+1) = 3 x_i + 1), the formal binomial power series
  G_i(z) := (1 + z)^(x_i) = sum_(j=0)^infinity binom(x_i, j) z^j (formal
  power series in z over Q)
  satisfy: (i) G_(i+1)(z)^(2^(e_i)) = (1 + z) G_i(z)^3; (ii) for every prime
  p | q and every integer j >= 0, v_p(binom(x_i, j)) = -j v_p(q) - v_p(j!)
  (detecting p = 5 on 23/5 and 187/5, p = 29 on 3811/29, and p = 7 with
  v_7(343) = 3 on the period-149 cycle 177337/343); and (iii) for every i,
  [Q(z)(G_i) : Q(z)] = [Q(z)(G_0, ..., G_(K-1)) : Q(z)] = q (by Eisenstein's
  criterion on Y^q - (1 + z)). On every positive integer cycle (q = 1), every
  G_i is a polynomial in Z[z] and the generated field has degree 1 over Q(z)
  for every period.
  (d) SHARP REDUCED-CELL DEN ACCEPTANCE SPINE UPGRADE: Let C be any nontrivial
  positive integer T-cycle of least period n, odd count K, g = gcd(n, K), and
  reduced coprime cell (p, k) := (n/g, K/g). By exact g-cancellation in
  L3(iii) (x_min < x_ub(p, k) := k / (3 (p - k theta) ln 2)) and best
  one-sided approximation:
  (d1) Unconditionally (via L13628(1a): x_min >= 2^24, eta < 0.99254),
  (p, k) satisfies k >= 12276 and p >= 19457 (semi(7+18) = (19457, 12276) is
  the first cell passing the stated L3(iii) test; no cycle is claimed there).
  Combining with L328 forces p / log_2(2 g p) > 95.19,
  p / (log_2(2 g p))^2 > 0.465, and p / (log_2(2 g p))^4 > 1.11 * 10^(-5);
  combining with the certified continued-fraction bound a_r <= 8228 for
  1 <= r <= 4747 (q_4747 > 2^8192) and L13505(b) forces
  p / log_2(2 g p) > 465.1, p / (log_2(2 g p))^2 > 11.12, and
  p / (log_2(2 g p))^4 > 6.35 * 10^(-3).
  (d2) Under (H68) (via L13628(1b): x_min >= 2^68, eta < 0.15091), (p, k)
  satisfies k >= 72057431991 and p >= 114208327604 (semi(21+1) =
  (114208327604, 72057431991) is the first cell passing the conditional test,
  without external cycle-length bounds; no cycle is claimed there).
  Combining with L328 forces p / log_2(2 g p) > 2.1828 * 10^8 (more than
  29318x the uncancelled reduced-cell minimum 7445.363351... at
  (301994, 190537) and more than 87314x the baseline threshold 2500),
  p / (log_2(2 g p))^2 > 4.172 * 10^5, and p / (log_2(2 g p))^4 > 1.524;
  combining with certified CF-8228 and L13505(b) forces
  p / log_2(2 g p) > 1.3583 * 10^9, p / (log_2(2 g p))^2 > 1.6155 * 10^7, and
  p / (log_2(2 g p))^4 > 2285.2. (Under (H71) and L13628(1c), the least
  surviving reduced cell remains semi(21+1), raising the L328 linear floor to
  > 2.1835 * 10^8 and the CF-8228 + L13505(b) linear floor to
  > 1.3611 * 10^9.)
  Consequently, any denominator floor log_2 q(w) >= c (n/g) - C log_2(2 n)
  (or q(w) = 1 => n/g <= C (log_2(2 n))^d) on primitive positive-window words
  with C/c (resp. C) at or below the corresponding bound excludes all
  nontrivial positive integer T-cycles (unconditionally in (d1), or under
  (H68)/(H71) in (d2)).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L3
  - L328
  - L13505
  - L13628
created: 2026-12-09T02:25:31Z
updated: 2026-12-09T02:25:31Z
---

# theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_proof|_proof]]: Proof of L13740: cyclic-quotient collapse of inhomogeneous Kummer ideals and exact norm-index identity (with explicit 187/5 factorization), primitive deep-cell vacuity with Mobius inversion and explicit Parseval floor, Eisenstein field degree of binomial germs, and g-cancelled reduced-cell DEN acceptance spine thresholds.

[[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/evidence/_index|evidence/]]: Exact integer, FLINT HNF/resultant, and 120-digit/256-bit flint.arb verification suite for L13740: 187/5 Kummer ideal collapse and pi = 1 + alpha^2 certificate, entropy exponent 1 - h_2(1/theta) > 0.05004 > 0.01477, p-adic binomial valuation checks across four controls up to 177337/343, certified 4748-term CF-8228 bound, and all DEN spine thresholds.

***

**Inhomogeneous Kummer combinations collapse to the scalar-plus-conductor ideal $I = (d, \beta)$ with $|\operatorname{Nm}(f^*)| = d [I : f R]$; restricting the phase route to primitive words makes its deep-cell criterion vacuous while leaving an unsigned Parseval floor above $2^{(0.05004... - o(1)) n}$; binomial germs $(1 + z)^{x_i}$ detect every prime factor of $q$ yet collapse to degree $1$ over $\mathbb{Q}(z)$ on integer cycles; and exact $g$-cancellation in `L3(iii)` upgrades the linear `DEN` acceptance threshold by over $29{,}318\times$ to $C/c < 2.1828 \times 10^8$ under `(H68)` (and $< 95.19$ / $< 465.1$ unconditionally).**

## Statement

Let $T$ be the shortcut map on positive rationals with odd denominator,
$\theta := \log_2 3$, and for a binary word $w$ of length $n \ge 1$ and odd
weight $K \ge 1$ with $\Delta := 2^n - 3^K \ne 0$, $D := |\Delta|$, cycle
numerator $\rho(w)$, $d := \gcd(D, \rho(w))$, $q(w) := D / d$,
$\eta := n - K \theta$, and $g := \gcd(n, K)$, let `(H68)` and `(H71)` be the
hypotheses that every positive integer below $2^{68}$ (respectively $2^{71}$)
reaches $1$ under $T$.

- **(a) Inhomogeneous Kummer ideal collapse and `187/5` witness.** Assume
  $\gcd(n, K) = 1$, rotate $w$ to start with `1` with odd positions
  $0 = E_0 < \dots < E_{K - 1} < n$, set $\alpha := 2^{1/K} > 0$,
  $R := \mathbb{Z}[1/2][\alpha]$, $\beta := \alpha^n - 3$, and
  $F := \sum_{i = 0}^{K - 1} \alpha^{K E_i - n i} \in R$. Then evaluation
  $\phi : R \to \mathbb{Z}/D\mathbb{Z}$ induces $R / \beta R \cong \mathbb{Z}/D\mathbb{Z}$
  with $\phi(F) = 3^{1 - K} \rho(w) \bmod D$, forcing
  $I := F R + \beta R = d R + \beta R$. For every nonzero $f \in I$ (including
  every nonzero inhomogeneous combination $h F + \beta G$ with $h, G \in R$),
  normalizing $f^* := \alpha^{-v(f)} f \in \mathbb{Z}[\alpha]$ gives
  $|\operatorname{Nm}(f^*)| = d [I : f R]$, so $|\operatorname{Nm}(f^*)| < D$
  if and only if $[I : f R] < q(w)$ (impossible when $q(w) = 1$). On the
  `187/5` cycle in cell $(27, 17)$ ($D = 5077565 = 5 \cdot 1015513$, $q = 5$,
  $d = 1015513$), $\pi := 1 + \alpha^2$ has $\operatorname{Nm}(\pi) = 5$ and
  $\pi \mid \beta$, and $f := \beta / \pi \in \mathbb{Z}[\alpha]$ has odd
  constant term $1$, $|\operatorname{Nm}(f^*)| = 1015513 = D/5$, and
  $f R = (D/5, \beta)$ (so $f \in I_w \iff 5 \mid q(w)$ across cell $(27, 17)$,
  certifying $5 \mid q$ on `187/5`).
- **(b) Primitive deep-cell vacuity, Möbius reduction, and unsigned Parseval floor.**
  - **(b1) Deep-cell vacuity:** By
    [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]]
    ($\eta < 0.99254 < 1$ unconditionally), no primitive parity word of a
    nontrivial positive integer $T$-cycle lies in a deep cell ($D \ge 2^{n - 1}$,
    i.e. $\eta \ge 1$).
  - **(b2) Exact Möbius primitive reduction:** For all $n > K \ge 1$ with
    $D = 2^n - 3^K > 0$,
    $H_{\mathrm{p}}(n, K) = \sum_{r \mid g} \mu(r) H(n/r, K/r) = n \cdot \#\{\text{positive integer } T\text{-cycles of least period } n \text{ and weight } K\}$.
  - **(b3) Exact unsigned Parseval floor:** For every cell $(n, K)$ with
    $1 \le K < n$ and $D = 2^n - 3^K > 0$,
    $\sum_{h = 1}^{D - 1} |\widehat{\mu}_{\mathrm{p}}(h)| \ge \sum_{h = 0}^{D - 1} |\widehat{\mu}_{\mathrm{p}}(h)|^2 - 1 \ge D / N_{\mathrm{p}} - 1 \ge D / \binom{n}{K} - 1$.
    In every positive-window cell ($0 < n - K \theta < 1$, $K \ge 1$),
    [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] yields
    $\sum_{h = 1}^{D - 1} |\widehat{\mu}_{\mathrm{p}}(h)| > 2^{(1 - h_2(1/\theta)) n} / (1440\, n^{133/10}) - 1$,
    with $1 - h_2(1/\theta) = 0.050044... > 0.05004 > 0.014771... = 1 - h_2(4/7)$.
- **(c) Binomial germ denominator detector and rank-1 collapse.** For any
  positive rational $T$-cycle with odd states $x_i = a_i / q$ ($\gcd(a_i, q) = 1$,
  $\gcd(q, 6) = 1$, $2^{e_i} x_{i + 1} = 3 x_i + 1$), the formal series
  $G_i(z) := (1 + z)^{x_i} \in \mathbb{Q}[\![z]\!]$ satisfy
  $G_{i + 1}(z)^{2^{e_i}} = (1 + z) G_i(z)^3$, exact $p$-adic valuation
  $v_p\binom{x_i}{j} = -j v_p(q) - v_p(j!)$ for every $p \mid q$ and $j \ge 0$
  (detecting $p = 5$ on `23/5` and `187/5`, $p = 29$ on `3811/29`, and $p = 7$
  on `177337/343`), and exact field degree
  $[\mathbb{Q}(z)(G_i) : \mathbb{Q}(z)] = [\mathbb{Q}(z)(G_0, \dots, G_{K - 1}) : \mathbb{Q}(z)] = q$
  over $\mathbb{Q}(z)$. On every positive integer cycle ($q = 1$), each $G_i$
  is a polynomial in $\mathbb{Z}[z]$ of field degree $1$ over $\mathbb{Q}(z)$,
  independent of the period.
- **(d) Sharp reduced-cell `DEN` acceptance spine upgrade.** For any nontrivial
  positive integer $T$-cycle with reduced coprime cell $(p, k) = (n/g, K/g)$,
  exact $g$-cancellation in
  [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (iii)]]
  ($x_{\min} < k / (3(p - k \theta) \ln 2)$) gives:
  - **(d1) Unconditional (`L13628(1a)`):** $k \ge 12276$ and $p \ge 19457$
    (`semi(7+18)`, the first cell passing the stated `L3(iii)` test; no cycle
    is claimed there). With `L328`, $p / \log_2(2 g p) > 95.19$,
    $p / (\log_2(2 g p))^2 > 0.465$, $p / (\log_2(2 g p))^4 > 1.11 \times 10^{-5}$;
    with the certified CF-$8228$ bound through $q_{4747} > 2^{8192}$ and
    [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]],
    $p / \log_2(2 g p) > 465.1$, $p / (\log_2(2 g p))^2 > 11.12$, and
    $p / (\log_2(2 g p))^4 > 6.35 \times 10^{-3}$.
  - **(d2) Under `(H68)` (`L13628(1b)`):** $k \ge 72057431991$ and
    $p \ge 114208327604$ (`semi(21+1)`, the first cell passing the
    conditional test, without external cycle-length bounds; no cycle is
    claimed there).
    With `L328`, $p / \log_2(2 g p) > 2.1828 \times 10^8$ ($> 29{,}318\times$
    the uncancelled reduced-cell minimum $7445.363351...$ at $(301994, 190537)$
    and $> 87{,}314\times$ the baseline $2500$),
    $p / (\log_2(2 g p))^2 > 4.172 \times 10^5$, and
    $p / (\log_2(2 g p))^4 > 1.524$; with certified CF-$8228$ and `L13505(b)`,
    $p / \log_2(2 g p) > 1.3583 \times 10^9$,
    $p / (\log_2(2 g p))^2 > 1.6155 \times 10^7$, and
    $p / (\log_2(2 g p))^4 > 2285.2$. Under `(H71)` and `L13628(1c)`, the least
    surviving reduced cell stays `semi(21+1)`, raising the linear floors to
    $> 2.1835 \times 10^8$ (`L328`) and $> 1.3611 \times 10^9$ (CF-$8228$ + `L13505(b)`).

The complete proof is on [the proof page](_proof.md).

## What it says

Clauses `(a)`–`(c)` pin exact algebraic and analytic obstructions across three
cycle-denominator frameworks, while Clause `(d)` establishes a sharper
acceptance spine for any future proof of a denominator floor:

1. **Kummer ideals cannot escape the cyclic quotient via inhomogeneous terms.**
   Extending
   [[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053]]
   and
   [[theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_index|L1122]]
   to arbitrary inhomogeneous combinations $h F + \beta G$ stays inside the
   ideal $I = (d, \beta)$, which the word determines through
   $d = \gcd(D, \rho(w))$ alone (the index $[R : I]$ can change within one
   cell). The `187/5` element
   $f = \beta / (1 + \alpha^2)$ demonstrates that strict norm savings exist
   once a prime divisor of $q$ is already present, while supplying no generic
   word-driven selector for arbitrary primitive words.
2. **Primitive restriction breaks deep-cell equivalence and leaves an exponential $L^1$ floor.**
   In
   [[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571]],
   deep cells ($D \ge 2^{n - 1}$) are reached only by repeating a cycle word;
   restricting to primitive words makes the deep-cell test vacuous by
   `L13628(1a)`. While Möbius inversion removes repetitions (including the ten
   cofactor-$5$ powers of
   [[theory/g0_cycles/L13572_cofactor_fence/_index|L13572]] on $(5r, 3r)$ for
   $r \ge 2$), exact Parseval forces the unsigned primitive $L^1$ sum above
   $2^{(0.050044... - o(1)) n}$, well above `L13571`'s threshold
   $2^{0.014771... n}$, so only a genuine signed cancellation estimate on
   least-period cells could advance the phase route.
3. **Field degree and single-germ order of binomial germs do not bound periods.**
   The binomial germs $(1 + z)^{x_i}$ sharply separate rational cycles ($q > 1$)
   from integer cycles ($q = 1$) via their $p$-adic valuations and field degree
   $q$ over $\mathbb{Q}(z)$, yet collapse to field degree $1$ on every integer
   cycle regardless of period, and each germ is then annihilated by the
   first-order operator $(1 + z)\partial_z - x_i$. So a bound on the field
   degree or on the differential order of an individual germ cannot constrain
   cycle periods. This does not extend to a common scalar differential
   operator for all $K$ germs: on a least-period integer cycle the $K$
   polynomials $(1 + z)^{x_i}$ are linearly independent, so their least common
   operator order is exactly $K$, and a bound on it would constrain $K$.
4. **Exact $g$-cancellation raises `DEN` headroom by more than four orders of magnitude.**
   Because `L3(iii)` depends only on the reduced ratio $n/K = p/k$, any minimum
   element floor $x_{\min} \ge X_0$ excludes every reduced cell $(p, k)$ below
   the first upper semiconvergent with $x_{\mathrm{ub}}(p, k) > X_0$ without
   external cycle-length bounds, lifting the linear `DEN` acceptance threshold
   under `(H68)` from $7445.363351...$ (headline $2500$) to
   $> 2.1828 \times 10^8$ (`L328`) and $> 1.3583 \times 10^9$ (CF-$8228$ +
   `L13505(b)`), and supplying unconditional thresholds $> 95.19$ (`L328`) and
   $> 465.1$ (CF-$8228$ + `L13505(b)`).

## What it does not give

- **No proof of `DEN(c, C)` or `L526`.** Clause `(d)` relaxes the acceptance
  constants required of a denominator floor, but proves no general denominator
  floor on primitive window words;
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] stays open.
- **No exclusion of signed primitive phase estimates or non-binomial germs.**
  Clause `(b3)` obstructs unsigned $L^1$ bounds (not signed cancellation), and
  Clause `(c)` treats the explicit binomial germ family $(1 + z)^{x_i}$ rather
  than every conceivable holonomic germ.
- **Hypotheses `(H68)` and `(H71)` are conditional in `(d2)`.** Only `(d2)`
  uses them; `(a)`, `(b)`, `(c)`, and `(d1)` are unconditional.

## What was on file and what is new

- **On file:** `L1053` and `L1122` gave the coprime norm interface and
  full-conductor additive ideal minimum; `L13571` and `L13572` established the
  phase-bound equivalences and cofactor-$5$ fence on all words; `L13628`
  established the unconditional and `(H68)`/`(H71)` collective cycle margins;
  and
  [[research/g0_cycles/integer_root_arithmetic/denominator_floor|the denominator-floor research page]]
  recorded the classic `(301994, 190537)` threshold $7445.363351...$ (headline
  `C/c <= 2500`).
- **New here:** the explicit `187/5` Kummer strict-saving witness
  $\pi = 1 + \alpha^2$ paired with coprime ideal collapse $I = (d, \beta)$ and
  $|\operatorname{Nm}(f^*)| = d [I : f R]$; primitive deep-cell vacuity, exact
  Möbius primitive reduction, and the explicit non-asymptotic unsigned Parseval
  floor with exponent $1 - h_2(1/\theta) > 0.05004$; the binomial-germ
  denominator detector with exact $p$-adic valuation and Eisenstein degree $q$;
  and the $g$-cancelled reduced-cell `DEN` acceptance spine upgrade across
  unconditional, `(H68)`, and `(H71)` regimes.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review record is
filed under the verification contract, and no Lean declaration covers this
claim.

**Dependency roles.**

- [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0)]] supplies
  the positive-cycle approximation inequality $0 < n/K - \theta < (3 x_{\min} \ln 2)^{-1}$
  in Clause `(d)`.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  supplies the effective irrationality measure $|\theta - p/k| > (360 k^{143/10})^{-1}$
  in Clauses `(b3)` and `(d)`.
- [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (tier 0)]]
  supplies the explicit one-sided bound $p \ln 2 - k \ln 3 > 2^{-53} k^{-25/6}$
  for $k > 2^{8192}$ in Clause `(d)` (paired with the self-contained certified
  CF-$8228$ check for $k \le 2^{8192}$).
- [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0)]]
  supplies the unconditional margin $\eta < 0.99254$ and $x_{\min} \ge 2^{24}$
  in Clauses `(b1)` and `(d1)`, and the `(H68)`/`(H71)` margins in Clause `(d2)`.

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/evidence/main.py
```

Both default and `--quick` modes finish in under two seconds using exact Python
integers, FLINT `fmpz_poly`/`fmpz_mat`, and certified `flint.arb` ball
arithmetic.

## Roadmap

- [ ] File an independent fresh-context review under `docs/verification.md` to
  promote to tier 1.
- [ ] Establish a linear or polylogarithmic denominator floor on primitive
  positive-window words within the relaxed Clause `(d)` acceptance thresholds
  to resolve
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
