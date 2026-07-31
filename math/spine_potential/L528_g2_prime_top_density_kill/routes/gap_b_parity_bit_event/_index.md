---
name: spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event
desc: |
  GAP B reload-frequency pricing, and the capital decision boundary it
  exposes. The exact fuel ledger separates strict depth-2 rides from
  nonexact 22 resets and welds M2 to a reload-work demand of 3(2p*-1);
  the two-rail capital coordinate then decides every hop of the all-odd
  game except one cell -- the depth-2 continuation at capital 2 -- and
  GAP B is exactly that cell. The banked pure-2 cylinders live in it.
tags: []
sources: []
status: open
created: 2026-07-31T15:25:00Z
updated: 2026-07-31T15:21:56Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_b_parity_bit_event/evidence/_index|evidence/]]: main.py is the route's green gate (stdlib exact integers, Fraction bracketing for log2 3, ~35 s): the exact reload ledger recomputed from its definitions on the independently regrown 465/2,683 all-odd trees with every representative cross-checked against the carry recurrence, the demand constant c* bracketed by exact rationals, the capital decision boundary swept over 786,408 states with explicit capital-2 undecided witnesses, the zero-gain family regrown from its congruence through n = 128, the twin-rail mirror ledger, and four in-process mutations that must fire; exit 0 = green. util/ carries the capital-2 phase-compression checker -- a third disjoint code path for the (T3b) reading, three mutations via --mutation, run on demand.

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

1. Test whether R3's coset-symmetry mechanism transports to (C-cage): R3 kills
   the infinite pure-2 tail through the digit window and `-1 in <8> mod 3^v`,
   and (C-cage) is a new hard constraint on exactly that game.
2. Otherwise prove `X_n = o(n)` on the residual class and then price literal
   positive fuel gain below `c*`.
3. Re-run the exchange driver on any candidate inequality before theorem spend;
   the zero-gain family is the first mandatory red fixture.
