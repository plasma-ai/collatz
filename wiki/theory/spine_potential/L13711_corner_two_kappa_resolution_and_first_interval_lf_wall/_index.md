---
name: theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall
desc: |
  Unconditional negative resolution of corner (2, kappa) for L13523/L13527
  (lim H^(-1) log_2 E_(A,L)^(d)(H) = 1 for A <= 2, 0 < L <= kappa; right slope
  1 - 3.4271503524...(L - kappa) via 11-arc ternary DP and Wu-Wang 2014 Thm
  1); L1174 descent giving density 0 for eventually periodic parts of
  E_(A,L)^(d) and EXC; zero-import uniform small-tilt pressure derivative L -
  (1/2) min(L, 2 kappa) and mirror -1 (LF) wall; and EXC lower-density
  criterion at s_c = 0.0101781585...
tags: []
sources: []
id: L13711
statement: |
  For d in {1, -1, 5}, let T_d be the shortcut map (T_d(x) = x/2 for even x,
  T_d(x) = (3 x + d)/2 for odd x), S_d the odd-to-odd Syracuse map with
  e_i = v_2(3 y_i + d), beta := log_2 3 = 1.584962500721...,
  kappa := (2 - beta)^(-1) = 2.409420839653..., and a_q^(d)(n) the odd-step
  count among the first q shortcut steps of n. Let E_(A, L)^(d)(H) be the
  L13523 exceptional count for T_d, D(z) := log_2((1 + z)/2), and
  g(z) := log_2(2 z / (1 + z)). Then (unconditionally, with zero L13522):
  (a) CORNER (2, kappa) RESOLUTION AND RIGHT-SIDE LOWER SLOPE (via L1174 and
  published Wu-Wang 2014 Thm 1): For every d in {1, -1, 5}:
  (a1) For every fixed A <= 2 and every fixed 0 < L <= kappa,
    lim_(H -> infinity) H^(-1) log_2 E_(A, L)^(d)(H) = 1.
  In particular, no power saving exists at the corner (2, kappa).
  (a2) With the 11-arc ternary inverse-certificate constants
    mu := 3809872 / (11 * 177147) = 1.95516717754... < 2,
    g := 967328 / (11 * 177147) = 0.49641771574... < 1/2,
    c := mu - beta = 0.37020467682...,
  we have 1 - kappa c = 0.10802113673... > 0, and for every
  kappa < L < (kappa + 1/beta) / (1 + c/beta) = 2.4646698935...,
    liminf_(H -> infinity) H^(-1) log_2 E_(2, L)^(d)(H) >= (1 - L c) / (1 - kappa c) = 1 - 3.4271503524... * (L - kappa).
  (b) NATURAL-DENSITY DESCENT, PERIODIC PART OF EXC, AND L13538(a) SYMMETRIC
  DIFFERENCE (via L1174):
  (b1) For every d in {1, -1, 5} and every function f(h) -> infinity, for
  1 - o(1) of integers n in [1, 2^h) there exists a shortcut time
  t = 2 kappa h + O(sqrt(h ln h)) with max_(i <= t) |a_i^(d)(n) - i/2| = O(sqrt(h ln h))
  and T_d^t(n) <= f(h).
  (b2) For every d in {1, -1, 5}, A > 0, and L > kappa, the eventually periodic
  part of E_(A, L)^(d) (in particular, the eventually periodic part of EXC) has
  natural density 0.
  (b3) On 3x + 1, if every positive integer < m reaches 1 (for instance m = 7),
  then for every L > 2 kappa and every tau with
  L / 2 < tau < kappa + (L - 2 kappa) / log_2(3 + 1/m) (note
  1 / log_2(22/7) = 0.6052987746... > 3/5), the high-odd set
  {1 <= n < 2^h : a_(floor(L h))(n) >= tau h} and the non-convergent set
  {1 <= n < 2^h : orbit of n never reaches 1} have symmetric difference o(2^h).
  (c) UNIFORM SMALL-TILT PRESSURE DERIVATIVE AND UNCONDITIONAL MIRROR -1 (LF)
  WALL (zero-import via L118; upper first-interval bound via L13523):
  Define P_L^unif(t) := limsup_(h -> infinity) h^(-1) log_2 sup_I 2^(-h) sum_(n in I) 2^(t a_(floor(L h))^(d)(n))
  over intervals I of 2^h consecutive integers, and P_L^+(t) by restricting to
  I = [0, 2^h) on 3x + 1. Set
  theta_* := lim_(xi -> 0+) limsup_(s -> infinity) max_(v >= 1, b(v) <= xi s) a_s^(1)(v) / s.
  (c1) For every d in {1, -1, 5} and every fixed L >= 1,
    lim_(t -> 0+) P_L^unif(t) / t = L - (1/2) min(L, 2 kappa).
  Hence for every 1 <= L < L^* := kappa / (1 - 1/beta) = 6.5283529706...,
  small fixed tilts t > 0 satisfy P_L^unif(t) < L t / beta, equivalently
  excess pressure P_L^unif(t) - L D(2^t) < L (t / beta - D(2^t)).
  (c2) For 3x + 1 and every fixed L > 2 kappa, (P_L^+)'(0+) <= kappa + (L - 2 kappa) theta_*
  unconditionally, where theta_* < 1 <=> (LF).
  (c3) Unconditional mirror-atom wall: if P_L^+(t) - L D(2^t) < L g(2^t) - 1
  (equivalently, P_L^+(t) < L t - 1) for some L >= 1 and t > 0, then (LF)
  holds unconditionally.
  (d) EXC POSITIVE LOWER-DENSITY FREQUENCY CRITERION (via L1174 and L13527):
  Put s_c := (kappa / 8) / (32 - kappa) = 0.0101781585... . For Y < infinity,
  let R_Y be the set of positive integers j for which some odd 1 <= y <= Y
  supports a passing, non-repeating L13523 core at A = 9/4 of odd length j
  with score fraction (j - (9/4) G_(j - 1)) / j >= s_c - j^(-1/3). Then
    liminf_(H -> infinity) M_H(EXC) / H > 0  =>  exists Y < infinity : liminf_(J -> infinity) |R_Y intersect [1, J]| / J > 0.
  [map: shortcut T_d and Syracuse S_d]
status: proved
tier: 0
depends_on:
  - L118
  - L1174
  - L13523
  - L13527
  - L13538
created: 2026-12-08T14:34:51Z
updated: 2026-12-09T08:08:24Z
---

# theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/_proof|_proof]]: Proof of L13711: subcritical block-marginal record lemma with Azuma-Hoeffding
and 11-arc ternary inverse DP certificate + Wu-Wang 2014 non-repetition for
corner (2, kappa), gapless progression joining for L1174 natural-density
descent, uniform concentration induction and mirror-atom wall for pressure
derivatives, and L1174/supermartingale EXC core-length frequency criterion.

[[theory/spine_potential/L13711_corner_two_kappa_resolution_and_first_interval_lf_wall/evidence/_index|evidence/]]: Exact integer, Fraction, and 100-dps mpmath.iv verification suite for L13711:
live from-scratch 177,147-class 11-arc ternary DP reproducing (3809872, 967328,
29) and mean score 13961/177147 > 0, supermartingale MGF < 1, 2-arc bit-length
padding, 100-dps constants (mu, g, c, right slope, L^*, s_c, 0.9576053541...),
and small-scale gapless joining and reflection checks.

***

**This card unconditionally settles the corner `(2, kappa)` of `L13523`/`L13527`
in the negative (`lim H^(-1) log_2 E_(2, kappa)^(d)(H) = 1`, zero power saving),
proves natural density `0` for the eventually periodic part of `EXC`, derives
the exact zero-import uniform small-tilt pressure derivative and unconditional
mirror `-1` `(LF)` wall, and reduces positive lower density of `EXC` to
positive lower density of near-critical core lengths on a finite head bank.**

## Statement

With $\beta = \log_2 3 = 1.584962500721...$,
$\kappa = (2 - \beta)^{-1} = 2.409420839653...$, and $d \in \{1, -1, 5\}$:

- **(a) Corner $(2, \kappa)$ resolution and right-side lower slope.**
  1. For every $A \le 2$ and $0 < L \le \kappa$,
     $\lim_{H \to \infty} H^{-1} \log_2 E_{A, L}^{(d)}(H) = 1$ (no power saving
     at $(2, \kappa)$).
  2. With $\mu = \frac{3809872}{11 \cdot 177147} = 1.95516717754... < 2$,
     $g = \frac{967328}{11 \cdot 177147} = 0.49641771574... < 1/2$, and
     $c = \mu - \beta = 0.37020467682...$, for every
     $\kappa < L < 2.4646698935...$ we have
     $\liminf_{H \to \infty} H^{-1} \log_2 E_{2, L}^{(d)}(H) \ge \frac{1 - L c}{1 - \kappa c} = 1 - 3.4271503524...(L - \kappa)$.
- **(b) Natural-density descent and periodic part of `EXC`.**
  1. For every $f(h) \to \infty$ and $1 - o(1)$ of $n \in [1, 2^h)$, there
     exists $t = 2\kappa h + O(\sqrt{h\ln h})$ with
     $\max_{i \le t}|a_i^{(d)}(n) - i/2| = O(\sqrt{h\ln h})$ and
     $T_d^t(n) \le f(h)$.
  2. The eventually periodic part of $E_{A, L}^{(d)}$ (and of `EXC`) has
     natural density $0$ for all $A > 0, L > \kappa$.
  3. On $3x + 1$, if all integers $< m$ reach $1$ (e.g. $m = 7$, where
     $1/\log_2(22/7) = 0.6052987746... > 3/5$), then for $L > 2\kappa$ and
     $\frac{L}{2} < \tau < \kappa + \frac{L - 2\kappa}{\log_2(3 + 1/m)}$, the
     `L13538(a)` high-odd set and the non-convergent set have symmetric
     difference $o(2^h)$.
- **(c) Uniform small-tilt pressure derivative and mirror `-1` `(LF)` wall.**
  1. Zero-import: $\lim_{t \downarrow 0} P_L^{\mathrm{unif}}(t)/t = L - \frac{1}{2}\min(L, 2\kappa)$
     for all $L \ge 1$ and $d \in \{1, -1, 5\}$, so for every
     $1 \le L < L^* = \kappa/(1 - 1/\beta) = 6.5283529706\dots$, small fixed
     tilts $t > 0$ satisfy $P_L^{\mathrm{unif}}(t) < L t/\beta$ (equivalently,
     excess pressure $P_L^{\mathrm{unif}}(t) - L D(2^t) < L(t/\beta - D(2^t))$).
  2. Unconditionally on $3x + 1$ for $L > 2\kappa$,
     $(P_L^+)'(0+) \le \kappa + (L - 2\kappa)\theta_*$, where
     $\theta_* < 1 \iff (\mathrm{LF})$.
  3. Unconditionally (zero `L13522`), if the first-interval excess pressure on
     $3x + 1$ beats the mirror `-1` floor,
     $P_L^+(t) - L D(2^t) < L g(2^t) - 1$ (equivalently $P_L^+(t) < L t - 1$),
     for some $L \ge 1$ and $t > 0$, then `(LF)` holds unconditionally.
- **(d) `EXC` positive lower-density frequency criterion.** With
  $s_c = \frac{\kappa/8}{32 - \kappa} = 0.0101781585...$,
  $\liminf_H M_H(\mathrm{EXC})/H > 0$ implies the existence of a finite head
  bank $Y < \infty$ whose passing near-critical $A = 9/4$ core-length set $R_Y$
  has positive lower asymptotic density $\liminf_J |R_Y \cap [1, J]|/J > 0$.

The complete proof is on [the proof page](_proof.md).

## What it says and why it matters

`L13523` and `L13527` reduced the tower-horn problem to power-saving or
logarithmic-density bounds on the exceptional sets $E_{A, L}$ and `EXC`.
Clause (a) rules out any power saving at the boundary corner $(2, \kappa)$
itself by marrying a forward subcritical record construction (via `L1174`
finite-stage block marginals and Azuma–Hoeffding) with an exact `177,147`-class
11-arc ternary inverse certificate whose mean gap frequency $g < 1/2$ yields
strictly positive reverse score drift `13961/177147 > 0`. Clauses (b)–(d)
isolate what remains past the corner: periodic starts carry natural density
zero, beating the mirror `-1` excess floor $P_L^+(t) - L D(2^t) < L g(2^t) - 1$
(i.e. $P_L^+(t) < L t - 1$) on $[0, 2^h)$ for $3x + 1$ forces `(LF)`
unconditionally, and positive lower density of `EXC` forces a finite bank of
heads to generate a positive lower density of near-critical core lengths.

*Remark (omitted unrefereed-preprint implications).* Under an external
unrefereed predecessor-density lower bound, the lower bound in Clause (c2)
matches $\kappa + (L - 2\kappa)\theta_*$ and Clause (d) links zero lower
density of every $R_Y$ to tower-horn exclusion. Those conditional implications
are intentionally excluded from this unconditional card.

## Dependency roles

- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]: supplies exact
  free-prefix parity independence for Clause (c1)'s uniform concentration
  induction.
- [[theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_index|L1174]]:
  supplies the ternary smoothing bound $\sum_{r > k} J_{r, r} \to 0$ driving
  Clauses (a), (b), and (d) (note that `L1174`'s smoothing rate imports Tao's
  Proposition 7.3).
- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]],
  [[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527]],
  and
  [[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538]]:
  define $E_{A, L}$, `EXC`, the first-passage landing of Clause (d), and the
  high-odd / mixed-mass benchmarks of Clauses (b3) and (c).
- Published peer-reviewed literature (claims-checked in `library/`):
  [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014) Theorem 1]]
  supplies $|s \ln 2 - a \ln 3| \ge \max(a, s)^{-4.6163051}$ for non-repetition
  in Clause (a).

## What it does not give

- **No power saving for $E_{2, \kappa + \eta}$ at any $\eta > 0$** (in
  particular $E_{2, 3}$ remains open here).
- **No proof of `(LF)` or zero lower logarithmic density of `EXC`.**

## Standing

Proved, tier 0: author-recorded by Plasma AI. Unconditional on `L118`,
`L1174`, `L13523`, `L13527`, `L13538`, and published Wu–Wang (2014) Theorem 1
(claims-checked in `library/`). No tier-granting review record is filed under
the verification contract, and no Lean declaration covers this claim.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (subject to `L118`, `L1174`, `L13523`, `L13527`, `L13538`, and published Wu–Wang 2014 Theorem 1).
- [ ] Establish power saving for $E_{2, \kappa + \eta}$ (in particular $E_{2, 3}$) and resolve `(LF)` or zero lower logarithmic density of `EXC`.
