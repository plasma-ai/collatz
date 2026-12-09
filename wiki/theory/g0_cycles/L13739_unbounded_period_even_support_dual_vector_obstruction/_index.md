---
name: theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction
desc: |
  Unbounded-period obstruction to word-forced bounded-support dual vectors on
  primitive (V2) words for every fixed g = gcd(n, K) >= 1 (all nonempty signed
  sums of support <= 6 have v_2 = O(log n) while log_2 H >= 0.09 n and
  q >= sqrt(D)), plus the explicit (65, 41) 4-run witness (max v_2 = 24, 26,
  29 for r = 2, 4, 6), wrap-parity slab equivalence S(t) != 0 <=> q nmid t,
  and the best-approximation multi-cut obstruction on upper convergents and
  semiconvergents of log_2 3.
tags: []
sources: []
id: L13739
statement: |
  Use the shortcut map T(x) = x/2 (even numerator), (3x + 1)/2 (odd numerator)
  on positive rationals with odd denominator, and put theta := log_2 3. For a
  binary parity word w = (w_0, ..., w_(n-1)) of length n >= 1 and odd-step
  weight K >= 1 with nonzero conductor Delta := 2^n - 3^K and D := |Delta|, let
  rho(w) := sum_(j: w_j = 1) 3^(K - 1 - o_j) 2^j (o_j = #{i < j : w_i = 1}),
  q(w) := D / gcd(D, rho(w)), shortcut states x_s := rho(sigma^s w) / Delta
  (0 <= s < n), cleared numerators X_s := q(w) x_s in Z, X_odd the length-K
  subvector of X_s at positions with w_s = 1, x_min(w) := min_(0 <= s < n) x_s,
  H(w) := max_(0 <= s < n) x_s, and H_odd(w) := max_(w_s = 1) x_s.
  (a) UNBOUNDED-PERIOD BOUNDED-SUPPORT DUAL-VECTOR OBSTRUCTION AND (65, 41)
  WITNESS:
  (a1) For every fixed integer g >= 1 and every sufficiently large upper
  convergent p/k > theta of theta = log_2 3 (setting n = g p, K = g k,
  gcd(n, K) = g, eta = n - K theta = g(p - k theta) > 0, D = 2^n - 3^K > 0),
  there exists a primitive length-n, weight-K binary word w whose positive
  rational cycle satisfies condition (V2) at every point, x_min(w) >
  (3(2^eta - 1))^(-1) (tending to infinity as k -> infinity), q(w) >= sqrt(D),
  and log_2 H(w) >= log_2 H_odd(w) >= (9/100) n, such that EVERY nonempty
  signed vector c in {-1, 0, 1}^n with 1 <= |supp(c)| <= 6 satisfies
  c . X != 0 and v_2(c . X) < ceil(160 log_2(2 n)) (in particular, the same
  bound holds for every c in {-1, 0, 1}^K with 1 <= |supp(c)| <= 6 on X_odd,
  with 2^(v_2(c . X)) < |supp(c)| H_odd(w) <= |supp(c)| H(w)).
  (a2) Concretely, on the primitive 4-run (V2) word
  1^6 0 1^9 0 1^13 0 1^13 0^21 of length n = 65 and weight K = 41 (eta =
  65 - 41 theta < 0.15091), one has q(w) = D = 420491770248316829 and
  H(w) = 83557442191951727649882112 / 420491770248316829 > 198000000
  (H_odd(w) = 55704961321137228350482465 / 420491770248316829 > 132000000);
  over all signed vectors c in {-1, 0, 1}^41 with |supp(c)| = r in {2, 4, 6},
  every dot product c . X_odd is nonzero and the exact maximum of
  v_2(c . X_odd) is 24 (r = 2), 26 (r = 4), and 29 (r = 6), satisfying
  2^24 < 2 H_odd(w) < 2 H(w), 2^26 < 4 H_odd(w) < 4 H(w), and
  2^29 < 6 H_odd(w) < 6 H(w) (while odd support sizes r in {1, 3, 5} have
  v_2(c . X_odd) = 0 identically).
  (b) WRAP-PARITY SLAB CONGRUENCE AND BEST-APPROXIMATION MULTI-CUT OBSTRUCTION:
  (b1) Let w begin with 1, let 0 = E_0 < E_1 < ... < E_(K-1) < n be the
  positions of the K ones of w, and for odd D = |2^n - 3^K| put
  v_i := 2^(E_i) 3^(-i) mod D (0 <= i < K). For any integer t, let
  u_i(t) := (t v_i) mod D in {0, ..., D - 1}, let s_i(t) be the unique
  centered residue of t v_i modulo D in [-(D - 1)/2, (D - 1)/2], and define
  S(t) := D^(-1) sum_(i=0)^(K-1) s_i(t), W(t) := #{i : u_i(t) > (D - 1)/2},
  and B(t) := sum_(i=0)^(K-1) (u_i(t) mod 2). Then
    D S(t) == t 3^(1 - K) rho(w) (mod D)   and   D S(t) == W(t) + B(t) (mod 2).
  Consequently, for every integer t with |S(t)| < 1, S(t) != 0 if and only if
  q(w) does not divide t. Oddness of W(t) + B(t) is strictly stronger than
  S(t) != 0: on the primitive (V2) cycle through 23/5 (word 11010, D = q = 5),
  t = 1 has centered residues (1, -1, 2) with nonzero even numerator
  D S(1) = 2 (W(1) + B(1) = 2); on the 3x - 1 integer cycle through 17 (word
  11110111000, D = 139, q = 1), exactly 74 of the 138 multipliers
  1 <= t <= 138 satisfy |S(t)| < 1 and all 74 have S(t) = 0.
  (b2) BEST-APPROXIMATION MULTI-CUT OBSTRUCTION: Let (n, K) be any upper
  convergent or upper semiconvergent to theta = log_2 3 (in particular
  gcd(n, K) = 1 and 0 < n - K theta < 1). Then (n, K) admits no partition into
  h >= 2 positive-conductor pairs (n_1, K_1), ..., (n_h, K_h) with
  n_j in Z_(>= 1), K_j in Z_(>= 0), 2^(n_j) > 3^(K_j), sum_(j=1)^h n_j = n,
  and sum_(j=1)^h K_j = K. In particular, no binary word of length n and
  weight K in any such cell -- including (27, 17), (46, 29), (65, 41),
  semi(7+18) = (19457, 12276), and semi(21+1) = (114208327604, 72057431991) --
  admits a partition into h >= 2 positive-conductor blocks.
  [map: shortcut T]
status: proved
tier: 1
depends_on: []
created: 2026-12-09T02:25:31Z
updated: 2026-12-09T08:21:24Z
---

# theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_proof|_proof]]: Proof of L13739: probabilistic avoidance of mod-2^M backward-recurrence congruences for supports of size <= 6 with binomial-mode count conditioning, adjacent-swap denominator floor q >= sqrt(D), exact wrap-parity congruence, and unimodular-basis proof of the best-approximation multi-cut obstruction.

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/_index|evidence/]]: Exact integer, meet-in-the-middle, and flint.arb checks for L13739: exhaustive support r = 2, 4, 6 search on the (65, 41) 4-run witness (max v_2 = 24, 26, 29), wrap-parity witnesses 23/5 and 3x - 1 through 17 (74/138 in slab, all 0), and upper convergent/semiconvergent verification on five cells up to (114208327604, 72057431991).

***

**For every fixed $g = \gcd(n, K) \ge 1$, arbitrarily large primitive `(V2)` words with $\eta \to 0^+$, $x_{\min} \to \infty$, $q \ge \sqrt{D}$, and exponentially large height $H$ defeat every bounded-support ($\le 6$) signed dual-vector congruence test even with a nonvanishing oracle; wrap-parity inside $|S(t)| < 1$ reduces to $q \nmid t$; and no upper convergent or upper semiconvergent cell of $\log_2 3$ admits any positive-conductor multi-cut.**

## Statement

Let $T$ be the shortcut map on positive rationals with odd denominator,
$\theta := \log_2 3$, and for a binary word $w = (w_0, \dots, w_{n - 1})$ of
length $n \ge 1$ and weight $K \ge 1$ with nonzero conductor
$\Delta := 2^n - 3^K$ and $D := |\Delta|$, let $\rho(w)$,
$q(w) := D / \gcd(D, \rho(w))$, shortcut states $x_s := \rho(\sigma^s w) / \Delta$,
cleared numerators $X_s := q(w) x_s \in \mathbb{Z}$, odd-state numerator
subvector $X_{\mathrm{odd}} \in \mathbb{Z}^K$, $x_{\min}(w) := \min_s x_s$,
$H(w) := \max_s x_s$, and $H_{\mathrm{odd}}(w) := \max_{w_s = 1} x_s$ be as in
the frontmatter.

- **(a) Unbounded-period bounded-support dual-vector obstruction and `(65, 41)` witness.**
  - **(a1) Unbounded period for every fixed $g \ge 1$.** Fix $g \ge 1$. For
    every sufficiently large upper convergent $p/k > \theta$ of $\theta$, put
    $n = g p$, $K = g k$, $\eta = n - K \theta = g(p - k \theta) > 0$, and
    $D = 2^n - 3^K > 0$. There exists a primitive length-$n$, weight-$K$ word
    $w$ whose positive rational cycle satisfies condition `(V2)` at every
    point, $x_{\min}(w) > [3(2^\eta - 1)]^{-1} \to \infty$, $q(w) \ge \sqrt{D}$,
    and $\log_2 H(w) \ge \log_2 H_{\mathrm{odd}}(w) \ge (9/100) n$, such that
    every nonempty $c \in \{-1, 0, 1\}^n$ with $1 \le |\operatorname{supp}(c)| \le 6$
    satisfies $c \cdot X \ne 0$ and $v_2(c \cdot X) < \lceil 160 \log_2(2 n) \rceil$.
    In particular, the same holds for every $c \in \{-1, 0, 1\}^K$ with
    $1 \le |\operatorname{supp}(c)| \le 6$ acting on $X_{\mathrm{odd}}$, with
    $2^{v_2(c \cdot X)} < |\operatorname{supp}(c)| H_{\mathrm{odd}}(w) \le |\operatorname{supp}(c)| H(w)$.
  - **(a2) Explicit `(65, 41)` 4-run `(V2)` witness.** On the primitive 4-run
    `(V2)` word `1^6 0 1^9 0 1^13 0 1^13 0^21` of length $n = 65$ and weight
    $K = 41$ ($\eta < 0.15091$), $q(w) = D = 420491770248316829$,
    $H(w) = 83557442191951727649882112 / 420491770248316829 > 198{,}000{,}000$,
    and $H_{\mathrm{odd}}(w) = 55704961321137228350482465 / 420491770248316829 > 132{,}000{,}000$.
    Over all signed vectors $c \in \{-1, 0, 1\}^{41}$ of support size
    $r \in \{2, 4, 6\}$, every dot product $c \cdot X_{\mathrm{odd}}$ is
    nonzero and $\max v_2(c \cdot X_{\mathrm{odd}})$ equals $24$ ($r = 2$),
    $26$ ($r = 4$), and $29$ ($r = 6$), all strictly below $\log_2(r H_{\mathrm{odd}}(w)) < \log_2(r H(w))$
    (while odd $r \in \{1, 3, 5\}$ give $v_2(c \cdot X_{\mathrm{odd}}) = 0$ identically).
- **(b) Wrap-parity slab congruence and best-approximation multi-cut obstruction.**
  - **(b1) Wrap-parity slab equivalence.** For $w$ starting with `1`, odd
    positions $0 = E_0 < \dots < E_{K - 1} < n$, $v_i \equiv 2^{E_i} 3^{-i} \pmod D$,
    $u_i(t) = (t v_i) \bmod D$, centered residues $s_i(t) \in [-(D - 1)/2, (D - 1)/2]$,
    $S(t) = D^{-1} \sum_i s_i(t)$, $W(t) = \#\{i : u_i(t) > (D - 1)/2\}$, and
    $B(t) = \sum_i (u_i(t) \bmod 2)$, one has
    $D S(t) \equiv t\, 3^{1 - K} \rho(w) \pmod D$ and
    $D S(t) \equiv W(t) + B(t) \pmod 2$. Inside $|S(t)| < 1$,
    $S(t) \ne 0 \iff q(w) \nmid t$. Oddness of $W(t) + B(t)$ is strictly
    stronger: on `23/5` (`11010`, $D = q = 5$), $t = 1$ gives centered
    residues $(1, -1, 2)$ with nonzero even numerator $D S(1) = 2$; on the
    $3x - 1$ cycle through `17` (`11110111000`, $D = 139$, $q = 1$), exactly
    $74$ of the $138$ nonzero multipliers $1 \le t \le 138$ satisfy
    $|S(t)| < 1$, and all $74$ have $S(t) = 0$.
  - **(b2) Best-approximation multi-cut obstruction.** No upper convergent or
    upper semiconvergent $(n, K)$ of $\theta = \log_2 3$ admits a partition
    $n = \sum_{j = 1}^h n_j$, $K = \sum_{j = 1}^h K_j$ ($h \ge 2$,
    $n_j \in \mathbb{Z}_{\ge 1}$, $K_j \in \mathbb{Z}_{\ge 0}$) with
    $2^{n_j} > 3^{K_j}$ for all $j$. In particular, no binary word in the
    cells $(27, 17)$, $(46, 29)$, $(65, 41)$,
    $\mathrm{semi}(7 + 18) = (19457, 12276)$, or
    $\mathrm{semi}(21 + 1) = (114208327604, 72057431991)$ admits a partition
    into $h \ge 2$ positive-conductor blocks.

The complete proof is on [the proof page](_proof.md).

## What it says

**Word-forced bounded-support dual vectors fail even with a nonvanishing oracle.**
To deduce $q(w) > 1$ from a signed vector $c \in \{-1, 0, 1\}^K$ of support size
$r$ via $2^{v_2(c \cdot X)} \le |c \cdot X| \le r q(w) H(w)$, one needs both
$c \cdot X \ne 0$ and $2^{v_2(c \cdot X)} > r H(w)$. Extending the barriers of
[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index|L13570]]
and
[[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|L13577]],
Clause `(a)` shows that even on primitive `(V2)` words with $q(w) \ge \sqrt{D}$
(and $q(w) = D$ on the concrete `(65, 41)` witness from
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]),
every nonempty signed sum of support at most $6$ can miss the divisibility
threshold $r H(w)$ exponentially, with $v_2(c \cdot X) = O(\log n)$ against
$\log_2 H(w) = \Omega(n)$. An oracle certifying $c \cdot X \ne 0$ cannot
supply the missing $2$-adic valuation.

**Wrap-parity reduces to divisibility by $q$, and upper best approximations block multi-cuts.**
Clause `(b1)` shows that inside the slab $|S(t)| < 1$, nonvanishing of $S(t)$
is tautologically equivalent to $q(w) \nmid t$, while oddness of $W(t) + B(t)$
detects only odd numerators and misses nonzero even ones such as $D S(1) = 2$
on `23/5`. Clause `(b2)` shows that the equal-weight and general positive-block
multi-cut mechanisms of
[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|L13715 (a)]]
cannot be applied on any coprime upper convergent or upper semiconvergent cell
of $\log_2 3$, including the exact threshold cells of
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]
and the reduced-cell denominator spine.

## What it does not give

- **No obstruction for unbounded support sizes or integer-specific properties.**
  Clause `(a1)` bounds signed vectors of support at most $6$ (though the same
  argument extends to any fixed support bound $r_0$ by adjusting the constant
  in $M$). It says nothing about dense vectors of support growing with $n$, nor
  about arguments exploiting a property specific to integer orbits ($q = 1$)
  rather than arbitrary primitive `(V2)` words.
- **No disproof of the linear denominator floor `DEN(c, C)`.** Every word
  constructed in `(a1)` has $q(w) \ge \sqrt{D}$, far above any linear
  denominator floor; the obstruction rules out a proof mechanism, not the
  denominator floor itself.
- **No exclusion of cycles.** This card establishes obstructions to proof
  mechanisms and leaves
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] open.

## What was on file and what is new

- **On file:**
  [[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index|L13570]]
  characterized nonnegative dual witnesses on $\{1, 2\}$-words;
  [[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|L13577]]
  established the $K = 10$ signed $\ell_1$-ball barrier and the hyperplane
  collapse of $\lambda_K(\mathcal{L}_M)$;
  [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]
  exhibited the 4-run `(65, 41)` `(V2)` witness; and
  [[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|L13715]]
  proved the equal-weight multi-cut denominator floor.
- **New here:** the unbounded-period probabilistic obstruction for signed
  supports of size at most $6$ on primitive `(V2)` words for every fixed
  $g \ge 1$ with $q \ge \sqrt{D}$ and exponential height $H$; the exhaustive
  $r \in \{2, 4, 6\}$ valuation certificate $(24, 26, 29)$ on the `(65, 41)`
  4-run witness; the exact wrap-parity slab equivalence with its `23/5` and
  $3x - 1$ `17` witnesses; and the best-approximation multi-cut obstruction for
  all upper convergents and upper semiconvergents of $\log_2 3$.

## Standing

**Proved, tier 1.** Unconditional (effective for Clauses `(a2)`, `(b1)`, `(b2)`
and asymptotic for Clause `(a1)`), with zero corpus dependencies
(`depends_on: []`) and no Lean declaration. On 2026-12-09 a fresh-context
independent reviewer (`Gemini 4 Neon (XHigh)`), distinct from the author and
given the assignment, review contract, and frozen extraction (frozen
`2026-12-09T07:01:31Z`), was charged to refute this claim and returned the
verdict **refutation-failed** (with non-blocking findings `F1`–`F4`). A
separate fresh-context independent grader (`Gemini 4 Neon (XHigh)`), distinct
from both the author and the reviewer, graded the report **pass**, accepted the
verdict **refutation-failed**, and ruled tier 1 warranted as of 2026-12-09 with
zero subject-byte patches required.
[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade, and both pure-stdlib exact-arithmetic verification
programs (`independent_check.py` and `grader_check.py`), with the frozen
extraction preserved under `evidence/assets/refutation_review/`.

**Exposure disclosure (`F1`) and materiality ruling.** The reviewer's frozen
extraction supplied `subject/_index.md` as the unstripped card file (retaining
`status: proved`, `tier: 0`, `## Standing`, and `## Roadmap`) rather than a
stripped `statement.md` extract, and the reviewer read cited corpus cards
(`L13578`, `L116`, `L13570`, `L13577`, `L13715`, `L13628`, and lines 1–120 of
`wiki/theory/g0_cycles/_index.md`) read-only solely to confirm the corpus
definition of `(V2)` and verify that none were load-bearing premises. Under
`docs/verification.md`'s content test, the independent grader explicitly ruled
this exposure **immaterial (non-material)**: the retained lines carried no
prior review verdict or private advocacy, nothing load-bearing in the report
relied on excluded prose, and the adversarial attacks and disjoint checks were
unaffected.

**Dependency roles.** None; the proof on [the proof page](_proof.md) is
completely self-contained (elementary continued fractions, $2$-adic backward
recurrence, binomial mode, and exact modular arithmetic). Condition `(V2)`
($x + 1 \ge 2^{v_2(x + 1)}$ at every cycle point) is purely definitional corpus
terminology verified directly in `_proof.md` without consuming any unproved
assertion of `L13578`.

**What the tier does not cover.** The tier covers Clauses `(a1)`, `(a2)`,
`(b1)`, and `(b2)` as frozen on `2026-12-09T07:01:31Z`, together with
`_proof.md` and `evidence/{_index.md, main.py}`. It does not cover signed dual
vectors of unbounded support, arithmetic properties specific to integer orbits
($q = 1$), exclusion of nontrivial cycles (`L526`), or the standing of
contextually mentioned corpus cards (`L13570`, `L13577`, `L13578`, `L13715`,
`L13628`, `L526`).

**Where the text differs from the reviewed text.** None of the reviewed
mathematical or computational files (`statement:`, `## Statement`, `_proof.md`,
`evidence/main.py`, and the prose of `evidence/_index.md`) changed from the
frozen text of `2026-12-09T07:01:31Z`; only this card's `tier`, `## Standing`,
and `## Roadmap` were updated for tier-1 filing (and the generated `verify/`
index row was added to `evidence/_index.md`).

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python \
    wiki/theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/evidence/main.py
```

Both default and `--quick` modes finish in under two seconds using exact Python
integers and certified `flint.arb` arithmetic.

## Roadmap

No mathematical gap is known in the proof as written, and the tier-1 refutation
review found none.

- [ ] Identify an arithmetic property specific to integer orbits ($q = 1$)
  that separates them from primitive `(V2)` words with $q \ge \sqrt{D}$ and
  exponential height $H$, toward
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
