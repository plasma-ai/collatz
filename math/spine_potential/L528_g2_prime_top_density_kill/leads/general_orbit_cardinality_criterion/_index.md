---
name: spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion
desc: |
  Lead (Tier 0, author-recorded): the orbit-cardinality counting
  mechanism replacing the -1 involution; a THEOREM lands: no
  canonical all-odd tail is eventually periodic with any
  supercritical depth pattern of period <= 14 (2508
  patterns: 2163 by criterion, 345 by exact decision, zero
  survivors). The r-tail is finite since theta = Delta/S lies in
  [1/log2 3, 2/3]; all-pattern PP-COS-ESC reduces to one
  multiplicative-order lower bound at the reduced conductors M_pi.
tags: []
sources: []
status: open
created: 2026-07-31T02:20:00Z
updated: 2026-07-31T02:20:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/general_orbit_cardinality_criterion/evidence/_index|evidence/]]: Two stdlib exact-integer gates: main.py (the census leg — closed
forms, the reduced-denominator law and ⟨3⟩-coset clause, the
criterion and integer tail through period 8, exact decisions inside
the word fuse, three teeth; ~20 s) and extension_main.py (the
extension leg — the float-free tail threshold, the period-11
residual identified from scratch, bounded MITM decisions with zero
survivors, four teeth, a 600-state bridge agreement; ~2 s); exit 0
= green.

***

**Tier 0 (author-recorded); ladder rungs per clause below.** This lead
consumes §1–§2 of the sibling
[[spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill/_index|shift_coordinate_constant2_kill]]
lead — the shift coordinate `u_N = -A_N/P_{N+1}`, the renewal law (U3)
and the reverse construction (C1) — and that lead's §5 corrected
periodic-pattern bridge, all at their tier-0 candidate rungs; the
theorem's rung is capped by that ground. The one outside input is
classical: `ord_{3^v}(2) = 2·3^{v-1}`. It is the filed successor of
the sibling's §5 periodic-pattern bridge (the first-pattern result
files below as a corollary), and its residual is stated on L568's
ladder as the
[[g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import/_index|periodic_conductor_order_import]]
lead. The exhaustive decision sweeps behind the period ≤ 14
accounting exceed this directory's bounded gates: the filed legs
re-run the closed forms, the criterion with its integer tail, the
residual identification, and bounded exact decisions; the
full-decision reproduction is specified exactly by the per-(π, r)
decision procedure below, which any auditor can re-implement and run
to the stated totals.

Standing hypotheses: the filed gap-one depth-{1,2} corner grammar and
the sibling lead's conventions. For a depth period
`π = (d_0, …, d_{L-1}) ∈ {1,2}^L`:

    Δ = Σ d_i,   S = L + Δ,   B = 2^S,   e_i = 1 + d_i,
    s_i = Σ_{j<i} e_j,   F = 3^Δ - 2^S,
    C_0 = 0,   C_{i+1} = 3^{d_i} C_i + 2^{s_{i+1}},   C_π := C_L,
    G = gcd(C_π, |F|),   M_π = |F| / G,
    Q_π = { (1/2) Σ_i 2^{s_i} r_i : r_i even, 0 ≤ r_i < 2^{e_i} }.

`π` is **supercritical** when `3^Δ > 2^S` — equivalently when its
depth-two density `p = K/L` (`K = #{i : d_i = 2}`) exceeds the critical
density `p* = (2-λ)/(λ-1)` of the
[[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
lead. By the corrected bridge, a reachable plus-lane state
`u = -A/3^M` (`A = 3^{d_prev} b + 1`, `b` odd) sustains a `π`-periodic
all-odd tail exactly when every base-`B` digit of the stream rational
`x = (u - C_π/(F·3^M))/2` lies in `Q_π`; **PP-COS-ESC** for `π` is the
statement that no reachable state does.

## 1. THEOREM: no all-odd tail is eventually periodic with period ≤ 14 (candidate proof awaiting adversarial audit)

**Statement.** On the gap-one depth-{1,2} corner grammar, no canonical
all-odd tail is eventually periodic with any **supercritical depth
pattern of period ≤ 14**.

Accounting (period = length for primitive patterns: a tail periodic
with a non-primitive pattern is periodic with its primitive root, and
supercriticality is invariant under repetition since `Δ` and `S` both
scale):

- **period 1** — `(2)`, the unique `M_π = 1` degenerate: this is the
  sibling lead's §3 theorem (`-1 ∈ ⟨8⟩ mod 3^v`); cited, not re-proved.
- **periods 2–9** — 120 primitive supercritical patterns: 69 by the
  criterion (§6 + §7), 51 by the exact decision (§8); all 444
  (pattern, r) pairs re-decided by a second implementation with
  identical verdicts.
- **period 10** — 50 patterns: all by the criterion.
- **period 11** — 231 patterns: 66 by the criterion; the other 165
  (the full `K = 8` layer, one conductor class
  `M_π = 88519643 = 193·458651`, index 600) decided exactly at every
  failing `r = 0..15` — all rotations run, no rotation-invariance
  lean. Zero surviving orbits.
- **period 12** — 288 patterns: 228 by the criterion; 60 residual (the
  `K = 10` layer; two conductor classes:
  `M_π = 14201190425 = 3^22 - 2^34` with `gcd(C_π, F) = 1` at 48
  rotations, failing `r = 3..14`, and `M_π = 2840238085 = F/5` — a
  cancellation class, `gcd = 5` — at 12 rotations, failing
  `r = 3..15`; `r ≤ 2` passes the criterion at this length, unlike
  period 11). All rotations decided exactly at `r ≤ 12`; class
  representatives decided at the remaining `r`; the non-representative
  rotations at those top `r` lean on §9 (rotation invariance). Zero
  surviving orbits.
- **period 13** — 377 patterns: 364 by the criterion; 13 residual (the
  `K = 12` layer, one cyclic class,
  `M_π = 572410702499 = 3^25 - 2^38`, `gcd = 1`, failing `r = 3..15`).
  All rotations decided exactly at `r ≤ 10`; the class representative
  decided at `r = 11..15` (§9 lean for the other rotations there).
  Zero surviving orbits.
- **period 14** — 1442 patterns: 1386 by the criterion; 56 residual —
  and both residual classes are cancellation classes
  (`F = 3^24 - 2^38 = 7551629537`; `gcd(C_π, F) = 131` at
  `M_π = 57646027`, 14 rotations, and `gcd = 23` at
  `M_π = 328331719`, 42 rotations; every `gcd = 1` pattern at this
  length is criterion-killed). Failing `r ∈ {0,1,2}` only; all 168
  (pattern, r) pairs decided per rotation — no §9 lean. Zero surviving
  orbits (718 candidate states total; the counting is this thin
  because the failing `r` are small).

Totals for periods 2–14: **2508 primitive supercritical patterns —
2163 by criterion + exact integer tail, 345 by exact decision. Zero
survivors anywhere**; the three decision sweeps walked
75,324,752,493 + 251,758,386,036 + 718 = **327,083,139,247 candidate
states** (max walk depth 5), every one dead.

**Where §9 (rotation invariance) is leaned on, precisely:** period-12
non-representative rotations at `r ∈ {13, 14}` (the `gcd = 1` classes)
and `r ∈ {13, 14, 15}` (the `gcd = 5` class); period-13
non-representative rotations at `r ∈ [11, 15]`. Everything else — in
particular all of period ≤ 11 — is decided per rotation. §9's proof is
one line; the lean is recorded for the auditor, not because the step
is doubted.

## 2. The mechanism: counting replaces the involution

Every prior kill in this family — the sibling lead's §3 constant-2
theorem and its `(2,2,2,1)` probe — ran on `-1 ∈ ⟨B⟩ mod q`: an
involution pairing `n` with `q - n` and forcing one of each pair into
the excluded upper half. That involution **provably fails at the very
next pattern**: `(1,2,2,2,2)` has `M_π = 3299` prime and
`ord_{3299}(2^{14}) = 1649` odd, so `⟨2^{14}⟩` has odd order and
cannot contain `-1`. The replacement is cardinality: the digit window
`Q_π` is a fixed `2^{-L}`-density set (`2^Δ` of the `B = 2^S` digit
values), the sustained states form a full `⟨B⟩`-coset of `(Z/q)^*`,
and the coset is too big to fit inside the window's pull-back. Nothing
about the *shape* of the window is used — only `|Q_π| = 2^Δ` and
`max Q_π < B/2` — which is what lets the mechanism run uniformly over
patterns, and it retains the prefix parameter `3^r` that killed the
traveling-phase predecessor: the denominator family `M_π·3^r` is
closed and the criterion is proved for every `r` at once.

## 3. Window closed forms (candidate proof)

`|Q_π| = 2^Δ` (the blocks occupy disjoint bit ranges) and

    max Q_π = 2^{S-1} - (1 + Σ_{i<L} 2^{s_i}) / 2  <  B/2

for **every** pattern. The strict inequality is what makes the digit
recursion contract; it is not an accident of one pattern.

## 4. (T1) The reduced-denominator law, with the ⟨3⟩-coset clause (candidate proof)

For every reachable plus-lane state `u = -A/3^M`
(`A = 3^{d_prev} b + 1`, `b` odd) starting a `π`-periodic sustaining
tail, write `x = (u - C_π/(F·3^M))/2 = -(A·F + C_π)/(2·F·3^M)` and
`2n' = A·F + C_π` (integral: `A` and `C_π` are even, `F` odd). The
reduced odd denominator of `x` is exactly

    q = M_π · 3^r,      r = M - min(M, v_3(n')) ∈ [0, M],

and the reduced numerator satisfies

    n ≡ (C_π / (2G)) · 3^{-v}   (mod M_π),      v = M - r,

so `n` lies in the **single ⟨3⟩-coset `(C_π/(2G))⟨3⟩` of
`(Z/M_π)^*`**.

*Proof.* `2n' = A·F + C_π ≡ C_π (mod F)` and `F` is odd, so
`gcd(n', F) = gcd(C_π, F) = G`; `F ≡ ∓1 (mod 3)`, so `gcd(F, 3) = 1`
and `gcd(n', F·3^M) = G·3^v`, whence `q = (|F|/G)·3^{M-v}`. For the
coset: `G | C_π`, `G` odd, `C_π` even, so `G | C_π/2` and
`n'/G ≡ (C_π/2)/G (mod M_π)`; `gcd(C_π/G, F/G) = 1` because a gcd is
prime-wise complete, so that residue is a unit; finally
`n = (n'/G)/3^v`. ∎

Since `B = 2^S ≡ 3^Δ (mod F)`, `⟨B⟩ ⊆ ⟨3⟩ (mod M_π)`: the coset
clause is orbit-invariant, so it restricts which orbits are
*reachable* without changing any orbit's size. It is not consumed by
the criterion below; it is recorded as available sharpening, priced in
§12.

## 5. (T2) The k-look-ahead counting lemma (candidate proof)

Let `V_k(q) = { n ∈ (0, q) : the first k base-B digits of -n/q lie in
Q_π }`. Then

    |V_k(q)|  ≤  |Q_π|^k · ceil(q / B^k)  =  2^{k·Δ} · ceil(q / B^k).

*Proof.* `-n/q = a_0 + a_1·B + … + a_{k-1}·B^{k-1} + B^k·(-n_k/q)`
gives `n ≡ -q·(a_0 + … + a_{k-1}·B^{k-1}) (mod B^k)`: each allowed
*word* pins one residue class mod `B^k`, and a class meets `(0, q)` at
most `ceil(q/B^k)` times. ∎

At `k = 1` this is the one-digit count of the corollary in §11. Taking
`k = ceil(log_2 q / S)` makes `ceil(q/B^k) = 1` and gives
`|V_k| ≤ 2^Δ · q^{Δ/S}` — a power saving over the `k = 1` bound
`q·2^{-L}`.

## 6. (T3) The criterion (candidate proof)

> If for every `r ≥ 0` there is a `k ≥ 1` with
>
>     (STAR)   2^{k·Δ} · ceil(M_π·3^r / B^k)  <  ord_{M_π·3^r}(B),
>
> then no canonical all-odd tail is eventually periodic with pattern
> `π`.

*Proof.* By §3 the digit recursion `n_{k+1} = (n_k + a_k·q)/B`
satisfies `n_{k+1} < n_k/B + q/2`, so the state absorbs into `(0, q)`,
where it becomes `n ↦ [B^{-1}n]_q` — a coset of `⟨B⟩` of size exactly
`ord_q(B)`. Every state of an all-allowed orbit lies in `V_k(q)` for
every `k`; §5 makes that impossible. ∎

## 7. (T4) The r-tail is free — PP-COS-ESC per pattern is a finite check (candidate proof)

Put `ω = ord_{M_π}(B)`, `a = v_3(ω)`, `σ = v_3(S)`, `θ = Δ/S`. Define
`r_0(π)` as the least `r ≥ 1 + σ + a` with

    2^{Δ·S} · (M_π · 3^r)^Δ  <  (ω · 3^{r-1-σ-a})^S .

Then (STAR) holds at every `r ≥ r_0(π)`, so PP-COS-ESC for `π` reduces
to the **finitely many** `r < r_0(π)` — exact integers throughout, no
real arithmetic anywhere in the chain.

*Proof.* For `r ≥ 1 + σ + a`, `ord_{3^r}(2) = 2·3^{r-1}` (classical)
gives `ord_{3^r}(B) = (2/gcd(S,2))·3^{r-1-σ}`, whose 3-adic valuation
is `r-1-σ ≥ a`; so `ord_q(B) = lcm(ω, ord_{3^r}(B)) ≥ ω·3^{r-1-σ-a}`.
Choosing `k = ceil(log_2 q / S)` in §5 bounds the left side of (STAR)
by `2^Δ·q^θ = 2^Δ·M_π^θ·3^{r·θ}`; the displayed inequality is that
comparison raised to the `S`-th power (`θ` cleared). Its truth is
monotone upward in `r`: one `r`-step multiplies the left side by
`3^Δ` and the right side by `3^S`, and `Δ < S`. ∎

**Why `θ < 1` holds with room.** With `p = K/L`, `Δ = L + K` and
`S = 2L + K`, so `θ = (1+p)/(2+p)`; supercriticality is `p > p*`, and
`(1+p*)/(2+p*) = 1/λ` because `1+p* = 1/(λ-1)` and
`2+p* = λ/(λ-1)`. Hence

    θ ∈ [ 1/log_2 3 , 2/3 ]  ≈  [0.63093, 0.66667]

for every supercritical pattern, with the lower endpoint attained
exactly at the critical density `p = p*`. The pinch constant of the
[[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
program and the conductor-tail exponent here are the same number —
the same balance identity seen from the 2-adic side.

Values at the residual classes: `r_0 = 38` (the period-11 class),
`41` and `43` (the two period-12 classes), `46` (the period-13 class).
Every `r < r_0` was then tested by exact (STAR) — the failing sets in
§1 are complete, not scan-truncated.

## 8. (T5) Exact decision at a fixed (π, r) (candidate proof)

Two interchangeable forms, cross-validated against each other.

*Iterated removal.* Let `W` be the maximal subset of `V_k(q)` invariant
under `n ↦ [B^{-1}n]_q`. `W` is a union of full orbits and every
member has *all* digits allowed, so `W = {}` iff PP-COS-ESC holds at
`(π, r)`. With `k` minimal such that `B^k ≥ q`, the cost is
`O(q^θ)` — subexponential in the conductor. Together with §7,
**PP-COS-ESC is decidable for any single pattern.**

*Meet-in-the-middle walk (the form run at scale).* Enumerate
`V_2 = { n ∈ (0, q) : first two base-B digits allowed }` completely by
a meet-in-the-middle over digit pairs — each `(a_0, a_1) ∈ Q_π^2` pins
one residue mod `B^2`, and `q < B^2` throughout the range needed —
then walk every member forward with the exact digit recurrence until a
disallowed digit. Every state of a fully-allowed orbit lies in `V_2`;
all dying decides the pair. Self-checks carried by the sweeps: exact
division at every step; every hit's walk re-survives its own two MITM
digits (walk depth ≥ 2, checked on all 327,083,139,247 walked states);
split-run part-counts sum to unsplit counts; heavy-job hit counts
match the density heuristic `q·2^{2Δ}/B^2` to four digits.
Cross-validation: hit counts equal a direct two-digit enumeration at
small conductors, and the iterated-removal implementation's 444
decided pairs plus its instrumented unit counts (106/201/620 at
`(1,2,2,2,2)`, `r = 0, 1, 2`) are reproduced exactly.

## 9. (T6) Rotation invariance (candidate proof)

If PP-COS-ESC holds for one rotation of a cyclic class it holds for
the class.

*Proof.* A tail eventually periodic with cyclic class `C`, read from
anchor `N_1 + j`, exhibits the `j`-th rotation as its pattern, and its
start is again a reachable plus-lane state. So a tail refuting any
rotation refutes them all; contrapositive gives the claim. ∎

## 10. Census facts worth the page (tier 0)

1. **The criterion's residual is always a near-critical layer, but not
   always the nearest layer.** Period 11: residual = `K = 8` (the
   minimal supercritical layer). Period 12: the minimal layer `K = 9`
   is criterion-killed; the residual is `K = 10`. Period 13: residual
   = `K = 12`, not the minimal `K = 10` or `K = 11`. The residual
   layers are exactly those whose conductor `3^Δ - 2^S` has an
   exceptionally small multiplicative order of `2^S` relative to its
   size — the order, not the criticality margin alone, decides.
2. **Cancellation reaches the residual.** The period-12 class with
   `gcd(C_π, F) = 5` is the first *residual* cancellation class (the
   earlier cancellation witnesses are criterion-killed). The reduced
   conductor `F/5` genuinely changes the failing-`r` set (`3..15` vs
   `3..14`) — the reduction matters to the arithmetic, exactly as the
   corrected bridge predicts.
3. **The failing-r onset moves.** Period 11 fails from `r = 0`;
   periods 12/13 fail only from `r = 3` (`r ≤ 2` criterion-killed).
   The prefix factor `3^r` initially *helps* the order side at these
   lengths (the 3-part of `ord_q(B)` does not grow until `r` clears
   the `1 + σ + a` threshold), then hurts; the residual window is
   where the count side's `3^{r·θ}` growth outruns the still-flat
   order side.

## 11. Corollary: the first pattern (1,2,2,2,2) (candidate proof awaiting adversarial audit)

The first pattern where the `-1` involution fails is one row of the
census, worked here as the criterion's minimal instance. No canonical
all-odd tail is eventually periodic with depth pattern `(1,2,2,2,2)`.
Every reduced digit-stream denominator is `q = 3299·3^r` (§4;
`gcd(C_π, F) = 1` here, `C_π = 105124`, `F = 3299` prime), and

    ord_q(2^{14}) = 1649 (r = 0),     1649·3^{r-1} (r ≥ 1).

At most `512·ceil(q/2^{14})` states can have an allowed next digit
(§5 at `k = 1`; `Q_π` is exactly the 14-bit digits with bits
1, 4, 7, 10, 13 forced zero, LSB indexed by 0, the other nine bits
free). This is strictly below the orbit size for every `r` (`r = 0`:
`512 < 1649`; `r ≥ 1`: reduces to `16384 < 42871·3^{r-1}`), so a full
orbit must escape the window. Direct enumeration confirms and shows
the bound slack: 106/201/620 allowed unit states at `r = 0, 1, 2`,
zero fully-allowed orbits.

## 12. The period-15 landscape, and the residual import

**Through period 14** the criterion fails (exact decision needed) at
exactly the reduced-conductor classes 46075 (period 6), 7153
(period 7), 84095 and 588665 (period 8), 88519643 (period 11),
14201190425 and 2840238085 (period 12), 572410702499 (period 13),
57646027 and 328331719 (period 14; both cancellation reductions,
`gcd` 131 and 23) — always with large subgroup index, and every one
decided.

**At period 15 the criterion collapses** (census only; decisions not
run): 1830 of 1935 patterns residual, in four conductor classes,
including the *entire* minimal supercritical layer `K = 11` (1365
rotations, `M = 3^26 - 2^41 = 342842572777`, index 1248, failing
`r = 3..21`) and the `K = 12` conductor
`3^27 - 2^42 = 3227550973883` at index 190,080, failing `r = 0..20`
(plus its `gcd = 61` cancellation reduction `M = 52910671703`, failing
`r ≤ 3`, and the `K = 14` conductor
`3^29 - 2^44 = 51038191320467`, index 2112, failing `r = 3..17`). The
`K = 12` collapse is **structural, not accidental**:
`gcd(Δ, S) = 3`, so the conductor factors algebraically —

    3^27 - 2^42 = (3^9 - 2^14)(3^18 + 3^9·2^14 + 2^28) = 3299 · (…)

— and algebraic factors force small orders. Any all-pattern import
must therefore either handle the `gcd(Δ, S) > 1` sub-family separately
(per-algebraic-factor orders) or be posed at the factor level; as
stated, it will systematically fail there. From period 15 on the
arithmetic import is genuinely *necessary*, not merely convenient: the
per-pattern finite check (§7) still stands, but the exact-decision
cost at these conductors (candidate sets up to `~3·10^12` per
(pattern, r), 1365 rotations in one layer) is beyond any single sweep.

**The successor.** All-pattern PP-COS-ESC follows from one importable
arithmetic statement — a multiplicative-order lower bound at the
reduced composite conductors, dominant case
`ord_{M_π}(2^S) > 2^Δ·M_π^{Δ/S}` with `Δ/S ≤ 2/3` — posed in the
coset-minimum program's own vocabulary as the
[[g2_divergence/L568_coset_minimum_reduction/leads/periodic_conductor_order_import/_index|periodic_conductor_order_import]]
lead on L568's ladder, where its two sharpenings (the ⟨3⟩-coset
clause, priced; the algebraic-factor sub-family, named) are recorded.
The hard cases sit on the critical density: the residual layers are
the near-critical ones, the same place the band/entropy instrument
bottoms out at `c = c_*`.

## Fences and scoping

- *Pointwise only:* exact algebra — congruences, one 2-adic geometric
  series, eventual periodicity of rational 2-adic digits, and
  multiplicative orders. No equidistribution, Weyl, density, or
  averaging device; no anchored-engine import.
- *Sign-site:* the `+1` fixes the renewal constant `-3^{-D}` of the
  sibling lead's (U3), hence `C_π`, hence the traveling point, the
  window offset, and the parity read (U2) that defines "all-odd".
  Note precisely: the ⟨3⟩-coset clause of §4 is determined by `C_π`
  alone (`2n' ≡ C_π mod F` independently of `A`) and is **not by
  itself** a plus-lane discriminator — the lane specificity enters
  upstream, at the renewal.
- *Twin:* the twin's deposit gives a different renewal
  (`u^- ≡ -u - 2/P_{N+1}` on the sibling's page), hence a different
  `C_π`, window offset and coset, and can change `gcd(C_π, F)`.
  Nothing transports; no twin claim is made.
- *Ghost L34:* no integral `A`, so §4's first congruence has no
  content — the ghost exits before the theorem starts.
- *Creature:* the theorem is a plus-lane statement through the
  bridge's reachable-state premise; the decision engine's kill of
  *every* `n ∈ (0, q)` is stronger than needed and keeps the
  reachable clause intact — the creature duty is carried by the
  statement's bridge premise, not by the count.
- *Aperiodic bulk (L260/L261):* this is a periodic-core boundary
  theorem. Reaching 2508 patterns instead of one does not touch the
  adaptive aperiodic bulk, and no fixed-profile exclusion is used.
- *What it does NOT give:* not all-pattern PP-COS-ESC, not (H), not
  L528 — **no progress is claimed on the top-density kill itself**.

## Dependencies

The theorem consumes the sibling lead's §1–§2 (the shift coordinate
and the reverse construction) and its §5 corrected periodic bridge,
both tier-0 candidate rungs on a tracked page — the theorem's rung is
capped by that ground, whatever its reach. The classical input
`ord_{3^v}(2) = 2·3^{v-1}` is cited as classical.

## Evidence

`evidence/main.py` (standard library, exact integers, ~20 s, exit 0 =
green): the §3 closed forms and the `θ` interval on every pattern
scanned; the §4 denominator law and coset clause against honest
`Fraction` reduction on reachable plus-lane states; the §6/§7 census
through period 8; the §8 exact decision on every residual pair inside
its word fuse (pairs beyond the fuse are the campaign scratch
records'); and three teeth — freeing two separator bits must break
the criterion at `(1,2,2,2,2)` while freeing one must not, the
traveling identity must fail at the wrong exponent pair, and honest
forward iteration must agree with the digit prediction on 400
reachable states.

`evidence/extension_main.py` (standard library, exact integers, ~2 s,
exit 0 = green): the float-free `r_0` and its monotonicity engine at
the residual classes; the period-11 residual identification from
scratch (layer, conductor, factorization, `ω`, index, complete
failing set, integer tail from `r_0 = 38`); the MITM decision re-run
on bounded rows with zero survivors; teeth (MITM count = direct
enumeration; high-table truncation strictly drops the count; one
freed separator bit keeps `2^10 < 1649`, two break `2^11 > 1649`);
and a 600-state honest-forward-map bridge agreement at the period-11
class. The full sweeps — 3084 (pattern, r) pairs for periods ≤ 11,
all 901 period-12/13 pairs, and all 168 period-14 pairs, every one
killed with zero survivors — are the campaign scratch records'.

## Verification debt

Fresh-context audit owed on: §4's coset clause; §5's word-to-class
bijection; §7's `lcm` lower bound and the `r_0` arithmetic; §8's
claim that the maximal invariant subset decides the question and the
MITM completeness argument (each allowed word pins one residue mod
`B^2`; `q < B^2` throughout); the census's primitivity and
supercriticality filters; the §9 leans exactly as listed in §1; and
the split-run bookkeeping of the sweeps.
