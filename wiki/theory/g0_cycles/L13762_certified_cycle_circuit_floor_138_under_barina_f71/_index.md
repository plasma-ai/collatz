---
name: theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71
desc: |
  Certified circuit floor m >= 138 for every nontrivial positive integer
  T-cycle conditional only on Barina (2025) F_71 and Rhin L328 (via Pade-free,
  prime-free L13760 transport and L13761's 40 rise rows; zero Hercher or
  unrefereed preprints): cascades H_min -> 91 -> 81, excludes all 45 cell/pair
  combinations for 1 <= m <= 137, and pins the exact m = 138 first open
  relaxation at (73, 74] / p41.
tags: []
sources:
  - David Barina, Improved verification limit for the convergence of the Collatz
    conjecture, J. Supercomput. 81, article 810 (2025),
    doi:10.1007/s11227-025-07337-0, Section 6
    (library/barina_2025_improved_verification_limit/section_6).
id: L13762
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on the positive
  integers, and put theta := log_2 3, L := ln 2, and H(x) := log_2(x + 1).
  Assume Barina (2025) Section 6 (F_71: every positive integer n < 2^71 reaches
  1 under T, so every state of a nontrivial positive integer T-cycle satisfies
  x >= 2^71 and H_min := H(x_min) > 71). Using only this hypothesis together
  with L3, L328 (Rhin 1987), L13760, and L13761 -- with Pade-free and
  prime-free orbit growth and finite exclusion, zero Hercher Theorem 23, and
  zero unrefereed preprints (note that L328 itself uses Rhin's published Pade
  measure):
  (a) CERTIFIED CIRCUIT-COUNT FLOOR m >= 138: Every nontrivial positive integer
  T-cycle has at least m >= 138 circuits (maximal odd runs / local minima) in
  one least period. Specifically, for every 1 <= m <= 137:
  - The initial L328 + L13760 odd-step budget
    K_0 = ceil(100000 (57/40)^137) = 118,205,154,562,059,262,182,597,424
    cascades via unimodular Farey brackets and the L13760 + L13761(c) 40-row
    height profile through H_min <= 91 (K_1 = 1,135,071,822,937,691,499,741) to
    H_min <= 81 (K_2 = 1,134,879,162,296,603,674,218);
  - Over the ten remaining dyadic cells H_min in (b, b + 1] (71 <= b <= 80),
    exact unimodular lattice enumeration yields exactly 45 admissible integer
    cell/pair combinations (including 16 non-primitive pairs), and joint
    marked-population convolutions (B in [b + 1, b + 37], verified explicitly
    for monotonicity and superadditivity including B in {80, 85}) strictly
    exclude all 45 combinations (minimum relative clock margin > 0.53%).
  Because all profile, lattice, and marked-convolution ceilings are monotone in
  m, all 1 <= m <= 137 are excluded simultaneously.
  (b) EXACT FIRST OPEN RELAXATION AT m = 138: Under the same 40-row / L13760
  profile and marked-population relaxation at cap M = 138, the first surviving
  cell/pair relaxation occurs in dyadic cell H_min in (73, 74] at the coprime
  pair (N, K) = (325919355854421968365, 205632218873398596256) (exact p41
  unimodular bracket denominator threshold); this is a profile relaxation
  survivor with no integer cycle exhibited. [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L3
  - L328
  - L13760
  - L13761
created: 2026-12-10T07:22:00Z
updated: 2026-12-10T07:22:00Z
---

# theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_proof|_proof]]: Proof of L13762: Barina F_71 + Rhin L328 root cascade H_min -> 91 -> 81 using L13760 elementary 57/40 transport and L13761's 40 rise rows, exhaustive unimodular lattice enumeration and marked-population clock exclusion of all 45 cell/pair combinations for 1 <= m <= 137, and exact identification of the m = 138 open relaxation at (73, 74] / p41.

[[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, and 2500-bit flint.arb verification suite for L13762 regenerating all 40 rise rows, checking the five named Farey brackets (p35..p49), root cascade K_0 -> 91 -> 81, marked convolutions at B = 80 and 85, explicit .upper()/.lower() exclusion of all 45 cell/pair combinations for 1 <= m <= 137, and the exact m = 138 open pair at (73, p41).

***

**Conditional only on Barina's published convergence floor $F_{71}$ ($x < 2^{71}$) and Rhin's published measure `L328`, combining the elementary four-circuit $57/40$ transport of `L13760` with the forty congruence-certified rise rows of `L13761(c)` (Padé-free and prime-free growth and exclusion; zero Hercher Theorem 23 and zero unrefereed preprints) certifies $m \ge 138$ for every nontrivial positive integer $T$-cycle by cascading $H_{\min} \to 91 \to 81$ and excluding all $45$ admissible dyadic cell/pair combinations for $1 \le m \le 137$, while pinning the exact $m = 138$ frontier to cell $(73, 74]$ at the `p41` threshold $(N, K) = (325919355854421968365, 205632218873398596256)$.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on the
positive integers, and put $\theta := \log_2 3$, $L := \ln 2$, and
$H(x) := \log_2(x + 1)$. Assume
[[../library/barina_2025_improved_verification_limit/section_6|Barina (2025), Section 6]]
($F_{71}$: every positive integer $n < 2^{71}$ reaches $1$ under $T$, so every
state of a nontrivial positive integer $T$-cycle satisfies $x \ge 2^{71}$ and
$H_{\min} := H(x_{\min}) > 71$). Using only this external hypothesis together
with
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]],
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760]],
and
[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761]]
— with Padé-free and prime-free orbit growth and finite exclusion, zero Hercher
Theorem 23, and zero unrefereed preprints (while `L328` itself is Rhin's
published Padé measure, so the full theorem is not globally Padé-free):

- **(a) Certified circuit-count floor $m \ge 138$.** Every nontrivial positive
  integer $T$-cycle has at least $m \ge 138$ circuits (maximal odd runs / local
  minima) in one least period. Specifically, at cap $M = 137$:
  - The initial `L328` + `L13760` odd-step budget
    $K_0 = \lceil 100000\,(57/40)^{137} \rceil = 118{,}205{,}154{,}562{,}059{,}262{,}182{,}597{,}424$
    cascades via unimodular Farey brackets and the `L13760` + `L13761(c)`
    $40$-row height profile through $H_{\min} \le 91$
    ($K_1 = 1{,}135{,}071{,}822{,}937{,}691{,}499{,}741$) to $H_{\min} \le 81$
    ($K_2 = 1{,}134{,}879{,}162{,}296{,}603{,}674{,}218$).
  - Across the ten remaining dyadic cells $H_{\min} \in (b, b + 1]$
    ($71 \le b \le 80$), exact unimodular lattice enumeration produces exactly
    $45$ admissible integer cell/pair combinations (including $16$
    non-primitive pairs), and joint marked-population convolutions
    ($B \in [b + 1, b + 37]$, checked explicitly for monotonicity and
    superadditivity including $B \in \{80, 85\}$) strictly exclude all $45$
    combinations (tightest relative clock margin $> 0.53\%$).
  - Because the root budget, height profiles, lattice ranges, and marked
    convolutions are all monotone upper bounds in $m$, every $1 \le m \le 137$
    is excluded simultaneously.
- **(b) Exact first open relaxation at $m = 138$.** Under the same $40$-row /
  `L13760` profile and marked-population relaxation at cap $M = 138$, the first
  surviving cell/pair combination occurs in dyadic cell $H_{\min} \in (73, 74]$
  at the coprime pair $(N, K) = (325919355854421968365, 205632218873398596256)$
  (the exact `p41` unimodular bracket denominator threshold); this is a
  relaxation survivor with no integer cycle exhibited.

The complete proof is on [the proof page](_proof.md).

## What it says

1. **Thirty-nine rungs beyond `L13510` on peer-reviewed inputs alone.**
   [[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510]]
   reached $m \ge 99$ using Hercher Theorem 23 and Simons–de Weger, while
   outside the corpus
   [[problems/collatz/no_nontrivial_cycles/claims/2026_10_24_marshall|Marshall's Lean claim]]
   reached $m \ge 112$ and
   [[problems/collatz/no_nontrivial_cycles/claims/2026_12_04_principia_native113|Principia's Native113 claim]]
   reached $m \ge 113$ on exponent-word cycles under $F_{71}$. Clause `(a)`
   reaches $m \ge 138$ on ordinary positive integer $T$-cycles consuming only
   two peer-reviewed inputs (Barina $F_{71}$ and Rhin `L328`) and zero
   unrefereed preprints or Chebyshev prime bounds.
2. **Exact diagnosis of the $m = 138$ frontier.** Clause `(b)` isolates the
   exact bottleneck stopping the $40$-row / $57/40$ engine: cell $(73, 74]$ at
   the `p41` convergent-threshold pair
   $(325919355854421968365, 205632218873398596256)$.

## What it does not give

- **Conditional on Barina's computational verification $F_{71}$.** Barina
  (2025) Section 6 is held at read status *claims checked; computational
  verification not rerun*; the unconditional circuit floor in this corpus
  remains `L13761(d1)`'s $m \ge 60$ from self-contained descent.
- **Not globally Padé-free.** Although the orbit growth (`L13760`), the $40$
  rise rows (`L13761(c)`), and the entire finite exclusion use no Padé
  approximants and no prime-counting bounds, the initial height ceiling
  $H_{\min} < 8 + 15 \log_2 K$ consumes `L328` (Rhin 1987), whose own proof
  uses Padé approximants.
- **No proof of `L526` and no exclusion of $m \ge 138$.** Finite circuit-count
  exclusions leave every $m \ge 138$ open;
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] remains
  open.

## What was on file and what is new

- **On file:** `L13510` certified $m \ge 99$ conditional on Hercher Theorem 23
  and Simons–de Weger; `L13760` provides the elementary four-circuit $57/40$
  transport; `L13761` provides the $40$ congruence-certified natural rise rows
  and the unconditional $m \ge 60$ floor. Outside the corpus,
  [[problems/collatz/no_nontrivial_cycles/claims/2026_12_04_principia_native113|Principia Native113]]
  claimed $m \ge 113$ under $F_{71}$ using six rise rows and a $73/50$
  transport.
- **New here:** The certified $m \ge 138$ circuit-count floor on Barina $F_{71}$
  and `L328` alone (cascade $K_0 \to 91 \to 81$ and strict `.upper()`/`.lower()`
  exclusion of all $45$ admissible cell/pair combinations for $1 \le m \le 137$)
  and exact characterization of the first open relaxation at $m = 138$
  ($(73, 74]$ / `p41`).

## Standing

Proved, tier 0: author-recorded by Plasma AI, conditional on Barina (2025)
Section 6 ($F_{71}$). No independent review record is filed under the
verification contract, and no Lean declaration covers this claim.

**Dependency roles.**

- [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0)]] supplies
  the cycle product identity $\Lambda = \sum_{\text{odd}} \ln(1 + 1/(3 x))$
  used in the root cascade, lattice bounds, and lower clock inequality.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  supplies $|\theta - N/K| > (360 K^{143/10})^{-1}$ for all $K \ge 1$,
  yielding the initial height ceiling $H_{\min} < 8 + 15 \log_2 K$.
- [[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760 (tier 0)]]
  supplies the elementary four-circuit $57/40$ transport certificate, potential
  weights, and depth ratio $D_{\max} = 10^6 / 1416187$.
- [[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761 (tier 0)]]
  supplies the $40$ unconditionally certified natural rise rows (`L13761(c)`),
  which are also independently regenerated in `evidence/main.py`.
- [[../library/barina_2025_improved_verification_limit/section_6|Barina (2025), Section 6]]
  (held in the library at read status *claims checked; computational
  verification not rerun*) supplies the explicit conditional hypothesis
  $x_{\min} \ge 2^{71}$ ($H_{\min} > 71$).

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/evidence/main.py
```

Default (full) mode regenerates all $40$ rise rows from congruences and runs
the complete $M = 137$ cascade, marked convolutions, $45$-pair exclusion,
small-$m$ monotonicity spot checks, and $M = 138$ open-pair check in about
twenty seconds. Pass `--quick` for a check in under two seconds running the
complete $M = 137$ cascade, all $45$ pair exclusions, marked convolutions, and
$M = 138$ check alongside a fast subset of the rise rows.

## Roadmap

- [ ] File an independent fresh-context review under `docs/verification.md` to
  promote to tier 1.
- [ ] Formalize the $40$-row verifier, `L13760` transport checker, and $45$-pair
  certificate in Lean to promote to tier 2.
- [ ] Strengthen local rise rows or sharpen transport below $57/40$ to close
  the $(73, 74]$ / `p41` relaxation at $m = 138$ and advance toward
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
