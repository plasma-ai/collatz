---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion
desc: |
  Lead: the orbit-cardinality counting mechanism replacing the -1
  involution. Conditional on the sibling shift-coordinate lead's
  periodic-pattern bridge, no canonical all-odd tail is eventually
  periodic with a supercritical depth pattern of least period exactly
  15 (committed gate). Periods 2-14 and 16-32 are author-recorded
  computation reports with zero survivors. All-pattern PP-COS-ESC
  reduces to a multiplicative-order lower bound at the reduced
  conductors M_pi.
tags: []
sources: []
research_state: ready
review_status: reviewed
last_reviewed: 2026-10-02
created: 2026-07-31T02:20:00Z
updated: 2026-10-02T21:07:05Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/evidence/_index|evidence/]]: Three stdlib gates: main.py (census through period 8: closed forms,
denominator law, coset clause, criterion, tail, word-fuse decisions,
three teeth), extension_main.py (integer tail threshold, period-11
residual, bounded MITM, four teeth, bridge) and t7_main.py
((T7) census at periods 15–16, Lemma P1, the full period-15 row);
exit 0 = green when run without `-O`; every check is a bare `assert`
and `extension_main.py` exits 0 unconditionally, so a `python -O` run
certifies nothing.

***

This lead consumes §1–§2 of the sibling
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/_index|shift_coordinate_constant2_kill]]
lead — the shift coordinate `u_N = -A_N/P_{N+1}`, the renewal law (U3)
and the reverse construction (C1) — and that lead's §5 corrected
periodic-pattern bridge, as explicit premises taken at that lead's own
standing; the theorem is conditional on that ground. The one outside
input is classical: `ord_{3^v}(2) = 2·3^{v-1}`. It is the filed successor of
the sibling's §5 periodic-pattern bridge (the first-pattern result
files below as a corollary), and its residual is stated on L568's
ladder as the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|periodic_conductor_order_import]]
lead. The author-recorded decision sweeps behind the boundary
accounting exceed this directory's bounded gates: the filed legs
re-run the closed forms, the criterion with its integer tail, the
residual identification, bounded exact decisions, the (T7) census
at periods 15–16 and the full period-15 row; the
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
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
lead. By the corrected bridge, a reachable plus-lane state
`u = -A/3^M` (`A = 3^{d_prev} b + 1`, `b` odd) sustains a `π`-periodic
all-odd tail exactly when every base-`B` digit of the stream rational
`x = (u - C_π/(F·3^M))/2` lies in `Q_π`; **PP-COS-ESC** for `π` is the
statement that no reachable state does.

## 1. THEOREM ON THE COMMITTED SURFACE: the supercritical least-period-15 boundary

**Statement.** On the gap-one depth-{1,2} corner grammar, no canonical
all-odd tail is eventually periodic with a supercritical depth pattern
of least period exactly 15. The complete period-15 row is reproduced by
evidence/t7_main.py through the T7, criterion, and exact-transversal
branches. The other committed gates establish only their explicitly
bounded lower-period overlap rows; no universal period-1--14 theorem is
inferred from computations absent from those gates. This theorem consumes
the corrected periodic bridge named in Dependencies and is conditional
on it.

The kill has three branches: the (T7) phase cover (§9b — sign-blind,
consuming no coset input), the counting criterion with its integer
tail (§6 + §7), and the exact decision (§8) run on a coset
transversal. Periods ≤ 14 are accounted pattern-by-pattern first;
periods 15–32 follow by the uniform per-class procedure after them
(the period-15 row on the committed gate; 16–32 as author-recorded
computation).

Accounting for periods ≤ 14 (period = length for primitive patterns:
a tail periodic with a non-primitive pattern is periodic with its
primitive root, and supercriticality is invariant under repetition
since `Δ` and `S` both scale):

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
is doubted. The period-15–32 sweep below is per-class throughout, so
§9 is leaned on at every class there. At period 15 the exact branch is
cheap enough to run at every rotation (195 rotations, 3,750 pairs,
62,640 orbits); the committed gate decides per class and leans on §9
there, a lean that running every rotation would remove.

**Decision procedure for periods 15–32 (per cyclic class, per `r`).**
For a class representative `π`, with `Δ, S, B = 2^S, F = 3^Δ - 2^S`,
`C_π`, `G = gcd(C_π, F)`, `M = F/G`, `c = C_π/(2G)`:

1. **(T7) phase cover (§9b)** — if `{f_i mod g_r} = Z/g_r` for every
   `0 ≤ r ≤ 1 + v_3(S)`, the class is dead at every `r`. Stop.
2. **(T4) tail (§7)** — compute `r_0(π)`; every `r ≥ r_0` is dead by
   the criterion.
3. For each `r < r_0`: **(T3) criterion (§6)** — if
   `min_k 2^{kΔ}·⌈M·3^r/B^k⌉ < ord_{M·3^r}(B)`, that pair is dead.
4. Otherwise **exact decision (§8) on a safe superset**: every
   reachable reduced numerator lies in the CRT set
   `X = c⟨3⟩_M × (Z/3^r)^*` (§4), parametrized by
   `(a, b) ∈ Z/A × Z/E` (`A = ord_M(3)`, `E = φ(3^r)`; 2 is a
   primitive root mod `3^r`) with `n ↔ (c·3^a mod M, 2^b mod 3^r)`.
   Multiplication by `B` translates `(a, b)` by `(Δ, S)` because
   `B ≡ 3^Δ (mod M)`. Walk one representative per `⟨(Δ, S)⟩`-orbit
   with `a_j = (-n_j·q^{-1}) mod B`, `n_{j+1} = (n_j + a_j·q)/B`
   until a forced separator bit of `a_j` is nonzero. Escaping is
   orbit-invariant, so one representative per orbit decides the
   orbit; `X` is a superset of the reachable set, so emptiness over
   `X` is stronger than needed.

**Transversal (candidate proof).** With `g = gcd(A, Δ)`, `T = A/g`,
`d = gcd(E, T·S)`, the box `{0 ≤ a < g} × {0 ≤ b < d}` is a complete
transversal of `(Z/A × Z/E)/⟨(Δ, S)⟩`.

*Proof.* Translation by `Δ` moves the first coordinate inside `gZ/A`,
so distinct `a < g` are inequivalent and any `a` can be reduced into
`[0, g)`; returning a first coordinate to itself needs
`j ≡ 0 (mod T)`, whose second-coordinate motion is `TS·Z/E`, of index
`d = gcd(E, TS)`, so distinct `b < d` are inequivalent and any `b`
reduces into `[0, d)`. ∎

Equivalently: the Hermite normal form of
`Λ = ⟨(A, 0), (0, E), (Δ, S)⟩ ⊂ Z²` has pivots `(g, d)`; in
particular `g·d = A·E/ord_q(B)` is a corollary, not an assumption.

AUTHOR-RECORDED EXTENSION, NOT PART OF THE THEOREM. The following
period-16--32 totals are frozen computation reports: no committed driver,
certificate, or transcript covers the load-bearing period-16--32
decisions, and period 30 alone contains 233,539,848 candidate orbits.
None of these rows may be cited as a theorem until a committed
full-range evidence leg survives verification. The rows for periods 16
to 29, 31 and 32, and every column of the period-30 row with its orbits
counted but not walked, were re-derived by the independent checker of
the review record
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/evidence/verify/rereview|evidence/verify/rereview]]
(a coset-transversal walk with the second-coordinate-first box and
2-adic slicing); that checker is not in the tree, so the roadmap item
asking for a committed full-range leg stays open.

Accounting for periods 15–32 (author-recorded computation, exact;
zero survivors and zero unresolved):

| L | patterns | cyclic classes | (T7) classes | finite-`r` pairs | criterion pairs | exact pairs | candidate orbits |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 15 | 1,935 | 129 | 116 | 756 | 506 | 250 | 4,176 |
| 16 | 2,480 | 155 | 19 | 8,359 | 5,231 | 3,128 | 508,407 |
| 17 | 3,213 | 189 | 175 | 518 | 518 | 0 | 0 |
| 18 | 12,564 | 698 | 698 | 0 | 0 | 0 | 0 |
| 19 | 16,663 | 877 | 826 | 2,601 | 2,601 | 0 | 0 |
| 20 | 21,640 | 1,082 | 307 | 47,245 | 47,217 | 28 | 525 |
| 21 | 82,131 | 3,911 | 3,848 | 3,571 | 3,571 | 0 | 0 |
| 22 | 109,824 | 4,992 | 1,538 | 220,600 | 220,549 | 51 | 306 |
| 23 | 145,498 | 6,326 | 5,012 | 65,530 | 65,530 | 0 | 0 |
| 24 | 189,720 | 7,905 | 2,296 | 436,113 | 285,862 | 150,251 | 5,106,312 |
| 25 | 726,200 | 29,048 | 26,843 | 158,366 | 158,363 | 3 | 75 |
| 26 | 971,334 | 37,359 | 28,403 | 631,178 | 627,046 | 4,132 | 2,319,300 |
| 27 | 1,285,578 | 47,614 | 47,590 | 1,914 | 1,914 | 0 | 0 |
| 28 | 4,789,848 | 171,066 | 170,251 | 59,587 | 59,587 | 0 | 0 |
| 29 | 6,474,540 | 223,260 | 202,661 | 1,523,320 | 1,523,320 | 0 | 0 |
| 30 | 8,654,940 | 288,498 | 263,826 | 2,768,478 | 1,792,563 | 975,915 | 233,539,848 |
| 31 | 31,621,023 | 1,020,033 | 1,013,024 | 456,064 | 456,064 | 0 | 0 |
| 32 | 43,079,456 | 1,346,233 | 1,019,201 | 31,051,477 | 31,050,136 | 1,341 | 359,352 |

Periods 15–26 subtotal: 2,283,202 patterns, 92,671 classes, 70,081
(T7) classes, 1,574,837 finite-`r` pairs, 1,416,994 criterion pairs,
157,843 exact pairs, 7,939,101 candidate orbits. Maximum escape depth
1 throughout; no walk reached the cap; T4 kills every `r ≥ r_0`; T6
transfers each representative result to all `L` rotations (every
enumerated word is checked to have least period `L`, so each class
has exactly `L` rotations, and `#classes · L = #patterns` holds in
every row above).

In the author-recorded extension reports, periods 27, 28, 29 and 31
need **no** exact decision at all: (T7) plus the criterion close them
outright; period 32 needs 1,341 pairs.
Period 30 is the expensive one — 975,915 exact pairs and
**233,539,848** candidate orbits, about 29x the whole 15–26 range,
every one walked and every one re-walked from a second anchor. The
cost is not monotone in `L`: it is governed by whether `S = 2L + K`
has a divisor `> L` dividing `ord_q(2)`, which is why the odd periods
are nearly free.

**Lane symmetry: the twin's coset dies too (author-recorded
computation).** The gate depends on the lane only through the coset
constant `c = C_π/(2G)`. Re-running it
with `c → -c (mod M_π)` — the twin's constant if the twin deposit is
the bare sign flip, under which `C^- = -C_π` exactly (settled algebra
conditional on the sibling lead's definitional read of the twin
deposit; the definition itself is not asserted here) — gives **zero
survivors and zero unresolved at every period of 15–26 that has exact
pairs**: all 157,843 exact pairs and all 7,939,101 candidate orbits,
every orbit re-walked from a second anchor. And `-1 ∈ ⟨3⟩ (mod M_π)`
fails at all 15 tracked conductors, so `-c⟨3⟩` really is a disjoint
coset rather than the same one relabeled — the run is not a
tautology. The periods with no exact pairs are lane-symmetric for
free: (T7) is sign-blind and the criterion does not see `c`. So the
period-15–26 boundary computation is lane-symmetric outright. Periods
30 and 32 (975,915 and 1,341 exact pairs) were not re-run on the twin
coset and remain the twin-side gap — a matter of compute, not an obstruction.

**Enumeration note (why the `2^L` ceiling is not a boundary).**
Supercriticality `3^{L+K} > 2^{2L+K}` forces `K > 0.7095·L` depth-2
blocks, so the domain is `Σ_{K > 0.7095·L} C(L, K)`, a small fraction
of `2^L` — sweeping all `2^L` masks was an implementation artifact of
earlier sweeps, not a bound. The pattern counts above are
independently cross-checked against the Möbius primitive-necklace
formula `Σ_{d | gcd(L,K)} μ(d)·C(L/d, K/d)` summed over the
supercritical `K`. The distinct reduced conductors per period are few
(5, 15, 6, 11, 8, 15, 13, 10, 11, 39, 22, 15 at L = 15…26; 19, 60,
29, 55, 21, 77 at L = 27…32), because all patterns of one `K`-layer
share `F` and differ only through `G = gcd(C_π, F)`.

**Coverage honesty.** Periods 15–26: three implementations with
per-pattern agreement on all 92,671 classes and 7,939,101 orbits
second-anchor re-walked; 27–29: two implementations; 30–32: one
implementation with internal checks. The heavy periods' full runs are
recorded as heavy computations awaiting independent
verification; the bounded re-derivation filed here is
`evidence/t7_main.py` (the period-15 row in full and the (T7) census
at periods 15–16).

**Period 33 is not claimed.** Its cost assessment is recorded: all ten of its
`K`-layers have been factored with certified `ord_p(2)`, and the
arithmetic-side residual (`g > L`, §9b) is possible at only one layer
with primitive patterns — `K = 24` (`S = 90`, the `gcd(Δ, S) = 3`
algebraic layer, sharing the factor 458651 with the `S = 30` conductor;
`g_r = 90` from `r = 3`) — and at the pattern-free layer `K = 33`
(`S = 99`, whose only word is the non-primitive `(2)^33`); it is
impossible at the eight others, among them `K = 30` (`S = 96`), where
`ord_F(2)` has 2-adic valuation 3 and 3-adic valuation 2, so `g_r = 24`
for every `r` and every reduced conductor; period 33 is therefore
mostly (T7)-plus-criterion cheap with the exact-pair load concentrated
in one layer. No decision there has
been run; nothing about period 33 is asserted.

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
`n'/G ≡ (C_π/2)/G (mod M_π)`; `gcd(C_π/G, F/G) = 1` because `G = gcd(C_π, F)`
(the cofactors of a gcd are coprime), so that residue is a unit; finally
`n = (n'/G)/3^v`. ∎

Since `B = 2^S ≡ 3^Δ (mod F)`, `⟨B⟩ ⊆ ⟨3⟩ (mod M_π)`: the coset
clause is orbit-invariant, so it restricts which orbits are
*reachable* without changing any orbit's size. It is not consumed by
the criterion below; it is recorded as available sharpening, assessed in
§12.

**Rotation lemma (class invariance of `M_π`).** For the left rotation
`π' = (d_1, …, d_{L-1}, d_0)`, `C_{π'} = 3^{d_0} C_π / 2^{e_0} - F`
exactly (`2^{e_0} | C_π`), so `gcd(C_{π'}, F) = gcd(C_π, F)`, `M_π` is
a class invariant, and the coset constant rotates by the unit
`3^{d_0} 2^{-e_0} (mod M_π)`. The per-class bookkeeping of §1 rests on
this.

THE REDUCTION IS ESSENTIAL. For
pi=(1,1,2,2,2,2,2,2), exact arithmetic gives
  C_pi=49350364, F=588665, G=gcd(C_pi,F)=7, M_pi=F/G=84095.
Thus C_pi/2 is not a unit modulo the full conductor F, while
C_pi/(2G)=3525026 is a unit modulo M_pi. The reachable numerator therefore
lies in the reduced-conductor coset
  (C_pi/(2G))<3> subset (Z/M_pi Z)^*,
not in a full-conductor unit coset. This witness makes the dependency repair
mathematical rather than presentational.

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

The absorption needs no hypothesis on the sign of `A` when `M_π > 1`:
if `n_k < 0`, then `n_{k+1} = (n_k + a_k·q)/B > n_k/B`, so the integer
sequence enters `[0, q)`, and it never hits `0`, which would need
`q | n_k`, impossible for a unit numerator when `q > 1`. The sign of
`A` (that is, of `b`) matters only for the degenerate `(2)`, where
`q = 1`.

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

    θ ∈ ( 1/log_2 3 , 2/3 ]  ≈  (0.63093, 0.66667]

for every supercritical pattern, with the lower endpoint approached as
`p` decreases to `p*`, never attained by a supercritical pattern. The pinch constant of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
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
start is again a reachable plus-lane state (by the sibling lead's
conventions, which this page consumes: a state on the forward orbit of
a reachable plus-lane state is reachable; the closure is not argued
here). So a tail refuting any rotation refutes them all; contrapositive
gives the claim. ∎

## 9b. (T7) The phase-cover kill

A third kill branch beside the criterion (T3) and the exact decision
(T5). Unlike those it consumes **no** filed input beyond the
definition of `Q_π` — no coset clause, no reachability, no bridge —
so it stands unconditionally, independent of the premises the rest of
the page consumes. Let `f_i = s_{i+1} - 1` (`0 ≤ i < L`)
be the forced-zero binary position of the `i`-th block, so
`Q_π = {a ∈ [0, B) : bit f_i of a is 0 for every i}`. For an odd `q`,
put `o = ord_q(2)` and `g = gcd(S, o)`.

> **(T7)** If `{f_i mod g : 0 ≤ i < L} = Z/gZ`, then **no** nonzero
> residue `n` mod `q` has an all-allowed digit stream: the
> `Q_π`-stream condition is unsatisfiable at `q` outright.

*Proof.* Let `0 < n < q`. Since `q` is odd, `q | 2^o - 1`, so
`a = n·(2^o - 1)/q` is an integer with `0 < a < 2^o - 1`. In `Z_2`,

    -n/q = a/(1 - 2^o) = Σ_{j≥0} a·2^{jo},

and because `a < 2^o` the copies occupy disjoint `o`-bit blocks, so
the binary expansion of `-n/q` is the `o`-bit block of `a` repeated,
with no carry. Hence the bit of `-n/q` at binary position `p` is the
bit of `a` at position `p mod o`. An all-allowed base-`B` stream
forces the binary positions `tS + f_i` to zero for every `t ≥ 0` and
every `i`. The subgroup of `Z/oZ` generated by `S` is exactly
`gZ/oZ`, so the forced residues are `∪_i (f_i + gZ/oZ)`, which is all
of `Z/oZ` precisely when `{f_i mod g} = Z/gZ`. Then every bit of `a`
is zero, i.e. `a = 0`, contradicting `a > 0`. ∎

**All `r` from one finite check.** For `q = M_π·3^r` with `3 ∤ M_π`,

    ord_q(2) = ord_{M_π}(2)                       (r = 0),
             = lcm(ord_{M_π}(2), 2·3^{r-1})       (r ≥ 1),

so the non-3 part of `o` is constant in `r ≥ 1` and its 3-part is
`3^{max(v_3(ord_{M_π}(2)), r-1)}`. Hence `g_r` is non-decreasing in
`r` and **stabilizes at `r = 1 + v_3(S)`**: checking
`0 ≤ r ≤ 1 + v_3(S)` proves (T7) for every `r ≥ 0`.

**The `D | q` shortcut is invalid** — this fence is the section's
own. It is tempting to pick a divisor `D | q`, replace `ord_q(2)` by
`ord_D(2)`, and run the same binary-period argument; the inference is
false, because the binary digits of `-n/q` are not those of
`-(n mod D)/D` — the complementary factor `q/D` does not cancel from
a unit numerator. Projection is legitimate only after forming the
finite set `V_k(q)` of §5. This fence prevents a spurious proof that
a small convenient prime factor kills the entire stream.

**Exact reach of the branch (two structural facts, candidate proof).**

1. **A ceiling.** Covering `Z/gZ` with `L` values needs `L ≥ g`.
   Since `g | S` and `2L ≤ S ≤ 3L`, a divisor `g > L` of `S` can only
   be `g = S` (or `g = S/2` when `S > 2L`), and then (T7) is
   **impossible**, not merely unlucky. So (T7) dies exactly on the
   sub-family where `S` (or `S/2`) divides `ord_q(2)` — the mechanism
   cannot be the all-pattern kill.
2. **A sufficient condition.** A depth-2 block advances `f` by 3 and
   a depth-1 block by 2, so along a run of `ℓ` consecutive depth-2
   blocks the forced positions `f_i, …, f_{i+ℓ}` form an arithmetic
   progression of step 3 with `ℓ + 1` terms. Hence if `gcd(3, g) = 1` and the pattern has a
   (cyclic) 2-run of length `≥ g`, then (T7) fires. Conversely
   `f_i mod 3` changes only at depth-1 blocks, and a supercritical
   pattern has few of those, which is why `3 | g` (possible only when
   `3 | S`) is the second failure mode.

**Coverage (exhaustive, exact).** (T7) alone kills 70,081 of the
92,671 cyclic classes of periods 15–26 (75.6%) — per-period counts in
§1's table, which runs through period 32 — including **all** 698
classes at period 18; at pattern level, 1,740/1,935 at L = 15,
304/2,480 at 16, 2,975/3,213 at 17, all 12,564 at 18, 15,694/16,663
at 19, 6,140/21,640 at 20. The failure modes split into an
**arithmetic-side** residual — `g_r > L`, which by the ceiling forces
`g = S` (or `g = S/2` when `S > 2L`): the sub-family where `S` or
`S/2` divides `ord_q(2)` — and a **pattern-side** one — `3 | g`,
possible only when `3 | S` — plus a thin genuinely-missed remainder
at `g ≤ L`. Census over periods 15–28, showing the dominant mode is
the structural one. Each non-(T7) class is counted at the first `r`
(smallest `r ≤ 1 + v_3(S)`) at which the covering fails, with `g = g_r`
there; a class with `g > L` is counted under `g > L` even when
`3 | g`.

| mode | where it dominates |
|---|---|
| `g_r > L` (impossible; `g = S`, or `g = S/2` when `S > 2L`) | 775/775 at L=20 (`g=S=55`), 5609/5609 at L=24 (`g=S=66`, `g=S=70`), 3385/3454 at L=22 (`g=S=60` ×3367, `g=S/2=30` ×17, `g=S=63` ×1), 4725/8956 at L=26 (`g=S/2=36` ×4613, `g=S=75`, `g=S=76`) |
| `3 \| g` (needs `3 \| S`; few depth-1 blocks) | 12 at L=15, 1314 at L=23, 4231 at L=26, 688 at L=28 |
| `g ≤ L`, genuinely missed residue | 5 at L=21, 126 at L=28 |

**Fences.** Pointwise exact algebra only: one 2-adic geometric
series, eventual periodicity of rational 2-adic digits, and
multiplicative orders — no equidistribution, density or averaging
device. Sign-site: (T7) is sign-**blind** — it kills every nonzero
residue mod `q`, so it makes no plus-lane discrimination; the lane
specificity of any kill that uses it comes entirely from the bridge
premise upstream, exactly as for the page's decision engine — and for
the same reason it kills the twin lane wherever it fires (§1, lane
symmetry). Ghost L34: no integral reachable numerator, so the premise
is empty there. Creature: excluded by the depth-{1,2} corner-grammar
premise. Aperiodic bulk (L260/L261): untouched — this is a
periodic-core branch; it does not discharge L321 and it is **not**
progress on L528.

**Corollary (T7-prime) — the kill from residue data alone (candidate
proof).** Let `π` be primitive supercritical with `S = L + Δ`
**prime**, `S > 3`. If no prime `p | M_π` satisfies `p ≡ 1 (mod S)`
and `S² ∤ M_π`, then `gcd(S, ord_{M_π·3^r}(2)) = 1` for every
`r ≥ 0`, so (T7) fires vacuously and `π` is dead.

*Proof.* `ord_{p^a}(2) | φ(p^a) = p^{a-1}(p-1)`; for prime `S`,
`S | p^{a-1}(p-1)` iff `S | p-1`, or `p = S` with `a ≥ 2` — both
excluded. So `S ∤ ord_{M_π}(2)`. For `r ≥ 1`,
`ord_{M_π·3^r}(2) = lcm(ord_{M_π}(2), 2·3^{r-1})` and a prime `S > 3`
divides `2·3^{r-1}` for no `r`. Hence `g_r = 1` for every `r`, and
the covering condition is trivial. ∎

**General form.** If `gcd(S, 6) = 1` and `ℓ ∤ p^{a-1}(p-1)` for every
prime `ℓ | S` and every `p^a ‖ M_π`, then `g_r = 1` for all `r`. The
hypothesis `gcd(S, 6) = 1` cannot be dropped: `2 | ord_{3^r}(2)` for
every `r ≥ 1` and `3 | ord_{3^r}(2)` for `r ≥ 2`.

**Coverage, exhaustive.** Over all 20 prime-`S` layers of periods
15–28 (35,592 cyclic classes): the hypothesis implies `g_r = 1` at
every `r`, and both hold on **all 35,592** (the converse is not a
theorem: a prime `p ≡ 1 (mod S)` can have `S ∤ ord_p(2)`, as the prime
`p = 17467 ≡ 1 (mod 41)` with `ord_{17467}(2) = 426` shows) — the
entire prime-`S` part of the range dies from the residues of `M_π`'s
prime factors, with no order magnitude used.

**What it gives the roadmap.** For these patterns the arithmetic input
is a *splitting* condition on `M_π` (no prime factor in the class
`1 mod S`), not an order-*size* condition. That is a different class
of arithmetic question from the order import's exponential lower
bound, and it is the second door the periodic core has. No claim is
made that the hypothesis holds at every period; at a pattern where it
fails, the size door (T3, §5's count) is what remains — and Lemma P1
below quantifies how rare such failures are.

**Lemma P1 (the Kummer obstruction; candidate proof).** Let `ℓ` be a
prime with `ℓ | S` and `ℓ ∤ Δ`, let `ℓ^e | S`, and let `p` be a prime
with `p ≡ 1 (mod ℓ^e)` and `p | 3^Δ - 2^S`. Then `3` is an `ℓ^e`-th
power residue mod `p`:

    3^((p-1)/ℓ^e) ≡ 1 (mod p).

*Proof.* In `F_p^*` the divisibility gives `3^Δ = 2^S`. Write
`2 = γ^a`, `3 = γ^b` for a generator `γ`; then `bΔ ≡ aS (mod p-1)`.
Since `ℓ^e | S` and `ℓ^e | p-1`, reduction mod `ℓ^e` gives
`bΔ ≡ 0 (mod ℓ^e)`, and `ℓ ∤ Δ` makes `Δ` invertible mod `ℓ^e`, so
`ℓ^e | b`. ∎

Equivalently: every prime divisor of `3^Δ - 2^S` in the progression
`1 mod ℓ^e` splits completely in the Kummer extension
`Q(ζ_{ℓ^e}, 3^{1/ℓ^e})`, of degree `ℓ^{e-1}(ℓ-1)·ℓ^e`; the generic
Chebotarev density of such primes is `1/(ℓ^e·ℓ^{e-1}(ℓ-1))` — smaller
by the factor `ℓ^e` than the progression `1 mod ℓ^e` alone. Machine
validation: over every `(Δ, S)` layer of periods 2–20, every prime
factor `p` of every `3^Δ - 2^S`, and every prime power `ℓ^e | S`
(every exponent `1 ≤ e ≤ v_ℓ(S)`) with `ℓ ∤ Δ` and `p ≡ 1 (mod ℓ^e)`,
over the layers that carry a primitive pattern — 58 `(p, ℓ^e)`
instances, zero failures (35 instances if only the exact prime powers
`ℓ^e ‖ S` are counted; `evidence/t7_main.py` re-verifies three
instances and the prime-`S` layer hypothesis at period 15's `K = 11`
layer).

**The corollary's reach, re-assessed by P1.** A hypothesis-breaking
prime — some `p ≡ 1 (mod S)` dividing `M_π`, `S` prime — must by P1
also have `3` an `S`-th power residue mod `p` (`S ∤ Δ` always:
`Δ < S`), i.e. it must split completely in `Q(ζ_S, 3^{1/S})` — a
Chebotarev class of density `1/(S(S-1))`, not `1/(S-1)`. The expected
number of breaking primes among the prime factors of `3^Δ - 2^S` is
about `ln ln F/(S(S-1))` per layer — of order `10^{-4}` at the
corollary's scales — so the exhaustive census above and the trial
sweep (no `p ≡ 1 (mod S)` with `p ≤ 2·10⁶` divides any
prime-`S` layer's conductor through period 36) are the expected behavior, not
luck: the first failure of the prime-`S` hypothesis is heuristically
far beyond any computationally reachable period. (Heuristic, quantified
by the lemma; no claim that failures never occur.)

**Re-assessment corrected (conditioning).** The rate above
mis-conditions by a factor `S`: P1 makes complete splitting a
CONSEQUENCE of `p | 3^Δ − 2^S ∧ p ≡ 1 (mod S)`, so the splitting
condition is not an independent `1/S` thinning of the breaking
class — among the prime factors of `F` the expected number of
breaking primes is `≈ ln ln F/(S−1)` per layer, not
`/(S(S−1))`. The correction is decided empirically by
stratifying the validation census: observed resonance counts track
`ln ln F/φ(ℓ^e)` uniformly across `ℓ^e` strata, while the
`1/(ℓ^e·φ(ℓ^e))` rate falls short by a factor growing like `ℓ^e`
(up to ≈28× at `ℓ^e = 19`); a complete factorization sweep of all
32 prime-`S` layers of periods 29–44 found zero breaking primes,
consistent with BOTH rates at that depth (corrected expectation
≈ 0.8), so the strata test, not the sweep, is the discriminator.
Consequence, corrected: the cumulative expected number of
prime-`S` breaking layers diverges (≈ 0.1 per period past ~28) and the first
failure of the prime-`S` hypothesis is plausibly within periods
~35–70 — the splitting door is a finite-range door, and the size
door (T3, §5's count) is structurally unavoidable rather than a
fallback for rare accidents. Further discrimination is a matter of
compute: extending complete prime-`S` factorizations through periods
~45–75 either exhibits the first breaking prime (which P1 then
forces to split completely in `Q(ζ_S, 3^{1/S})` — a free
consistency check, and the first live prime-`S` residual layer to
route through the size door) or, at zero through ~75 (corrected
expectation ≳ 3), evidences a non-random index model on this
family. (The correction re-assesses the heuristic only — Lemma P1
itself and the census stand as recorded.)

## 10. Census facts worth the page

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

## 11. Corollary: the first pattern (1,2,2,2,2)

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
reduced composite conductors `M_π·3^r` at every `r < r_0(π)`, displayed
here in its dominant case `r = 0` (the `r = 0` bound alone does not
give the criterion: period 12 passes (STAR) at `r = 0, 1, 2` and fails
at `r = 3..14`)

    ord_{M_π}(2^S)  >  2^Δ·⌈M_π/2^S⌉  =  min_k 2^{kΔ}·⌈M_π/2^{kS}⌉

(the minimum sits at `k = 1`; when `M_π < 2^S` the demand is exactly
`ord_{M_π}(2^S) > 2^Δ`, and in index form
`[(Z/M_π)^* : ⟨2^S⟩] < φ(M_π)/(2^Δ·⌈M_π/2^S⌉)`). The power form
`ord_{M_π}(2^S) > 2^Δ·M_π^{Δ/S}` must **not** be posed: it is
unsatisfiable at every pattern — `Δ ≥ L` gives `S/L ≥ 2`, so
`2^Δ·M^{Δ/S} > M ⟺ 2^{ΔS/L} > M`, and
`2^{ΔS/L} ≥ 4^Δ > 3^Δ > F ≥ M_π > φ(M_π) ≥ ord_{M_π}(2^S)` for
every `M_π > 1` (machine-checked over all 61,003 primitive
supercritical patterns of periods 2–20, zero exceptions, two
independent enumerators; a further exploratory census, not retained
here, agreed). The statement is posed in the coset-minimum program's
own vocabulary as the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|periodic_conductor_order_import]]
lead on L568's ladder, where its sharpenings (the ⟨3⟩-coset clause,
assessed; the algebraic-factor sub-family, named; the display repair's
exact impossibility proof; the projection-capacity refinement and
the calibration data) are recorded. The hard cases sit on the
critical density: the residual layers are the near-critical ones,
the same place the band/entropy instrument bottoms out at `c = c_*`.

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
- *Twin, corrected:* the older reading — a different `C_π`, hence
  possibly a different reduced conductor — is not established. What
  stands is two facts. (a) If the twin deposit is the bare sign flip,
  then `C^- = -C_π` exactly (settled algebra conditional on the
  sibling lead's definitional read of the twin deposit, which is not
  asserted here): the reduced conductor is then the **same** and only
  the coset constant flips to `-c`; and `-1 ∈ ⟨3⟩ (mod M_π)` fails at
  all 15 tracked conductors, so the twin's coset `-c⟨3⟩` is disjoint
  from `c⟨3⟩` and the coset-based exact branch provably does not
  transport. (b) (T7) is sign-blind and kills the twin lane wherever
  it fires. The lane symmetry of the full boundary computation is
  recorded in §1; periods 30 and 32 remain the twin-side gap.
- *Ghost L34:* no integral `A`, so §4's first congruence has no
  content — the ghost exits before the theorem starts.
- *Creature:* the theorem is a plus-lane statement through the
  bridge's reachable-state premise; the decision engine's kill of
  *every* `n ∈ (0, q)` is stronger than needed and keeps the
  reachable clause intact — the creature duty is carried by the
  statement's bridge premise, not by the count.
- *Aperiodic bulk (L260/L261):* this is a periodic-core boundary
  theorem. Reaching period 32 instead of one pattern does not touch
  the adaptive aperiodic bulk, no fixed-profile exclusion is used,
  and nothing here discharges L321.
- *What it does NOT give:* not all-pattern PP-COS-ESC, not (H), not
  L528 — **no progress is claimed on the top-density kill itself**.

## Dependencies

The reduced-denominator/coset clause and the mixed-radix sustaining bridge
consume `shift_coordinate_constant2_kill` §§1--2 and §5: the shift coordinate
(U1)--(U3), reverse construction (C1), and corrected reduced-conductor
periodic-pattern bridge. That carrier is consumed as an explicit premise at
the sibling lead's own standing. It in turn consumes the
`parity_transfer_law` lead for the canonical representative's parity bit.
Thus every theorem on this page that needs integer reachability or the
allowed-digit bridge remains explicitly conditional on those premises. The
local cancellation, single-<3>-coset algebra, T7, HNF, and order
calculations stand on their own, but they do not establish the bridge.

The classical input `ord_{3^v}(2)=2*3^{v-1}` is cited as classical.
`periodic_conductor_order_import` is a successor/residual arithmetic program,
not the carrier of the reachability bridge and not a substitute dependency.

## Evidence

`evidence/main.py` (standard library, exact integers, except that the
census leg's `θ`-interval test and tail threshold use floating-point
logarithms (the extension gate carries the exact-integer forms), ~20 s,
exit 0 = green when run without `-O`; every check is a bare `assert` and
`extension_main.py` exits 0 unconditionally, so a `python -O` run
certifies nothing): the §3 closed forms and the `θ` interval on every pattern
scanned; the §4 denominator law and coset clause against honest
`Fraction` reduction on reachable plus-lane states; the §6/§7 census
through period 8; the §8 exact decision on every residual pair inside
its word fuse (pairs beyond the fuse are author-recorded
computations not retained in this tree); and three teeth — freeing two separator bits must break
the criterion at `(1,2,2,2,2)` while freeing one must not, the
traveling identity must fail at the wrong exponent pair, and honest
forward iteration must agree with the digit prediction on 400
reachable states.

`evidence/extension_main.py` (standard library, exact integers, ~2 s,
exit 0 = green when run without `-O`; every check is a bare `assert` and
`extension_main.py` exits 0 unconditionally, so a `python -O` run
certifies nothing): the float-free `r_0` and its monotonicity engine at
the residual classes; the period-11 residual identification from
scratch (layer, conductor, factorization, `ω`, index, complete
failing set, integer tail from `r_0 = 38`); the MITM decision re-run
on bounded rows with zero survivors; teeth (MITM count = direct
enumeration; high-table truncation strictly drops the count; one
freed separator bit keeps `2^10 < 1649`, two break `2^11 > 1649`);
and a 600-state honest-forward-map bridge agreement at the period-11
class. The full sweeps — 3084 (pattern, r) pairs for periods ≤ 11,
all 901 period-12/13 pairs, and all 168 period-14 pairs, every one
killed with zero survivors — are author-recorded computations not retained in
this tree.

`evidence/t7_main.py` (standard library, exact integers, <1 s,
exit 0 = green when run without `-O`; every check is a bare `assert` and
`extension_main.py` exits 0 unconditionally, so a `python -O` run
certifies nothing): the bounded re-derivation behind §1's period-15–32
extension and §9b — (1) the (T7) census at periods 15 and 16 from
scratch in exact integers: necklace enumeration with the Möbius
cross-check, the standing closed forms, certified orders
(factorization by trial division plus deterministic Miller–Rabin,
verified by multiply-back; each order certified by pow-check plus
prime-divisor minimality), the stabilized-`r` covering check —
asserting 129 classes/116 phase-killed at 15 and 155/19 at 16;
(2) Lemma P1's hypotheses and conclusion re-verified on three
recorded instances and the T7-prime hypothesis checked on the full
prime-`S` layer `K = 11` of period 15 (`S = 41`, 91 classes);
(3) the period-15 row of §1's table re-run in full through the
three-branch procedure — every count asserted
(1935/129/116/756/506/250/4176), the HNF index identity
`g·d = A·E/ord_q(B)` asserted at every exact pair, every orbit walked
to escape and re-walked from a second anchor, zero survivors.
The committed theorem boundary is the exact period-15 row, together with
only the lower-period overlap clauses each bounded gate actually executes.
Heavy unexecuted lower-period totals and the 16--32 runs are author-recorded
extension reports carrying zero theorem warrant until committed legs
reproduce them.

## Roadmap

- [x] The complete least-period-15 row filed on a committed reproducible
  evidence surface; bounded lower-period overlaps fenced to their gates.
- [ ] Reproduce periods 16--32 with an arbitrary-precision full-range
  engine, per-period certificates/digests, second-anchor rewalks, and a
  failing mutation; only a fresh verification may restore the stronger
  theorem.

## Current review

Two earlier independent adjudications of the page as it stood on
2026-07-31 were recorded here, and until the review below the page
recorded itself as tier 0, author-recorded, with ladder rungs per clause
and a fresh-context audit owed on its coset clause, word-to-class
bijection, tail arithmetic, exact-decision and transversal arguments,
census filters, rotation leans, sweep bookkeeping and phase-cover
branch. The first returned refuted-as-stated on the dependency clause
and on the period-32 boundary as an evidentiary theorem, not on the
conditional cancellation and coset algebra: the verifier canceled
denominators and rebuilt the bridge blocks independently and found no
counterexample, and the combinatorial procedure, the transversal and
the period-15 row survived, but the bridge rode the then-unreviewed
parity-transfer and shift-coordinate chain and no committed driver
covered the period 16 to 32 decisions. The second, charged with
refuting (T7), its stabilized-`r` reduction and structural ceiling,
T7-prime, Lemma P1, the (T7) columns through period 32 and the four
zero-exact rows, returned refutation-failed, rederiving the phase-cover
and Kummer arguments and the exact tables without reviving the
period-32 boundary; a further independent probe reproduced the workload
totals of periods 16, 24 and 30 without deciding survivors.

The page as it stood on 2026-10-02 was re-reviewed blind, from an
extraction of this page and its evidence index kept outside the
repository, by an independent reviewer charged with refutation and then
by a distinct grader; the records are
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/evidence/verify/rereview|rereview]]
and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/evidence/verify/rereview_grade|rereview_grade]],
and the grade's outcome is review status reviewed and research state
ready. The route rests on two premises it consumes explicitly and does
not prove: the sibling shift-coordinate lead's corrected
periodic-pattern bridge (a reachable plus-lane state sustains a
`π`-periodic all-odd tail exactly when every base-`B` digit of its
stream rational lies in `Q_π`), taken at that lead's own standing, and
the reachability closure of that lead's conventions (a state on the
forward orbit of a reachable plus-lane state is reachable); neither is
refuted or established by this review, and the degenerate pattern `(2)`
is cited to the sibling. On those premises the section 1 theorem for
least period exactly 15 is refutation-failed as a conditional theorem,
reproduced independently by the reviewer and by the grader with the
row's counts (1,935 patterns, 129 classes, 116 phase-killed, 756
finite-`r` pairs, 506 criterion, 250 exact, 4,176 orbits, every
representative escaping, none unresolved), the reviewer deciding every
exact pair at every one of the 195 rotations as well. The table rows
for periods 16 to 32 were reproduced by the reviewer's checker in every
column with every orbit walked, except that the period-30 orbits were
counted and not walked, so that row's survivor column is the one cell
no independent run confirms; the grader reproduced periods 16 to 26 in
full. (T7) with its stabilized-`r` reduction and structural ceiling,
T7-prime with its general form, and Lemma P1 are refutation-failed
unconditionally, and so are the closed forms, the reduced-denominator
law and coset clause, the counting lemma, the criterion, the finite
tail, the exact decision, rotation invariance (given the closure
premise), the transversal and its Hermite normal form, the periods 2 to
14 accounting with its residual conductors and failing sets, the
lane-symmetry walk at periods 15 to 26, the enumeration note, the
section 10 census facts, the `(1,2,2,2,2)` corollary and the section 12
landscape and successor statement. Three census sentences were
refuted-as-stated and are corrected above in the grade's exact text:
the P1 machine-validation count of 58 instances, which counts every
prime-power divisor `ℓ^e | S` over the layers with a primitive pattern
(35 under exact prime powers); the T7-prime coverage sentence, which
stated an equivalence where only the implication is a theorem; and the
period-33 cost sentence, which placed the arithmetic-side residual at
three layers when it is possible at the one primitive layer `K = 24`
and the pattern-free layer `K = 33` and impossible at the eight others.
The three evidence programs reran green with their printed outputs
reproduced verbatim, but every check is a bare `assert` and
`extension_main.py` exits 0 unconditionally, so a run under `python -O`
certifies nothing; the Evidence section and the evidence index now say
so, and the lasting repair, each check an explicit test exiting nonzero
through the shared checker and `extension_main.py` exiting with the
checker's status, is owed program maintenance not executed by this
review. Landed as well, as the record's and the grade's suggested text:
the open lower endpoint of the `θ` interval; the `2L ≤ S ≤ 3L` bound
and the `ℓ + 1` terms of the 2-run progression; the counting convention
of the mode census with the `g = S = 63` class at period 22; the
every-`r` form of the successor statement; the per-rotation period-15
figures beside the rotation leans; the gcd justification in the proof
of (T1); the rotation lemma that makes `M_π` a class invariant; the
reviewer's unretained reproduction of the period 16 to 32 rows beside
the table; the sign remark on the absorption argument; and the closure
premise named in the proof of (T6). Still owed by the author: naming
the fifteen conductors the lane-symmetry sentence tracks, which the
page does not identify (`-1 ∉ ⟨3⟩ (mod M_π)` holds at all 36 conductors
carrying exact pairs at periods 15 to 26, so the sentence survives
under every reading). The sweeps' own state counts and split-run
bookkeeping are run reports the tree does not hold, and the roadmap
item asking for a committed full-range leg for periods 16 to 32 stays
open. No tier is assigned and no claim's status changes by this review;
a lead carries no tier, no page under the theory tree names this lead,
and the lead claims no progress on L528.
