---
name: theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion
desc: |
  Three base-(9/8) and (3/2) finite-window theorems: (a) finite signed
  recurrence lemma via Hankel rank extension and primitive factor division;
  (b) effective Dubickas gap above B_D = (9 - P(8/9))/144 on
  [N, O(N (log N)^0.223)] (N = 65,536 -> U = 36,338,688) with dense-G_delta
  waiting-time limit; (c) two-word macro tiling exclusion on {110, 101} with
  2^ell-complexity tapes evading L9971, plus the centered 3/2 radius-1/5 bound.
tags: []
sources:
  - Arturas Dubickas, On the distance from a rational power to the nearest integer, J. Number Theory 117 (2006), no. 1, 222-239, doi:10.1016/j.jnt.2005.07.004 (context for the Dubickas radius B_D; not consumed as a proof premise).
id: L13746
statement: |
  Write lambda := 9/8, r := 8/9, P(x) := prod_(h >= 0) (1 - x^(2^h)),
  B_D := (9 - P(r)) / 144, and ||x|| := min_(m in Z) |x - m|.
  (a) FINITE SIGNED RECURRENCE LEMMA: Let M, s be integers with M >= 1,
  s >= 4 M, Q := 8^M, L := 9^M, alpha := L / Q, D := ceil(s / M) + 2, and
  T := 64 D <= 2^(2 M). Then there exist no integers H_0, ..., H_(2 T) with
  H_0 != 0, odd integer C, signs b_0, ..., b_(2 T - 1) in {-1, 1}, and real
  1 <= Z <= 2^s satisfying simultaneously
    Q H_(j + 1) = L H_j + C b_j   (0 <= j < 2 T),
    |H_j - Z alpha^j| <= 2^(4 M)  (0 <= j <= 2 T).
  (b) EFFECTIVE GAP ABOVE THE DUBICKAS RADIUS: For any real theta > 0 and
  integer N >= 65,536 with 4 <= 16 theta lambda^N and 16 theta <= lambda^N,
  let M = 2^k be the least power of two with 2^M >= 1024 N, and set
  B := ceil(N (7/6)^k) + 5 M + 10, U := 256 (B + 4 M), and
  delta_N := P(r) r^(3 M) / 288. Then some integer i in [N, U] satisfies
    ||theta lambda^i|| > B_D + delta_N.
  In particular, U = O(N (log N)^(log_2(7/6))) with log_2(7/6) < 0.223 (at
  N = 65,536: M = 32, B = 141,820, U = 36,338,688), delta_N >=
  (P(r)/288) (1024 N)^(-6 log_2 lambda), and iterating windows gives
  >>_theta log X / log log X distinct exceedances in [1, X]. Conversely, for
  every 0 < c < 1/2 and 0 < rho < log lambda / log 8, a dense G_delta of
  theta > 0 satisfies ||theta lambda^i|| < c throughout arbitrarily late
  linear-length windows [j, j + floor(rho j)].
  (c) TWO-WORD MACRO TILING EXCLUSION, MAXIMAL COMPLEXITY EVADING L9971, AND
  CENTERED 3/2 RADIUS-1/5 BOUND:
  (c1) For any fixed positive ordinary shortcut orbit in the three-step macro
  language {110, 101} of L10265 and all sufficiently large macro indices N
  (with M = 2^k as in (b)), the next ceil(300 N / M) consecutive aligned
  length-M blocks cannot be drawn from at most two binary words u, v in
  {0, 1}^M (which may depend on N, need not be complements, and impose no
  constraint outside the interval). The same asymptotic exclusion holds on
  any fixed odd denominator q.
  (c2) There exist infinite binary tapes containing such aligned two-word
  tilings at infinitely many scales N_j = 2^(2^j), having maximal factor
  complexity 2^ell for every length ell >= 1, and having eventually no equal
  or complementary match of length ceil(b / 20) from any earlier start to
  second start b (evading L9971's match criterion since
  log_2(9/8) / log_2 8 > 1/20). Conversely, an unconstrained fair binary tape
  almost surely avoids the two-word tiling criterion eventually.
  (c3) For beta := 3/2, theta > 0, integer N >= 0 with z := theta beta^N >= 1,
  and integer l >= 0, if ||theta beta^j|| <= 1/5 for all j in [N, N + l],
  then
    l <= log_2(5 z) + (1 + log_2(3/2)) log_2(z + 1/5).
  At any strictly smaller uniform radius rho < 1/5, l <= log_2(z + 1/5).
  [map: shortcut T (three-step macro {110, 101})]
status: proved
tier: 0
depends_on:
  - L9971
  - L10265
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_proof|_proof]]: Complete self-contained proof of L13746: finite Hankel vanishing and antidiagonal rank extension, integral annihilator and primitive Qz - L division, finite-endpoint Thue-Morse desubstitution with parity alignment yielding the effective Dubickas gap, two-word macro tiling exclusion and Borel-Cantelli maximal-complexity construction evading L9971, and exact 3/2 radius-1/5 bound.

[[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/evidence/_index|evidence/]]: Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite for L13746 covering Hankel divisibility and rank controls, the N = 65,536 window and B_D enclosure, all 2,588 admissible length-20 sign strings, exact macro word tolls for M <= 8, evasion exponents, and centered 3/2 endpoint-flip controls.

***

**Establishes a self-contained finite signed recurrence exclusion by Hankel rank extension, derives an explicit effective gap above the Dubickas radius $B_D = (9 - P(8/9))/144$ inside every late window $[N, O(N(\log N)^{0.223})]$ (with concrete endpoint $U = 36{,}338{,}688$ at $N = 65{,}536$), excludes arbitrarily late two-word aligned macro tilings on $\{110, 101\}$ (covering maximal-complexity $2^\ell$ tapes that evade `L9971`), and proves an explicit linear-scale bound for centered powers of $3/2$ at radius $1/5$.**

## Statement

Write $\lambda := 9/8$, $r := 8/9$, $P(x) := \prod_{h \ge 0} (1 - x^{2^h})$,
$B_D := (9 - P(r))/144 \in (0.06246925, 0.06246926)$, and
$\|x\| := \min_{m \in \mathbb{Z}} |x - m|$.

- **(a) Finite Signed Recurrence Lemma.** Let $M, s \in \mathbb{Z}$ satisfy
  $M \ge 1$, $s \ge 4 M$, $Q := 8^M$, $L := 9^M$, $\alpha := L/Q$,
  $D := \lceil s/M \rceil + 2$, and $T := 64 D \le 2^{2M}$. There exist no
  integers $H_0, \dots, H_{2T}$ with $H_0 \ne 0$, odd integer $C$, signs
  $b_0, \dots, b_{2T - 1} \in \{-1, 1\}$, and real $1 \le Z \le 2^s$ satisfying
  simultaneously $Q H_{j + 1} = L H_j + C b_j$ ($0 \le j < 2T$) and
  $|H_j - Z \alpha^j| \le 2^{4M}$ ($0 \le j \le 2T$).
- **(b) Effective gap above the Dubickas radius.** For every real $\theta > 0$
  and integer $N \ge 65{,}536$ with $4 \le 16 \theta \lambda^N$ and
  $16 \theta \le \lambda^N$, let $M = 2^k$ be the smallest power of two with
  $2^M \ge 1024 N$, and put $B := \lceil N (7/6)^k \rceil + 5M + 10$,
  $U := 256(B + 4M)$, and $\delta_N := P(r) r^{3M} / 288$. Then some integer
  $i \in [N, U]$ satisfies $\|\theta \lambda^i\| > B_D + \delta_N$. In
  particular, $U = O(N (\log N)^{\log_2(7/6)})$ with $\log_2(7/6) < 0.223$
  (at $N = 65{,}536$: $M = 32, k = 5, B = 141{,}820, U = 36{,}338{,}688$),
  $\delta_N \ge (P(r)/288)(1024 N)^{-6 \log_2 \lambda}$, and restarting windows
  gives $\gg_\theta \log X / \log \log X$ distinct exceedances in $[1, X]$.
  Conversely, for every $0 < c < 1/2$ and $0 < \rho < \log \lambda / \log 8$,
  a dense $G_\delta$ of $\theta > 0$ satisfies $\|\theta \lambda^i\| < c$
  throughout arbitrarily late linear-length windows $[j, j + \lfloor \rho j \rfloor]$.
- **(c) Two-word macro tiling exclusion, maximal complexity evading `L9971`, and centered $3/2$ radius-$1/5$ bound.**
  - **(c1)** For any fixed positive ordinary shortcut orbit in the three-step
    macro language $\{110, 101\}$ of
    [[theory/g2_divergence/L10265_ordinary_rational_power_bridge/_index|L10265]]
    and all sufficiently large macro indices $N$ (with $M = 2^k$ as in `(b)`),
    the next $\lceil 300 N / M \rceil$ consecutive aligned length-$M$ blocks
    cannot be drawn from at most two binary words $u, v \in \{0, 1\}^M$ (the
    words may vary with $N$, need not be complements, and the tape outside the
    interval is unconstrained in $\{110, 101\}$). The same asymptotic
    exclusion transfers to any fixed odd denominator $q$.
  - **(c2)** There exist infinite binary tapes containing such aligned two-word
    tilings at infinitely many scales $N_j = 2^{2^j}$, having maximal factor
    complexity $2^\ell$ at every length $\ell \ge 1$, and satisfying eventually
    for all large second starts $b$ that no equal or complementary block match
    of length $\lceil b/20 \rceil$ occurs against any earlier start (evading
    [[theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion/_index|L9971]]
    because $\log_2(9/8)/\log_2 8 > 1/20$). Conversely, an unconstrained fair
    binary tape almost surely avoids the two-word criterion eventually.
  - **(c3)** For $\beta := 3/2$, $\theta > 0$, integer $N \ge 0$ with
    $z := \theta \beta^N \ge 1$, and integer $l \ge 0$, if
    $\|\theta \beta^j\| \le 1/5$ for all $j \in [N, N + l]$, then
    $l \le \log_2(5 z) + (1 + \log_2(3/2)) \log_2(z + 1/5)$. For any strictly
    smaller uniform radius $\rho < 1/5$, $l \le \log_2(z + 1/5)$.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause `(a)` isolates a completely finite, self-contained algebraic engine:
any exact integer solution to $Q H_{j + 1} = L H_j + C b_j$ ($C$ odd,
$b_j \in \{\pm 1\}$) that shadows a real exponential $Z (9/8)^{M j}$ within
$2^{4M}$ over $2 T$ steps forces leading Hankel minors $A_D, \dots, A_T$ to
vanish by $C^{d-1}$ divisibility vs. Hadamard's bound, extends the minimal
annihilator across the whole window by antidiagonal column elimination, divides
out the primitive factor $Q z - L$ via $Q^{T - 1}$ divisibility, and reaches a
contradiction against the nonzero main term at $T - 1$.

Clause `(b)` pairs `(a)` with a finite-endpoint Thue–Morse desubstitution
argument: under $\|\theta \lambda^i\| \le B_D + \delta_N$, the three forbidden
normalized patterns $+---$, $+--+--$, and $+--+-+-$ lock the starting parity of
all equal adjacent block pairs after the bounded initial constant run, allowing
$k$ doubling stages to collapse $[N, U]$ into $2 T$ aligned length-$M$ blocks
satisfying `(a)`. This turns the qualitative lower bound of
[[../library/dubickas_2006_distance_rational_power_nearest_integer/_index|Dubickas (2006)]]
into an explicit finite-window exceedance with waiting-time exponent
$O((\log N)^{0.223})$ above the dense-$G_\delta$ linear waiting-time barrier.

Clause `(c)` applies `(a)` directly to arbitrary two-word tilings of
$\{110, 101\}$ macro orbits without needing complementation or low complexity
(covering maximal-complexity $2^\ell$ tapes that evade `L9971` and every
automatic/Sturmian/forbidden-factor subshift), while honestly recording both
its fixed-denominator transfer (limiting its use as a $q = 1$ integrality
detector) and its measure-zero scope on unrestricted fair binary tapes. Clause
`(c3)` gives the sharp elementary linear-scale analogue for centered powers of
$3/2$ at radius $1/5$.

## What it does not give

- **No proof of `M98` (centered radius $1/9$) or `L528`.** The gap of Clause
  `(b)` exceeds $B_D \approx 0.062469 < 1/9$, and Clause `(c1)` excludes
  two-word-tiled macro tapes rather than all $\{110, 101\}^\infty$ tapes;
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] and
  `M98` remain open.
- **No natural positive lower density of exceedances.** Restarting windows in
  `(b)` gives $\gg_\theta \log X / \log \log X$ exceedances up to $X$, not a
  positive density.
- **No integrality separation in `(c1)`.** Scaling by any fixed odd denominator
  $q$ leaves `(c1)` valid asymptotically because $q 9^M \le 2^{4M}$ eventually.

## What was on file and what is new

- **On file:** `L10265` established the equivalence between excluding positive
  ordinary $\{110, 101\}^\infty$ orbits and `M98` ($\|\xi(9/8)^i\| > 1/9$);
  `L9971` excluded repeated or complementary macro blocks of length $m$ with
  $m \log_2 Q - (j + m)\log_2(P/Q) \to \infty$; and
  [[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722 (d)]]
  used infinite-horizon signed recurrence arithmetic for centered exceedances.
- **New here:** the standalone finite-horizon Signed Recurrence Lemma `(a)`,
  finite-endpoint Thue–Morse desubstitution giving the explicit effective gap
  on $[N, O(N(\log N)^{0.223})]$ above $B_D$ with its dense-$G_\delta$ barrier,
  the general two-word macro tiling exclusion covering maximal-complexity
  $2^\ell$ tapes that evade `L9971`, and the explicit centered $3/2$ radius-$1/5$
  window bound.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Every deduction in Clauses
`(a)`–`(c)` is 100% self-contained in [the proof page](_proof.md), using no
external literature theorem as a proof premise (Dubickas 2006 is cited solely
as context for the name of the radius $B_D$). No independent review record is
filed, and no Lean declaration covers this claim.

**Dependency roles.**

- [[theory/g2_divergence/L10265_ordinary_rational_power_bridge/_index|L10265 (tier 0)]]
  supplies the literal $\{110, 101\}$ three-step macro language and its
  $8 y_{i + 1} = 9 y_i + e_i$ ordinary-orbit correspondence in Clause `(c1)`.
- [[theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion/_index|L9971 (tier 0)]]
  supplies the repeated/complementary match criterion whose evasion is proved
  in Clause `(c2)`.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/evidence/main.py
```

Both default (full) and `--quick` modes finish in under two seconds using exact
Python `int`/`Fraction` arithmetic and 256-bit `flint.arb`.

## Roadmap

- [ ] File an independent fresh-context adversarial review under
  `docs/verification.md` to promote to tier 1.
- [ ] Push effective exceedance radii from $B_D + \delta_N$ toward $1/9$
  (`M98`) or remove the two-word tiling hypothesis on $\{110, 101\}^\infty$
  toward [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
