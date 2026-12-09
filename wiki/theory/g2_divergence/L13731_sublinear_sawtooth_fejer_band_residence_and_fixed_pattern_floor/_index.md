---
name: theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor
desc: |
  Unconditional sublinear growing-K(B) sawtooth Fejer-Parseval sub-1/2
  start-count bound ((5/7) s* = 0.4120361985... < 1/2, removing the fixed-K
  height obstruction for this structured start count), exact-integer
  fixed-pattern and unconditioned hard-slice H1 moment floors
  (0.5554213003... at a_0 = 2/5, root 0.43091091...), aligned-cell tilted
  limit via Minkowski Q_k, and tightened Base-2 spectral bracket
  (0.4325111055, 0.4327130023).
tags: []
sources: []
id: L13731
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on Z_(>= 1),
  alpha = log_2 3, p_0 = 1/alpha, H_2(x) = -x log_2 x - (1 - x) log_2(1 - x),
  q_0(a_0) = (p_0 - a_0)/(1 - a_0) for a_0 in (0, p_0),
  H(a_0) = (1 - a_0) H_2(q_0(a_0)), and s* = H(2/5) = (3/5) H_2(q_0(2/5)).
  (a) SUBLINEAR GROWING-K(B) SAWTOOTH FEJER-PARSEVAL BOUND: Put
  L = floor(10 B / 7), r_B = floor(sqrt(B)), and for any integer K >= 2 let
  S_(B, K) be the L13588(b) sawtooth family of length-L words partitioned into
  K cells of length ell = floor(L/K), each starting with 1^(floor(2 ell / 5))
  followed by free length-r_B sub-blocks of floor(q_0(2/5) r_B) ones (and
  floor(q_0(2/5) r') ones on any incomplete cell-end sub-block, arbitrary
  letters on the L - K ell tail). Assuming L13588(b), there exists an
  unbounded integer sequence K(B) -> infinity (so cell run lengths
  floor(2 ell / 5) = o(B) are genuinely sublinear) such that the number of
  positive starts x in [1, 2^B) whose length-L parity word lies in
  S_(B, K(B)) is at most 2^(((5/7) s* + o(1)) B), where
  (5/7) s* in (0.4120361985, 0.4120361986) < 1/2.
  (b) EXACT-INTEGER FIXED-PATTERN AND UNCONDITIONED HARD-SLICE FLOORS:
  (b1) For any a_0 in (0, p_0) and any fixed-1^(r_0) macro-cell pattern
  J subset [0, u) of density |J|/u = a_0 whose maximal fixed-1 runs all have
  length >= r_0 (u >= r_0), let W_J(p_0) be all length-u parity words
  matching 1 on J with total one-count A = floor(p_0 u), and let
  c_J(d) = #{(w, w') in W_J(p_0)^2 : C(w) - C(w') = d} (d in Z) be the exact
  unreduced integer offset-difference multiplicity. Uniformly in J and
  u >= r_0, for every integer k >= 1 (omega = 1 - 1/k),
      (1/u) log_2 ||c_J||_k^(1/2) >= max(H(a_0) - ((1 - a_0)/2) omega, H(a_0)/2) - O_(a_0)(r_0^(-1/5)).
  Hence no separated fixed-1^(r_0) moment bound (r_0 -> infinity) in Base-2,
  Base-3, coupled bases, or unreduced Z can drop below
  Floor_Z(a_0) = (1 - a_0) H_2(q_0(a_0)) / (2 - H_2(q_0(a_0))), which equals
  0.5554213003... at a_0 = 2/5 and crosses 1/2 only at the unique root
  a_Z* in (0.43091091, 0.43091092).
  (b2) At a_0 = 2/5, the same asymptotic lower bound holds for the
  unconditioned hard slice W_union(u; r) of all length-u words with
  floor(p_0 u) ones, aligned 1^r-cell coverage >= (2/5) u, longest run o(u),
  and prefix discrepancy max_(s <= u) |a_s - p_0 s| = o(u), for both exact
  integer and cyclic mod-2^u offset-difference autocorrelations as
  r -> infinity and u/r -> infinity.
  (c) ALIGNED-CELL TILTED OPERATOR LIMIT: For nonnegative f on Z/2^u Z set
  Q_k(f) = (sum_(d mod 2^u) c_f(d)^k)^(1/(2k)), P_k(z) = lim_(u -> infinity)
  (1/u) log_2 Q_k(z^(a_u)), and P_(k,r)(z, lambda) = limsup_(M -> infinity)
  (1/(M r)) log_2 Q_k(z^(a_(M r)) lambda^(r R_r)) for aligned r-cell 1^r counts
  R_r (weighting each bit inside an aligned 1^r-cell by lambda). Then
  Q_k(f + t delta_(-1)) <= Q_k(f) + t for all t >= 0, k >= 1, and
      lim_(r -> infinity) P_(k,r)(z, lambda) = max(P_k(z), log_2(z lambda))
  for all z > 0, lambda >= 1, k >= 1. Minimizing over lambda >= 1 recovers
  L13634's Base-2 tilted floor Floor_2^tilt(2/5) in (0.55673219, 0.55673220).
  (d) BASE-3 DROP-OUT AND TIGHTENED BASE-2 SPECTRAL BRACKET:
  (d1) Both separated Base-3 branches (whole piece d = p_0 for all k >= 1,
  and free letters d = q_0 <= q_0(2/5) for all k > 1, with equality at k = 1)
  are strictly dominated by L13611's combinatorial bound.
  (d2) Optimizing the horizon L = 2k/(k + 1) across integer orders k tightens
  the L13633/L13634 Base-2 sub-1/2 threshold bracket to
  (a_int*, a_menu*) subset (0.4325111055, 0.4327130023), where
  a_int* in (0.4325111055, 0.4325111056) is the universal integer-order
  Base-2 lower bound (giving 0.55673402784... at a_0 = 2/5, k = 15) and
  a_menu* in (0.4327130022, 0.4327130023) is attained on L13633's retained
  420-pair spectral menu at (k, z) = (10, 29/50), L = 20/11 (giving
  0.55697115638... at a_0 = 2/5 via (14, 16/25), L = 28/15).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13588
  - L13611
  - L13612
  - L13633
  - L13634
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_proof|_proof]]: Complete proof of L13731: diagonalization of L13588(b) to sublinear K(B) -> infinity, exact-integer fixed-pattern Hoeffding/Holder floor, Raney cyclic-rotation sharpening for unconditioned hard slices, Minkowski Q_k inequality for aligned-cell tilted operators, Base-3 drop-out, and 1D+ell minimax collapse tightening the Base-2 spectral bracket.

[[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/evidence/_index|evidence/]]: Pure-Python 60-digit mpmath.iv and exact integer/rational verification
suite for L13731 checking (5/7) s*, Floor_Z(2/5), a_Z*, arbitrary-u tail
padding, Raney rotation, 60-digit interval Minkowski Q_k under lambda^(r R_r),
infinite-k universal integer-order a_int* with analytic k >= 40 tail bound,
and exhaustive comparison across all 420 records in L13633's spectral menu.

***

**Extends `L13588(b)`'s sub-$1/2$ Fejér–Parseval start-count exponent
$\frac{5}{7} s^* = 0.4120361985... < 1/2$ unconditionally to genuinely
sublinear sawtooth cells ($K(B) \to \infty$, removing the fixed-$K$ height
obstruction for this structured start count), and closes the entire separated
fixed-pattern and aligned-cell autocorrelation architecture at $a_0 = 2/5$
(universal exact-integer floor $0.5554213003... > 1/2$, Base-2 spectral
bracket tightened to $(0.4325111055, 0.4327130023)$).**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$, $\alpha = \log_2 3$, $p_0 = 1/\alpha$,
$H_2(x) = -x\log_2 x - (1 - x)\log_2(1 - x)$,
$q_0(a_0) = (p_0 - a_0)/(1 - a_0)$, $H(a_0) = (1 - a_0) H_2(q_0(a_0))$, and
$s^* = H(2/5) = \frac{3}{5} H_2(q_0(2/5)) = 0.5768506779...$.

- **(a) Sublinear growing-$K(B)$ sawtooth Fejér–Parseval bound.** Set
  $L = \lfloor 10 B / 7 \rfloor$ and $r_B = \lfloor \sqrt{B} \rfloor$. For
  each integer $K \ge 2$, let $\mathcal{S}_{B, K}$ be the
  [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588 (b)]]
  sawtooth family of length-$L$ parity words divided into $K$ cells of length
  $\ell = \lfloor L/K \rfloor$, each beginning with
  $1^{\lfloor 2\ell/5 \rfloor}$ followed by free length-$r_B$ sub-blocks of
  $\lfloor q_0(2/5) r_B \rfloor$ ones (and $\lfloor q_0(2/5) r' \rfloor$ ones
  on any incomplete cell-end sub-block, arbitrary letters on the $L - K\ell$
  tail). Assuming `L13588 (b)`, there exists an unbounded integer sequence
  $K(B) \to \infty$ (with genuinely sublinear cell run lengths
  $\lfloor 2\ell/5 \rfloor = o(B)$) such that the number of positive starts
  $x \in [1, 2^B)$ whose length-$L$ parity word lies in
  $\mathcal{S}_{B, K(B)}$ is at most

  $$
  2^{\left(\frac{5}{7} s^* + o(1)\right) B},
  \qquad \frac{5}{7} s^* \in (0.4120361985, 0.4120361986) < \frac{1}{2}.
  $$

- **(b) Exact-integer fixed-pattern and unconditioned hard-slice floors.**
  - *(b1) Fixed-$1^{r_0}$ macro-cell floor:* Fix $a_0 \in (0, p_0)$. For any
    pattern $J \subset [0, u)$ of density $|J|/u = a_0$ whose maximal
    fixed-$1$ runs all have length $\ge r_0$ ($u \ge r_0$), let $W_J(p_0)$ be
    all length-$u$ words matching $1$ on $J$ with $A = \lfloor p_0 u \rfloor$
    ones, and let
    $c_J(d) = \#\{(w, w') \in W_J(p_0)^2 : C(w) - C(w') = d\}$ ($d \in \mathbb{Z}$)
    be the exact unreduced integer offset-difference multiplicity. Uniformly
    in $J$ and $u \ge r_0$, for every integer $k \ge 1$ ($\omega = 1 - 1/k$),

    $$
    \frac{\log_2 \|c_J\|_k^{1/2}}{u}
    \ge \max\!\left(H(a_0) - \frac{1 - a_0}{2}\omega,\; \frac{1}{2} H(a_0)\right) - O_{a_0}\!\left(r_0^{-1/5}\right).
    $$

    Hence no two-group separated fixed-$1^{r_0}$ moment bound ($r_0 \to \infty$)
    in Base-2, Base-3, coupled bases, or unreduced $\mathbb{Z}$ can beat
    $\mathrm{Floor}_{\mathbb{Z}}(a_0) = \frac{(1 - a_0) H_2(q_0(a_0))}{2 - H_2(q_0(a_0))}$,
    which equals $0.5554213003...$ at $a_0 = 2/5$ and crosses $1/2$ only at
    the unique root $a_{\mathbb{Z}}^* \in (0.43091091, 0.43091092)$.

  - *(b2) Unconditioned hard-slice floor at $a_0 = 2/5$:* The same asymptotic
    lower bound (with $-o(1)$ as $r \to \infty$ and $u/r \to \infty$) holds
    for the unconditioned union $W_{\mathrm{union}}(u; r)$ of all length-$u$
    words having $\lfloor p_0 u \rfloor$ ones, aligned $1^r$-cell coverage
    $\ge \frac{2}{5} u$, longest run $o(u)$, and prefix discrepancy
    $\max_{s \le u} |a_s - p_0 s| = o(u)$, for both exact integer and cyclic
    $\mathbb{Z}/2^u\mathbb{Z}$ offset-difference autocorrelations.

- **(c) Aligned-cell tilted transfer operator limit.** For nonnegative $f$ on
  $\mathbb{Z}/2^u\mathbb{Z}$, set
  $Q_k(f) := (\sum_{d \bmod 2^u} c_f(d)^k)^{1/(2k)}$,
  $P_k(z) := \lim_{u \to \infty} u^{-1}\log_2 Q_k(z^{a_u})$, and
  $P_{k, r}(z, \lambda) := \limsup_{M \to \infty} (M r)^{-1}\log_2 Q_k(z^{a_{M r}} \lambda^{r R_r})$
  where $R_r$ counts aligned all-one $r$-cells (weighting each bit inside an
  aligned $1^r$-cell by $\lambda$). Then
  $Q_k(f + t\delta_{-1}) \le Q_k(f) + t$ for all $t \ge 0$, $k \ge 1$, and

  $$
  \lim_{r \to \infty} P_{k, r}(z, \lambda) = \max\!\bigl(P_k(z),\; \log_2(z\lambda)\bigr)
  $$

  for every $z > 0$, $\lambda \ge 1$, $k \ge 1$. Minimizing over $\lambda \ge 1$
  recovers
  [[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634]]'s
  exact Base-2 tilted floor
  $\mathrm{Floor}_2^{\mathrm{tilt}}(2/5) \in (0.55673219, 0.55673220)$.

- **(d) Base-3 drop-out and tightened Base-2 spectral bracket.**
  - *(d1)* Both separated Base-3 branches (whole piece $d = p_0$ for all
    $k \ge 1$, and free letters $d = q_0 \le q_0(2/5)$ for all $k > 1$,
    with equality at $k = 1$) are strictly dominated by
    [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]]'s
    combinatorial bound.
  - *(d2)* Optimizing the horizon $L = 2k/(k + 1)$ over integer orders $k$
    tightens the
    [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]] /
    [[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634]]
    Base-2 sub-$1/2$ threshold bracket to
    $(a_{\mathrm{int}}^*, a_{\mathrm{menu}}^*) \subset (0.4325111055, 0.4327130023)$,
    with universal integer-order lower bound
    $a_{\mathrm{int}}^* \in (0.4325111055, 0.4325111056)$ ($0.55673402784...$
    at $a_0 = 2/5, k = 15$) and retained 420-pair spectral-menu upper bound
    $a_{\mathrm{menu}}^* \in (0.4327130022, 0.4327130023)$ at
    $(k, z) = (10, 29/50)$, $L = 20/11$ ($0.55697115638...$ at $a_0 = 2/5$ via
    $(14, 16/25)$, $L = 28/15$).

The complete proof is on [the proof page](_proof.md).

## What it says

**Removes the fixed-$K$ height obstruction for this structured start count
and closes the separated fixed-pattern `H1` architecture.**
In [[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|L13613]],
combining a fixed run count $K$ with
[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]]'s
$\forall\varepsilon > 0$ height-flatness makes the orbit hypothesis vacuously
empty, because a macroscopic run of length $\ell \ge \beta L_i / K$
($L_i = \lfloor 2 B_i / (1 + \beta) \rfloor$) forces a climb
$\ge \frac{2\beta \log_2(3/2)}{K(1+\beta)} B_i - O(1)$, hence a deviation
$\max_{0 \le k \le L_i} |\log_2 x_{u+k} - \log_2 x_u| \ge \frac{\beta \log_2(3/2)}{K(1+\beta)} B_i - O(1)$
from the start. Clause (a) removes the fixed-$K$ height obstruction for this
structured start count: diagonalizing `L13588 (b)` yields an unbounded
$K(B) \to \infty$ whose cell run lengths $\lfloor 2\ell/5 \rfloor = o(B)$
are genuinely sublinear while preserving the exact sub-$1/2$ upper-bound
exponent $\frac{5}{7} s^* = 0.4120361985...$ on starts in $[1, 2^B)$
matching $\mathcal{S}_{B, K(B)}$.

On the obstruction side, clauses (b)–(d) prove that the `0.0328` gap between
`L13633` ($a_0 = 541/1250$) and the `H1` target $a_0 = 2/5$ cannot be closed
by strengthening the modulus (Base-3, coupled bases, or exact unreduced
$\mathbb{Z}$), by dropping fixed-pattern conditioning on the hard slice, or
by introducing an aligned-$r$-cell tilted transfer operator. Any proof of
sub-$1/2$ residence at $a_0 = 2/5$ for arbitrary sublinear `H1` rows must
break two-group separated Cauchy–Schwarz itself (for example via centered
whole-word variance at cell size $r \ge 14$).

## What it does not give

- **Orbit residence without a positive-share hypothesis.** Clause (a)
  diagonalizes an *upper bound* on the number of starts below $2^B$ matching
  $\mathcal{S}_{B, K(B)}$; that bound permits zero starts and by itself
  supplies no positive share along a common orbit. Converting it into an
  orbit-residence conclusion requires a separate positive-share hypothesis
  or theorem.
- **Arbitrary `H1` rows.** Clause (a) covers the structured growing-$K(B)$
  sawtooth family $\mathcal{S}_{B, K(B)}$, not arbitrary height-flat `H1`
  rows.
- **Not effective in Clause (a).** The diagonalized growth rate $K(B) \to \infty$
  inherits the ineffective Subspace Theorem thresholds of `L13588 (b)`.

## What was on file and what is new

- **On file:** `L13588 (b)` handled fixed cell counts $M \ge 2$; `L13613`
  attempted an orbit upgrade under fixed $K$ (vacuous under `L13612`);
  `L13633` and `L13634` bracketed the Base-2 spectral sub-$1/2$ threshold in
  $(0.43250004, 0.4328)$.
- **New here:** sublinear $K(B) \to \infty$ sawtooth Fejér–Parseval
  sub-$1/2$ start-count bound (removing the fixed-$K$ height obstruction);
  universal exact-integer fixed-pattern and unconditioned hard-slice floors
  at $0.5554213003...$; exact aligned-cell tilted limit via Minkowski's
  inequality for $Q_k$; Base-3 drop-out; and tightened Base-2 spectral
  bracket $(0.4325111055, 0.4327130023)$.

## Standing

Proved, tier 0 (author-recorded). Zero external uncarded dependencies; Clauses
(b), (c), and (d1) are 100% zero-import, while Clauses (a) and (d2) rest on
corpus tier-0 cards `L13588`, `L13611`, `L13612`, `L13633`, and `L13634`.

**Dependency roles.**

- [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588]]:
  Clause (b) supplies the fixed-$M$ sawtooth bound diagonalized in Clause (a).
- [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]]
  and
  [[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]]:
  supply generalized block lifting for Clause (c) and the combinatorial
  baseline for Clause (d1).
- [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]]
  and
  [[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634]]:
  supply the 420-pair Base-2 spectral menu and tilted floor tightened in
  Clauses (c) and (d2).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Attack centered whole-word variance $V = \sum_\beta (N_\beta - \overline{N})^2$
  at aligned cell scale $r \ge 14$ to bypass separated Cauchy–Schwarz at
  $a_0 = 2/5$.
