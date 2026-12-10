---
name: theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors
desc: |
  Zero-import, prime-free, Pade-free two-hop determinant theorems on arbitrary
  orbits and H1 towers: (a) 1.46 ordinary-clock transport (tightened to 1.425
  in L13760); (b) small-cofactor ceilings 1.18386 (A=1/4), 1.05247 (A=1/10),
  and 1 (A<=1/50), killing divergence under eventual alpha<=1/50 or alpha<=1/4
  with nondecreasing depths; (c) mixed H1 clock bands, L13755(a3) >23% floor,
  ramp floors, and Evertse-free L13748(a) for B<1.6622868846... .
tags: []
sources: []
id: L13766
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on positive
  integers (and fixed positive odd-denominator rationals n/q in Clause (c5)),
  with theta := log_2 3 = 1.5849625007..., beta := theta - 1, k := beta/theta,
  and U := 317/200. At an ordinary start (first odd state of a maximal odd
  run) write x + 1 = 2^d m (d >= 1, m >= 1 odd), H := log_2 m, h := d + H,
  and alpha := H/h; an ordinary hop obeys 2^(g + d') m' = 3^d m + 2^g - 1
  with g = v_2(3^d m - 1) >= 1. A true trough is an ordinary start with
  d >= 2; a complete run between consecutive true troughs (indexed b_k,
  b_(k+1) among ordinary starts, with v_k = b_(k+1) - b_k >= 1 Syracuse
  contractions of total 2-adic exponent S_k >= 2 v_k) obeys
  2^(L_k) m_(k+1) = 3^(M_k) m_k + c_k with M_k = d_k - 1 + v_k,
  L_k = d_(k+1) - 1 + S_k, 0 < c_k < 2^(S_k), relative carry
  rho_k = c_k / (2^(L_k) m_(k+1)) = f_k 2^(-h_(k+1)) (f_k in [1/4, 2)), and
  e_k = -log_2(1 - rho_k) in (0, 1). All clauses are 100% zero-import,
  prime-free, and Pade-free (zero cyclicity assumed).
  (a) ARBITRARY-ORBIT 1.46 ORDINARY-CLOCK TRANSPORT: On every finite segment
  of ordinary starts with heights h(i), every i, n in range satisfy
    h(i + n) <= (13/10) (73/50)^n max{h(i), 1585000/73}.
  Between true troughs b_0, b_N all of whose trough heights are at least
  20,000, the sharper bound h(b_N) <= (59581/50000) (73/50)^(b_N - b_0) h(b_0)
  holds. (L13760 tightens the unrestricted zero-import base on arbitrary
  orbits to 57/40 = 1.425, with spectral rate 1.4246233234... .)
  (b) SMALL-COFACTOR RECURRENCE AND ZERO-IMPORT DIVERGENCE EXCLUSIONS:
  Suppose successive true troughs satisfy alpha_i <= A <= 1/4, and set
  B(A) := U^2 / (1 + U - 2 U A), q(A) := max(1, sqrt(B(A))), and
  s_i := -log_2 rho_(i-1) (so h_i - 1 < s_i <= h_i + 2). On every four-trough
  window (the first supplying the incoming carry),
    s_(i+2) <= max{s_(i+1), B(A) s_i + 55(1 + v_i + v_(i+1))}.
  Consequently the limsup exponential base of height per ordinary hop along
  the capped true troughs is at most q(A): explicitly q(1/4) < 1.18386
  (B = 100489/71700), q(1/10) < 1.05247 (B = 100489/90720), and q(A) = 1 for
  A <= 1/50 (B(1/50) = 100489/100864 < 1; exact B(A) = 1 cutoff
  A_* = (1 + U - U^2)/(2 U) = 0.02295741... > 1/50). The same base holds per
  true trough when partial sums of v_i grow subexponentially in true-trough
  rank. For A <= 1/50, trough heights through rank n are O(1 + max_(j < n) v_j)
  (hence at most linear in ordinary-hop distance), and a divergent capped tail
  cannot have v_i + v_(i+1) = o(h_i). In particular: (b1) an eventual cap
  alpha <= 1/50 on all ordinary starts forces depth-one starts to disappear
  and excludes positive integer divergence outright, with no growth-rate
  assumption; (b2) an eventual cap alpha <= 1/4 together with eventually
  nondecreasing depths on consecutive ordinary starts also excludes positive
  integer divergence outright.
  (c) MIXED H1 TWO-HOP DIFFERENCE TEST, BANK FLOORS, AND EVERTSE-FREE DRIFT
  EXCLUSION:
  (c1) Mixed two-hop test: On any two consecutive bridges
  2^(L_i) m_(i+1) = 3^(M_i) m_i + C_i (L_i = G_i + d_(i+1), M_i = d_i + o_i,
  0 < C_i <= 2^(G_i) (3/2)^(o_i), rho_i = C_i / (2^(L_i) m_(i+1)) <= 2^(-E_i),
  E_i = h_(i+1) - beta o_i >= d_(i+1) - k L_i + beta d_i + k H_i + (1-k) H_(i+1))
  between selected ordinary starts, the positive integers
  X := 2^((L_0 - L_1)_+) 3^((M_1 - M_0)_+) m_1^2 and
  Y := 2^((L_1 - L_0)_+) 3^((M_0 - M_1)_+) m_0 m_2 satisfy
  X(1 - rho_0) = Y(1 - rho_1) and |X - Y| <= max(X rho_0, Y rho_1); whenever
  max(X rho_0, Y rho_1) < 1, oddness of m_j forces L_0 = L_1.
  (c2) Mixed H1 pd-anchor clock-variation bands: Along consecutive L577
  present-dominated anchors of a positive integer H1 tower, an eventual cap
  alpha_i <= A at those selected anchors forces infinitely many consecutive
  shift exponents to obey |L_(i+1)/L_i - 1| > delta for both
  (delta, A) = (1/20, 1/10) and (delta, A) = (1/5, 1/200).
  (c3) L13755(a3) > 23% cofactor floor: In both the guarded (j = 2) and
  unguarded (j = 1) dimension-3/5 constructions of L13755(a3)
  (d_(i+1) = ceil(21 d_i / 20), G_i = floor(3 d_(i+1)/2) - j ceil(sqrt(d_i))),
  for every choice of interior gap bits, every two-hop positive integer
  follower with d_1 >= 10^6 satisfies max_(0 <= i <= 2) alpha_i > 23/100.
  (c4) Zero-import local floors for W1-W4, paired orientations, and perturbed
  jitter ramp: For d_0 >= 1000, on two consecutive ordinary hops of W1-W4
  (L13743(b2)) or of any paired orientation tape in L13747/L13754,
    H_1 > d_1 - theta (d_1 - d_0),    H_0 > (2 - theta) d_1 + g_0 - 1;
  on the mixed perturbed ramp 1^(64 + 2 i + eps_i) 0^(24 + i) 010 of L13754(b)
  with arbitrary jitter eps_i in {0, 1} and d_0 >= 1000,
    H_1 > d_1 - beta - 3 theta,       H_0 > (2 - theta) d_1 + G_0 - theta - beta - 1.
  (c5) Evertse-free L13748(a) prescribed-drift exclusion: For either depth
  list D_i = D_0 + i or D_i = D_0 + floor(log_2(i + 1)), d_i = D_i + O(1),
  0-delimited gaps g_i (each starting and ending with 0 as in L13748(a)) of
  length G_i = floor((3 d_(i+1) - 6 floor(sqrt(d_(i+1))))/2), and cumulative
  odd counts O_i = floor((c_i + B(D_i - D_0))/theta), whenever
    0 < B < 2 - beta (5/(2 theta) - 1) = 1.6622868846...,
  every such infinite tape admits no positive fixed-odd-denominator rational
  entrance n_0 / q, with zero external imports. [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L577
  - L13747
  - L13748
  - L13754
  - L13755
  - L13760
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/_proof|_proof]]: Complete zero-import proof of L13766: true-trough local master equations,
signed two-hop determinant and four unnormalized quadrant margins, 32-state
1.46 ordinary-clock transport, small-cofactor recurrence and A<=1/50 plus
monotone A<=1/4 divergence kills, mixed-stretch two-hop test, H1 clock
bands, L13755(a3) >23% floor, W1-W4 / paired / jitter local floors, and
self-contained dyadic-shell summability removing Evertse from L13748(a) for
B < 1.6622868846... .

[[theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/evidence/_index|evidence/]]: Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite
for L13766 checking all 32,768 direct pair-weight inequalities, true-trough
determinant signs and polynomial margin identities, small-cofactor
recurrence constants, mixed H1 bands and L13755(a3) boundary triples near
d_1 = 10^6, constructive W1-W4 / paired / jitter double hops, and the
Evertse-free L13748(a) threshold.

***

**Establishes a self-contained, prime-free, Padé-free suite of two-hop determinant obstructions on arbitrary positive integer orbits and mixed `H1` towers: `1.46` ordinary-clock transport (complementing `L13760`'s sharper `1.425` four-trough transport), an elementary small-cofactor recurrence giving ceilings `1.18386` ($A = 1/4$), `1.05247` ($A = 1/10$), and `1` ($A \le 1/50$) that rules out positive integer divergence outright under eventual $\alpha \le 1/50$ or eventual $\alpha \le 1/4$ with nondecreasing ordinary depths, mixed `H1` clock-variation bands and a `> 23%` cofactor floor on both guarded and unguarded `L13755(a3)` followers ($d_1 \ge 10^6$), local linear bank floors on `W1`–`W4`, `L13747`/`L13754` paired tapes, and `L13754(b)` jitter ramps ($d_0 \ge 1000$), and an Evertse-free exclusion of positive fixed-odd-denominator rational entrances in `L13748(a)` for $B < 1.6622868846...$.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on
positive integers (and fixed positive odd-denominator rationals $n/q$ in
Clause `(c5)`), with $\theta := \log_2 3 = 1.5849625007...$,
$\beta := \theta - 1$, $k := \beta/\theta$, and $U := 317/200$. At an
**ordinary start** (first odd state of a maximal odd run) write
$x + 1 = 2^d m$ ($d \ge 1$, $m \ge 1$ odd), $H := \log_2 m$, $h := d + H$,
and $\alpha := H/h$; an ordinary hop obeys
$2^{g + d'} m' = 3^d m + 2^g - 1$ with $g = v_2(3^d m - 1) \ge 1$. A
**true trough** is an ordinary start with $d \ge 2$; a complete run between
consecutive true troughs $b_k, b_{k+1}$ (with $v_k = b_{k+1} - b_k \ge 1$
Syracuse contractions of total exponent $S_k \ge 2 v_k$) satisfies
$2^{L_k} m_{k+1} = 3^{M_k} m_k + c_k$ with $M_k = d_k - 1 + v_k$,
$L_k = d_{k+1} - 1 + S_k$, $0 < c_k < 2^{S_k}$, relative carry
$\rho_k = c_k / (2^{L_k} m_{k+1}) = f_k 2^{-h_{k+1}}$ ($f_k \in [1/4, 2)$),
and $e_k = -\log_2(1 - \rho_k) \in (0, 1)$. Every clause below is **100%
zero-import, prime-free, and Padé-free** and uses **no cyclicity**.

- **(a) Arbitrary-orbit `1.46` ordinary-clock transport.** On every finite
  segment of ordinary starts with heights $h(i)$, every $i, n$ in range obey
  $h(i + n) \le \frac{13}{10}(73/50)^n \max\{h(i), 1585000/73\}$. Between
  true troughs $b_0, b_N$ all having $h \ge 20{,}000$, the sharper bound
  $h(b_N) \le \frac{59581}{50000}(73/50)^{b_N - b_0} h(b_0)$ holds.
  *(Note:
  [[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760]]
  tightens the unrestricted zero-import exponential base on arbitrary orbits
  to $57/40 = 1.425$, with spectral rate $1.4246233234...$; Clause `(a)`
  records the ordinary-clock two-hop formulation and direct 32,768-triple
  certificate built on the four-quadrant determinant used throughout Clauses
  `(b)` and `(c)`.)*
- **(b) Small-cofactor recurrence and zero-import divergence exclusions.**
  Suppose consecutive true troughs satisfy $\alpha_i \le A \le 1/4$, and set
  $B(A) := \frac{U^2}{1 + U - 2 U A}$, $q(A) := \max(1, \sqrt{B(A)})$, and
  $s_i := -\log_2 \rho_{i-1} \in (h_i - 1, h_i + 2]$. On every four-trough
  window (the first supplying the incoming carry),
  $s_{i+2} \le \max\{s_{i+1}, B(A) s_i + 55(1 + v_i + v_{i+1})\}$. Hence the
  limsup exponential base of height per ordinary hop along capped true
  troughs is at most $q(A)$: explicitly $q(1/4) < 1.18386$
  ($B = 100489/71700$), $q(1/10) < 1.05247$ ($B = 100489/90720$), and
  $q(A) = 1$ for $A \le 1/50$ ($B(1/50) = 100489/100864 < 1$; exact
  $B(A) = 1$ cutoff $A_* = (1 + U - U^2)/(2 U) = 0.02295741... > 1/50$). The
  same base holds per true trough when partial sums of $v_i$ grow
  subexponentially in true-trough rank. **For $A \le 1/50$**, trough heights
  through rank $n$ are $O(1 + \max_{j < n} v_j)$ (at most linear in
  ordinary-hop distance), and a divergent capped tail cannot have
  $v_i + v_{i+1} = o(h_i)$. In particular: **(b1)** an eventual cap
  $\alpha \le 1/50$ on **all ordinary starts** forces depth-one starts to
  disappear ($v_i = 1$ eventually) and excludes positive integer divergence
  outright, with no growth-rate assumption; **(b2)** an eventual cap
  $\alpha \le 1/4$ together with eventually nondecreasing depths on
  consecutive ordinary starts also excludes positive integer divergence
  outright.
- **(c) Mixed `H1` two-hop difference test, bank floors, and Evertse-free
  drift exclusion.**
  1. *(Mixed two-hop test)* On any two consecutive bridges
     $2^{L_i} m_{i+1} = 3^{M_i} m_i + C_i$ ($L_i = G_i + d_{i+1}$,
     $M_i = d_i + o_i$, $0 < C_i \le 2^{G_i}(3/2)^{o_i}$,
     $\rho_i = C_i/(2^{L_i} m_{i+1}) \le 2^{-E_i}$,
     $E_i = h_{i+1} - \beta o_i \ge d_{i+1} - k L_i + \beta d_i + k H_i + (1-k) H_{i+1}$)
     between selected ordinary starts,
     $X := 2^{(L_0 - L_1)_+} 3^{(M_1 - M_0)_+} m_1^2$ and
     $Y := 2^{(L_1 - L_0)_+} 3^{(M_0 - M_1)_+} m_0 m_2$ obey
     $X(1 - \rho_0) = Y(1 - \rho_1)$ and
     $|X - Y| \le \max(X \rho_0, Y \rho_1)$; whenever
     $\max(X \rho_0, Y \rho_1) < 1$, oddness of $m_j$ forces $L_0 = L_1$.
  2. *(Mixed `H1` pd-anchor clock-variation bands)* Along consecutive
     [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]
     present-dominated anchors of a positive integer `H1` tower, an eventual
     cap $\alpha_i \le A$ at those selected anchors forces
     $|L_{i+1}/L_i - 1| > \delta$ infinitely often for both
     $(\delta, A) = (1/20, 1/10)$ and $(\delta, A) = (1/5, 1/200)$.
  3. *(`L13755(a3)` `> 23%` cofactor floor)* In both the guarded ($j = 2$)
     and unguarded ($j = 1$) dimension-$3/5$ constructions of
     [[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|L13755(a3)]]
     ($d_{i+1} = \lceil 21 d_i / 20 \rceil$,
     $G_i = \lfloor 3 d_{i+1}/2 \rfloor - j \lceil \sqrt{d_i} \rceil$), for
     every choice of interior gap bits, every two-hop positive integer
     follower with $d_1 \ge 10^6$ satisfies
     $\max_{0 \le i \le 2} \alpha_i > 23/100$.
  4. *(Zero-import local ramp floors)* For $d_0 \ge 1000$, on two
     consecutive ordinary hops of `W1`–`W4`
     ([[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|L13743(b2)]])
     or of any paired orientation tape in
     [[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_index|L13747]]
     / [[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|L13754]],
     one has $H_1 > d_1 - \theta(d_1 - d_0)$ and
     $H_0 > (2 - \theta) d_1 + g_0 - 1$; on the mixed perturbed ramp
     $1^{64 + 2i + \epsilon_i} 0^{24+i} 010$ of `L13754(b)` with arbitrary
     jitter $\epsilon_i \in \{0, 1\}$ and $d_0 \ge 1000$, one has
     $H_1 > d_1 - \beta - 3\theta$ and
     $H_0 > (2 - \theta) d_1 + G_0 - \theta - \beta - 1$.
  5. *(Evertse-free `L13748(a)` prescribed-drift exclusion)* For either depth
     list $D_i = D_0 + i$ or $D_i = D_0 + \lfloor \log_2(i + 1) \rfloor$,
     $d_i = D_i + O(1)$, **`0`-delimited gaps** $g_i$ (each starting and
     ending with `0`, as in
     [[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|L13748(a)]])
     of length
     $G_i = \lfloor (3 d_{i+1} - 6 \lfloor \sqrt{d_{i+1}} \rfloor)/2 \rfloor$,
     and cumulative odd counts
     $O_i = \lfloor (c_i + B(D_i - D_0))/\theta \rfloor$, whenever
     $0 < B < 2 - \beta(5/(2\theta) - 1) = 1.6622868846...$, every such
     infinite tape admits no positive fixed-odd-denominator rational entrance
     $n_0 / q$, with zero external imports.

The complete proof is on [the proof page](_proof.md).

## What it says

Eliminating the middle odd bank $m_1$ between two consecutive run equations
produces a single integer determinant $D$ divisible by $2^{\min(L_0, L_1)}$
whose sign matches $\operatorname{sign}(\rho_0 - \rho_1)$ unconditionally.
Tracking the negative log relative carry $s_i = -\log_2 \rho_{i-1}$
neutralizes the $D = 0$ degeneracy without any height threshold: both
$D < 0$ and $D = 0$ give $s_{i+2} \le s_{i+1}$, while $D > 0$ forces at
least one of four exact unnormalized margins to be negative. Under a small
cofactor fraction cap $\alpha_i \le A$, the contraction factor
$B(A) = U^2 / (1 + U - 2 U A)$ drops strictly below $1$ at
$A_* = 0.02295741... > 1/50$. Because every depth-one ordinary start
$x \ge 5$ has $\alpha(x) \ge \log_2 3 / (1 + \log_2 3) = 0.613147... > 1/2$,
an eventual cap $\alpha \le 1/50$ (or $\alpha \le 1/4$ with nondecreasing
depths) on all ordinary starts automatically eliminates depth-one starts and
kills positive integer divergence completely elementarily.

On arbitrary mixed `H1` stretches, the symmetric identity
$X(1 - \rho_0) = Y(1 - \rho_1)$ turns any strict carry-decay advantage over
$\max(2 H_1, H_0 + H_2 + |\Delta|)$ into the equality $L_0 = L_1$. This
rules out slowly varying shift exponents under small anchor banks, forces
every finite two-hop integer follower of `L13755(a3)`'s dimension-$3/5$
family ($d_1 \ge 10^6$) to carry a `> 23%` cofactor fraction, gives
immediate local linear floors on `W1`–`W4`, paired orientations, and the
jitter ramp, and replaces Evertse (1984) Theorem 2 on `L13748(a)` for every
drift parameter $B < 1.6622868846...$.

## What it does not give

- **No resolution of unrestricted `L527` or `H1` cofactor caps.** Clauses
  `(b)` and `(c2)` assume an explicit upper cap $A$ on cofactor fractions
  $\alpha_i = H_i / h_i$; the `H1` hypothesis $d_i \to \infty$ supplies no
  such cap (even $m_i = o(2^{d_i})$ is vastly weaker than
  $\log_2 m_i = o(d_i)$).
- **No transfer from local bank floors to initial quadratic floors.** On
  paired tapes and ramps, the exact linear drift
  $H_{i+1} - H_i = (\theta - 1.5) d_i + O(1)$ already creates quadratic
  internal bank growth from a bounded initial bank, so Clause `(c4)`'s local
  floors do not substitute for `L13747`'s initial-bank quadratic floor or
  alter `L13754`'s period barriers or `L13755(b2)`'s Padé valuations.
- **No signed-rational or large-$B$ replacement for Evertse / Subspace.**
  Clause `(c5)` covers positive fixed-odd-denominator rationals for
  $B < 1.6622868846...$; larger $B$ in `L13748(a)` still relies on Evertse,
  and signed-rational exclusions in `L13755(a)` still rely on the Subspace
  Theorem.

## What was on file and what is new

- **On file:** `L577` established the `H1` present-dominated clearance
  reduction; `L13743`, `L13747`, `L13748`, `L13754`, and `L13755` developed
  linear-forms, Tschakaloff, Evertse, Subspace, and cone obstructions on
  scheduled and irregular `G1` tower families; and `L13760` proved
  unrestricted `1.425` four-trough elementary transport on arbitrary orbits.
- **New here:** the zero-import small-cofactor recurrence in $s_i = -\log_2 \rho_{i-1}$
  yielding the $A \le 1/50$ ordinary-start divergence kill and the
  $A \le 1/4$ monotone-depth divergence kill; the direct 32,768-triple
  ordinary-clock `1.46` transport certificate; the mixed-stretch two-hop
  identity $X(1 - \rho_0) = Y(1 - \rho_1)$ with `H1` clock-variation bands
  and the `> 23%` finite-follower cofactor floor on both guarded and
  unguarded `L13755(a3)` tapes; the zero-import local bank floors on
  `W1`–`W4`, `L13747`/`L13754` paired orientations, and `L13754(b)`'s jitter
  ramp; and the Evertse-free exclusion of positive fixed-odd-denominator
  rationals in `L13748(a)` for $B < 1.6622868846...$.

## Standing

Proved, tier 0 (author-recorded by Plasma AI): 100% zero-import, prime-free,
and Padé-free (zero external literature theorems consumed). No independent
review record is filed, and no Lean declaration covers this claim.

**Dependency roles.**

- [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (tier 0)]]
  supplies the present-dominated `H1` anchor-clearance definition and
  eventual $Q_i = 3 d_{i+1} - 2 G_i \to \infty$ condition used in Clause
  `(c2)` (with the exit-clearance direction also proved inline in
  [_proof.md](_proof.md)).
- [[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_index|L13747 (tier 0)]]
  and [[theory/g1_tower/L13754_period_8_bank_irrationality_5k_flips_and_period_17_perturbed_ramp/_index|L13754 (tier 0)]]
  supply the paired-orientation and perturbed jitter-ramp schedule
  definitions analyzed in Clause `(c4)`.
- [[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|L13748 (tier 0)]]
  supplies the prescribed-drift `0`-delimited family definitions of Clause
  `(c5)` (and the irregular box of `L13748(d)` noted in [_proof.md](_proof.md)).
- [[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|L13755 (tier 0)]]
  supplies the guarded ($j = 2$) and unguarded ($j = 1$) dimension-$3/5$
  constructions analyzed in Clause `(c3)`.
- [[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760 (tier 0)]]
  supplies the sharper unrestricted zero-import `1.425` (`1.4246233234...`)
  four-trough transport benchmark noted alongside Clause `(a)`.

## How to verify

Read [the proof page](_proof.md), then run the self-contained verification
suite from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/evidence/main.py
```

Default (full) mode finishes in under five seconds using exact Python
`int`/`Fraction` arithmetic and 256-bit `flint.arb` ball arithmetic (zero
bare `assert`s). Pass `--quick` for a reduced empirical orbit range while
keeping every certificate, 32,768-triple check, corner check, and exact
constructive double-hop check active.

## Roadmap

- [ ] File an independent adversarial review under `docs/verification.md` to
      promote to tier 1.
- [ ] Determine whether `H1` clearance alone or multi-hop couplings force
      cofactor bounds below $A = 1/50$ or clock stability contradicting
      Clause `(c2)` on a divergent integer orbit toward
      [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
