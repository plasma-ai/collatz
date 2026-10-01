---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/depth_reach
title: The selector's depth-admissibility and reach law
desc: |
  Candidate claims R1–R5: the selector window's first leg collapses to
  the level-free invariant N_r = p_{r+1} - 3p_r - 21; admissibility
  forces a partial quotient a_{r+1} >= 3 (so depth 3 is inadmissible at
  every level, a theorem); a reach bound through small-quotient
  stretches; and the direction correction — the obstruction to an
  all-levels selector is an exponentially long run of SMALL quotients,
  while a giant quotient is self-repairing for existence.
  Checker: depth_free/depth_reach_check.py.
tags: []
sources: []
created: 2026-07-30T09:16:32Z
updated: 2026-07-30T09:16:32Z
---

# The selector's depth-admissibility and reach law

***

**Standing: author-recorded, tier 0, audit open.** Candidate proof awaiting
adversarial audit. This note is not a re-statement of
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/selector_theorem|selector_theorem]]:
it collapses that theorem's window
hypothesis (W) into a level-free depth invariant, identifies the admissible
depth set exactly, proves a reach bound, and thereby replaces that page's
prose obstruction ("a giant next partial quotient can defeat a fixed depth")
with a sharper and *different* one. It mints nothing and holds no id.

<!-- BEGIN PRECISE STATEMENT -->

**Setting.** Exactly the selector theorem's: `alpha = log_2 3` with convergents
`p_i/q_i` and partial quotients `a_i`, `D_i = 2^{p_i} - 3^{q_i}`, depth index
`3 <= r <= j-2`, `m = j - r`, `b = p_{r+1} + p_r - 2`, and the window
hypothesis (W) of the candidate Selector Theorem,

    N = 2(p_{r+1} - p_r) - b - 23 >= 0                                  (W1)
    2^N q_{r+1}^4 > (q_j (q_j + q_{j+1}) 9^{m-2})^4 .                   (W2)

**Claim R1 (the window's first leg is level-free).** Substituting `b`,

    N = N_r := p_{r+1} - 3 p_r - 21 ,

identically. So (W1) constrains the DEPTH alone; the level `j` does not appear.

**Claim R2 (admissibility forces a large partial quotient).** For `r >= 1`,

    p_{r+1} - 3 p_r = (a_{r+1} - 3) p_r + p_{r-1} ,

so `N_r >= 0` implies `a_{r+1} >= 3`. Hence

    {admissible depths} subset {r >= 3 : a_{r+1} >= 3} ,

and `a_{r+1} = 3` additionally requires `p_{r-1} >= 21`.

**Corollary R3 (depth 3 is inadmissible at every level).** `a_4 = 2`, so
`N_3 = p_4 - 3p_3 - 21 = 19 - 24 - 21 = -26 < 0`. Depth 3 fails (W1) for
**every** level `j`, whatever the cross-conductor gcd does. The exactly
admissible depths are `{6, 8, 13}` for `r <= 14` (certified digits), with
`N_6 = 212` and `N_8 = 21,544`.

**Claim R4 (reach through a stretch of small partial quotients).** Suppose
`a_i <= 2` for every `r+2 <= i <= j+1`. Then `q_i <= 3 q_{i-1}` on that range,
so `q_{j+1} <= 3^{j-r} q_{r+1}` and
`q_j(q_j + q_{j+1}) <= 2 q_{j+1}^2 <= 2 * 3^{2(j-r)} q_{r+1}^2`. Feeding this
into (W2) and taking base-2 logarithms, (W2) holds as soon as

    m  <  1 + (N_r - 4 log2 q_{r+1} - 4) / (16 log2 3) .                (R4)

**Corollary R5 (the obstruction is an exponentially long run of SMALL partial
quotients, not one giant quotient).** By (R4), for depth `r` to lose level `j`
across a small-quotient stretch one needs

    j - r  >=  1 + (N_r - 4 log2 q_{r+1} - 4) / 25.36… ,

and `N_r >= (a_{r+1} - 3) p_r` grows geometrically in `r` (`p_r >= phi^r`),
while `log2 q_{r+1}` grows linearly in `r`. So the required run of consecutive
`a_i <= 2` is **exponentially long in `r`**. Conversely a single giant `a_{j+1}`
cannot be the enemy of *existence*: it adds only `log2 a_{j+1}` to (W2)'s
demand while simultaneously creating a new admissible depth at `r' = j` with
`N_{r'} >= (a_{j+1} - 3) p_j`. This **corrects the direction** of the selector
theorem's stated limitation: for a FIXED depth a giant next quotient does
defeat the window, but for the depth-EXISTENCE question it is self-repairing.

**Exact finite corroboration (all integers).** With the exactly certified
digits `a_0..a_16` and, beyond that, the digit list pinned by the
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/selector_reduction|reduction note]]
(tier 0, cited, not re-derived — every statement resting on it
is marked):

| depth `r` | `a_{r+1}` | `N_r` | levels (W2) certifies |
|---:|---:|---:|---|
| 6 | 5 | 212 | `[8, 13]` — **boundary: `j = 14` fails** |
| 8 | 23 | 21,544 | `[10, >= 27]` — cap-limited |
| 13 | 55 | 15,879,918 | `[15, >= 27]` — cap-limited |
| 15 | 4 | 33,873,815 | `[17, >= 27]` — cap-limited |
| 16 | 3 | 17,087,894 | `[18, >= 27]` — cap-limited |
| 19 | 15 | 7,919,304,982 | `[21, >= 27]` — cap-limited |

Each depth's certified level set is an **interval** `[r+2, J(r)]` (verified,
not assumed). **Declared cap:** the sweep stops at `j = 27`, so every `J(r)`
above except `J(6) = 13` is a floor, not a boundary; nothing beyond `j = 27`
is claimed either way.

Coverage of the levels that actually need a depth — the Cond_3-failing levels
above the exact base:

| `j` | 8 | 10 | 11 | 12 | 13 | 15 | 18 | 19 | 21 | 23 | 26 | 27 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| admissible depths reaching `j` | 6 | 6,8 | 6,8 | 6,8 | 6,8 | 8,13 | 8,13,15,16 | 8,13,15,16 | +19 | +21 | +23,24 | +23,24 |

Every such level in `8 <= j <= 15` is covered using certified digits only;
`18 <= j <= 27` is covered on the pinned list. The number of covering depths
**grows** with `j` (1 at `j = 8`, 8 at `j = 27`). At `j = 8` the depth `r = 6`
is **forced** — it is the unique admissible depth — which is exactly the depth
the selector theorem's horizon table uses; at `j = 10..13` the admissible set
is `{6, 8}` and that table's `r = 8` is one of the two.

**Statement fences.** This note claims sizes and window arithmetic only. It
makes NO divisibility exclusion, no cell claim, no census claim, no descent
claim (L167), and answers neither L5 nor L118 by itself. It supplies no
substitute for the UC_mS valuation witness. Every object is built from the
ladder alone, so it is `c`-covariant by construction and `3n+c` never enters;
under the c-scaling test it reads no positivity. It claims **no universal gcd
fact** — admissibility here is the SIZE leg only, and Theorem CG's
`(j,m) = (11,7)` gcd 23 resonance stands untouched. It is not a covering-bound
argument and does not re-pose any bar item as a covering problem. It supplies
no bound on `t` and takes no Bajpai–Bennett input. The exact base boundary
`j = 3,4,5,6` is untouched: this note claims window arithmetic, not
certifications, and both census conventions there remain as bar item 2 states
them (all-cyclic absolute-seam 80 / 1,760 / 85,280 / 187,408; interior-only
standard-cut 32 / 1,320 / 79,040 / 176,800; zero letter-valid hits; the `j = 3`
formal hits visible in both conventions). The scope is standard convergent
cells: no semiconvergent, no defect count `R >= 4`, no area-4 conclusion, no
mixed `2+1` rung. The real `3n-1` twin `(K,A) = (7,11)` stays outside: `(11,7)`
is not a convergent pair of the ladder.

**Not claimed.** (R4)/(R5) do NOT prove an all-levels depth-existence theorem.
They convert the residual gap from "bound `q_{j+1}` at every level" (an
irrationality-measure statement) into "bound the length of runs of consecutive
partial quotients `a_i <= 2` in the CF of `log_2 3` by an exponentially growing
threshold". That is a strictly different and weaker-looking requirement, but it
is still open, and no claim is made that it is provable. It is also distinct
from gcd-resonance runs (one reappearing prime dividing the `H_k` of several
consecutive depths — a gcd-leg phenomenon with its own exact certificates),
whereas this concerns runs of small CF digits in the size leg. The two must
not be conflated.

<!-- END PRECISE STATEMENT -->

## Proof

**R1.** `2(p_{r+1} - p_r) - (p_{r+1} + p_r - 2) - 23 = p_{r+1} - 3p_r - 21`.

**R2.** `p_{r+1} = a_{r+1} p_r + p_{r-1}` gives the displayed identity. If
`a_{r+1} <= 2` then `(a_{r+1} - 3) p_r + p_{r-1} <= p_{r-1} - p_r < 0 < 21`, so
`N_r < 0`. If `a_{r+1} = 3` then `N_r = p_{r-1} - 21`, whence `p_{r-1} >= 21`.

**R3.** `a_4 = 2` (certified below by the exact 2-3 algorithm, not recalled),
`p_3 = 8`, `p_4 = 19`.

**R4.** On the stated range `q_i = a_i q_{i-1} + q_{i-2} <= 2q_{i-1} + q_{i-2}
<= 3 q_{i-1}`, so `q_{j+1} <= 3^{(j+1)-(r+1)} q_{r+1}`. Also `q_j < q_{j+1}`,
so `q_j(q_j + q_{j+1}) < 2 q_{j+1}^2`. Then

    4 log2( q_j(q_j+q_{j+1}) 9^{m-2} )
      <  4 [ 1 + 2(j-r) log2 3 + 2 log2 q_{r+1} ] + 8(m-2) log2 3
      =  4 + 8 log2 q_{r+1} + 16 (m-1) log2 3 ,

using `j - r = m`. (W2) reads `N_r + 4 log2 q_{r+1} > 4 log2(...)`, so it holds
whenever `N_r + 4 log2 q_{r+1} >= 4 + 8 log2 q_{r+1} + 16(m-1) log2 3`, which
rearranges to (R4). ∎

**R5.** Contrapositive of (R4), plus `N_r >= (a_{r+1} - 3) p_r` from R2 and
`p_r >= phi^r` (the `p` recurrence dominates Fibonacci). For the second half:
`q_{j+1} = a_{j+1} q_j + q_{j-1}`, so a giant `a_{j+1}` enters (W2)'s
right-hand side only through `log2 q_{j+1} = log2 a_{j+1} + O(log q_j)`, i.e.
additively in `log2 a_{j+1}`; whereas `a_{j+1} >= 3` makes `r' = j` admissible
by R2 with `N_{r'} = p_{j+1} - 3p_j - 21 >= (a_{j+1} - 3) p_j`, i.e. linearly
in `a_{j+1}`. ∎

**Sanity check of (R4)'s tightness.** At `r = 6`: `N_6 = 212`, `q_7 = 306`, so
(R4) gives `m < 1 + (212 - 33.0… - 4)/25.36… = 7.90…`, i.e. `j <= 13` — and the
exact sweep's boundary is exactly `J(6) = 13`. (The bound is stated for a
small-quotient stretch, which is not literally the case here, so the agreement
is corroboration, not a derivation.)

## Runnable check

Run, from the door's `evidence/depth_free/` directory:

```sh
python3 depth_reach_check.py --output output/depth_reach_output.json
# EXIT=0, "DEPTH REACH CHECK PASSED — exact integers only"
```

Expected runtime is a few minutes (the exact certification of `a_0..a_16`,
with its tens-of-Mbit integer comparisons, dominates).

The checker certifies `a_0..a_16` by the exact 2-3 exponent algorithm (no
pinned list, no floats), verifies R1's identity and R2's identity at every
index in range, verifies that `N_r >= 0` implies `a_{r+1} >= 3` at every index,
recomputes `N_3 = -26` and `a_4 = 2`, computes each admissible depth's certified
level set and verifies it is an interval, and verifies that every Cond_3-failing
level in range is reached by at least one admissible depth. `2^{N_r}` is never
materialized (`N_r` reaches ~10^13): where `N_r` is at least the bit length of
(W2)'s right-hand side the inequality is immediate, and otherwise `2^{N_r}` is
small — both branches exact. Cond_3's own predicate uses a declared shortcut
with an asserted certificate: for `q_j - 3q_{j-1} > 400` the script asserts
`49^4 q_{j+1}^4 < 3^400` before concluding.
