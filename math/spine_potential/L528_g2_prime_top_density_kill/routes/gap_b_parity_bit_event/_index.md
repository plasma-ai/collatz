---
name: spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event
desc: |
  GAP B reload-frequency pricing, the capital decision boundary, and the
  seed-window transfer. The exact fuel ledger welds M2 to a reload-work
  demand; the two-rail capital coordinate decides every all-odd hop
  except the capital-2 depth-2 cell -- exactly GAP B. The (T6) identity
  reads that cell off the fixed 2-adic seed (b_N even iff the next
  gap-window digit is 1), (T8) prices the target (supp(nu) infinite, two
  window disjuncts), (T9) measures the seed cost of all-odd survival.
  GAP B stays open: bar clause 1 is unmet by everything here.
tags: []
sources: []
status: open
created: 2026-07-31T15:25:00Z
updated: 2026-07-31T18:03:15Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/_index|evidence/]]: main.py is the route's green gate (stdlib exact integers, ~35 s): the reload ledger, the demand constant, the capital decision boundary with capital-2 witnesses, the zero-gain family, the twin-rail mirror, four in-process mutations; exit 0 = green. util/ carries the on-demand standalone probes: the (T3b) phase-compression checker, the (T6) transfer driver and its orbit-native auditor seed_window_audit (four mutations; also the (T9) census), the (T6b) red-fixture domain driver, the (T7) transport probe, extra_probes for the (T3)/(R2)/(C-cage) clauses and (T4) reachability, and the (T8) criticality-weld check.

***

**Status: open route, Tier 0 throughout. Every clause below is at the ladder
rung stated with it; nothing is promoted above the rung its evidence supports.
This page does not close GAP B.**

## Mechanism

On an all-odd window write the two **rails** of the deposit:

```text
c_i  = b_i + 1,   phi_i = v_2(c_i)      the plus rail (the +1 deposit's zero)
ct_i = b_i - 1,   psi_i = v_2(ct_i)     the twin rail (the -1 deposit's zero)
```

Substituting each into (PT) gives two exact hop laws with corner constants

```text
2^e c_{i+1}  = 3^d c_i  + j P' + kappa,       kappa  = 2^e + 1 - 3^d
2^e ct_{i+1} = 3^d ct_i + j P' + kappat,      kappat = 3^d + 1 - 2^e = 2 - kappa

kappa (2,3) = 0    kappa (2,2) = -4   kappa (1,3) = 6    kappa (1,2) = 2
kappat(1,2) = 0    kappat(1,3) = -4   kappat(2,2) = 6    kappat(2,3) = 2
```

Exactly two constants vanish, one per rail. `kappa(2,3) = 0` makes a `j = 0`
depth-2 -> depth-2 hop an exact **plus ride**, `8 c_{i+1} = 9 c_i`, spending
three plus-rail bits. `kappat(1,2) = 0` makes a `j = 0` depth-1 -> depth-1 hop
an exact **twin ride**, `4 ct_{i+1} = 3 ct_i`, spending two twin-rail bits; its
fixed point `b = 1` is the known constant-depth-1 all-odd survivor. For odd
`b != +-1`, `phi + psi = v_2(b^2-1) >= 3` and `min(phi,psi) = 1`, so exactly one
rail is funded; write the **capital** `mu = max(phi,psi) = phi + psi - 1 >= 2`.

## (T1) The exact reload ledger

**Ladder rung: candidate proof awaiting adversarial audit.**

With `R` exact plus rides, `X` nonexact 22 resets, `K` and `L` the positive
gain and leakage of `phi` over non-ride hops, `T` the driving depth-2 letters
among `n` hops, `A` the adjacent 22 pairs, `N11` the adjacent 11 pairs, and
`delta = 1{d_n=2} - 1{d_0=2}`:

```text
3R = phi_0 - phi_n + K - L,     A = 2T - n + N11 + delta,     A = R + X,
W := K + 3X = 3A - phi_0 + phi_n + L,     W >= 3(2T-n-1) - phi_0 + 1.
```

The proof is the telescoping of the ride law against the signed non-ride
changes, plus an exact two-letter count. No distribution, periodicity, or
fixed-modulus closure enters. `3X` is not renamed fuel: it is the exact
three-bit bookkeeping substitute a nonzero correction supplies on a 22 hop, and
omitting it is the defect in the naive demand composition.

## (T2) What M2 actually demands

**Ladder rung: candidate proof awaiting adversarial audit.**

Composing (T1) with M2's floor `p > p* - (m_0+2)/((log_2 3 - 1) n)` gives, on
any hypothetical all-odd supercritical tail measured by prefixes from one fixed
onset,

```text
liminf_n W_n / n  >=  c* := 3(2 p* - 1) = 3(5 - 3 log_2 3)/(log_2 3 - 1)
                          = 1.2570677481087286...
```

and only `K_n/n >= c* - 3 X_n/n - o(1)` for literal fuel income. **The sentence
"high depth-2 density forces linear positive fuel gain" does not follow** from
(T1) + M2. The banked long-horizon all-odd ceiling near 0.50 is still roughly
0.18--0.21 below `p* = 0.70951...`, but this ledger does not convert that
measured slack into a theorem.

## (T3) The capital decision boundary

**Ladder rung: candidate proof awaiting adversarial audit** (the decided half
is elementary `v_2` algebra; the undecided half is settled by explicit
witnesses).

Let `M = D_{N+1}`. On the filed grammar, requiring the next representative odd:

- **(E1)** the parity of the **depth-1 child** is a function of
  `(d_N, M mod 2, phi_N, psi_N)` at every capital -- a 40-row table;
- **(E2)** the parity of the **depth-2 child** is a function of the same key at
  every capital `mu_N >= 3`, and when `phi_N >= 3` of `(d_N, phi_N)` alone;
- **(E3)** at capital `mu_N = 2` -- that is `b_N = 3, 5, 11, 13 (mod 16)` --
  the parity of the depth-2 child is a function of **no** capital datum;
- **(E4)** (T1)'s counters split exactly along the boundary:
  `R = #{i : d_i = 2, phi_i >= 4}` and `X = #{i : d_i = d_{i+1} = 2, phi_i <= 2}`.

The load-bearing decided clauses:

```text
d=2, phi>=4 : 8 | 9c forces j=0 -> the depth-2 child is an exact ride with
              phi' = phi - 3; the depth-1 child is even.  d'=2 is FORCED.
d=2, phi==3 : both children even.  The state is DEAD.
d=1, phi>=4 : v_2(jP'+6) = 3 exactly, so the depth-2 child is even; the
              depth-1 child is odd iff M is odd, and then phi' = 1 exactly.
d=1, psi>=3 : j=0, an exact twin ride, psi' = psi - 2.
d=1, psi==2 : the depth-1 child is even, so d'=2 is FORCED.
```

Two corollaries:

- **(C-mod3)** on an all-odd window, `3` never divides `v_2(b_i+1)` at a
  depth-2 letter -- the forced ride chain would descend onto the dead cell
  `phi = 3`. Equivalently a depth-2 letter with `phi >= 4` forces the next
  `floor(phi/3)` letters to be 2.
- **(C-cage)** at every index with `d_i = d_{i+1} = 2`, either `phi_i >= 4` (a
  forced exact ride) or `(phi_i, psi_i)` is one of `(2,1), (1,2), (1,3)`, i.e.
  `v_2(b_i^2 - 1)` is 3 or 4. A pure-depth-2 all-odd run is caged at capital
  `<= 3` off its rides.

Every clause specialises to a row of M1's filed mod-16 census; the increment is
that the clauses are **uniform in the capital** (the census truncates at mod 16
and lumps every `phi >= 4` into one cell) and give the **exact successor
capital**, from which the chain law and (C-mod3) follow. (C-mod3) is an
infinite family of dead cylinders at unbounded modulus; it is consistent with
the banked brick that mod-`2^k` relaxed automata bound exactly 1 at every `k`.

## (T3b) Where the parity risk lives -- the capital-2 reading

**Ladder rung: candidate proof awaiting adversarial audit** (complete `v_2`
case analysis over the 16 odd `(d, b mod 16)` rows; every clause is a
regrouping of M1's banked 32-cell census
([[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]),
whose table already banks the mod-2 conductor-phase collapse).

The census, read in the rail coordinate at depth-2 letters (`d = 2`), splits
the 22-continuation game into exactly four regimes:

```text
b mod 16 = 15  (phi >= 4) : ride       -- continuation FORCED (child odd)
b mod 16 =  7  (phi  = 3) : dead cell  -- both children even
b mod 16 =  9  (psi  = 3) : FREE       -- depth-2 child odd at BOTH phases
b mod 16 =  1  (psi >= 4) : CLOSED     -- depth-2 child even at BOTH phases
b mod 16 = 3,5,11,13 (capital 2)       -- the only cells where parity risk exists
```

Consequences, each exact:

- **(R1) The decided `X` traffic is risk-free.** Every non-ride 22 hop at
  capital 3 sits at `psi = 3` (`b = 9 mod 16`), where the depth-2 child is odd
  at both conductor phases — steering there costs the adversary no parity
  event. On the pinned words this is 35 of 96 and 162 of 472 `X` hops. All
  parity risk in the 22 channel is confined to the capital-2 cells: the
  one-parity-bit event of the door, on 22 traffic, can fire **only** at
  `b = 3, 5, 11, 13 (mod 16)`.
- **(R2) The rail-bit law.** At capital 2 write `beta` for bit 3 of the funded
  rail (`beta = bit_3(b+1)` when `phi = 2`, i.e. `b = 11 mod 16` gives
  `beta = 1`; `beta = bit_3(b-1)` when `psi = 2`, i.e. `b = 13 mod 16` gives
  `beta = 1`). Then the depth-2 child is odd exactly when
  - `psi = 2` (either driving depth): `beta = 1`;
  - `phi = 2`, `d = 1`: `beta = 1`;
  - `phi = 2`, `d = 2`: `beta + M = 1 (mod 2)` — the one cell where the
    conductor phase enters.

  The door's "one parity bit per hop" is, on the 22 channel, literally this
  bit: the funded rail's fourth bit, XOR the phase bit in the plus-funded
  driving-depth-2 cell.

- **(R3) The twin-funded exit asymmetry.** At `phi = 2` (`b = 3, 11 mod 16`,
  `d = 2`) the depth-1 child is odd at both phases — a failed 22 continuation
  always has the depth-1 exit. At `psi = 2` the depth-1 child is odd only at
  `M` odd (`b = 5 mod 16` at `M` even is M1's dead cell): a 22 run standing at
  `psi = 2, beta = 0` with `M` even **dies outright**.
- **(R4) The zero-gain family is constant-cell.** On the (T4) family,
  `3^{D+2i} mod 8` is constant in `i`, so `b_i mod 16` is constant: `D` even
  gives `b_i = 13 (mod 16)` (the `psi = 2` risk cell held at `beta = 1`
  forever), `D` odd gives `b_i = 9 (mod 16)` (the free channel forever). The
  extremal object holds one cell of the census for its whole life — the
  sharpest form of "the family sits where the capital coordinate cannot see."

**What this does not give.** The `beta` stream at successive capital-2 visits
is decided `e + 4` bits deep per hop (PT's nonclosure), and the banked brick —
mod-`2^k` relaxed automata bound exactly 1 at every `k` — already excludes any
finite-depth constraint on it: the census regrouped this way makes M1's
criticality visible by inspection (at either phase, each driving depth has
exactly 4 of 8 odd rows admissible per letter, mean offspring exactly 1), and
it relocates nothing quantifier-shaped. The open theorem is unchanged; what
sharpens is its target: price the `beta` stream at capital-2 22 hops,
pointwise, on the adaptive aperiodic class.

Corroboration on a third disjoint code path (raw PT arithmetic, neither
gate leg reused): `evidence/util/mod2_phase_compression_check.py`. Run from
this directory:

```sh
python3 evidence/util/mod2_phase_compression_check.py
```

Printed: `MOD2 PHASE COMPRESSION PASS`, 786,408 states (12 conductor
exponents x 2 depths x 32,767 odd `b`); the phase-dependent depth-2 rows are
exactly the four `v_2(A) = 2` rows `(1,1), (1,9), (2,3), (2,11)`. Three
mutations fire (`--mutation` flag; exit 1, no acceptance JSON), red inputs:
`phase_blind` (`b=3, d=2, D=11`), `coarse_mod8` (`b=9, d=1, D=11`),
`delete_plus_one` (`b=9, d=1, D=11`).

## (T4) The exact-balance obstruction, and where GAP B lives

**Ladder rung: failed approach and the obstruction it revealed**, carried by an
explicit witness family.

`W = 3A - phi_0 + phi_n + L` is an **identity**. An upper bound on `W` is
therefore a stronger accounting reformulation of the desired adjacency bound,
not a reduction to an independently scarce resource.

The banked repunit/`C(M)` finite pure-depth-2 cylinders make this exact. For
every finite `n`, setting `s = n+2`, `q_r = (8^r - 1)/7`, `K0 = 3s+1`, any `D`
with `3^D > 2^{K0}`, and `b_0 = -1 - 2*3^D*q_s (mod 2^{K0})`, the next `n`
prescribed depth-2 hops satisfy `phi_i = 1` and `j_i = 2`, hence

```text
p = 1,   R = K = L = 0,   X = A = n,   W = 3n.
```

Existence of the cylinders is banked ground; the ledger reading is the
increment: **correction steering pays the whole finite-window demand at zero
literal fuel gain**, at three times the required rate. The state is local to
PT, its `D` and `b_0` depend on `n`, and reachability from the fixed corner
origin is **not** asserted; it is neither an infinite-word counterexample nor
in tension with the banked R3 theorem.

(T3) says why this family is not an accident of the ledger coordinate: it sits
at `phi == 1` with twin capital exactly 3 (or exactly 2) at every index --
**inside (E3)'s undecided cell and its capital-3 neighbour**, where every
decided clause is vacuous or permissive. Consequently:

> **Brick (prose judgment).** No GAP B argument whose only dynamical input is a
> forcing or dead-cylinder law conditioned on rail capital can prove the
> density ceiling (H). Strengthening the capital law in either rail does not
> reach the witness family.

This sharpens "X is unpriced" into "**X is exactly the undecided depth-2
traffic**". Measured split on the pinned words:

| word | hops | depth-2 letters | R (decided rides) | X at capital 3 (decided) | X at capital 2 (undecided) |
|---|---:|---:|---:|---:|---:|
| constrained deepest | 464 | 242 | 32 | 35 | 61 |
| unconstrained deepest | 2682 | 1316 | 160 | 162 | 310 |

## (T5) The twin-rail mirror ledger, and why it cannot bite

**Ladder rung: candidate proof awaiting adversarial audit** for the identity;
**failed approach and the obstruction it revealed** for the verdict.

`kappat(1,2) = 0` gives the mirror telescoping on the twin rail,

```text
2 R- = psi_0 - psi_n + K- - L-,        N11 = R- + X-,
R- = #{d_i = d_{i+1} = 1, psi_i >= 3},  X- = #{d_i = d_{i+1} = 1, psi_i = 1},
```

the counter identification coming from (T3): `psi = 2` at a depth-1 letter
forces `d' = 2`, so it is never an 11 hop. Pointwise `min(phi,psi) = 1`, so
**the two rails are never funded at the same index** -- the adversary cannot
ride both.

It supplies no density bound, for two independent reasons. Since `A <= T`
(each 22 pair consumes a distinct depth-2 letter),
`N11/n = A/n - 2T/n + 1 - delta/n <= 1 - p`, so above `p*` the mirror ledger
governs under `1 - p* = 0.29049...` of the word while the demand it would have
to contradict lies on the depth-2 traffic. And on the zero-gain family
`N11 = 0` outright: the mirror ledger is **empty** on exactly the object that
kills the route. Recorded so the probe is not re-walked.

## (T6) The parity bit is a seed digit: the DICT/GAP-B window transfer

**Ladder rung: candidate proof awaiting adversarial audit.**

On a gap-one block word `1^{d_0} 0 1^{d_1} 0 ...` put
`D_N = sum_{i<N} d_i`, `L_N = sum_{i<N}(d_i+1)`, `P_N = 3^{D_N}`, and let
`c_N` be the shortcut carry (`c_0 = 0`,
`c_{N+1} = 3^{d_N} c_N + 2^{L_N}(3^{d_N} - 2^{d_N})`), so that the endpoint at
tape time `L_N` of a seed `n` in the prefix cylinder is `(P_N n + c_N)/2^{L_N}`. Let
`n_N` be DICT's plain cylinder minimum, `n_N^+ = n_N + t_N 2^{L_N}` its augmented
minimum, `x_N^min` the plain endpoint, and `G_N = (P_N n_N^+ + c_N + 2^{L_N})
/ 2^{L_N + d_N}` the augmented endpoint mantissa
([[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
item 5, DICT/N1, tier 0). Then, with the band clock of
[[spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/_index|parity_transfer_law]]:

```text
(clock weld)   L_N + d_N = d_0 + H_N
(carry weld)   c_N = P_N + 2^{d_0} C_N - 2^{L_N}
(transfer)     b_N = G_N = (x_N^min + 1 + P_N t_N) / 2^{d_N}
(parity)       b_N even  <=>  s_N = bit_{L_N + d_N}(nu) = 1
```

where `s_N in {0,1}` is the seed's single digit in the gap window immediately
following the odd-run window that codes `t_N` (N1's window split
`u_N = t_N + 2^{d_N} s_N`). The proof is four elementary steps, each pointwise on
arbitrary adaptive words: the two welds by induction (the carry weld's step is
exactly the clock weld); the augmented congruence reduced by the carry weld gives
`G_N = C_N 2^{-H_N} (mod P_N)`; the no-wrap step is the all-low endpoint bound
`0 <= a_k < 3^{o_k}` at `k = L_N + d_N` together with `3` not dividing `C_N`,
giving `0 < G_N < P_N` and hence `b_N = G_N`; and the parity step reads the
endpoint `3^{d_N}(G_N + P_N s_N) - 1` of the next cylinder minimum, which is even
because the odd run ends there.

**What it is not.** It is an identity, not a frequency theorem. It reconstructs
every `b_N`, hence the rail valuations `phi_N`, `psi_N` and every (T1) counter
`R, X, K, L, W = K + 3X`, and supplies no upper bound on `W`. An all-odd tail
(`b_N` odd eventually) becomes exactly a fixed-origin digit-avoidance tail
(`s_N = 0` eventually): the parity event is relocated, not priced.

**Prior art, stated plainly.** The parity half is a specialization of the filed
tier-0 THEOREM D of
[[spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/_index|all_low_endpoint_transport]]
(`bit_N(nu(w)) = (a_N + omega_N) mod 2`, candidate proof) at a gap letter. The
increment on this page is the DICT/GAP-B weld — the two welds, `b_N = G_N` in
DICT's augmented-mantissa coordinate, and the `t_N`/`s_N` window bookkeeping that
names which digit decides. No priority is claimed.

**Sign, twin, ghost, wall.** The `+1` of `3x+1` enters as `x_N^min + 1`; the
zero-shift locus is `x_N^min = -1 (mod 2^{d_N})`. The `3x-1` twin uses
`x_N^min - 1` and moves the locus to `+1`: the identity does not survive the sign
flip (the `flip_plus_to_minus` and `twin_minus_one` mutations both break at
`b_N = G_N`), so nothing transports unchanged to the twin's realized cycles.
Before parity reduction `G_N` is one affine endpoint/carry quotient, so its
cycle-side `S`-degree is at most 1: the carry-collapse test of
`wiki/approach_vetting.md` pre-kills any cycle-exclusion use, and the statement is
deliberately a nonclosed fixed-origin digit identity making no cycle-side claim.
The L34 ghost has no integral shortcut carry, hence no augmented minimum and no
`nu` window — it exits before the first congruence. The identity is pointwise and
uses no averaging, fixed modulus, or periodic profile, so the L260/L261 aperiodic
bulk is left wholly to the unproved support statement below; no periodic-core
conclusion is advertised.

**The exact remaining obligation.** GAP B is now: *every residual enemy seed has a
`1`-digit at infinitely many gap positions* — equivalently, an all-odd dodger has
`supp(nu)` eventually inside its own parity-1 positions. No banked theorem
excludes that self-aligned class; N5's obstruction on
[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
(digit geometry alone cannot close it; a proof must consume NT) applies verbatim.
See (T8) for what this costs the door's target.

**The page's own clauses, reconfirmed on this coordinate.** (T3), (R2) and
(C-cage) are derived on this page by `v_2` algebra on the rail recurrence. Reading
every child parity instead as a gap digit — this section's identity — and asserting
the two answers equal at every state, all fixed-origin `{1,2}` words to 12 blocks
(8,188 states) satisfy every clause with no exception: 242 rides with
`phi' = phi - 3` and even depth-1 child, 271 dead cells, 265 `d=1, phi>=4` states
with the depth-1 child odd exactly at `M` odd and `phi' = 1`, 515 `psi`-side states,
984 inhabited caged 22 continuations with `phi >= 4` or `v_2(b^2-1) in {3,4}`, and
1,965 capital-2 rows obeying (R2) including the conductor-phase cell. Mutations
`ride_drop_is_two` and `cage_valuation_five` fire. Two disjoint derivations of the
same clause set is chain hygiene, not a tier; it rules out a misalignment between
this coordinate and the rail coordinate it welds to.
(`evidence/util/extra_probes.py`.)

**Evidence.** `evidence/util/parity_window_transfer.py`: 5,732 exact prefix states
on 562 words, 728 adaptive all-odd states, 1,130 capital-2 states, three mutations
firing (break the augmented congruence, shift the window offset left, flip
`x+1` to the twin's `x-1`); exit 0. Independent fourth path
`evidence/util/seed_window_audit.py`: 1,225 orbit-native states on 505 integer and
2-adic seeds (408 of them with `b_N` even, so both parities are exercised) plus
952 states on eight prescribed words to 120 blocks, and 120,800 tape positions of
the endpoint law with the all-low bound; four mutations firing
(`window_offset_left`, `twin_minus_one`, `parity_not_complemented`,
`t_window_bit`); exit 0.

## (T6b) The zero-gain family is domain-decoupled from the seed coordinate

**Ladder rung: candidate proof awaiting adversarial audit** (a domain verdict).

(T4)'s zero-gain family specifies a local PT state `(D, b_0 mod 2^{K0})` and a
finite future; DICT's `nu` requires a fixed-origin prefix, the clocks `H, C`, and
a whole-word completion. The family supplies none of these — (T4) itself does not
assert reachability from the corner origin — so the fixture has no `nu` and no
`t`-window support to read: it is neither `t`-visible nor `t`-invisible, it is
outside the coordinate's domain. Consequently **the capital-blindness brick is not
extended by this leg**, and the family remains a valid red fixture for
local-capital mechanisms only.

Regrown from congruence (13) (`s = n+2`, `q_r = (8^r-1)/7`, `K0 = 3s+1`, least `D`
with `3^D > 2^{K0}`, `b_0 = -1 - 2*3^D q_s mod 2^{K0}`): `n = 8` gives `D = 20`,
`K0 = 31`, `b_0 = 382657357`; `n = 64` gives `D = 126`, `K0 = 199`,
`b_0 = 259510285020820795287347877893488978095341424008398642211709`. Both sit at
`b = 13 (mod 16)`, `phi = 1`, `psi = 2` — (R4)'s cell — and every prescribed local
hop has `b` odd, `phi = 1`, `j = 2`.

The tempting substitution of the canonical pure-depth-2 completion changes the
object: the fixed-origin word `(110)^infinity` is realized by `nu = -5` (the
`-5 -> -7 -> -10` cycle) and has `b_N = 3^{D_N} - 1`, **even** at every `N >= 1`,
not (T4)'s odd target. That is banked R3 read in one line of the new coordinate:
`-5 = ...1111011` carries a `1`-digit at every gap position, so the parity event
fires at every stage of the constant-depth-2 word.

**Reopening condition, quantified (computational evidence).** An
origin/reachability certificate for the family. (T4) admits ANY `D` with
`3^D > 2^{K0}`; sweeping every fixed-origin `{1,2}` word at the least admissible
`D`, and at the two `D` above it for `n <= 10`, over `n = 2..12` gives **0 hits in
1,346,557 words across 29 `(n,D)` cells**, testing the congruence
`b = b_0 (mod 2^{K0})` and not merely equality (at `n = 8`, `D = 20` that is all
`F_21 = 10,946` compositions of 20, reproducing the (T6b) driver). Each cell
carries a positive control — a genuinely reachable `b` re-found by the same sweep —
and the red-control mutation `sweep_target_reachable` fires, so the zeros are not a
search that finds nothing.

The limit is exact and says where a resurrection must look: the word supply
`F_{D+1} ~ phi^D` covers `2^{K0}` residue classes only once
`D >= K0 / log2(phi) = 1.440 K0`, while the family needs only
`D > K0 / log2(3) = 0.631 K0`. Every cell swept lies in the window
`0.631 K0 < D < 1.440 K0` where counting forbids a hit and the sweep confirms
none; above `1.440 K0` counting no longer forbids one and nothing here tests it.
**Consequence:** a local-capital mechanism is still walled by (T4), but a
fixed-origin/seed-coordinate mechanism is not walled by it in that window — the
family is not blind to the new coordinate, it is out of its range.

## (T7) R3's coset symmetry does not transport to (C-cage)

**Ladder rung: failed approach and the obstruction it revealed** (witness plus
mechanism); the universal form is **prose judgment**.

The exact fixed-origin all-odd prefix with depths `(1,1,1,1,2,2,1)` has band
representatives `1, 1, 1, 41, 593, 4615`. Its `41 -> 593` hop is a non-ride 22 hop
with `v_2(41^2 - 1) = 4`, so it sits inside (C-cage); with
`u = -(3^d b + 1)/3^{D+d}` and `y = (u - 8*3^{-M})/2`, that hop obeys R3's radix
shift `y' = (y - sigma)/8` exactly, `sigma = 3`. The following depth-1 hop
`593 -> 4615` instead obeys

```text
y' = y/4 - 3^{-M}/2 - r/8,      r = u mod 4 = 2,
```

and the false base-8 step leaves the exact nonzero defect `-4619/26244`
(`26244 = 4*3^8`). The mechanism is structural: a depth-1 hop changes the radix
from 8 to 4 and injects a prefix-dependent source term, and (C-cage) constrains
only indices with `d_i = d_{i+1} = 2`, so it neither removes nor prices depth-1
hops. **No subclass is killed.** The stronger sentence "no eventually periodic
base-8 tail or fixed-denominator coset survives" is recorded as prose judgment,
not proved by this witness: a different normalization is the reopening condition.

**Evidence.** `evidence/util/c_cage_transport_probe.py`, exit 0; all five exact
facts above independently recomputed with `Fraction` arithmetic on a second code
path at CONVERGE.

## (T8) What GAP B's target costs, measured against what the kill needs

**Ladder rung: proved, at the rung of its weakest input** — (T6)'s identity
(candidate proof, this page) and DICT's realizability IFF (tier 0, candidate
proof, on
[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
item 5, read live). The underlying 2-adic parity-vector bijection is classical
(Bernstein-Lagarias) and is cited, not claimed.

Let `w` be a residual enemy word and `nu` its 2-adic seed; `supp(nu)` its 1-digit
positions, `supp(w)` its parity-1 (odd-run) positions, the gap positions their
complement inside the tape.

```text
(a)  (T6):   b_N even at infinitely many N   <=>  supp(nu) meets the GAP positions i.o.
(b)  DICT:   w has a positive-integer realizer  <=>  supp(nu) is finite
(c)  a,b:    b_N even i.o.  =>  supp(nu) infinite  =>  w carries no orbit
(d)  N1:     t_j != 0 at some j  <=>  supp(nu) meets supp(w)
```

Three consequences, each exact:

- **(T8a) The banked sufficiency certificate has a second, disjoint proof.** (c)
  derives it with no Archimedean step: no margin account, no `S_N`, no
  `m_0 + S_N >= 2^{H_N}`. The door's one-line certificate and this one share no
  step, so the certificate no longer rests on a single derivation. Corroboration,
  not a new theorem.
- **(T8b) The minimal sufficient target is `supp(nu)` infinite, and GAP B is one
  of its two window disjuncts.** By (a) GAP B is the GAP-window disjunct; by (d)
  the pincer's open `t_j != 0` i.o. lead is the ODD-RUN-window disjunct. Either
  disjunct closes the door on `w`; the disjunction is strictly weaker than either.
  The two lanes are therefore not alternatives to be raced — they are the two
  halves of one criterion, and the criterion itself is the cheapest true target.
- **(T8c) GAP B's own statement is not necessary for the kill, and which stronger
  thing it is depends on a class reading the door has not fixed.** A seed with
  infinitely many 1-digits all inside its odd-run windows kills `w` by (b) while
  leaving `b_N` odd at every `N`: on such a word the door's "i.o." form is FALSE
  while L528's kill on that word is already achieved, and if that word's depth-2
  density additionally reaches `p*` — the density form's own hypothesis, not
  automatic — the density form is false as well. Hence:
  - read over WORDS (the door's literal phrasing, realization being what is
    refuted), GAP B is a priori strictly stronger than the kill, with the excess
    exactly the self-aligned non-integral class. Inhabitedness of that class at
    density `>= p*` is OPEN — (T9)'s exhaustive census exhibits no witness — so
    "strictly" is conditional and "not necessary" is unconditional;
  - read over REALIZABLE words only, every member has `nu` a nonnegative integer,
    so `supp(nu)` is finite, so by (a) `b_N` is odd for all large `N` on every
    member: GAP B's statement is false pointwise on its own class and is provable
    only by proving the class empty. In that reading GAP B *is* the kill, and the
    parity phrasing adds only a harder-looking surface.

**What this does not say.** It does not make GAP B false — no ghost word at
density `>= p*` is exhibited, and none may exist. It does not weaken (T6): the
identity is untouched. It does not touch GAP A, whose mod-8 branch criterion is a
different instrument on the same representatives.

### The criticality weld (exact, per-index)

**Ladder rung: proved (elementary algebra).** Honesty: the first
equivalence is very likely implicit in M2's own derivation of `p*` on
[[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
(it is where `p*` comes from); the tightness against N3's constant is on
no page (the constant `0.3690702...` appears only on
[[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]],
where `p*` never appears). Recorded as packaging, not discovery.

**The criticality weld (exact, per-index).** On gap-one words with
depths in {1,2}, with `k_j` the number of depth-2 blocks among the first
`j`, `D_j = j + k_j` and `N_j = 2j + k_j`, so for every block index `j`,
writing `λ = log₂3`:

```text
N_j < λ D_j   ⟺   k_j/j > p* = (2−λ)/(λ−1)   ⟺   j/N_j < 1 − 1/λ = 0.3690702…
```

(`N_j < λD_j ⟺ j(2−λ) < k_j(λ−1)`; `j/N_j = 1/(2 + k_j/j)` with
`2 + p* = λ/(λ−1)`; irrationality of `λ` excludes equality.) So the
door's density form, the NT clock condition, and N3's gap-position
tape-density constant are ONE inequality in three coordinates on this
grammar. Two consequences: N3's conclusion adds ZERO constraint against
the supercritical enemy — the enemy's gap tape density is below
`1 − 1/λ` automatically, and any pose "squeezing" M2's floor against
N3's bound is squeezing a tautology; and the density form of GAP B
translates into the seed coordinate with no slack — the enemy must place
its gap windows at tape density approaching `1 − 1/λ` from below while
its seed's 1-digits eventually avoid every one of them, i.e. the
avoidance set of the self-aligned class has explicit positive tape
density `≈ 0.369`.

(Exact check: `evidence/util/criticality_weld_check.py`, exit 0 -- the
equivalence is an identity in `lambda`, so the check exercises both ends
of the certified bracket `1054/665 < log2 3 < 485/306`.)

### Door-edit proposal (the parent's pen; staged here, radioed with this filing)

1. **Retune the door's posed target to the seed-support criterion with its two
   window disjuncts.** Replace "prove `b_N` is even infinitely often on every
   residual enemy word" as the *sole* target with: "prove `supp(nu)` is infinite
   on every residual enemy word — sufficient by DICT's realizability IFF — of
   which the GAP-window disjunct is GAP B (`b_N` even i.o., by the seed-window
   identity) and the odd-run-window disjunct is the pincer's `t_j != 0` i.o.
   lead." Both current lanes remain fundable; the disjunction becomes the bar's
   quantifier target, and a candidate proving either window passes clause 1.
2. **Fix the class reading in the bar.** State whether "residual enemy word"
   ranges over words (2-adic seeds included) or over realizable words only. In the
   seed coordinate the two readings differ sharply (see (T8c)), and the door's
   bar currently does not say which it means. This is a clarity defect the
   identity exposes, not a defect the identity creates.
3. **Record beside the 450-hop sustain brick that the sustain witnesses are
   seed-growing.** The brick's witnesses obstruct the parity form; with the
   realizability axis attached they are not near-enemies: in an exhaustive
   fixed-origin census to 400 blocks no all-odd stretch of 16+ blocks realized by
   a single integer carries a depth-2 letter ((T9)). The brick stands; what the
   note adds is that it walls the parity form and not the seed-support criterion.
4. **No brick is proposed for retirement, and nothing here is bar-passing.** GAP
   B stays OPEN; clause 1 is unmet by everything filed this iteration.

## (T9) The seed cost of all-odd survival: an exhaustive fixed-origin census

**Ladder rung: computational evidence** — exhaustive at ONE onset over a BOUNDED
horizon. By bar clause 1 this files as ground gained, never as progress toward the
quantifier; the brick that no fixed-horizon forcing lemma can be true class-level
(every finite all-odd word has its own integer realizer) applies to it in full.

(T6) makes the all-odd game a digit game: at a block-closing gap letter the seed
must spend a `1`-digit exactly when the least-residue endpoint is odd — exactly
when `b_N` is even. So the all-odd words are precisely the branches that never
spend a gap digit, and each branch carries its own running minimal realizer, so
the seed cost of survival is measured rather than estimated. Growing the
fixed-origin tree (`d in {1,2}`, gap one, corner origin) with no beam truncation
(maximum width 632 against a 5,000 cap, so every frontier below is the complete
set of all-odd words at that depth):

```text
blocks           50   100   150   200   250   300   350   400
surviving words  55   166   294   424   533   518   744   632
max depth-2    0.460 0.520 0.533 0.475 0.480 0.493 0.491 0.500
```

(width series from `--sample-every 50`; the width count is non-monotone — 744 at
350 against 632 at 400 — which is critical branching, not growth, and agrees with
(M1)'s exact "mean offspring 1")

- **Exact depth-2 ceiling.** Because each frontier is complete, the maximum
  depth-2 density over ALL all-odd words at each depth is exact: it stays in
  `[0.46, 0.534]` through 400 blocks (1,000 tape positions) and is 0.500 at 400 —
  never within 0.20 of `p* = 0.70951`. This reproduces the banked ~0.50 all-odd
  ceiling of
  [[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
  (M2) on an independent code path and in a new coordinate. The census carries no
  margin constraint, so it neither reproduces nor contradicts the margin tree's
  465-extinction; the tree here does not die.
- **Density costs seed bits.** The deepest high-density survivors have minimal
  realizers of 999 bits at tape length 1,000 (slope 0.999) with ~300 one-digits,
  all inside odd-run windows by construction; odd-run window occupancy is ~0.60,
  i.e. `t_j != 0` at about 60% of blocks.
- **The two enemy demands are measurably exclusive.** A `t`-free run of `r` blocks
  is `r` consecutive all-odd blocks realized by ONE fixed integer (the minimal
  realizer stands still), so `(r, local depth-2 density)` is the exact finite
  approximation to the enemy: an integer orbit staying all-odd at high depth-2
  density. Over the complete frontier at the sample depth (runs are counted on
  branches alive at that depth), the densest such run at each length:

  | integer-realized run length | densest local depth-2 density |
  |---|---|
  | `>= 8` blocks | 0.500 |
  | `>= 16` blocks | 0.000 |
  | `>= 32` blocks | 0.000 |
  | `>= 64` blocks | 0.000 |
  | `>= 128` blocks | 0.000 |

  Identical at all eight 50-block samples from 50 to 400 (the `>= 8` entry varies
  in `[0.0, 0.5]`; every longer entry is 0.0): **no stretch of 16 or more
  consecutive all-odd blocks realized by a single integer contains even one
  depth-2 letter.** Among survivors at density `>= 0.45`, the longest `t`-free
  tail is 3 to 7 blocks. The one long-quiet branch is the depth-1 corridor — the
  trivial cycle (`nu = 1`, `b_N = 1` forever).

- **The integer side, directly.** All 150,000 odd seeds below 300,000: all-odd
  gap-one run lengths are `0: 124795, 1: 16657, 2: 6211, 3: 1549, 4: 509, 5: 170,
  6: 52, 7: 35, 8: 6, 9: 6, 10: 6, 12: 1, 13: 2`, plus one outlier at 199 blocks —
  the seed `1`, depth-2 density 0. The densest run of at least 2 blocks is density
  1.0 over 2 blocks (seed 38,655).

**Reading, stated so it is not over-read.** The census says the enemy's two
demands — depth-2 density above `p*` (M2's supercriticality) and a minimal
realizer that stops growing (realizability) — do not co-occur anywhere in an
exhaustive fixed-origin census to 400 blocks, and it puts numbers on the
trade-off. It proves nothing class-level: one onset, one horizon, and the
finite-word realizer brick forbids promoting it. Its use is directional — it
locates the axis on which the class visibly pays as the **seed-growth axis**
(`t_j != 0` at ~60% of blocks on exactly the words whose gap digit is silent by
construction), which is (T8b)'s other disjunct.

**Anchors verified by the same probe** (both exact, both banked ground restated):
the trivial word (`nu = 1`, gap digits all 0, `b_N` odd forever) and the
constant-depth-2 word (`nu = -5`, gap digits all 1, `b_N = 3^{D_N} - 1` even at
every `N >= 1` — R3 in one line of the seed coordinate).

## Posed sub-problem

Prove, pointwise on the adaptive aperiodic all-odd class, an infinite
fixed-word coherence inequality forcing

```text
limsup_n (K_n + 3 X_n) / n  <  c*
```

or otherwise contradicting M2's density. The theorem must charge both large
fuel refills and nonexact 22 resets, and by (T4) it must reach the undecided
capital-2 cell: a bound on `K` alone leaves the three-bit steering channel
untouched, and no capital-conditioned law reaches it at all. An alternative
reopening is `X_n = o(n)` together with an independent cap on `K_n`.

**The sharpest current coordinate is (T6)'s.** The same open statement, in
the seed coordinate: *on every residual enemy word the fixed seed `nu` has a
`1`-digit at infinitely many gap positions* — or the density form via the
criticality weld: no seed whose `1`-digits eventually avoid its own gap
windows sustains `k_j/j >= p*`, where the avoidance set has tape density
approaching `1 - 1/log2(3) ~= 0.369` from below. By (T8) the minimal
sufficient target is weaker than either lane alone: `supp(nu)` infinite, of
which GAP B is the gap-window disjunct and the pincer's `t_j != 0` i.o. lead
the odd-run-window disjunct. N5's obstruction stands verbatim — digit
geometry alone cannot exclude the self-aligned class; a proof must consume
NT or the margin account.

## Evidence stood on

- [[spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/_index|parity_transfer_law]]
  carries the exact canonical correction law and its unbounded-precision rider;
  read its rung live.
- [[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
  carries M1's 32-cell census and M2's `p*` floor; the independent refutation
  attempt on M2 failed to refute it, which does not promote its rung here.
- [[spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill/_index|shift_coordinate_constant2_kill]]
  carries the pure-2 sustaining set `C(M)`, its own capital formula (pure-2
  sustainment length -- a different quantity from the rail capital above), and
  the R3 theorem excluding an eventually constant-2 all-odd tail.
- [[spine_potential/L528_g2_prime_top_density_kill/routes/parity_quota_extinction/_index|parity_quota_extinction]]
  carries the fuel table, the cone cap, and the standing reload-pricing gap.
- [[spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]
  carries the (E') sufficiency clause.
- [[spine_potential/L528_g2_prime_top_density_kill/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
  item 5 carries DICT (the augmented-minimum shift and the realizability IFF)
  and N1's seed-window split, the (T6)/(T8) seed side; tier 0, composed at
  tier 0.
- [[spine_potential/L529_no_divergent_orbit/leads/all_low_endpoint_transport/_index|all_low_endpoint_transport]]
  carries THEOREM D, whose gap-letter specialization is (T6)'s parity half;
  prior art, cited not re-claimed.
- L260/L261, L321, L146/L147, read live in `math/lemmas.md`, are wall and sign
  context; they are not silently promoted into proof edges.

## Instrument record

- **Would-deliver.** A class-level bound below `c*` proves the density form of
  GAP B and, with M2 and (E'), refutes positive realization on the residual
  class.
- **Reduction.** Not yet a reduction: (T1) is an exact accounting
  reformulation. (T3) *is* a reduction of the search space -- it localises the
  open bit to one named cell -- but (T4) shows that cell is precisely where the
  coordinate goes blind. It never reduces the problem to a finite automaton or
  a periodic core.
- **First increment.** The exact ledger, the corrected demand constant, the
  zero-gain steering obstruction, the two-rail decision boundary, and the
  capital-blindness brick, with exact drivers on two disjoint code paths.
- **Kill tests.** Delete the `+1`; charge the ride 2 bits instead of 3;
  classify every 22 hop as a ride; swap the two rails; place the decision
  boundary at capital 2. All fire.
- **Sign story.** The `+1` enters `A = 3^d b + 1` and selects `j`; the plus
  rail `b+1` has no positive zero, whereas the twin rail `b-1` realizes its
  zero at `b = 1`. Both rails are visible inside the plus lane, and the
  `rail_swap` mutation shows they are not interchangeable.

## Lens and wall duties

Completion pair `R x Z_2`, with `Z_3` at the conductor dock. Transfer carriers:
PT for the correction bit, the two rail recursions for reload work, M2 for
Archimedean demand. The strictness site is not an average carrier bias; it must
be an infinite coherence loss in the correction/refill stream at capital 2.

- **L260/L261.** Every identity here is pointwise on arbitrary adaptive words.
  The remaining supply theorem explicitly owns the adaptive aperiodic bulk; no
  periodic-profile conclusion is advertised.
- **Creature.** Word statistics survive, but the `3n + 5,077,565` 27-cycle
  disagrees with the `+1` value update at all 17 odd steps; the instrument
  consumes orbit/value/carry data, not word statistics.
- **Twin.** At `b = 1` the twin rail is infinite and rides forever while the
  plus rail is 1; the plus conclusion does not transport, and the twin rail is
  the excluded degenerate state of the decision table.
- **Ghost.** L34 exits at `2*6 != 3*4 + 1`, before an integral carry or a
  canonical representative exists.

## Fences

No equidistribution, Weyl, aggregate-density, or fixed-modulus closed-dynamics
step is licensed. One-hop M1 admission counts supply no occupation law; the
filed refuted-readings record supplies opposite transition completions with the
same admission table. The repunit and zero-gain families forbid consecutive-run
and bounded-horizon caps. The cone cap prices ride length, not reload
frequency. Any future proof must be a full-quantifier infinite-word coherence
theorem.

## What would sharpen this

1. A growth law for the minimal realizer `n_min(j)` on words holding
   `k_j/j >= p*` — the odd-run-window disjunct of (T8), exactly the axis
   where (T9) measures the class paying (`t_j != 0` at ~60% of blocks, seed
   bit-length slope ~1, and no integer-realized stretch of 16+ blocks
   carrying a single depth-2 letter). The sign site is the same
   `x^min + 1`; the wall pricing is inherited from (T6)'s pointwise form.
   (The R3-to-(C-cage) transport is dead as posed — (T7); reopening only
   with a normalization that survives depth-1 hops.)
2. Otherwise prove `X_n = o(n)` on the residual class and then price literal
   positive fuel gain below `c*`.
3. Re-run the exchange driver on any candidate inequality before theorem
   spend. The zero-gain family red fixture is for local-capital mechanisms
   only: it is outside the seed coordinate's domain ((T6b)), so a
   fixed-origin candidate's mandatory red fixtures are the trivial word
   (`nu = 1`) and the constant-depth-2 word (`nu = -5`) instead.
4. Deciding inhabitedness of the self-aligned non-integral class at density
   `>= p*` would settle which reading of the door's target is live ((T8c));
   it is an infinite-horizon question the census cannot touch.
