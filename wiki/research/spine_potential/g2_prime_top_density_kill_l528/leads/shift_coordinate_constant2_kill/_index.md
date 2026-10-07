---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill
desc: |
  Closed (resolved): the 2-adic shift coordinate u_N = -A_N/P_{N+1}
  rewrites the parity transfer law as one exact renewal on Z_2; the
  pure-depth-2 sustaining set is the explicit self-similar set
  8*3^{-M} + 2K with an exact capital formula; and a THEOREM lands: no
  all-odd tail is eventually constant depth 2 (-1 in <8> mod 3^v kills
  the digit window). The capital ledger toward (H) is dead as stated;
  the periodic bridge is corrected to the reduced conductor M_pi and
  handed to the sibling lead.
tags: []
sources: []
research_state: closed
review_status: reviewed
last_reviewed: 2026-10-02
created: 2026-07-30T22:00:59Z
updated: 2026-10-07T20:43:12Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence/_index|evidence/]]: One stdlib exact-integer gate: the shift coordinate against the
carry recurrence ((U0)-(U3), 298 hops at 1536-bit precision), the
reverse construction, the traveling fixed point, the capital
formula, the theorem's group and digit-window legs (v = 2..9), the
ledger refutation datum, and the (2,2,2,1) bridge probe; exit 0 =
green in the default interpreter mode.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/verification_record|verification_record]]: Non-author adversarial disposition for the shift-coordinate
constant-2 kill (frozen sections 1-3): REFUTED-AS-STATED on the
twin-coordinate display alone — the plus-lane core (shift coordinate, renewal, exact
sustaining set, capital formula, and the theorem excluding
eventually constant depth 2) survived every refutation attempt.
No tier is asserted; the lead remains tier 0.

***

This lead consumes (PT) from the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/parity_transfer_law/_index|parity_transfer_law]]
lead and feeds the
[[research/spine_potential/g2_prime_top_density_kill_l528/doors/stabilization_bridge/_index|stabilization_bridge]]
door's Frontier item 3. The full development artifacts are not retained
in this tree; the runnable legs cited below are re-run by the filed
evidence gate.

Standing hypotheses: the filed gap-one depth-{1,2} corner grammar and the
canonical representative of the parity-transfer law (PT): conventions
`D_{N+1} = D_N + d_N`, `H_{N+1} = H_N + 1 + d_{N+1}`,
`C_{N+1} = 3^{d_N} C_N + 2^{H_N}`, `P_N = 3^{D_N}`, `Q_N = 2^{H_N}`,
`b_N = [C_N Q_N^{-1}]_{P_N}`, `A_N = 3^{d_N} b_N + 1`, `e_N = 1 + d_{N+1}`,
`j_N = [-A_N P_{N+1}^{-1}]_{2^{e_N}}`, `b_{N+1} = (A_N + j_N P_{N+1})/2^{e_N}`.
No low-lift hypothesis is used anywhere in this lead: (PT) governs the
canonical representative unconditionally on the grammar.

## 1. The shift coordinate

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
precision across five fresh words, zero failures (development records not
retained in this tree); the filed gate re-runs 298 hops at 1536-bit
precision.

## 2. The pure-depth-2 sustaining set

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

Machine leg (development records not retained in this tree, all assertions
held): the fixed
point sustained 1,000 hops (precision-limited) with self-similarity at
every hop; 20/20 random elements of `C(M)` sustained 300 hops; the capital
formula agreed with honest iteration on 400 random states and 232
reachable orbit states. The filed gate re-runs the fixed point at 300
hops, 12 constructed elements at 240 hops, and the capital formula on 300
random states plus the test word's orbit states.

Consequences the corpus already observed, now exact: the repunit family
`b ≡ (8^m-1)/7` of the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
lead's failed-approach record lies, at `d_N = 2` and conductor phase
`M = 3`, on the ray `σ_k = 1` of `C(M)`: its 2-adic limit `b = -1/7` is
exactly that ray's state, and truncating at `m` digits changes digit
`m-1` of `y/2` from 1 to 5, so (C3) gives the run `m-1`; the
identification is phase-dependent (the same run recurs along other rays
of `C(M)` at `(d_N, M) = (2, 4)`, `(2, 5)` and `(1, 3)`, and at other
phases the run law need not hold); arbitrarily long finite runs exist as
residue classes ((C1) at each `s`); and no
fixed-modulus automaton can decide sustainment (the digits of `σ` are
unbounded data) — the standing precision-growth obstruction, now with its
exact extremal structure.

## 3. THEOREM: no all-odd tail is eventually constant depth 2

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
`x = -c'/3^v` with `gcd(c', 3) = 1`, `0 < c' < 3^v` (each digit shift
sends the numerator `c` to `(c + d_0 3^M)/8`, which stays in `(0, 3^M)`;
equivalently, the block `D` of a purely periodic stream satisfies
`0 ≤ D < 8^p`), the shifted tails are `x_k = -c'_k/3^v` with
`c'_k = c'·8^{-k} mod 3^v` reduced into `(0, 3^v)` —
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
- *Twin:* the twin's deposit is `-1` (`2^e b^- = 3^d b^- - 1 + j^- P'`),
  with `A^- = 3^d b^- - 1 = 3^d(P_N - b_N) - 1 = P_{N+1} - A_N`, so the
  twin shift coordinate is exactly `u^- = -A^-/P_{N+1} = -1 - u`; the
  plus-lane argument does not transport unchanged, and no twin claim is
  made (plus-lane-only, per the FLOOR calibration). The formula
  `u^- ≡ -u - 2/P_{N+1}`, with the twin sustaining constant read as
  `8·3^{-M}` shifted by that offset, is refuted as stated: it differs
  from the true `u^-` by the odd 2-adic unit `(2 - P_{N+1})/P_{N+1}`
  and already disagrees modulo 2 (word `(1,1)`: `u = -4/9`,
  `u^- = -5/9`, formula `2/9`). Nothing else on this page consumes a
  twin coordinate.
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
ledger (development records not retained in this tree), a depth-1 move
jumps κ by up to **+9** in a development sample whose recorded histogram
(Δκ ≤ 0: 226, +1: 58, +2: 32, ≥+3: 27) totals 343 moves against its
stated 312 states, a discrepancy the unretained records cannot resolve;
the load-bearing datum, a depth-1 jump ≥ +3, is reproduced by the filed
gate on 5 of its word's 144 odd orbit states; and the jump size is
structurally unbounded (a depth-1 shift can align `u` with a deep `C(M)`
cylinder). **Brick:** any (H)-mechanism on this coordinate
must bound the *frequency* of large capital injections, not their size —
i.e. it must bound how often the depth-1 map can land in the exponentially
thin sets `{κ ≥ k}` (relative Haar measure `2^{-k}` among even states
per (C1)), which is a recurrence statement, not a one-step bound.

## 5. The periodic-pattern bridge (corrected law, candidate proof; successor filed)

The same reverse construction runs for any eventually periodic depth
pattern `π = (d_0, …, d_{L-1})`: with `Δ = Σ d_i`, `S = L + Δ`,
`s_i = Σ_{j<i} (1 + d_j)` and the affine numerator

    C_0 = 0,   C_{i+1} = 3^{d_i} C_i + 2^{s_{i+1}},   C_π := C_L,

the sustaining constant is the traveling point `z_π = C_π/(3^Δ - 2^S)`
(a 2-adic geometric sum of ratio `2^S/3^Δ`) at conductor exponent 0; at
exponent `M` it is `u*_π(M) = 3^{-M} z_π`, as section 6 writes it; and
its reduced denominator is

    M_π = |3^Δ - 2^S| / gcd(C_π, |3^Δ - 2^S|)

— **not**, in general, the full composite conductor `|3^Δ - 2^S|` of
the [[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]/window
program. The universal full-denominator law is **disproved by explicit
witness**: the primitive supercritical `π = (1,1,2,2,2,2,2,2)` has
`C_π = 49350364`, `F = 3^14 - 2^22 = 588665 = 5·7·11^2·139`,
`gcd = 7`, reduced `7050052/84095` (earlier cancellations: first
nonconstant `(1,2,1,2)`, `gcd = 59`; first primitive `(1,1,2,2,2)`,
`gcd = 7`, both subcritical). Every periodic-pattern statement must be
posed at `M_π`, never at `3^Δ - 2^S`. The reduced numerator of the digit
variable `(u − u*_π(M))/2 = −(A(3^Δ − 2^S) + C_π)/(2(3^Δ − 2^S)·3^M)`
moreover lies in the single `⟨3⟩`-coset `(C_π/(2G))⟨3⟩` of `(Z/M_π)^*`
(`G = gcd(C_π, |3^Δ - 2^S|)`), an orbit-invariant constraint since
`2^S ≡ 3^Δ (mod 3^Δ - 2^S)`.

The full digit-window successor is PP-COS-ESC: every reachable
`⟨2^S⟩`-coset in a divisor of `M_π·3^M` must hit the complement of
the mixed-radix digit window. The `(2,2,2,1)` point remains the valid
instance it was: `gcd(C_π, 139) = 1`, so `M_π = 139 = 3^7 - 2^11`,
`ord(2^{11} mod 139) = 138` (a primitive root), and
`-1 ∈ ⟨2^{11}⟩ mod 139` (machine-verified; the filed gate re-runs the
probe at both moduli `139` and `139·3^4`). It is **not**
pattern-uniform: for `π = (1,2,2,2,2)`, `M_π = 3299` is prime with
`ord_{3299}(2^{14}) = 1649` odd, so `-1` is absent from `⟨2^{14}⟩`
and the §3(iv-v) symmetry does not transport. The successor is filed
as the sibling
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]]
lead: a counting principle replacing the `-1` involution, carrying
the prefix parameter `3^M` uniformly, with an author-recorded exact
sweep reporting zero survivors among the 2,508 primitive supercritical
patterns of periods 2 to 14 and the all-pattern residual stated as one
multiplicative-order import on L568's ladder.

## 6. The traveling-phase parity calculation (restricted candidate; the whole-pattern route is a failed approach)

**Restricted candidate theorem.** For the pattern `π = (1,2,2,2,2)`
(depth sum `Δ = 9`, total shift `S = L + Δ = 14`, reduced conductor
`M_π = 3299 = 3^9 − 2^14`, prime), the zero-boundary traveling
phase-zero point is `−26281/3299`. Since `ord_3299(3) = 1649` and
`gcd(9, 1649) = 1`, every full-period exponent progression
`D ↦ D + 9` reaches arbitrarily large `D ≡ 2 (mod 1649)`, and the least
canonical representative at exponent `D` is the integer `b_D` in
`(0, 3^D)` with `3299 b_D ≡ −26281 (mod 3^D)`, that is
`b_D = (t 3^D − 26281)/3299` with `t = [26281·3^{−D}]_{3299}` once
`3^D > 26281`; on that class `t = 2187`, odd, as is `26281`, so `b_D` is
EVEN, infinitely often along that slice. Small-`D` guard (load-bearing):
at `D = 2` the unreduced quotient is `−2` while the canonical residue is
`7`; the parity conclusion is used only at arbitrarily large
exponents in the same residue class, never at small `D`.

**Candidate death: do not promote this to a whole-pattern kill.** The
whole-pattern phase-parity route is DEAD. The traveling point is the
single all-zero-digit member of the sustaining family; a general
reachable state differs from it by a free mixed-radix digit stream
whose denominator carries the prefix factor `3^M`, and those digits
are precisely what decides sustainment. The identity

    (u − u*_π(M))/2 = −(A(3^Δ − B) + C_π)/(2(3^Δ − B)·3^M),   B = 2^S,

exhibits both missing variables (`A` and `3^M`) — the phase
computation controls the all-zero digit stream and nothing else. The
restricted zero-boundary-slice parity fact above stands at its
stated rung. Reopen only by lifting to the full `M_π·3^M` conductor —
which the orbit-cardinality mechanism
([[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]])
does by a different route that does not rehabilitate this one.

A bounded census through period length 21 (143,135 primitive
supercritical patterns) finds the same obstruction on every
zero-boundary traveling slice (computational evidence at exactly that
range). It samples no prefix data and must not be presented as
evidence for the whole-pattern theorem.

## Evidence

`evidence/main.py`: (U0)–(U3) against the definitional carry recurrence on
a fresh 300-letter word at 1536-bit precision; (C1) on 12 constructed
elements of `C(M)` sustaining 240 pure-depth-2 hops; (C2) 300 self-similar
hops of the traveling fixed point; (C3) against honest iteration on 300
random states and the test word's orbit states; the theorem legs
(`-1 = 8^{3^{v-2}} mod 3^v`, coset symmetry and half-interval exclusion for
`v = 2..9`, the tail-numerator coset trace, the `v = 0` digit failure); the
§4 refutation datum (a depth-1 κ-jump `≥ +3`; every depth-2 move spends
exactly 1); and the §5 probe. Exit 0 = green in the default interpreter
mode only: the checks are bare `assert`s, which `python -O` strips (see
the evidence index). Standard library, integers only.

## Current review

An earlier non-author adversarial disposition, scoped to sections 1 to 3 as
they stood on 2026-08-05, is retained at
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/verification_record|verification_record]]:
refuted-as-stated on the twin-coordinate display alone, while the plus-lane
core (the shift coordinate and its renewal, the exact sustaining set, the
capital formula and the theorem excluding eventually constant depth 2)
survived every attack; the corrected twin coordinate `u^- = -1 - u` and
its mod-2 witness are carried in the Fences above; that record asserted no
tier, and until the review below the page recorded itself as tier 0,
author-recorded, with named attack points awaiting a fresh audit.

The page as it stood on 2026-10-02 was re-reviewed blind, from an extraction
of this page and its evidence index kept outside the repository, by an
independent reviewer charged with refutation and then by a distinct grader;
the records are
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence/verify/rereview|rereview]]
and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/evidence/verify/rereview_grade|rereview_grade]],
and the grade's outcome is review status reviewed and research state closed
with outcome resolved. The section 3 theorem is refutation-failed in every
step, (i) to (v), with its one unstated bound `0 < c' < 3^v` written out
in step (ii); its inputs (U0) to (U3) and (C1) to (C3) of sections 1 and 2 are
refutation-failed by exact-rational and exhaustive legs structurally
different from the filed gate (every unit coset of `⟨8⟩` modulo `3^v` for
`v ≤ 8`; every odd state at conductor exponent `M ≤ 9`, all 4,373 with
finite capital); its only consumed result, (PT), was re-derived from the
conventions, and the classical primitive-root fact is proved for every `v`.
The arithmetic of sections 4 to 6 is refutation-failed: the depth-2 spend
of exactly 1 and the unbounded depth-1 jump; the traveling point and the
reduced conductor `M_π` with the witness `(1,1,2,2,2,2,2,2)` and the earlier
cancellations; the digit-variable coset; the `(2,2,2,1)` instance and the
non-uniform `(1,2,2,2,2)`; the restricted parity fact with its
small-`D` guard; the displayed identity; and the census count 143,135. Two
sentences were refuted-as-stated and are corrected above in the grade's
exact text: the section 2 remark reading the repunit family as the ray
`σ_k = 1` of `C(M)` without its conductor phase, true at
`(d_N, M) = (2, 3)` and phase-dependent elsewhere; and the section 4
histogram, whose bins total
343 moves against the stated 312 states, a discrepancy the unretained
records cannot resolve while the load-bearing jump `≥ +3` is reproduced by
the filed gate. The evidence program reran green in the default interpreter
mode, but every check is a bare `assert`, so a run under `python -O` prints
the same lines and exits 0 with no check performed; the Evidence section
and the evidence index say so, and the move of the checks to the shared
`tools.Checker` is owed program maintenance not executed by this review.
Landed as well, as the grade's suggested text: the exponent-0 reading of
`z_π` with `u*_π(M) = 3^{-M} z_π`; the digit variable named in the
`⟨3⟩`-coset sentence; the subcritical label on the earlier cancellations;
the sibling's sweep stated as an author-recorded count of 2,508 patterns
rather than a kill; the numerator bound in step (ii); the relative Haar
measure in section 4; and the explicit dictionary
`b_D = (t 3^D − 26281)/3299` in section 6. The lead is closed as resolved:
its named objective, the kill of eventually-constant-depth-2 all-odd tails
on the grammar, is reached by the section 3 theorem; the capital ledger
toward (H) is dead with its brick; the whole-pattern phase-parity route is
dead with its reopening condition; and the periodic-pattern bridge,
corrected to `M_π`, is handed to the sibling
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]]
lead. No tier is assigned by this review, and no claim's status changes.
