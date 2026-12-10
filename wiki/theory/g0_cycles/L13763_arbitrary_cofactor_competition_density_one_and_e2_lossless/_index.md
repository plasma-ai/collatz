---
name: theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless
desc: |
  Arbitrary-cofactor double-block competition: lossless e = 2 reduction to
  e' = 1 (obstructions require e >= 3); primitive coprime obstructions at
  N = 87 (95 vs 91), 30/93 in [2, 94], >= 855/4095 in [2, 4096], and exact
  unrestricted all-e gaps 11 (N = 2795) and 12 (N = 5055, 7567 at e = 3);
  density-1 excess M_1(N) >= N + d and fixed t = 5 bound M_1(N) - N >
  log_2(N - 3) - 2 i.o.; plus infinite t = 1 Hensel family and e = 1 exclusion
  strip.
tags: []
sources: []
id: L13763
statement: |
  Use the shortcut Collatz map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on
  positive integers, and put theta := log_2 3. A rise-fall block Run(a, e)
  (a, e >= 1) maps odd x = 2^a t - 1 (odd t > 0) via a odd steps and e even
  steps to odd y = (3^a t - 1) / 2^e (requiring v_2(3^a t - 1) = e). A
  connected double block Run(a, e) -> Run(b, f) has score a + b, starting
  ceiling x + 1 = 2^a t <= 2^N (cutoff N >= 2), and master equation
  3^a t + (2^e - 1) = 2^(e + b) u (odd u > 0, v_2(3^b u - 1) = f >= 1); it is
  primitive, coprime, and non-gap-divisible when 3 nmid t, gcd(t, u) = 1, and
  (2^e - 1) nmid u. Let M_e(N) maximize a + b over connected double blocks
  with first fall e and 2^a t <= 2^N, and put M(N) := max_(e >= 1) M_e(N).
  Baseline M_1(N) >= N holds for every N >= 2 (via largest odd a <= N, t = 1).
  (a) EXACT e = 2 LOSSLESS REDUCTION THEOREM: For every integer N >= 2,
  M_2(N) <= M_1(N). Every connected double block Run(a, 2) -> Run(b, f) with
  2^a t <= 2^N either has a >= 2, in which case 3 | u automatically and
  (a - 1, 1, b + 1, t, u/3) defines a valid first-fall-one double block with
  identical score a + b and ceiling 2^(a - 1) t <= 2^(N - 1) (verified on 532
  exact pairs 2 <= a <= 29, 1 <= b <= 19), or has a = 1, in which case
  a + b <= N - 2 < N <= M_1(N). Consequently, every strict obstruction
  M(N) > M_1(N) requires first fall e >= 3.
  (b) PRIMITIVE COPRIME e >= 3 OBSTRUCTIONS AND EXACT ALL-e MAXIMA:
  (b1) At N = 87, Run(61, 4) -> Run(34, 2) (t = 46399339,
  u = 21466858634969815377037653, x = 2^61 t - 1 in (2^86 - 1, 2^87)) is
  primitive, coprime, and non-gap-divisible and achieves score 95 against
  exact M_1(87) = 91 (attained at a = 42, e = 1, b = 49, t = 28450176007399),
  so M(87) - M_1(87) = 4. Exhaustively over 2 <= N <= 94, exactly 30 of the
  93 cutoffs satisfy M(N) > M_1(N); all 30 are attained by primitive, coprime,
  non-gap-divisible witnesses with e >= 3, with maximum gap 5 on [2, 94] at
  N = 12 (Run(12, 4) -> Run(6, 1), 18 vs 13) and N = 48 (Run(36, 5) ->
  Run(20, 1), 56 vs 51).
  (b2) Exhaustively over ALL first falls e >= 1 without cap on e:
  M(2795) = 2814 (a = 1463, e = 5, b = 1351) vs M_1(2795) = 2803 (exact gap 11);
  M(5055) = 5077 (a = 3402, e = 5, b = 1675) vs M_1(5055) = 5065 (exact gap 12);
  and M(7567) = 7591 (a = 538, e = 3, b = 7053) vs M_1(7567) = 7579 (exact gap
  12, attained at e = 3). At N = 27693, (a = 13359, e = 4, b = 14358) gives
  score 27717 against exact M_1(27693) = 27711 (gap >= 6). All four witnesses
  are primitive, coprime, and non-gap-divisible. Across 2 <= N <= 4096 (4,095
  cutoffs), comparing e in {1, 3, 4, 5} exhaustively certifies at least 855
  strict failures M(N) > M_1(N).
  (c) NATURAL DENSITY-ONE e = 1 EXCESS LAW AND FIXED t = 5 COMPETITOR:
  (c1) Fix an integer excess d >= 1 and put w := d + 1. For any s >= 1 indices
  3 <= j_1 < ... < j_s with j_(i+1) >= j_i + w, as N ranges over one complete
  period 2^(j_s + w - 2) translated strictly past j_s, the hit indicators
  I_i(N) := 1{[-3^(j_i - N)]_(2^(j_i + w)) <= 2^(j_i)} (where brackets denote
  least nonnegative residue, each hit yielding an exact e = 1 double block
  with a = N - j_i and a + b >= N + d) are independent Bernoulli(2^(-w))
  variables. Consequently, for every fixed integer d >= 1, the set
  {N >= 2 : M_1(N) >= N + d} has natural density 1. Quantitatively, for every
  fixed xi > 0, setting d(L) := floor(log_2 L - (1 + xi) log_2 log_2 L) on
  dyadic shells 2^L <= N < 2^(L + 1), the set {N : M_1(N) >= N +
  d(floor(log_2 N))} has natural density 1.
  (c2) For every k >= 3, the unique odd a_k in (0, 2^(k - 2)) with
  5 * 3^(a_k) + 1 == 0 (mod 2^k) satisfies a_k -> infinity as k -> infinity;
  taking N_k = a_k + 3 yields an e = 1, t = 5 double block with b >= k - 1,
  so M_1(N) - N > log_2(N - 3) - 2 holds for infinitely many N.
  (d) INFINITE PRIMITIVE t = 1, e >= 3 HENSEL FAMILY AND e = 1 EXCLUSION STRIP:
  (d1) For e = 1 and any b >= 2, no t = 1 solution exists (3^a + 1 != 0 mod 8).
  By contrast, for every e >= 3 and every b >= 1, there is a unique even
  a in (0, 2^(e + b - 2)) with 3^a + (2^e - 1) == 0 (mod 2^(e + b)), giving
  a primitive, coprime, non-gap-divisible t = 1 double block with actual rise
  b_act >= b and (2^e - 1) nmid u unconditionally (since 2^e - 1 == 7 mod 8
  cannot divide 3^a); taking N = a gives M_e(N) - N >= b (and > log_2 N - e + 2
  whenever a > 2^(e + b - 3), infinitely often).
  (d2) If e >= 3, c := 2^e - 1, b >= 1, and 3^N == -c (mod 2^(e + b)), then
  every e = 1 double block with 2^a t <= 2^N and score a + b' >= N + b
  (setting j := N - a in [0, N - 1]) satisfies
  max(3^j, c 2^j) >= 2^(min(e + b, j + b + 1)) and 3^(N - j) + 2^(-j) >=
  2^(b + 1). In particular, whenever b >= e, every such e = 1 competitor must
  satisfy both a > b / theta and N - a > b / theta.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-10T07:19:10Z
updated: 2026-12-10T07:19:10Z
---

# theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/_proof|_proof]]: Proof of L13763: exact e = 2 lossless reduction to e' = 1, 2-adic residue test and all-e exhaustion at N = 87, 2795, 5055, 7567, exact w-disjoint Bernoulli(2^(-w)) joint law and density-1 excess M_1(N) >= N + d, fixed t = 5 logarithmic competitor, and infinite primitive t = 1 Hensel family with e = 1 endpoint exclusion strip.

[[theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/evidence/_index|evidence/]]: Zero-assert exact integer verification suite for L13763 certifying the N = 87 primitive witness, 532 e = 2 lossless reductions, exhaustive [2, 94] and [2, 4096] censuses, exact unrestricted all-e maxima at N = 2795, 5055, 7567, exact w-disjoint Bernoulli laws with non-disjoint control, fixed t = 5 competitors, and the e >= 3 Hensel family with 9,665 endpoint exclusions.

***

**Every first-fall-$2$ double block reduces losslessly to first-fall-$1$ ($M_2(N) \le M_1(N)$), whereas primitive coprime $e \ge 3$ blocks strictly beat $M_1(N)$ by `4` at $N = 87$, `11` at $N = 2795$, and `12` at $N = 5055$ and $N = 7567$ (attained at $e = 3$) across at least `855` cutoffs in $[2, 4096]$; conversely, $M_1(N) \ge N + d$ holds on a set of natural density $1$ for every fixed $d \ge 1$ (and for $d = \lfloor \log_2 L - (1 + \xi)\log_2\log_2 L \rfloor$ on dyadic shells), fixed $t = 5$ achieves $M_1(N) - N > \log_2(N - 3) - 2$ infinitely often, and every $e = 1$ competitor against an $e \ge 3$ Hensel lift with $b \ge e$ is forced into the middle strip $a, N - a > b / \log_2 3$.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on positive
integers, and put $\theta := \log_2 3$. A connected rise-fall block
$\operatorname{Run}(a, e)$ ($a, e \ge 1$) maps odd $x = 2^a t - 1$ (odd
$t > 0$) via $a$ odd steps and $e$ even steps to odd
$y = (3^a t - 1) / 2^e$ ($v_2(3^a t - 1) = e$). A connected double block
$\operatorname{Run}(a, e) \to \operatorname{Run}(b, f)$ has score $a + b$,
starting ceiling $x + 1 = 2^a t \le 2^N$ ($N \ge 2$), and master equation
$3^a t + (2^e - 1) = 2^{e + b} u$ (odd $u > 0$, $v_2(3^b u - 1) = f \ge 1$); it
is *primitive, coprime, and non-gap-divisible* when $3 \nmid t$,
$\gcd(t, u) = 1$, and $(2^e - 1) \nmid u$. Put $M_e(N) := \max(a + b)$ over
connected double blocks with first fall $e$ and $2^a t \le 2^N$, and
$M(N) := \max_{e \ge 1} M_e(N)$. For every $N \ge 2$, taking the largest odd
$a \le N$ and $t = 1$ yields $e = b = 1$ and $M_1(N) \ge N$.

- **(a) Exact $e = 2$ lossless reduction theorem.** For every $N \ge 2$,
  $M_2(N) \le M_1(N)$. Every connected double block
  $\operatorname{Run}(a, 2) \to \operatorname{Run}(b, f)$ with
  $2^a t \le 2^N$ either has $a \ge 2$ — in which case $3 \mid u$ automatically
  and $(a - 1, 1, b + 1, t, u/3)$ is a valid first-fall-$1$ double block with
  identical score $a + b$ and $1$-bit smaller ceiling
  $2^{a - 1} t \le 2^{N - 1}$ (verified on `532` exact pairs) — or has $a = 1$,
  in which case $a + b \le N - 2 < N \le M_1(N)$. Every strict obstruction
  $M(N) > M_1(N)$ therefore requires $e \ge 3$.
- **(b) Primitive coprime $e \ge 3$ obstructions and exact unrestricted all-$e$ maxima.**
  - **(b1) Exact $N = 87$ witness and $[2, 94]$ census.** At $N = 87$,
    $\operatorname{Run}(61, 4) \to \operatorname{Run}(34, 2)$
    ($t = 46399339$, $u = 21466858634969815377037653$) is primitive, coprime,
    and non-gap-divisible with score `95` against exact $M_1(87) = 91$ (sharp
    witness $a = 42, e = 1, b = 49, t = 28450176007399$), so
    $M(87) - M_1(87) = 4$. Exhaustively on $2 \le N \le 94$, exactly `30` of
    the `93` cutoffs satisfy $M(N) > M_1(N)$; all `30` are achieved by
    primitive, coprime, non-gap-divisible $e \ge 3$ witnesses, with maximum gap
    `5` at $N = 12$ (`18` vs `13`) and $N = 48$ (`56` vs `51`).
  - **(b2) Exact all-$e$ maxima at $N = 2795, 5055, 7567$ and $[2, 4096]$ census.**
    Certified over *every* first fall $e \ge 1$ without cap on $e$:
    $M(2795) = 2814$ (`(1463, 5, 1351)`) vs $M_1(2795) = 2803$ (exact gap `11`);
    $M(5055) = 5077$ (`(3402, 5, 1675)`) vs $M_1(5055) = 5065$ (exact gap `12`);
    and $M(7567) = 7591$ (`(538, 3, 7053)`) vs $M_1(7567) = 7579$ (exact gap
    `12`, attained at $e = 3$). At $N = 27693$, `(13359, 4, 14358)` achieves
    `27717` against exact $M_1(27693) = 27711$ (gap $\ge 6$). All four
    witnesses satisfy $3 \nmid t$, $\gcd(t, u) = 1$, and $(2^e - 1) \nmid u$.
    Exhaustively over $e \in \{1, 3, 4, 5\}$ on $2 \le N \le 4096$, at least
    `855` of the `4095` cutoffs satisfy $M(N) > M_1(N)$.
- **(c) Natural density-one $e = 1$ excess law and fixed $t = 5$ competitor.**
  - **(c1)** Fix $d \ge 1$ and put $w := d + 1$. For any $s \ge 1$ indices
    $3 \le j_1 < \dots < j_s$ with $j_{i + 1} \ge j_i + w$, over one period
    $2^{j_s + w - 2}$ translated strictly past $j_s$, the indicators
    $I_i(N) := \mathbf{1}\{[-3^{j_i - N}]_{2^{j_i + w}} \le 2^{j_i}\}$ are
    exact independent $\mathrm{Bernoulli}(2^{-w})$ variables. Hence
    $\{N \ge 2 : M_1(N) \ge N + d\}$ has natural density $1$ for every fixed
    $d \ge 1$, and quantitatively so does
    $\{N : M_1(N) \ge N + d(\lfloor \log_2 N \rfloor)\}$ with
    $d(L) := \lfloor \log_2 L - (1 + \xi)\log_2\log_2 L \rfloor$ for any fixed
    $\xi > 0$.
  - **(c2)** For every $k \ge 3$, the unique odd $a_k \in (0, 2^{k - 2})$ with
    $5 \cdot 3^{a_k} + 1 \equiv 0 \pmod{2^k}$ satisfies $a_k \to \infty$, and
    taking $N_k := a_k + 3$ gives $M_1(N) - N > \log_2(N - 3) - 2$ for
    infinitely many $N$.
- **(d) Infinite primitive $t = 1, e \ge 3$ Hensel family and $e = 1$ exclusion strip.**
  - **(d1)** For $e = 1$ and $b \ge 2$, $t = 1$ never solves
    $3^a t + 1 \equiv 0 \pmod{2^{1 + b}}$. For every $e \ge 3$ and $b \ge 1$,
    the unique even $a \in (0, 2^{e + b - 2})$ with
    $3^a + (2^e - 1) \equiv 0 \pmod{2^{e + b}}$ gives a primitive, coprime,
    non-gap-divisible $t = 1$ witness with actual rise $b_{\mathrm{act}} \ge b$
    and $(2^e - 1) \nmid u$ unconditionally, giving $M_e(N) - N \ge b$ at
    $N = a$ (and $M_e(N) - N > \log_2 N - e + 2$ infinitely often).
  - **(d2)** Whenever $e \ge 3$, $c := 2^e - 1$, $b \ge 1$, and
    $3^N \equiv -c \pmod{2^{e + b}}$, every $e = 1$ double block with
    $2^a t \le 2^N$ and $a + b' \ge N + b$ ($j := N - a \in [0, N - 1]$) obeys
    $\max(3^j, c 2^j) \ge 2^{\min(e + b, j + b + 1)}$ and
    $3^{N - j} + 2^{-j} \ge 2^{b + 1}$. Whenever $b \ge e$, every such
    competitor lies strictly in the middle strip $a > b/\theta$ and
    $N - a > b/\theta$.

The complete proof is on [the proof page](_proof.md).

## What it says

This claim pins down both sides of arbitrary-cofactor two-run competition
between first-fall-$1$ double blocks and higher first falls $e \ge 2$:

1. **Exact sharp threshold at $e = 3$ and unrestricted separation up to `12`.**
   Clause `(a)` rules out $e = 2$ completely by an algebraic division-by-$3$
   identity that strictly tightens the starting ceiling by one bit at zero score
   loss. Clause `(b)` demonstrates that primitive, coprime, non-gap-divisible
   $e \ge 3$ witnesses nonetheless defeat $M_1(N)$ across a dense finite set of
   cutoffs (`30/93` in $[2, 94]$, $\ge 855/4095$ in $[2, 4096]$) and achieve
   exact all-$e$ separation `11` at $N = 2795$ and `12` at $N = 5055$ and
   $N = 7567$ (already at $e = 3$), certified over arbitrarily large $e$ via the
   exact $e > j$ unique-cofactor collapse $t = [3^{-a}]_{2^{j + 1}}$.
2. **Why $e = 1$ cannot stay boundedly close to $N$ on a positive proportion.**
   Clause `(c1)` exploits the exact $2$-adic structure of
   $\langle 3 \rangle \bmod 2^k$ to establish exact independence of $w$-disjoint
   cofactor windows, forcing $M_1(N) - N \to \infty$ on a natural-density-$1$
   set (even at scale $(1 - o(1))\log_2\log_2 N$). Clause `(c2)` shows further
   that even a single fixed cofactor $t = 5$ reaches logarithmic excess
   $\log_2(N - 3) - 2$ infinitely often, matching the logarithmic scale of the
   $t = 1, e \ge 3$ Hensel family `(d1)`.
3. **Deterministic endpoint exclusion for competing $e = 1$ witnesses.**
   Along the $e \ge 3$ Hensel sequence with $b \ge e$, Clause `(d2)` clears
   both boundary strips $a \le b/\theta$ and $N - a \le b/\theta$ of any $e = 1$
   competitor, isolating the unexcluded middle range
   $b/\theta < a < N - b/\theta$ (where live competitors such as
   $(e = 3, b = 5, N = 46, j = 35)$ do occur).

## What it does not give

- **No proof of infinitely many strict separations or unbounded gaps.** While
  `(b)` exhibits exact gaps up to `12` and `(d1)` gives an infinite primitive
  $t = 1, e \ge 3$ family with $M_e(N) - N > \log_2 N - e + 2$, proving
  $M(N) > M_1(N)$ for infinitely many $N$ (or $\limsup(M(N) - M_1(N)) = \infty$,
  or positive lower asymptotic density of failures) remains open: it requires
  controlling $e = 1$ competitors in the middle range of `(d2)`.
- **No exclusion of nontrivial Collatz cycles.** This card analyzes local
  two-run rise-fall maximization under a starting bit-length ceiling $2^N$ and
  leaves [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] open.

## What was on file and what is new

- **On file:** Earlier corpus work on two-run rise-row ceilings (such as
  [[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510]]) established
  explicit finite two-run rise ceilings at fixed heights, without resolving
  whether arbitrary-cofactor two-run maxima reduce losslessly to first fall
  $e = 1$ or how $M_1(N) - N$ behaves asymptotically.
- **New here:** the exact $e = 2$ lossless reduction theorem (`(a)`); primitive
  coprime non-gap-divisible $e \ge 3$ counterexamples with exhaustive `[2, 94]`
  and `[2, 4096]` censuses and all-$e$-certified maxima at $N = 2795, 5055, 7567$
  (`(b)`); the exact $w$-disjoint Bernoulli law, density-$1$ $e = 1$ excess, and
  fixed $t = 5$ logarithmic i.o. bound (`(c)`); and the infinite primitive
  $t = 1, e \ge 3$ Hensel family paired with the exact $e = 1$ endpoint
  exclusion strip (`(d)`).

**The search behind "new".** Checked `wiki/lemmas.md` and `wiki/theory/g0_cycles/`
for `M_1(N)`, `first-fall-one`, `lossless reduction`, and `Run 61 4`; no
existing claim card treats arbitrary-cofactor first-fall competition or the
density-$1$ excess law for $M_1(N)$.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review record is
filed under the verification contract, and no Lean declaration covers this
claim.

**Dependency roles.** None; the proof on [the proof page](_proof.md) is
completely self-contained in elementary $2$-adic modular arithmetic and exact
integer computation (`depends_on: []`).

## How to verify

Read [the proof page](_proof.md), then run the executable suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13763_arbitrary_cofactor_competition_density_one_and_e2_lossless/evidence/main.py
```

Default (full) mode runs in about 45 seconds using pure Python integers and
certifies every witness, reduction, census (`[2, 94]` and `[2, 4096]`), exact
all-$e$ maximum (`N = 2795, 5055, 7567`), joint Bernoulli law, negative control,
Hensel family, and exclusion check. Pass `--quick` for a fast check (under two
seconds) covering `N = 87`, all `532` $e = 2$ pairs, `[2, 94]`, joint laws,
fixed $t = 5$, the Hensel family, all `9,665` exclusions, and all four large
primitive witnesses with exact $M_1(2795)$ (omitting exact $M_1$ at `5055`,
`7567`, `27693`, the `[2, 4096]` census, and the three large all-$e$
exhaustions).

## Roadmap

- [ ] File an independent fresh-context review under `docs/verification.md` to
  promote to tier 1.
- [ ] Resolve whether $M(N) > M_1(N)$ holds for infinitely many $N$ (or with
  unbounded gap $M(N) - M_1(N)$) by bounding middle-range $e = 1$ competitors in
  Clause `(d2)`.
