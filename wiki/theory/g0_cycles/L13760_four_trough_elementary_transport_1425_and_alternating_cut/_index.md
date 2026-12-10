---
name: theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut
desc: |
  Unconditional elementary four-circuit orbit transport at rate 57/40 (exact
  graph spectral rate 1.424623323407... on 1->5->6->7->1, restart < 20018.78)
  via four-trough a_1-canceling elimination surviving alpha_1 = 1/2 and a
  3,920-node / 3,187-leaf rational certificate, holding on ALL positive
  integer orbits down to x_0 = 1 without cyclicity, Pade, primes, Subspace,
  or F_71; plus the scoped 62->138->62 alternating cut H_2/H_0 < (1.39958)^2.
tags: []
sources: []
id: L13760
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on the positive
  integers, and put theta := log_2 3, beta := theta - 1 = log_2(3/2),
  s_0 := 9906/6250 < theta < s_1 := 317/200, and H(x) := log_2(x + 1).
  Starting from any positive odd integer x_0 >= 1 (with no cyclicity
  assumption), define the sequence of ordinary circuit heads x_0, x_1, ... by
  d_i := v_2(x_i + 1) >= 1, u_i := (x_i + 1)/2^(d_i) odd,
  b_i := v_2(3^(d_i) u_i - 1) >= 1, x_(i+1) := (3^(d_i) u_i - 1)/2^(b_i),
  H_i := H(x_i), L_i := b_i + d_(i+1), and R_i := 2^(L_i) u_(i+1) / (3^(d_i) u_i).
  A true trough is an odd state x_i = 3 (mod 4) with r_i := v_2(x_i + 1) >= 2,
  a_i := (x_i + 1)/2^(r_i) odd, and cofactor fraction alpha_i := (log_2 a_i)/H_i;
  a complete true-trough run from x_i to the next true trough x_(i+1) consists
  of r_i - 1 rising odd steps followed by v_i >= 1 contracting odd-to-odd steps
  of valuations e >= 2 (total drop S_i), giving M_i := r_i - 1 + v_i,
  L_i := S_i + r_(i+1) - 1, 3^(M_i) a_i + c_i = 2^(L_i) a_(i+1), and
  R_i := 2^(L_i) a_(i+1) / (3^(M_i) a_i).
  (a) FOUR-TROUGH a_1-CANCELING ELIMINATION AND NONVANISHING: On any three
  consecutive complete true-trough runs x_0 -> x_1 -> x_2 -> x_3, putting
  U := L_0 + L_1 - L_2 and V := M_0 + M_1 - M_2 yields the integer determinant
    D := 2^(U_+) 3^((-V)_+) a_2^2 - 2^((-U)_+) 3^(V_+) a_0 a_3,
  whose sign equals sgn(R_0 R_1 - R_2) and in which the middle cofactor a_1
  cancels identically (surviving alpha_1 = 1/2). Each complete run has total
  contracting error E_i in [1/2, 2), odd positive carry c_i = 2^(S_i - 1) E_i < 2^(S_i),
  and R_i - 1 = E_i / (x_(i+1) + 1 - E_i); consequently H_3 >= H_1 + 4 forces
  R_0 > R_2 and hence D > 0 unconditionally on arbitrary true-trough segments.
  (b) CERTIFIED ELEMENTARY FOUR-CIRCUIT TRANSPORT ON ALL POSITIVE INTEGER ORBITS:
  Let w : [0, 1] -> [1, 1416187/10^6] linearly interpolate the ordinates
  10^(-6) (1000000, 1147328, 1234043, 1242072, 1297683, 1351582, 1385948,
  1385714, 1416187) on the grid t = (0, 25, 40, 50, 60, 70, 80, 90, 100)/100,
  and define the circuit potential P_i := H_i w(d_i / H_i). Unconditionally for
  EVERY positive odd integer x_0 >= 1 and its entire forward orbit of ordinary
  circuit heads (arbitrary or hypothetical divergent orbits included, with zero
  cyclicity, zero Pade approximants, zero prime bounds, zero Subspace Theorem,
  and zero verification floor F_71):
  (b1) Uniform four-circuit contraction: The 64 rational decision trees in
  evidence/transport1425.json (3,920 nodes, 3,187 leaves) certify exact rational
  bin-transition ceilings Q_(a,b) < (57/40)^4 (maximum leaf bound < 4.122946 <
  10556001/2560000 = (57/40)^4) such that whenever d_i/H_i lies in bin a and
  d_(i+4)/H_(i+4) lies in bin b (0 <= a, b <= 7),
    P_(i+4) <= Q_(a,b) max(P_i, 20000) < (57/40)^4 max(P_i, 20000).
  (b2) Exact certified-graph spectral rate and rational fourth-power Lyapunov
  weights: On the 8-state transition graph (Q_(a,b)), the maximum cycle
  geometric mean is attained on the 4-cycle 1 -> 5 -> 6 -> 7 -> 1 with exact
  product D_* = 57574582645565077747524970940200479161623072449957 / (2 * 10^47),
  giving exact per-circuit spectral rate D_*^(1/16) = 1.424623323407...
  (in (1424623323407/10^12, 1424623323408/10^12)). Exact rational fourth-power
  weights Y_0, ..., Y_7 >= 1 (Z_a := Y_a^(1/4), max_a Z_a = 1.000938500...)
  satisfy Q_(a,b)^4 Y_b <= D_* Y_a for all 0 <= a, b <= 7, giving spectral-rate
  four-circuit transport with constant restart floor 20000 max_a Z_a =
  20018.770012... < 20018.77002.
  (b3) All-distance height envelope: For every integer d >= 0 and every i >= 0,
    H_(i+d) <= (1416187/10^6) ((317/200)/(57/40))^3 (57/40)^d max(H_i, 20000)
            = (45112655295431/23149125000000) (57/40)^d max(H_i, 20000)
            < 1.94878448 (57/40)^d max(H_i, 20000),
  with exact prefactor 1.948784470... and max_(t in [0,1]) t/w(t) = 10^6/1416187.
  (c) SCOPED ALTERNATING PAIR CUT (62 -> 138 -> 62): On any three consecutive
  true troughs x_0 -> x_1 -> x_2 with H_0 >= 5 * 10^8, contracting-step counts
  1 <= v_0, v_1 <= 199, and cofactor fractions alpha_0, alpha_2 in
  [19/160, 3/25] and alpha_1 in [99/200, 1/2], retaining the shared middle
  height H_1 in the two-run determinant forces
    H_2 / H_0 < (69979/50000)^2 = (1.39958)^2
  (upper square root 1.399579987... < 1.39958). This cut is scoped strictly to
  the 62 -> 138 -> 62 triple and does not establish a global rate below 1.40.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-10T07:18:42Z
updated: 2026-12-10T20:15:39Z
---

# theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_proof|_proof]]: Proof of L13760: four-trough a_1-canceling elimination and nonvanishing,
exact disjunctive certificate reconstruction over 3,920 nodes and 3,187
leaves yielding uniform 57/40 transport and graph spectral rate
D_*^(1/16) = 1.424623323407... on arbitrary positive integer orbits, and
the scoped 62->138->62 alternating pair cut.

[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/evidence/_index|evidence/]]: Zero-assert exact Fraction and 2500-bit flint.arb verification suite for L13760 reconstructing all 64 decision trees in transport1425.json (3,920 nodes, 3,187 leaves), spectral rate D_*^(1/16) and all eight rational fourth-power Lyapunov weights, the scoped 62->138->62 cut, and empirical non-cyclic and true-trough 4-tuple checks.

***

**Four-trough $a_1$-canceling determinant elimination survives the $\alpha_1 = 1/2$ barrier and, combined with a 3,920-node / 3,187-leaf rational certificate, proves unconditional elementary four-circuit transport $P_{i + 4} \le (57/40)^4 \max(P_i, 20000)$ (exact certified-graph spectral rate $D_*^{1/16} = 1.424623323407...$ on $1 \to 5 \to 6 \to 7 \to 1$, restart floor $20018.770012... < 20018.77002$, and all-distance height envelope $H_{i + d} \le 1.94878448\,(57/40)^d \max(H_i, 20000)$) on every arbitrary or hypothetical divergent positive integer orbit down to $x_0 = 1$ with zero cyclicity, zero Padé, zero primes, zero Subspace Theorem, and zero $F_{71}$, alongside the scoped `62 -> 138 -> 62` alternating pair cut $H_2 / H_0 < (1.39958)^2$.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on the
positive integers, and put $\theta := \log_2 3$, $\beta := \theta - 1 = \log_2(3/2)$,
$s_0 := 9906/6250 < \theta < s_1 := 317/200$, and $H(x) := \log_2(x + 1)$.
Starting from any positive odd integer $x_0 \ge 1$ (without assuming cyclicity),
define the forward sequence of ordinary circuit heads $x_0, x_1, \dots$ by
$d_i := v_2(x_i + 1) \ge 1$, $u_i := (x_i + 1) / 2^{d_i}$ odd,
$b_i := v_2(3^{d_i} u_i - 1) \ge 1$, $x_{i + 1} := (3^{d_i} u_i - 1) / 2^{b_i}$,
$H_i := H(x_i)$, $L_i := b_i + d_{i + 1}$, and
$R_i := 2^{L_i} u_{i + 1} / (3^{d_i} u_i)$. A true trough is an odd integer
$x_i \equiv 3 \pmod 4$ with $r_i := v_2(x_i + 1) \ge 2$,
$a_i := (x_i + 1) / 2^{r_i}$ odd, and cofactor fraction
$\alpha_i := (\log_2 a_i) / H_i$; a complete true-trough run $x_i \to x_{i + 1}$
consists of $r_i - 1$ rising odd steps followed by $v_i \ge 1$ contracting
odd-to-odd steps of valuations $e \ge 2$ (total drop $S_i$), with
$M_i := r_i - 1 + v_i$, $L_i := S_i + r_{i + 1} - 1$,
$3^{M_i} a_i + c_i = 2^{L_i} a_{i + 1}$, and
$R_i := 2^{L_i} a_{i + 1} / (3^{M_i} a_i)$.

- **(a) Four-trough $a_1$-canceling elimination and nonvanishing.** On any three
  consecutive complete true-trough runs $x_0 \to x_1 \to x_2 \to x_3$, setting
  $U := L_0 + L_1 - L_2$ and $V := M_0 + M_1 - M_2$ produces the integer
  determinant
  $D := 2^{U_+} 3^{(-V)_+} a_2^2 - 2^{(-U)_+} 3^{V_+} a_0 a_3$,
  which eliminates $a_1$ identically (surviving $\alpha_1 = 1/2$) and satisfies
  $\operatorname{sgn}(D) = \operatorname{sgn}(R_0 R_1 - R_2)$. The combined
  contracting error $E_i$ of $v_i \ge 1$ contractions satisfies
  $1/2 \le E_i < 2$, $c_i = 2^{S_i - 1} E_i$ is a positive odd integer strictly
  below $2^{S_i}$, and $R_i - 1 = E_i / (x_{i + 1} + 1 - E_i)$. Hence
  $H_3 \ge H_1 + 4$ forces $R_0 > R_2$ and therefore $D > 0$ unconditionally on
  arbitrary true-trough segments.
- **(b) Certified elementary four-circuit transport on all positive integer orbits.**
  Let $w : [0, 1] \to [1, 1416187/10^6]$ linearly interpolate the ordinates
  $10^{-6}(1000000, 1147328, 1234043, 1242072, 1297683, 1351582, 1385948, 1385714, 1416187)$
  on the grid $t = (0, 25, 40, 50, 60, 70, 80, 90, 100)/100$, and define
  $P_i := H_i w(d_i / H_i)$. Unconditionally for every positive odd integer
  $x_0 \ge 1$ and its entire forward orbit of ordinary circuit heads (including
  arbitrary and hypothetical divergent orbits, with zero cyclicity, zero Padé
  approximants, zero prime bounds, zero Subspace Theorem, and zero verification
  floor $F_{71}$):
  - **(b1) Uniform four-circuit contraction:** The $64$ rational decision trees
    in [transport1425.json](evidence/transport1425.json) ($3{,}920$ nodes,
    $3{,}187$ leaves) certify exact rational bin-transition bounds
    $Q_{a b} < (57/40)^4$ (maximum leaf bound $< 4.122946 < 10556001/2560000 = (57/40)^4$)
    such that whenever $d_i / H_i$ lies in bin $a$ and $d_{i + 4} / H_{i + 4}$
    lies in bin $b$ ($0 \le a, b \le 7$),
    $P_{i + 4} \le Q_{a b} \max(P_i, 20000) < (57/40)^4 \max(P_i, 20000)$.
  - **(b2) Exact certified-graph spectral rate and rational fourth-power Lyapunov weights:**
    On the $8$-state transition graph $(Q_{a b})$, the maximum cycle geometric
    mean is attained on $1 \to 5 \to 6 \to 7 \to 1$ with exact product
    $D_* = 57574582645565077747524970940200479161623072449957 / (2 \cdot 10^{47})$,
    giving per-circuit spectral rate $D_*^{1/16} = 1.424623323407...$ (certified
    in $(1424623323407/10^{12}, 1424623323408/10^{12})$). Exact rational
    fourth-power weights $Y_0, \dots, Y_7 \ge 1$ ($Z_a := Y_a^{1/4}$,
    $\max_a Z_a = 1.000938500...$) satisfy $Q_{a b}^4 Y_b \le D_* Y_a$ for all
    $0 \le a, b \le 7$, yielding spectral-rate four-circuit transport with
    constant restart floor $20000 \max_a Z_a = 20018.770012... < 20018.77002$.
  - **(b3) All-distance height envelope:** For every integer $d \ge 0$ and every
    $i \ge 0$,
    $H_{i + d} \le \frac{1416187}{10^6}\bigl(\frac{317/200}{57/40}\bigr)^3 (57/40)^d \max(H_i, 20000) = \frac{45112655295431}{23149125000000} (57/40)^d \max(H_i, 20000) < 1.94878448\,(57/40)^d \max(H_i, 20000)$,
    with exact prefactor $1.948784470...$ and
    $\max_{t \in [0, 1]} t / w(t) = 10^6 / 1416187 = 0.706121437...$.
- **(c) Scoped alternating pair cut (`62 -> 138 -> 62`).** For any three
  consecutive true troughs $x_0 \to x_1 \to x_2$ with $H_0 \ge 5 \cdot 10^8$,
  contracting-step counts $1 \le v_0, v_1 \le 199$, and cofactor fractions
  $\alpha_0, \alpha_2 \in [19/160, 3/25]$ and $\alpha_1 \in [99/200, 1/2]$,
  retaining the shared middle height $H_1$ in the two-run determinant forces
  $H_2 / H_0 < (69979/50000)^2 = (1.39958)^2$ (certified upper square root
  $1.399579987... < 1.39958$). This cut is scoped strictly to the
  `62 -> 138 -> 62` triple.

The complete proof is on [the proof page](_proof.md).

## What it says

1. **Purely elementary, non-cyclic growth ceiling below $1.425$.** Every circuit
   of the shortcut map admits an elementary growth ceiling $H_{i + 1} \le \theta H_i$
   ($\theta = 1.584962...$). Pure two-run determinants on true troughs hit a
   continuous-limit structural floor near $1.4478$ because the three-cycle
   $(\alpha_0, \alpha_1, \alpha_2) = (0, 5/8, 1/40)$ hides behind the
   $(1 - 2\alpha_1)$ sign change at $\alpha_1 = 1/2$. Eliminating $a_1$ via
   three-run signed products $R_0 R_1 / R_2$ removes that wall and certifies
   uniform four-circuit contraction at rate $57/40 = 1.425$ (exact graph
   spectral rate $1.424623323407...$) with constant restart floor $20{,}000$ in
   $P_i$, down to $x_0 = 1$ on arbitrary positive integer trajectories.
2. **Immediate reuse across cycles and divergent trajectories.** Because Clause
   `(b)` uses neither cyclicity nor any height floor, it supplies a direct
   elementary growth backbone for both cycle exclusions (consumed by
   [[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761]]
   and
   [[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|L13762]])
   and height ceilings on hypothetical divergent orbits. These ceilings do not
   bear on
   [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] or
   [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]: a
   bound on how fast heights grow neither excludes divergence nor keeps the
   checkpoint depths at present-dominated times bounded.
3. **Shared middle height closes the `62 -> 138 -> 62` alternating pair.**
   Clause `(c)` shows that keeping the exact shared middle height $H_1$ in the
   two-run determinant removes the $[0.495, 0.500)$ slack on the `62 -> 138 -> 62`
   true-trough triple, forcing $H_2 / H_0 < (1.39958)^2$.

## What it does not give

- **No proof of `L526`, `L527`, or `L528`.** Lowering the per-circuit height
  growth rate from $\theta = 1.584962...$ to $57/40 = 1.425$ still permits
  exponential growth in circuit distance;
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]], and
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] remain
  open.
- **Sharpness is certified for the 8-state graph, not for integer trajectories.**
  The four-cycle $1 \to 5 \to 6 \to 7 \to 1$ attains $D_*^{1/16} = 1.424623323407...$
  in the certified transition matrix $(Q_{a b})$; whether integer orbits approach
  this rate is unresolved.
- **No global $1.40$ rate across all pairs.** Clause `(c)` applies strictly to
  the `62 -> 138 -> 62` true-trough triple under $H_0 \ge 5 \cdot 10^8$ and
  $v_0, v_1 \le 199$; it does not cover $\alpha_1 > 1/2$ pairs or certify a
  global bound below $1.40$.

## What was on file and what is new

- **On file:** Elementary single-circuit growth gave $H_{i + 1} \le \theta H_i$
  ($\theta = 1.584962...$); prior cycle bounds in
  [[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|L13749]]
  and
  [[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|L13750]]
  either relied on $\theta$ or invoked the Quantitative Subspace Theorem. Outside
  the corpus, the Principia development recorded on
  [[problems/collatz/no_nontrivial_cycles/claims/2026_12_04_principia_native113|the Principia Native113 claim page]]
  introduced two-run consecutive determinants and a 32-state $73/50 = 1.46$
  pair-potential transport.
- **New here:** Four-trough $a_1$-canceling elimination surviving $\alpha_1 = 1/2$;
  the 64-tree, 3,920-node / 3,187-leaf rational disjunctive certificate
  `transport1425.json` proving uniform four-circuit contraction at rate
  $57/40 = 1.425$ and exact certified-graph spectral rate $1.424623323407...$
  with exact rational fourth-power Lyapunov weights $Y_0, \dots, Y_7$ on
  arbitrary positive integer orbits down to $x_0 = 1$; and the scoped
  `62 -> 138 -> 62` alternating cut $H_2 / H_0 < (1.39958)^2$.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review record is
filed under the verification contract, and no Lean declaration covers this
claim.

**Dependency roles.**

- None: `L13760` is completely self-contained and consumes neither corpus claim
  cards nor external literature results.

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/evidence/main.py
```

Both default (full) and `--quick` modes finish in under five seconds using exact
Python integers, `Fraction`, and certified 2500-bit `flint.arb` ball arithmetic,
reconstructing all $64$ trees ($3{,}920$ nodes, $3{,}187$ leaves) from
[transport1425.json](evidence/transport1425.json), checking all spectral weights
and the `62 -> 138 -> 62` cut, and stress-testing non-cyclic orbits and
true-trough $4$-tuples.

## Roadmap

- [ ] File an independent fresh-context review under `docs/verification.md` to
  promote to tier 1.
- [ ] Formalize the four-circuit certificate checker and non-cyclic transport
  bound in Lean to promote to tier 2.
- [ ] Extend multi-run elimination or higher-order cuts past the $1 \to 5 \to 6 \to 7 \to 1$
  spectral bottleneck toward stronger orbit ceilings for
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
