---
name: theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths
desc: |
  Two-hop differencing crosses the single-hop [0.46, 0.60] Pade clearance wall
  through L13743(a1)'s 2 g_i = 3 d_(i+1) boundary: two consecutive ordinary
  hops with d_0 >= 10^12, H_j <= 10^(-4) d_j, and clearance in [0.46, c_*]
  (in any of four normalizations) are impossible up to (a) c_* = 0.56 by
  divisibility alone (zero-import), (b) c_* = 0.58 by prime-free Pade
  (zero-import), and (c) c_* = 0.60 using only BKLNW Cor 2.1 + Sch 76 Thm 6*
  (no RS 75). No single-hop conclusion follows.
tags: []
sources:
  - "Samuel Broadbent, Habiba Kadiri, Allysa Lumley, Nathan Ng, and Kirsten Wilk, Sharper bounds for the Chebyshev function theta(x), Math. Comp. 90 (2021), no. 331, 2281-2315 (arXiv:2002.11068v2), Corollary 2.1, p. 3 (library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1; Clause (c) only)."
  - "Lowell Schoenfeld, Sharper bounds for the Chebyshev functions theta(x) and psi(x). II, Math. Comp. 30 (1976), no. 134, 337-360, Theorem 6* / eq. (5.2*), p. 356 (library/schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star; Clause (c) only)."
id: L13768
statement: |
  Use the positive integer shortcut map T(x) = x/2 (x even), (3 x + 1)/2
  (x odd), with theta := log_2 3 = 1.5849625007... . Consider two consecutive
  ordinary hops 2^(L_i) m_(i+1) = 3^(d_i) m_i + 2^(g_i) - 1 (i = 0, 1) with
  depths d_0, d_1, d_2 >= 1, odd positive integer banks m_0, m_1, m_2,
  all-even gap lengths g_0, g_1 >= 1, shift exponents L_i := g_i + d_(i+1),
  bank heights H_j := log_2 m_j, and card scales Z_(card, i) := theta d_i + H_i.
  Assume d_0 >= 10^12, H_j <= 10^(-4) d_j for j = 0, 1, 2, and
  0.46 <= gamma_i <= c_* for i = 0, 1, where gamma_i is any one of the four
  clearance normalizations:
    (i)   g_i / L_i   (which includes the L13743(a1) boundary 2 g_i = 3 d_(i+1) at 0.60),
    (ii)  log_2(2^(g_i) - 1) / L_i,
    (iii) log_2(2^(g_i) - 1) / (theta d_i),
    (iv)  log_2(2^(g_i) - 1) / Z_(card, i).
  Then both k' := d_0 - d_1 > 0.143 d_0 and l := L_0 - L_1 > 0.2275 d_0 are
  strictly positive, the integer difference J := 2^l m_1^2 - 3^(k') m_0 m_2
  is odd (hence nonzero regardless of sign), and such a two-hop triple is
  impossible for:
  (a) c_* = 0.56 by elementary integer divisibility alone (100% zero-import,
  no Pade; certified slack w - l_+ = 0.0052711689... > 0.00527, below the
  continuous zero-bank divisibility cutoff 1 - (-theta + sqrt(theta^2 + 4 theta))/(2 theta)
  = 0.5614214185...);
  (b) c_* = 0.58 by prime-free Place-3 hypergeometric Pade at (13/25, 21/50)
  applied to the single difference master 3^(k') (m_0 m_2) + J = 2^l m_1^2
  via L13767(a) (100% zero-import, zero primes; certified slacks
  0.0022588389... > 0.00225 and 0.0670466756... > 0.06704);
  (c) c_* = 0.60 by Chebyshev-strengthened Place-3 hypergeometric Pade at
  (3/5, 9/25) applied to 3^(k') (m_0 m_2) + J = 2^l m_1^2 via L13767(a1),
  conditional ONLY on the two-bound Chebyshev pair BKLNW (2021) Corollary 2.1
  and Schoenfeld (1976) Theorem 6* (Rosser-Schoenfeld 1975 and BKLNW Table 14
  are NOT required): at N_0 = 6.25 * 10^7 (34 Schoenfeld cells) the certified
  slacks are 0.0171586890... > 0.01715 and 0.1281289210... > 0.12812, and at
  the realized scale N = floor(l/3) >= 7.5 * 10^10 (48 Schoenfeld cells) the
  certified slacks are 0.0175095659... > 0.01750 and 0.1284797664... > 0.12847.
  No exclusion of a single isolated hop is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L577
  - L13743
  - L13767
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_proof|_proof]]: Complete proof of L13768: single-hop bootstrap across all four clearance
normalizations, strict positivity of difference exponents k' = d_0 - d_1
and l = L_0 - L_1, oddness and nonvanishing of J = 2^l m_1^2 - 3^(k') m_0 m_2,
raw divisibility contradiction at c_* = 0.56, Place-3 Pade contradictions
on the difference master at c_* = 0.58 (prime-free) and c_* = 0.60 (BKLNW
Cor 2.1 + Schoenfeld 1976 Thm 6* only), and continuous-model carry
compression analysis.

[[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/evidence/_index|evidence/]]: Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite
for L13768 certifying all four clearance-normalization conversions, all
three two-hop wall exclusions (0.56 divisibility, 0.58 prime-free Pade,
0.60 two-bound Chebyshev Pade at N_0 = 6.25 * 10^7 and N_0 = 7.5 * 10^10
with zero Rosser-Schoenfeld cells), continuous-model carry compression,
and empirical difference-master identities.

***

**Bridges the single-hop `[0.46, 0.60]` hypergeometric Padé clearance wall all the way through `L13743(a1)`'s `2 g_i = 3 d_(i+1)` boundary (`g_i/L_i = 3/5 = 0.60`) by applying Place-3 Padé to the *difference* of two consecutive ordinary-hop exponents: two consecutive ordinary integer hops with $d_0 \ge 10^{12}$, $H_j \le 10^{-4} d_j$, and clearance in $[0.46, c_*]$ (in any of four normalizations) are impossible up to $c_* = 0.56$ by divisibility alone (zero-import), $c_* = 0.58$ by prime-free Padé (zero-import), and $c_* = 0.60$ using solely BKLNW (2021) Corollary 2.1 and Schoenfeld (1976) Theorem 6\* (no Rosser–Schoenfeld 1975 required).**

## Statement

Use the positive integer shortcut map $T(x) = x/2$ ($x$ even), $(3 x + 1)/2$
($x$ odd), with $\theta := \log_2 3 = 1.5849625007...$. Consider two
consecutive ordinary hops $2^{L_i} m_{i+1} = 3^{d_i} m_i + 2^{g_i} - 1$
($i = 0, 1$) with depths $d_0, d_1, d_2 \ge 1$, positive odd integer banks
$m_0, m_1, m_2$, all-even gap lengths $g_0, g_1 \ge 1$, shift exponents
$L_i := g_i + d_{i+1}$, bank heights $H_j := \log_2 m_j$, and card scales
$Z_{\mathrm{card}, i} := \theta d_i + H_i$. Assume $d_0 \ge 10^{12}$,
$H_j \le 10^{-4} d_j$ for $j = 0, 1, 2$, and $0.46 \le \gamma_i \le c_*$ for
$i = 0, 1$, where $\gamma_i$ is **any** of the four clearance normalizations:
`(i)` $g_i / L_i$ (which includes
[[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|L13743(a1)]]'s
exact boundary $2 g_i = 3 d_{i+1}$ at $3/5 = 0.60$),
`(ii)` $\log_2(2^{g_i} - 1)/L_i$,
`(iii)` $\log_2(2^{g_i} - 1)/(\theta d_i)$, or
`(iv)` $\log_2(2^{g_i} - 1)/Z_{\mathrm{card}, i}$.

Then $k' := d_0 - d_1 > 0.143 d_0 > 0$ and $l := L_0 - L_1 > 0.2275 d_0 > 0$,
the integer difference $J := 2^l m_1^2 - 3^{k'} m_0 m_2$ is odd (hence
nonzero regardless of sign), and such a two-hop triple is impossible for:

- **(a) $c_* = 0.56$ (100% zero-import, divisibility alone, no Padé):**
  raw divisibility yields $0 \le \log_2 |J| < l - w d_0 < 0$ with certified
  slack $w - l_+ = 0.0052711689... > 0.00527$ (strictly below the continuous
  zero-bank divisibility cutoff
  $1 - \frac{-\theta + \sqrt{\theta^2 + 4\theta}}{2\theta} = 0.5614214185...$).
- **(b) $c_* = 0.58$ (100% zero-import, prime-free Padé via `L13767(a)`):**
  applying the Place-3 prime-free row `(13/25, 21/50)` at $N_0 = 2000$ to the
  single difference master $3^{k'} (m_0 m_2) + J = 2^l m_1^2$ contradicts
  [[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767(a1)]]'s
  master inequality with certified slacks $0.0022588389... > 0.00225$
  (Branch 1) and $0.0670466756... > 0.06704$ (Branch 2).
- **(c) $c_* = 0.60$ (conditional ONLY on the two-bound Chebyshev pair
  [[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|BKLNW (2021) Corollary 2.1]]
  and
  [[../library/schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star|Schoenfeld (1976) Theorem 6*]];
  Rosser–Schoenfeld 1975 and BKLNW Table 14 are NOT used):** applying Place-3
  row `(3/5, 9/25)` to $3^{k'} (m_0 m_2) + J = 2^l m_1^2$ via `L13767(a1)`
  contradicts the master inequality with certified slacks
  $0.0171586890... > 0.01715$ and $0.1281289210... > 0.12812$ already at
  $N_0 = 6.25 \times 10^7$ ($34$ Schoenfeld-1976 cells), and
  $0.0175095659... > 0.01750$ and $0.1284797664... > 0.12847$ at the
  realized scale $N = \lfloor l/3 \rfloor \ge 7.5 \times 10^{10}$ ($48$
  Schoenfeld-1976 cells).

No exclusion of a single isolated hop follows. The complete proof is on
[the proof page](_proof.md).

## What it says

Single-hop hypergeometric Padé at $z = -8, 9$ hits an asymptotic clearance
ceiling near $g / L \le 0.4591$, well short of `L13743(a1)`'s clearance
boundary $2 g = 3 d'$ ($g / L = 0.60$). Direct positive composition of two
consecutive hops makes the relative carry *worse* (at $g/L = 0.60$,
$r = 0.4\theta = 0.633985...$, direct composition raises the carry ratio
from $0.60$ to $(1 + 0.60 r)/(1 + r) = 0.844800...$). Subtracting the two
hop equations instead eliminates the middle bank $m_1$ into a *single*
difference master equation $3^{k'}(m_0 m_2) + J = 2^l m_1^2$ whose odd
signed carry $J \ne 0$ has compressed relative carry ratio
$1 - r^2 / [\theta(1 - r)] = 0.307148... < 0.32$, far below `L13767(b)`'s
Place-3 reach $0.43834$. Because $l > 0.2275 d_0$ gives
$N = \lfloor l/3 \rfloor > 7.5 \times 10^{10}$, the `0.60` contradiction
requires only BKLNW Corollary 2.1 and Schoenfeld 1976 Theorem 6\* —
Rosser–Schoenfeld 1975 is completely unnecessary.

## What it does not give

- **No single-hop exclusion.** The theorem forbids *two consecutive*
  ordinary hops both having clearance in $[0.46, c_*]$ and tiny banks
  $H_j \le 10^{-4} d_j$; it makes no assertion about an isolated single hop.
- **No extension to large banks ($H_j > 10^{-4} d_j$) or mixed gaps.** The
  hypothesis requires ordinary (all-even-gap) hops and bank heights at most
  $10^{-4} d_j$ at all three endpoints ($d_0 \ge 10^{12}$).
- **No replacement for `L13743(a3)` ($g/L \approx 0.685$).** Beyond $0.60$,
  the compressed carry ratio increases again toward the Place-3 wall.

## What was on file and what is new

- **On file:** `L13743(a1)` established two-sided linear headroom
  $L > 2^{-48} Z$ on positive-clearance stretches ($2 G \le 3 d'$, i.e.
  $G/L \le 0.60$) via Matveev (2000), while `L13767` established $O(10^{-2})$–$O(10^{-1})$
  single-hop Padé headroom only up to $g/L \le 0.43834$ (asymptotic wall
  near $0.4591$).
- **New here:** the two-hop exponent-differencing reduction compressing the
  carry ratio from $0.60$ down to $0.307148...$, closing the entire
  `[0.46, 0.60]` consecutive-hop wall via elementary divisibility (`0.56`),
  prime-free Padé (`0.58`), and the minimal two-bound Chebyshev pair (`0.60`,
  without Rosser–Schoenfeld 1975).

## Standing

Proved, tier 0 (author-recorded by Plasma AI), strictly fenced by clause:
Clauses `(a)` and `(b)` are 100% zero-import and prime-free; Clause `(c)` is
conditional solely on BKLNW (2021) Corollary 2.1 and Schoenfeld (1976)
Theorem 6\* (neither Rosser–Schoenfeld 1975 nor BKLNW Table 14 is used). No
independent review record is filed, and no Lean declaration covers this
card.

**Dependency roles.**

- [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (tier 0)]]
  supplies the ordinary-hop bank equation $2^{g + d'} m' = 3^d m + 2^g - 1$.
- [[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|L13743 (tier 0)]]
  supplies the positive-clearance boundary $2 g = 3 d'$ (`L13743(a1)`) and
  card-scale normalization $Z_{\mathrm{card}} = \theta d + H$.
- [[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767 (tier 0)]]
  supplies the Place-3 hypergeometric Padé master inequality (`L13767(a1)`),
  the zero-import prime-free row `(13/25, 21/50)` (`L13767(a3)`, used in
  Clause `(b)`), and the defect-$2$ Kummer prime-cell divisor framework
  (`L13767(a1)`, used in Clause `(c)`).
- [[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|BKLNW (2021), Corollary 2.1 (read status: claims checked, proof not verified)]]
  supplies $\vartheta(x) \le (1 + 193378/10^{13}) x$ ($x \ge 0$) consumed
  only in Clause `(c)`.
- [[../library/schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star|Schoenfeld (1976), Theorem 6* (read status: claims checked, proof not verified)]]
  supplies $\vartheta(x) \ge (998697/10^6) x$ ($x \ge 1{,}155{,}901$)
  consumed only in Clause `(c)`.

## How to verify

Read [the proof page](_proof.md), then run the self-contained verification
suite from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/evidence/main.py
```

Both default (full) and `--quick` modes finish in under one second using
exact Python `int`/`Fraction` arithmetic and 256-bit `flint.arb` ball
arithmetic (zero bare `assert`s).

## Roadmap

- [ ] File an independent adversarial review under `docs/verification.md` to
      promote to tier 1 (and verify BKLNW Corollary 2.1 and Schoenfeld
      Theorem 6\* to clear external read-status debt for Clause `(c)`).
- [ ] Explore raising the bank cap $H_j \le 10^{-4} d_j$ to larger linear
      fractions and extending two-hop exponent differencing to mixed-gap
      `H1` stretches toward
      [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
