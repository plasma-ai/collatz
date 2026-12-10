---
name: theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1
desc: |
  Four G1-tower H1 theorems: (a) fixed-denominator symbolic drift exclusion
  (Evertse 1984 Theorem 2) and dim-0.5768506779... excluded H1 family;
  (b) expanding positive-cone certificates sharpened to 1,880 bits (m=16) and
  5,522 bits (m=32), plus one-site N/2 - O(sqrt(N)) dim-3/5 corollary;
  (c) adversarial plateau giving S_N -> inf yet S_(e_k+1) < f(k) infinitely
  often in rank; (d) irregular geometric H1 family excluding signed rationals.
tags: []
sources:
  - Jan-Hendrik Evertse, On sums of S-units and linear recurrences, Compositio Math. 53 (1984), no. 2, 225-244, Theorem 2, display (14) (p. 228).
id: L13748
statement: |
  Use the shortcut map T on positive odd-denominator rationals n/q (fixed odd
  q >= 1, odd numerator map n |-> (3 n + q)/2), alpha := log_2 3,
  beta := alpha - 1, A_t := alpha * #{u < t : w_u = 1} - t, and the L577
  anchor-clearance H1 definitions (selected present-dominated anchors c_i of
  depth d_i, exit e_i = c_i + d_i, stretch G_i = c_(i + 1) - e_i with o_i odd
  letters, K_i := G_i + d_(i + 1), clearance Q_i = 3 d_(i + 1) - 2 G_i -> inf).
  At precision N (M = 2^N) with odd-start unshifted residue r_N mod M, write
  H_-(N) := min{a + b > 0 : a, b >= 0, a r_N + b == 0 mod M},
  S_N := M / H_-(N), and H_+(N) := min{p + v > 0 : p, v >= 0, p == r_N v mod M}
  (so H_+/2 <= S_N <= H_+ by L13717).
  (a) FIXED-DENOMINATOR SYMBOLIC DRIFT EXCLUSION AND DIM-0.57685... FAMILY
  (conditional on Evertse 1984, Theorem 2, display (14), with C > 0): On any
  positive rational H1 orbit on a fixed odd denominator q, writing the shifted
  stretch map (y = n + q) as y |-> (3^(o_i) y + q U_i) / 2^(G_i), one has
  A_t -> +inf, log_2 n_t = A_t + O_(n_0, q)(1), sum_t 2^(-A_t) < inf, and for
  each fixed integer k >= 1,
    limsup_(r -> inf) (d_r + sum_(i = r)^(r + k - 1) (K_i - log_2 U_i)) / A_(c_r) <= 1,
  and the same bound holds replacing K_i - log_2 U_i by d_(i + 1) - beta o_i.
  If a common b > 0 eventually satisfies d_(r + j) >= b d_r (1 <= j <= k) for
  each fixed k, then A_(c_r) / d_r -> +inf (and sup_k limsup_r c_(r + k)/c_r < inf).
  For D_i = D_0 + i or D_0 + floor(log_2(i + 1)), d_i = D_i + O(1),
  s_i = floor(sqrt(d_(i + 1))), G_i = floor((3 d_(i + 1) - 6 s_i)/2) with guard
  zeros at endpoints and multiples of s_i, fixed B > 0, and prescribed total
  odd counts floor((c_i + B(D_i - D_0))/alpha), sufficiently large D_0 produces
  formal H1 tapes admitting no positive rational entrance on any fixed odd
  denominator q, with parity-metric Hausdorff dimension
  (3/5) H_2((5/(2 alpha) - 1)/(3/2)) in (0.5768506779, 0.5768506780) per depth list.
  (b) EXPANDING POSITIVE-CONE VALUATION CERTIFICATES AND ONE-SITE COROLLARY
  (unconditional): After an arbitrary history of length b_0, prescribe
  consecutive pieces 1^(D + h i) 0^(G + j i) W for 0 <= i < (s + 2) m, where
  D, G, h >= 1, j >= 0, W is empty or ends in 0, s := 1 if j = 0 else 2,
  ell := h + j, sigma := h alpha - ell > 0, and
  Gamma := [3 ell - (s + (1 + s)^2) sigma] / 2 > 0. Then at end precision N,
    log_2 S_N >= Gamma m^2 - beta b_0 - O_(h, j)((1 + D + G + |W|) m + log(m + 1))
  (for fixed D, G, W or along windows with D + G + |W| = o(m)), excluding every
  fixed positive rational whenever cofinal patches diverge. At
  (D, G, h, j, W) = (64, 24, 2, 1, 010), the explicit annihilator row gives
  a priori floors 1,752 bits (m = 16, N = 11,872) and 5,330 bits (m = 32,
  N = 36,032), and its unique lowest-valuation index-0 term yields exact common
  orders E_* = 11,264 and E_* = 33,216, sharpening the attainable floors on
  those exact same explicit rows to 1,880 bits (m = 16) and 5,522 bits (m = 32)
  (exact cone optima 5,935 and 18,015 bits). Separately, opposing the unique
  matching reduced positive rational of height <= 2^(t/2) at controllable sites
  of spacing o(t) forces log_2 S_N >= N/2 - o(N) eventually (and N/2 - O(sqrt(N))
  on a guarded dim-3/5 formal H1 family with one free site per gap).
  (c) ADVERSARIAL PLATEAU FOR ARBITRARILY SLOW ESCAPE IN RANK (unconditional):
  For every nondecreasing unbounded real function f on Z_(>= 1), there exists a
  formal H1 tape with S_N -> +inf yet S_(e_k + 1) < f(k) at infinitely many
  complete exits indexed by selected-anchor rank k. Along any reduced positive
  rational n/q matching precision N with A = max(n, q), B = min(n, q),
  M = 2^N > A^2, exact two-coin optimization gives H_-(N) = (M + (A - B) u)/A
  where 0 <= u < A solves B u == M mod A (u = 0 for A = 1).
  (d) IRREGULAR GEOMETRICALLY GROWING H1 FAMILY EXCLUDING ALL SIGNED RATIONALS
  (unconditional): Let d_0 >= 64 and choose integers satisfying
  8 d_i / 5 <= d_(i + 1) <= 13 d_i / 8, 1 <= G_i <= 29 d_i / 50, with each
  stretch starting and ending in 0 and having o_i <= 3 G_i / 5 ones. Starting
  at a main run, every such formal tape is nonperiodic H1 and has irrational
  shifted entrance U = x_0 + 1 in Z_2 (excluding every signed rational P/Q with
  odd Q > 0). Explicitly, at N_i = c_i + d_i, the raw shifted prefix pair
  (b_i, p_i) := (3^(D_i), -C_i^+) (both nonzero for i >= 1) obeys
    v_2(b_i U - p_i) = N_i,
    N_i - log_2 max(|b_i|, |p_i|) >= [1 - (5/3)(alpha - 1)] d_i - log_2(1 + c_i).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L577
  - L13717
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_proof|_proof]]: Complete proof of L13748: fixed-denominator reciprocal height identity and Evertse Theorem 2 symbolic drift exclusion with dim-0.57685... construction, expanding-window polynomial annihilator with sharpened exact common orders (1,880 / 5,522 bits) and one-site dim-3/5 corollary, nested rational-plateau construction for arbitrarily slow rank escape with exact two-coin formula, and irregular geometrically growing H1 family with explicit exact-order raw shifted pairs.

[[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/evidence/_index|evidence/]]: Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite for L13748 covering the dim-0.5768506779... entropy enclosure, brute-force cone_cost validation, exact expanding-window certificates including 1,880 bits (m=16) and 5,522 bits (m=32) plus perturbed controls, exact two-coin and rank-(12 + 2^1893) plateau checks, and 8-hop extremal irregular H1 raw-row certification.

***

**Establishes four complementary `G1`-tower `H1` results: a fixed-denominator symbolic drift exclusion ruling out a dimension-$0.57685...$ guarded `H1` family; explicit expanding-window positive-cone valuation certificates sharpened to $1{,}880$ bits at $m = 16$ and $5{,}522$ bits at $m = 32$ (plus a one-site $N/2 - O(\sqrt{N})$ dimension-$3/5$ corollary); an adversarial nested-plateau construction proving that `H1` permits arbitrarily slow escape $S_{e_k + 1} < f(k)$ along infinitely many anchor ranks despite $S_N \to \infty$; and an irregular geometrically growing `H1` family whose explicit raw shifted pairs $(3^{D_i}, -C_i^+)$ exclude every signed rational entrance.**

## Statement

Use the shortcut map $T$ on positive odd-denominator rationals $n/q$ (fixed odd
$q \ge 1$, odd numerator step $n \mapsto (3 n + q)/2$), $\alpha := \log_2 3$,
$\beta := \alpha - 1$, $A_t := \alpha \#\{u < t : w_u = 1\} - t$, the
anchor-clearance `H1` conventions of
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (selected
present-dominated anchors $c_i$ of depth $d_i$, exit $e_i = c_i + d_i$, stretch
$G_i = c_{i + 1} - e_i$ with $o_i$ odd letters, $K_i := G_i + d_{i + 1}$,
clearance $Q_i = 3 d_{i + 1} - 2 G_i \to \infty$), and the opposite-sign-cone
minimum $H_-(N) := \min\{a + b > 0 : a, b \ge 0,\; a r_N + b \equiv 0 \pmod{2^N}\}$,
dual height $S_N := 2^N / H_-(N)$, and positive-cone minimum
$H_+(N) := \min\{p + v > 0 : p, v \ge 0,\; p \equiv r_N v \pmod{2^N}\}$
($H_+/2 \le S_N \le H_+$ by
[[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717]]).

- **(a) Fixed-denominator symbolic drift exclusion and dimension-$0.57685...$ family (conditional on Evertse 1984, Theorem 2, display (14), with $C > 0$).**
  On any positive rational `H1` orbit on a fixed positive odd denominator $q$,
  writing the shifted stretch map ($y = n + q$) as
  $y \mapsto (3^{o_i} y + q U_i) / 2^{G_i}$, we have $A_t \to +\infty$,
  $\log_2 n_t = A_t + O_{n_0, q}(1)$, $\sum_t 2^{-A_t} < \infty$, and for each
  fixed integer $k \ge 1$,
  $\limsup_{r \to \infty} \bigl(d_r + \sum_{i = r}^{r + k - 1} (K_i - \log_2 U_i)\bigr) / A_{c_r} \le 1$,
  and likewise with $K_i - \log_2 U_i$ replaced by $d_{i + 1} - \beta o_i$. If
  a common $b > 0$ eventually satisfies $d_{r + j} \ge b d_r$ ($1 \le j \le k$)
  for each fixed $k$, then $A_{c_r} / d_r \to +\infty$ (and
  $\sup_k \limsup_r c_{r + k}/c_r < \infty$). Taking
  $D_i = D_0 + i$ or $D_0 + \lfloor \log_2(i + 1) \rfloor$,
  $d_i = D_i + O(1)$, $s_i = \lfloor \sqrt{d_{i + 1}} \rfloor$,
  $G_i = \lfloor (3 d_{i + 1} - 6 s_i)/2 \rfloor$ with guard zeros at endpoints
  and multiples of $s_i$, fixed $B > 0$, and prescribed total odd counts
  $\lfloor (c_i + B(D_i - D_0))/\alpha \rfloor$, sufficiently large $D_0$
  produces formal `H1` tapes admitting no positive rational entrance on any
  fixed odd denominator $q$, with parity-metric Hausdorff dimension
  $\frac{3}{5} H_2\!\left(\frac{5/(2\alpha) - 1}{3/2}\right) \in (0.5768506779, 0.5768506780)$
  for each fixed depth list.
- **(b) Expanding positive-cone valuation certificates (sharpened to `1,880` / `5,522` bits) and one-site corollary (unconditional).**
  After any history of length $b_0$, take consecutive pieces
  $1^{D + h i} 0^{G + j i} W$ for $0 \le i < (s + 2) m$, where
  $D, G, h \ge 1$, $j \ge 0$, $W$ is empty or ends in `0`, $s := 1$ if $j = 0$
  and $s := 2$ if $j > 0$, $\ell := h + j$, $\sigma := h \alpha - \ell > 0$,
  and $\Gamma := [3 \ell - (s + (1 + s)^2) \sigma] / 2 > 0$. Then at end
  precision $N$,
  $\log_2 S_N \ge \Gamma m^2 - \beta b_0 - O_{h, j}((1 + D + G + |W|) m + \log(m + 1))$
  (for fixed $D, G, W$ or along windows with $D + G + |W| = o(m)$), excluding
  every fixed positive rational whenever cofinal patches diverge. At
  $(D, G, h, j, W) = (64, 24, 2, 1, \mathtt{010})$, the explicit polynomial
  annihilator row gives a priori theorem discounts of $1{,}752$ bits
  ($m = 16, N = 11{,}872$) and $5{,}330$ bits ($m = 32, N = 36{,}032$); the
  unique lowest-valuation index-$0$ term fixes exact common orders
  $E_* = 11{,}264$ and $E_* = 33{,}216$, sharpening the certified discount
  floors on those exact same rows to **$1{,}880$ bits** ($m = 16$) and
  **$5{,}522$ bits** ($m = 32$) (with exact cone optima $5{,}935$ and
  $18{,}015$ bits). Separately, opposing the unique matching reduced positive
  rational of height $\le 2^{t/2}$ at controllable sites of spacing $o(t)$
  forces $\log_2 S_N \ge N/2 - o(N)$ eventually (and $N/2 - O(\sqrt{N})$ on a
  guarded dimension-$3/5$ formal `H1` family using one site per gap).
- **(c) Adversarial plateau construction: arbitrarily slow escape in anchor rank (unconditional).**
  For every nondecreasing unbounded real function $f$ on $\mathbb{Z}_{\ge 1}$,
  there exists a formal `H1` tape with $S_N \to +\infty$ yet
  $S_{e_k + 1} < f(k)$ at infinitely many complete exits indexed by
  selected-anchor rank $k$. Whenever a reduced positive rational $n/q$ matches
  precision $N$ with $A = \max(n, q)$, $B = \min(n, q)$, $M = 2^N > A^2$, exact
  two-coin minimization gives $H_-(N) = (M + (A - B) u) / A$ where
  $0 \le u < A$ solves $B u \equiv M \pmod A$ ($u = 0$ if $A = 1$), and
  $H_+(N) = n + q$ for $M > (n + q)^2$.
- **(d) Irregular geometrically growing `H1` family excluding every signed rational entrance (unconditional).**
  Let $d_0 \ge 64$ and choose integers satisfying
  $8 d_i / 5 \le d_{i + 1} \le 13 d_i / 8$ and $1 \le G_i \le 29 d_i / 50$,
  with each stretch starting and ending in `0` and containing
  $o_i \le 3 G_i / 5$ ones. Starting at a main run, every such formal tape is
  nonperiodic `H1` and has irrational shifted entrance $U = x_0 + 1 \in \mathbb{Z}_2$
  (excluding every signed rational $P/Q$ with odd $Q > 0$). Explicitly, at
  $N_i = e_i = c_i + d_i$, the raw prefix pair $(b_i, p_i) := (3^{D_i}, -C_i^+)$
  (both coordinates nonzero for $i \ge 1$) obeys $v_2(b_i U - p_i) = N_i$ and
  $N_i - \log_2 \max(|b_i|, |p_i|) \ge [1 - \frac{5}{3}(\alpha - 1)] d_i - \log_2(1 + c_i) \to +\infty$.

The complete proof is on [the proof page](_proof.md).

## What it says

Together these four clauses map the exact boundary of current `G1`-tower
irrationality and positive-cone height mechanisms:

1. **Symbolic drift rules out near-critical mixed gaps on every fixed odd denominator.**
   Clause `(a)` generalizes the fixed-term $S$-unit depth budget of
   [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]] and
   [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725 (c)]]
   to arbitrary fixed odd denominators $q$ and converts it into a purely
   symbolic criterion excluding a large guarded mixed-gap `H1` family of
   dimension $0.5768506779...$ (even for logarithmically slow or jittered
   depths), while exhibiting the $k \log_2 q$ payment that prevents exclusion
   of escaping denominators.
2. **Expanding affine mixed windows admit explicit zero-import positive-cone certificates, but exact geometric cancellation is fragile.**
   Clause `(b)` reaches quadratic-surplus regimes ($A_{c_i} \asymp i^2$,
   $d_i \asymp i$) outside Clause `(a)` via a completely self-contained
   polynomial shift annihilator that guarantees strictly positive coefficients
   at both coordinate axes, yielding sharpened exact floors of $1{,}880$ bits
   ($m = 16$) and $5{,}522$ bits ($m = 32$) at $(64, 24, 2, 1, \mathtt{010})$.
   A $1$-bit popcount depth perturbation destroys this unmodified filter
   (dropping to $-5{,}049$ bits) even though exact cone reduction still yields
   $18{,}047$ bits.
3. **Rank alone cannot force a uniform eventual lower rate on `H1`.**
   Clause `(c)` proves that even among formal `H1` tapes that do escape every
   fixed positive rational ($S_N \to \infty$), nested periodic rational plateaus
   can pin $S_{e_k + 1} < f(k)$ along infinitely many anchor ranks for any
   prescribed unbounded $f$ — ruling out any universal rank-only eventual rate
   theorem across unrestricted `H1` tapes.
4. **Geometric growth supplies explicit zero-import exact-order witnesses excluding all signed rationals.**
   Clause `(d)` requires no Evertse or Tschakaloff input and no affine-depth
   rigidity: arbitrary irregular depths in $[8/5, 13/8]$ and arbitrary mixed
   stretches up to $29 d_i / 50$ with at most $3/5$ ones are excluded from ALL
   signed rationals directly by the raw shifted prefix rows $(3^{D_i}, -C_i^+)$.

## What it does not give

- **No proof of `L527`.** None of Clauses `(a)`–`(d)` covers all formal `H1`
  tapes simultaneously (for example, the uniformly perturbed expanding family
  $d_i = 64 + 2i + \varepsilon_i$, $\varepsilon_i \in \{0, 1\}$, stretch
  $0^{24 + i} 010$ lies outside `(a)`, `(b)`, and `(d)`);
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] stays open.
- **No uniform-in-$k$ constant in Clause `(a)`.** Clause `(a)` consumes
  [[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2, display (14)]]
  at each fixed $k \ge 1$ with an ineffective, $k$-dependent constant read as
  $C > 0$; the library read status of Evertse (1984) is *claims checked; proof
  not verified*. Clauses `(b)`, `(c)`, and `(d)` are 100% zero-import and
  unconditional.
- **No exclusion of `V_k`-based or subsequence rates in `(c)`.** Clause `(c)`
  obstructs eventual lower rates in rank $k$ alone, leaving open rates in the
  half-window clearance $V_k$ or along cofinal subsequences.

## What was on file and what is new

- **On file:**
  [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
  established the integer reciprocal height bound;
  [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]] and
  [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725]]
  established integer-case fixed-term $S$-unit bounds;
  [[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444]]
  treated fixed-stretch arithmetic ramps; and
  [[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717]]
  established opposite-sign-cone duality $S_N$.
- **New here:** the fixed-odd-denominator extension of the reciprocal and
  symbolic drift bounds with its dimension-$0.5768506779...$ excluded `H1`
  family; the expanding mixed-stretch positive-cone polynomial certificate with
  sharpened exact common orders ($1{,}880$ / $5{,}522$ bits) and one-site
  dimension-$3/5$ corollary; the adversarial arbitrarily-slow-escape `H1`
  plateau theorem with exact two-coin formula; and the irregular geometrically
  growing `H1` family excluding every signed rational entrance.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Clauses `(b)`, `(c)`, and `(d)`
are 100% self-contained with zero external literature inputs; Clause `(a)` is
conditional on Evertse (1984), Theorem 2, display (14) (library read status
*claims checked; proof not verified*, constant $C > 0$ read in the standard
positive sense). No independent review record is filed, and no Lean declaration
covers this claim.

**Dependency roles.**

- [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (tier 0)]]
  supplies the anchor-stream `H1` clearance reduction, score $3 a_t - 2 t$, and
  within-run pd criterion $5 a \ge Q_i$ used across Clauses `(a)`–`(d)`.
- [[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717 (tier 0)]]
  supplies the opposite-sign-cone dual height $S_N = 2^N / H_-(N)$ and
  transference $H_+/2 \le S_N \le H_+$ used in Clauses `(b)` and `(c)` (also
  re-verified in [the proof page](_proof.md)).
- [[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2, display (14) (read status: claims checked, proof not verified)]]
  supplies the fixed-dimension $S$-unit lower bound over $\mathbb{Q}$ with
  $S = \{\infty, 2, 3\}$ and $T = \{2\}$ in Clause `(a)` alone.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/evidence/main.py
```

Default (full) mode finishes in under ten seconds and checks every clause,
including literal-word construction of the $m = 8, 16, 32$ expanding-window
certificates (exact sharpened floors $1{,}880$ and $5{,}522$ bits), perturbed
and history/one-mode controls, brute-force `cone_cost` validation, the
rank-$(12 + 2^{1893})$ two-coin plateau control, and the $8$-hop extremal
irregular `H1` raw-row check. Pass `--quick` (under two seconds) to run all
checks through $m = 16$ alongside exact analytical bounds for $m = 32$.

## Roadmap

- [ ] File an independent fresh-context adversarial review under
  `docs/verification.md` to promote to tier 1.
- [ ] Extend positive-cone certificates from exact affine windows to the
  uniformly perturbed expanding family $d_i = 64 + 2i + \varepsilon_i$
  ($\varepsilon_i \in \{0, 1\}$, stretch $0^{24 + i} 010$) toward
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
