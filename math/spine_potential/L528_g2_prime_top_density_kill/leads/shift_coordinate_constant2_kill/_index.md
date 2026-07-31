---
name: spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill
desc: |
  Lead (Tier 0, author-recorded): the 2-adic shift coordinate
  u_N = -A_N/P_{N+1} rewrites the parity transfer law as one exact
  renewal on Z_2; the pure-depth-2 sustaining set is the explicit
  self-similar set 8*3^{-M} + 2K with an exact capital formula; and
  a THEOREM lands: no all-odd tail is eventually constant depth 2
  (-1 in <8> mod 3^v kills the digit window). The capital ledger
  toward (H) is refuted as stated; the periodic-pattern bridge to
  conductors 3^D - 2^E is the staged successor pose.
tags: []
sources: []
status: open
created: 2026-07-30T22:00:59Z
updated: 2026-07-30T22:00:59Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill/evidence/_index|evidence/]]: One stdlib exact-integer gate: the shift coordinate against the
carry recurrence ((U0)-(U3), 298 hops at 1536-bit precision), the
reverse construction, the traveling fixed point, the capital
formula, the theorem's group and digit-window legs (v = 2..9), the
ledger refutation datum, and the (2,2,2,1) bridge probe; exit 0 =
green.

***

**Tier 0 (author-recorded); ladder rungs per clause below.** This
lead consumes (PT) from the
[[spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/_index|parity_transfer_law]]
lead and feeds the
[[spine_potential/L528_g2_prime_top_density_kill/doors/stabilization_bridge/_index|stabilization_bridge]]
door's Frontier item 3. The full development artifacts are the 4.11
detached chain records'; the runnable legs cited below are re-run by
the filed evidence gate.

Standing hypotheses: the filed gap-one depth-{1,2} corner grammar and the
canonical representative of the parity-transfer law (PT): conventions
`D_{N+1} = D_N + d_N`, `H_{N+1} = H_N + 1 + d_{N+1}`,
`C_{N+1} = 3^{d_N} C_N + 2^{H_N}`, `P_N = 3^{D_N}`, `Q_N = 2^{H_N}`,
`b_N = [C_N Q_N^{-1}]_{P_N}`, `A_N = 3^{d_N} b_N + 1`, `e_N = 1 + d_{N+1}`,
`j_N = [-A_N P_{N+1}^{-1}]_{2^{e_N}}`, `b_{N+1} = (A_N + j_N P_{N+1})/2^{e_N}`.
No low-lift hypothesis is used anywhere in this lead: (PT) governs the
canonical representative unconditionally on the grammar.

## 1. The shift coordinate (candidate proof awaiting adversarial audit)

Define, at each anchor `N`, the 2-adic number

    u_N := -A_N / P_{N+1}  ∈ Z_2

(the exact quotient; `P_{N+1}` is odd). Then:

- **(U0)** `v_2(u_N) = v_2(A_N)`; in particular `u_N` is even iff `b_N` is
  odd.
- **(U1)** `j_N = u_N mod 2^{e_N}`, and in `Z_2`
  `b_{N+1} = -P_{N+1} · (u_N >> e_N)`, where `x >> e := (x - (x mod 2^e))/2^e`
  is the exact 2-adic shift.
- **(U2)** (parity read) `b_{N+1} mod 2 = ` bit `e_N` of `u_N`. Hence the
  depth-1 child of a state is odd iff bit 2 of `u_N` is 1, and the depth-2
  child is odd iff bit 3 of `u_N` is 1: the two availability bits of the
  all-odd dead-cylinder table are consecutive bits of one 2-adic number.
- **(U3)** (renewal law) `u_{N+1} = (u_N >> e_N) - 3^{-D_{N+2}}` exactly in
  `Z_2`.

*Proof.* (U0): `P_{N+1}` is a unit. (U1): `u_N ≡ -A_N P_{N+1}^{-1}` mod every
power of 2, so its least residue mod `2^{e_N}` is `j_N` by definition; then
`A_N + j_N P_{N+1} = (j_N - u_N) P_{N+1}` in `Z_2` and
`j_N - u_N = -2^{e_N}(u_N >> e_N)`, so dividing by `2^{e_N}` gives (U1).
(U2): reduce (U1) mod 2; `P_{N+1}` odd. This agrees with (PT): bit `e_N` of
`u_N` is the top bit of the lifted correction
`ĵ_N = u_N mod 2^{e_N+1}`. (U3):

    u_{N+1} = -A_{N+1}/P_{N+2} = -(3^{d_{N+1}} b_{N+1} + 1)/(3^{d_{N+1}} P_{N+1})
            = -b_{N+1}/P_{N+1} - 3^{-D_{N+2}}
            = (u_N >> e_N) - 3^{-D_{N+2}}     by (U1). ∎

State form used below: write the state as `(u, M)` with `M` the conductor
exponent already consumed (`u = u_N`, `M = D_{N+1}`). A move `d' ∈ {1,2}`
requires bit `1+d'` of `u` equal to 1 (else the next representative is even)
and sends

    (u, M)  ↦  ((u >> (1+d')) - 3^{-(M+d')},  M + d').

Machine leg: 1,985 renewal checks and 1,990 parity reads at 2048-bit
precision across five fresh words, zero failures (4.11 detached chain
records); the filed gate re-runs 298 hops at 1536-bit precision.

## 2. The pure-depth-2 sustaining set (candidate proof awaiting adversarial audit)

Fix `(u_0, M)` with `u_0` even (current representative odd). Call `u_0`
**s-sustaining** if the pure-depth-2 continuation keeps the representative
odd for `s` consecutive hops, i.e. iterating
`u_{t+1} = (u_t >> 3) - 3^{-(M+2t+2)}` keeps bit 3 of `u_t` equal to 1 for
`t = 0, …, s-1`.

- **(C1)** (reverse construction) For any even `u'` and any
  `r ∈ {0, 2, 4, 6}`, the state `u = 8(u' + 3^{-(M+2)}) + r` is even, has
  bit 3 equal to 1, and steps to `u'`. Conversely every even predecessor
  arises this way. Hence, for every `s`,

      u_0 is s-sustaining  ⟺  u_0 ≡ 8·3^{-M} + 2σ  (mod 2^{3s+1})
                               for some σ with base-8 digits in {0,1,2,3},

  and the full sustaining set (`s = ∞`) is exactly

      C(M) = 8·3^{-M} + 2K,   K := { Σ_k σ_k 8^k : σ_k ∈ {0,1,2,3} } ⊂ Z_2.

  The constant `8·3^{-M}` is the 2-adic sum `Σ_{k≥0} 8^{k+1} 3^{-(M+2k+2)}`
  (geometric, ratio `8/9`, `|8/9|_2 = 1/8 < 1`).

- **(C2)** (traveling fixed point) `u* = 8·3^{-M}` (all `σ_k = 0`) satisfies
  bit 3 = 1 (`v_2(u*) = 3` exactly) and steps to `8·3^{-(M+2)}`: the
  self-similar point. So **∞-sustaining points exist in `Z_2`**: the pure-2
  game is not abstractly dead, and no finite certificate can kill it.
- **(C3)** (capital formula) Define the pure-2 capital `κ(u, M)` as the
  largest `s` such that `u` is s-sustaining. Then with
  `y := u - 8·3^{-M}` (even), `κ(u, M)` equals the number of leading base-8
  digits of `y/2` that lie in `{0,1,2,3}`.

*Proof.* (C1): evenness of `u` is `r` even; bit 3 of `u` is bit 0 of
`u' + 3^{-(M+2)}` = 0 + 1 = 1, automatic; `u >> 3 = u' + 3^{-(M+2)}`, so the
move lands on `u'`. Induct and sum the geometric series; digits `σ_k = r_k/2`.
(C2): direct computation, `(u* >> 3) = 3^{-M} = 3^{-(M+2)}·9`, so
`u*' = 9·3^{-(M+2)} - 3^{-(M+2)} = 8·3^{-(M+2)}`. (C3): restate (C1) at
depth `s`. ∎

Machine leg (4.11 detached chain records, all assertions held): the fixed
point sustained 1,000 hops (precision-limited) with self-similarity at
every hop; 20/20 random elements of `C(M)` sustained 300 hops; the capital
formula agreed with honest iteration on 400 random states and 232
reachable orbit states. The filed gate re-runs the fixed point at 300
hops, 12 constructed elements at 240 hops, and the capital formula on 300
random states plus the test word's orbit states.

Consequences the corpus already observed, now exact: the repunit family
`b ≡ (8^m-1)/7` of the
[[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
lead's failed-approach record is the ray `σ_k = 1` of `C(M)` (the
run-length law `run = m-1` is (C3) evaluated on that ray); arbitrarily
long finite runs exist as residue classes ((C1) at each `s`); and no
fixed-modulus automaton can decide sustainment (the digits of `σ` are
unbounded data) — the standing precision-growth obstruction, now with its
exact extremal structure.

## 3. THEOREM: no all-odd tail is eventually constant depth 2 (candidate proof awaiting adversarial audit)

**Statement.** On the gap-one depth-{1,2} corner grammar, there is no index
`N_1` and infinite word with `d_N = 2` for all `N ≥ N_1` whose canonical
representatives `b_N` are odd for all `N ≥ N_1`. Equivalently: every all-odd
word takes depth 1 infinitely often.

**Proof.**

*(i) Reachable states are negative rationals with 3-power denominators.*
At the start of a hypothetical eventually-pure-2 all-odd tail the state is
`u = -A/3^M` with `A = 3^d b + 1`, `1 ≤ b < 3^{M-d}` odd (so `A` even,
`0 < A < 3^M + 1`), and `u` even. An infinite tail means `u ∈ C(M)`, i.e.

    y/2 = (u - 8·3^{-M})/2 = -(A + 8)/(2·3^M) = -c/3^M,  c := A/2 + 4 ∈ Z_{>0},

has **all** base-8 digits (as a 2-adic integer) in `{0,1,2,3}`.

*(ii) Rationality forces an eventually periodic digit stream.* `y/2` is a
rational 2-adic integer, so its base-8 digit stream is eventually periodic.
Write the tail value after the preperiod as `x`. Shifting a digit-constrained
stream keeps it digit-constrained, so `x` also has all digits in `{0,1,2,3}`,
and `x` is purely periodic. Every shift of `x` is again a rational with the
same reduced denominator `3^v` (`0 ≤ v ≤ M`): explicitly, if
`x = -c'/3^v` with `gcd(c', 3) = 1`, `0 < c' < 3^v`, the shifted tails are
`x_k = -c'_k/3^v` with `c'_k = c'·8^{-k} mod 3^v` reduced into `(0, 3^v)` —
the tail numerators run over the multiplicative coset `c'⟨8⟩ mod 3^v`.

*(iii) The degenerate tails die.* If `v = 0`: `x` is an integer. A negative
integer has 2-adic tail digits all 7 — not `≤ 3`. A nonnegative integer has a
terminating stream, so all deep digits of `y/2` vanish and `y/2` equals a
nonnegative integer — contradicting `y/2 = -c/3^M < 0` (a rational equals its
2-adic image). So `v ≥ 1` and `x = -c'/3^v` with `c' > 0`.

*(iv) The digit window is the lower half-interval.* Let `p = ord_{3^v}(8)`
(the tail's period). Purely periodic with value `-c'/3^v` means the repeating
digit block is the base-8 expansion of the integer

    D = c'·(8^p - 1)/3^v   (0 < D < 8^p),

since `-D/(8^p-1) = D·(1 + 8^p + 8^{2p} + …)` repeats `D`'s digits with no
carries. The base-8 digits of `D`, MSB-first, are the period of the **real**
base-8 expansion of `c'/3^v ∈ (0,1)`; digit `k+1` equals
`⌊8·frac(8^k c'/3^v)⌋`. So "all digits ≤ 3" is exactly

    frac(8^k c'/3^v) < 1/2  for all k,   i.e.   c'_k < 3^v/2  for all k:

the entire coset `c'⟨8⟩ mod 3^v` lies in the open lower half `(0, 3^v/2)`.

*(v) The coset is symmetric and cannot fit.* `2` is a primitive root modulo
`3^v` (classical), so `ord_{3^v}(2) = 2·3^{v-1}` and
`ord_{3^v}(8) = 2·3^{v-2}` for `v ≥ 2` (for `v = 1`, `⟨8⟩ = ⟨2⟩` is
everything). In all cases `⟨8⟩` is a cyclic subgroup of even order of the
cyclic group `(Z/3^v)^*`, hence contains the unique involution `-1`:
explicitly `-1 = 8^{3^{v-2}} (mod 3^v)` for `v ≥ 2`. Therefore the coset
contains, together with `c'_0 = c'`, also `3^v - c'`. Both lie in
`(0, 3^v/2)` is impossible, since they sum to `3^v`. Contradiction. ∎

**Fences and scoping.**

- *Pointwise only:* the proof is exact algebra — congruences, one geometric
  series, eventual periodicity of rational 2-adic digits, and the group fact
  `-1 ∈ ⟨8⟩ mod 3^v`. No equidistribution, Weyl, density, or averaging
  device appears (L545(d) clean); no anchored-engine import (CV1 clean).
- *Sign-site:* the `+1` of the deposit enters through `A = 3^d b + 1` in the
  constant `8·3^{-M}` (via `A + 8`); with the deposit deleted the sustaining
  set's offset changes and the positivity step (iii) fails — the mutation
  evidence of the parity_transfer_law driver (857 parity flips) carries the
  oriented read (L146/L147 engaged at the same site as (PT)).
- *Twin:* the twin's deposit is `-1` (`2^e b^- = 3^d b^- - 1 + j^- P'`), so
  the twin shift coordinate is stated precisely as:
  `A^- = 3^d b^- - 1 = 3^d(P_N - b_N) - 1`, giving
  `u^- ≡ -u - 2/P_{N+1}`, and the twin sustaining constant becomes
  `8·3^{-M}` shifted by that offset, with the opposite boundary
  orientation; the plus-lane argument does not transport unchanged, and no
  twin claim is made (plus-lane-only, per the FLOOR calibration).
- *Ghost L34:* the ghost has no integral carry (`2·6 ≠ 3·4 + 1`), hence no
  `A_N`, no exact `u`, and (i) already fails: the proof consumes exact
  integrality at the first congruence.
- *Aperiodic bulk (L260/L261):* the theorem's content is precisely that a
  periodic (constant-2) core cannot carry an all-odd tail; it makes no claim
  about the aperiodic bulk and is consistent with the wall.
- *What it does NOT give:* not (H) (density-1 tails are killed, densities in
  `(p*, 1)` are not); not `b_N` even i.o. on the class; not L528. The
  known all-odd survivor, constant depth 1 (`b_N = 1`), is subcritical and
  untouched — correctly so.

## 4. The capital ledger toward (H): refuted as stated (failed approach)

The natural successor — a potential argument "each depth-1 move gains at
most γ capital, each depth-2 move spends 1, so depth-2 density
`≤ γ/(1+γ) < p*` for `γ ≤ 2`" — is **dead as stated**: on the measured
ledger (4.11 detached chain records), a depth-1 move jumps κ by up to
**+9** in a 312-state sample (histogram mass: Δκ ≤ 0: 226, +1: 58, +2: 32,
≥+3: 27), and
the jump size is structurally unbounded (a depth-1 shift can align `u` with
a deep `C(M)` cylinder). **Brick:** any (H)-mechanism on this coordinate
must bound the *frequency* of large capital injections, not their size —
i.e. it must price how often the depth-1 map can land in the exponentially
thin sets `{κ ≥ k}` (measure `2^{-k}` per (C1)), which is a recurrence
statement, not a one-step bound.

## 5. The periodic-pattern bridge (heuristic; the successor pose)

The same reverse construction runs for any eventually periodic depth
pattern π with per-period total shift `E` and conductor increment `Δ`: the
sustaining constant becomes a geometric sum of ratio `2^E/3^Δ`, whose value
acquires the denominator `3^Δ - 2^E` — **the full composite conductor of the
[[g2_divergence/L568_coset_minimum_reduction/_index|L568]]/window
program**. For π = (2,2,2,1) (depth-2 density 3/4 > p*):
`3^7 - 2^11 = 139`, `ord(2^{11} mod 139) = 138` (a primitive root), and
`-1 ∈ ⟨2^{11}⟩ mod 139` (machine-verified). If the mixed-radix digit-window
analysis carries through as in §3(iv-v) — the window per 11-bit block is a
product set with even low bits, disjoint from its complement — the same
symmetry kills eventually-(2,2,2,1)-periodic all-odd tails, a
**supercritical-density** enemy. This is where the parity program and the
coset-minimum program (L568, the ESS route) meet: the pattern kills live at
exactly the composite conductors `|3^Δ - 2^E|`. Not proved here; staged as
the next pose's target — the filed gate re-runs the `-1 ∈ ⟨2^{11}⟩` probe
at both moduli, and the fuller probe data are the 4.11 detached chain
records'.

## Evidence

`evidence/main.py`: (U0)–(U3) against the definitional carry recurrence on
a fresh 300-letter word at 1536-bit precision; (C1) on 12 constructed
elements of `C(M)` sustaining 240 pure-depth-2 hops; (C2) 300 self-similar
hops of the traveling fixed point; (C3) against honest iteration on 300
random states and the test word's orbit states; the theorem legs
(`-1 = 8^{3^{v-2}} mod 3^v`, coset symmetry and half-interval exclusion for
`v = 2..9`, the tail-numerator coset trace, the `v = 0` digit failure); the
§4 refutation datum (a depth-1 κ-jump `≥ +3`; every depth-2 move spends
exactly 1); and the §5 probe. Exit 0 = green. Standard library, integers
only.
