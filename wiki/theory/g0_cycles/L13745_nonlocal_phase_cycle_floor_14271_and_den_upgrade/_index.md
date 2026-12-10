---
name: theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade
desc: |
  Deterministic non-local logarithmic-phase circle coupling with exhaustive
  shortcut descent on [1, 23*2^20] (band [17*2^20, 23*2^20]: 3,145,728 odd
  seeds, max first descent 292 steps), proving every nontrivial positive cycle
  state exceeds 24,117,248, raising the unconditional reduced-cell floor from
  12,276 to k >= 14,271 (p >= 22,619, K >= 14,271), and upgrading the
  unconditional linear DEN thresholds to 109.00 (L328) and 535.20 (CF-8228 +
  L13505(b)).
tags: []
sources: []
id: L13745
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on the positive
  integers, and put theta := log_2 3 and Z := 2^24 = 16,777,216. Let C be any
  nontrivial positive integer T-cycle (outside {1, 2}) of least shortcut period
  N, odd count K, g := gcd(N, K), and reduced coprime cell (p, k) := (N/g, K/g).
  (a) EXHAUSTIVE FINITE DESCENT AND STATE FLOOR: Every positive integer in
  [1, 23 * 2^20] = [1, 24,117,248] reaches 1 under T. In particular, every odd
  integer in the missing band [17 Z / 16, 23 Z / 16] = [17 * 2^20, 23 * 2^20]
  (3,145,728 odd seeds, 17,825,793 through 24,117,247) descends strictly below
  Z within at most 292 shortcut steps (longest at 20,638,335; peak shortcut
  state 153,148,462,601,876 at 19,638,399; at most 26 length-12 blocks to an
  endpoint below Z), and every odd integer in the lower gap (Z, 17 Z / 16)
  (524,288 odd seeds) descends strictly below Z within at most 216 steps.
  Hence every state (in particular every odd state) of C satisfies
  x > 24,117,248.
  (b) NON-LOCAL LOGARITHMIC-PHASE COUPLING AND REDUCED-CELL FLOOR: Using only
  x > Z and avoidance of [17 Z / 16, 23 Z / 16] by every odd state of C, put
  A := 17/16, B := 23/16, I := (1 - A^(-1) + B^(-1)) / (2 ln 2), and
  R(p, k) := 3 Z (p ln 2 - k ln 3) / k. Partitioning the K = g k odd states
  into g consecutive blocks of length k and coupling uniform phase on R / Z to
  the rotated regular k-grid yields the deterministic necessary condition
    0 < R(p, k) < K^(-1) sum_(i=0)^(K-1) (Z / x_i)
                <= min{1, I + 2 / k + 4 k / (3 Z ln 2)}.
  Over all coprime pairs (p, k) with 1 <= k <= 14,271 and R(p, k) in (0, 1),
  precisely (19457, 12276), (20511, 12941), and (21565, 13606) violate this
  bound, while (22619, 14271) is the first surviving cell. Consequently,
  unconditionally (with no external (H68) or (H71) verification hypothesis),
    k >= 14,271,   p >= 22,619,   K >= 14,271,   N >= 22,619.
  (c) UNCONDITIONAL DEN ACCEPTANCE SPINE UPGRADE: Combining p >= 22,619 with
  the unconditional cycle-margin bound eta = g (p - k theta) < 0.99254 of
  L13628(1a) yields, for every nontrivial positive integer T-cycle C:
  (c1) via L328: p / log_2(2 N) > 109.00, p / (log_2(2 N))^2 > 0.52535, and
  p / (log_2(2 N))^4 > 0.000012201;
  (c2) via the certified CF-8228 bound through q_4747 > 2^8192 and L13505(b):
  p / log_2(2 N) > 535.20, p / (log_2(2 N))^2 > 12.6641, and
  p / (log_2(2 N))^4 > 0.0070904.
  Consequently, any proved denominator floor
  log_2 q(w) >= c (N / g) - C log_2(2 N) (c > 0) on every primitive
  positive-window word w excludes all nontrivial positive integer T-cycles
  unconditionally whenever C / c <= 109.00 (via L328) or C / c <= 535.20
  (via CF-8228 and L13505(b)). [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L328
  - L13505
  - L13628
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_proof|_proof]]: Complete proof of L13745: exhaustive C11 descent through 23*2^20, blockwise logarithmic-phase circle coupling and two-arc superlevel bound on [17/16, 23/16], unimodular basis cell reduction excluding (19457, 12276), (20511, 12941), and (21565, 13606), and unconditional DEN spine upgrade to 109.00 and 535.20.

[[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/evidence/_index|evidence/]]: Zero-assert exact Fraction, 256-bit/18000-bit flint.arb, and exhaustive C11 verification suite for L13745 covering the full [1, 23*2^20] descent, exact cell scan and unimodular certificate, DEN thresholds, CF-8228, and rational/signed cycle controls including the mechanical (21565, 13606) and (22619, 14271) cycles.

***

**Coupling uniform circle phase to rotated regular $k$-grids across each reduced block of a hypothetical nontrivial cycle converts the exhaustively verified missing band $[17 \cdot 2^{20}, 23 \cdot 2^{20}]$ into a deterministic phase-envelope obstruction that excludes all reduced cells below $(22619, 14271)$ — raising the unconditional reduced odd-count floor from $12{,}276$ to $k \ge 14{,}271$ ($p \ge 22{,}619$), proving every cycle state exceeds $24{,}117{,}248$, and lifting the unconditional linear `DEN` thresholds from $95.19$ / $465.1$ to $109.00$ / $535.20$.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on the
positive integers, put $\theta := \log_2 3$ and $Z := 2^{24} = 16{,}777{,}216$,
and let $C$ be any nontrivial positive integer $T$-cycle of least shortcut
period $N$, odd count $K$, $g := \gcd(N, K)$, and reduced coprime cell
$(p, k) := (N/g, K/g)$.

- **(a) Exhaustive finite descent and state floor.** Every positive integer
  $1 \le x \le 23 \cdot 2^{20} = 24{,}117{,}248$ reaches $1$ under $T$. In
  particular, every odd integer in the band
  $[17 Z / 16, 23 Z / 16] = [17 \cdot 2^{20}, 23 \cdot 2^{20}]$
  ($3{,}145{,}728$ odd seeds, $17{,}825{,}793$ through $24{,}117{,}247$)
  descends strictly below $Z$ within at most $292$ shortcut steps (longest at
  $20{,}638{,}335$; peak shortcut state $153{,}148{,}462{,}601{,}876$ at
  $19{,}638{,}399$; at most $26$ length-$12$ shortcut blocks to an endpoint
  $< Z$), and every odd integer in the lower gap $(Z, 17 Z / 16)$ ($524{,}288$
  odd seeds) descends strictly below $Z$ within at most $216$ steps (peak
  $30{,}171{,}305{,}459{,}816$ at $16{,}786{,}431$). Hence every state (and in
  particular every odd state) of $C$ satisfies $x > 24{,}117{,}248$.
- **(b) Non-local logarithmic-phase coupling and reduced-cell floor.** Using
  only $x > Z$ and avoidance of $[17 Z / 16, 23 Z / 16]$ by every odd state of
  $C$, put $A := 17/16$, $B := 23/16$,
  $I := (1 - A^{-1} + B^{-1}) / (2 \ln 2)$, and
  $R(p, k) := 3 Z (p \ln 2 - k \ln 3) / k$. Partitioning the $K = g k$ odd
  states into $g$ consecutive blocks of length $k$ and coupling uniform phase
  on $\mathbb{R}/\mathbb{Z}$ to each rotated regular $k$-grid gives the
  deterministic necessary inequality
  $0 < R(p, k) < K^{-1} \sum_{i = 0}^{K - 1} Z / x_i \le \min\{1, I + 2/k + 4k / (3 Z \ln 2)\}$.
  Over all coprime $(p, k)$ with $1 \le k \le 14{,}271$ and $0 < R(p, k) < 1$,
  precisely $(19457, 12276)$, $(20511, 12941)$, and $(21565, 13606)$ violate
  this bound, while $(22619, 14271)$ is the first admissible cell. Therefore,
  unconditionally, $k \ge 14{,}271$, $p \ge 22{,}619$, $K \ge 14{,}271$, and
  $N \ge 22{,}619$.
- **(c) Unconditional `DEN` acceptance spine upgrade.** Combining
  $p \ge 22{,}619$ with $\eta = g(p - k \theta) < 0.99254$ from
  [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]]
  forces, for every nontrivial positive integer $T$-cycle $C$: via
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
  $p / \log_2(2 N) > 109.00$, $p / (\log_2(2 N))^2 > 0.52535$, and
  $p / (\log_2(2 N))^4 > 0.000012201$; and via the certified CF-$8228$ bound
  through $q_{4747} > 2^{8192}$ and
  [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]],
  $p / \log_2(2 N) > 535.20$, $p / (\log_2(2 N))^2 > 12.6641$, and
  $p / (\log_2(2 N))^4 > 0.0070904$. Hence any proved bound
  $\log_2 q(w) \ge c(N/g) - C \log_2(2 N)$ ($c > 0$) on all primitive
  positive-window words excludes all nontrivial positive integer $T$-cycles
  unconditionally whenever $C/c \le 109.00$ (Branch 1) or $C/c \le 535.20$
  (Branch 2).

The complete proof is on [the proof page](_proof.md).

## What it says

Pointwise `L3(iii)` uses only the single minimum state $x_{\min}$: even given
the full state floor $x_{\min} > 24{,}117{,}248$ of Clause `(a)`, `L3(iii)`
yields $x_{\mathrm{ub}}(21565, 13606) = 30{,}406{,}456... > 24{,}117{,}248$ and
therefore cannot exclude the reduced cell $(21565, 13606)$ (at any multiplicity
$g \ge 1$). Clause `(b)` breaks past that pointwise barrier by extracting
non-local distribution information from the missing band $[17 Z / 16, 23 Z / 16]$
across all $k$ phases of every reduced block simultaneously:

1. **Blockwise reset defeats large multiplicity $g$.** Partitioning into $g$
   blocks of length $k$ resets the phase drift error to at most $k C_Z$ inside
   each block, regardless of how large $g$ (or the full-cycle margin $\eta$)
   is, while coprimality $\gcd(p, k) = 1$ permutes the regular $k$-grid
   bijectively.
2. **Sharp two-arc envelope exclusion of $(21565, 13606)$.** Every superlevel
   set of the octave-band envelope $f(t)$ is a union of at most two circle arcs
   (including single endpoints and wraparound), so Voronoi coupling costs at
   most $2/k + 4 k C_Z$ and drops the mean $Z / x_i$ ceiling from $1$ down to
   below $0.546$, excluding $(21565, 13606)$ with margin exceeding $0.005817$.
3. **Physical rationality control confirms sharpness.** On the balanced-exponent
   rational closure at $(21565, 13606)$, the minimum floor is $21{,}934{,}179$
   with $1{,}863$ odd states inside the forbidden band; at $(22619, 14271)$,
   the balanced-exponent closure has minimum floor $32{,}525{,}517$ and $0$ band
   hits, showing that positive rational closure genuinely survives at the first
   admissible cell.

## What it does not give

- **No proof of `DEN(c, C)` or `L526`.** Clause `(c)` raises the unconditional
  linear `DEN` thresholds from `95.19` / `465.1` to `109.00` / `535.20`, but
  proves no denominator floor on primitive window words;
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] remains
  open.
- **No exclusion of `(22619, 14271)`.** The surviving cell $(22619, 14271)$ has
  $R \in (0.372092, 0.372093)$ below the current envelope bound
  $I + 2/k + 4k C_Z \in (0.546015, 0.546016)$, and admits an explicit positive
  rational closure avoiding the band.
- **No external `(H68)` or `(H71)` input.** All bounds here are unconditional
  in the sense of `L13628(1a)` (using only the self-contained finite C11
  descent and corpus claims).

## What was on file and what is new

- **On file:**
  [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]]
  proved $x_{\min} \ge 2^{24}$, $\eta < 0.99254$, and $K \ge 12{,}276$
  unconditionally;
  [[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|L13740 (d1)]]
  established the unconditional reduced-cell floor $k \ge 12{,}276$
  ($p \ge 19{,}457$) and linear `DEN` thresholds $95.19$ (`L328`) and $465.1$
  (CF-$8228$ + `L13505(b)`).
- **New here:** the deterministic blockwise circle-coupling inequality with a
  missing integer band $[17 Z / 16, 23 Z / 16]$, exhaustive C11 descent through
  $23 \cdot 2^{20} = 24{,}117{,}248$, exclusion of all reduced cells through
  $(21565, 13606)$ to obtain $k \ge 14{,}271$ ($p \ge 22{,}619$) unconditionally,
  and the upgraded unconditional `DEN` thresholds $109.00$ / $535.20$ ($d = 1$),
  $0.52535$ / $12.6641$ ($d = 2$), and $0.000012201$ / $0.0070904$ ($d = 4$).

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review record is
filed under the verification contract, and no Lean declaration covers this
claim.

**Dependency roles.**

- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
  supplies the effective irrationality measure
  $|\theta - p/k| > (360 k^{143/10})^{-1}$ for Branch 1 of Clause `(c)`.
- [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (tier 0)]]
  supplies the one-sided bound $p \ln 2 - k \ln 3 > 2^{-53} k^{-25/6}$ for
  $k > 2^{8192}$ in Branch 2 of Clause `(c)`.
- [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (tier 0)]]
  supplies the unconditional full-cycle margin $\eta < 0.99254$ in Clause `(c)`
  (and the base descent below $2^{24}$, which `evidence/assets/band_verify.c`
  also re-verifies independently).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/evidence/main.py
```

Default (full) mode compiles and executes `evidence/assets/band_verify.c`
exhaustively across all odd seeds in $[3, 24{,}117{,}248]$, certifies the
unimodular cell reduction, all-denominator scan, 18,000-bit CF-$8228$ bound,
all six `DEN` cutoffs, and all small and mechanical rational cycle controls in
under five seconds. Pass `--quick` to compile-check `band_verify.c` and replay
its extremal and sampled seeds in pure Python alongside all analytic and
small-cycle certificates in under two seconds.

## Roadmap

- [ ] File an independent fresh-context adversarial review under
  `docs/verification.md` to promote to tier 1.
- [ ] Extend the phase-envelope obstruction past $(22619, 14271)$ (requiring an
  integer-specific restriction beating the surviving rational control, with
  upper mean below $0.372092$) or prove a denominator floor within the upgraded
  Clause `(c)` thresholds toward
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
