---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event
desc: |
  GAP B: the fuel/capital ledger, seed-window transfer, corner
  reduction and terminal 2-adic forecast coordinate. (T6)-(T16) read
  the parity bit as a seed digit, split the infinite-support target,
  price the deficit/repetition/integer/MAC/two-lane coordinates,
  give the local law and frozen-pin wall, refute the Lopez-Stoll
  bridge, weld p* to the deposit threshold and kill the unbounded
  window-excess subclass. Open at forecast-site nonstabilization;
  the lane is held terminal, not a wall.
tags: []
sources: []
status: open
created: 2026-07-31T15:25:00Z
updated: 2026-09-19T01:07:53Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/_index|evidence/]]: main.py is the green gate. util/ carries the primary exact probes for (T3b)-(T16), including T16's deposit-ledger and post-verification repair drivers with five mutation teeth, beside the corner-reduction bank's 14-tooth run_mutations battery for (T11)-(T13). verify/t16_salvage/ is the shared-nothing exact cylinder/carry/forecast and reduced-value audit with five discriminating witnesses. Every driver takes a scratch output destination; committed outputs carry no evidentiary weight.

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

**Ladder rung: candidate proof awaiting adversarial audit on the decided
clauses; exact-successor-capital consequence disproved.**  The batch
fresh-context verification's symbolic quotient-table attack (786,408 states)
preserved the decision boundary and funded-rail laws; the counterexample
below strikes the stronger successor-capital reading.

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

Every decided clause specializes to a row of M1's filed mod-16 census and is
**uniform in the funded rail's capital** (the census truncates at mod 16 and
lumps every `phi >= 4` into one cell).  The zero-constant ride laws give the
exact *funded-rail* successor valuation (`phi' = phi-3` on the plus ride and
`psi' = psi-2` on the twin ride), but they do not determine the other rail and
therefore do not determine the successor capital.  The chain law and (C-mod3)
use only the plus funded-rail law and survive unchanged.  (C-mod3) is an
infinite family of dead cylinders at unbounded modulus; it is consistent with
the banked brick that mod-`2^k` relaxed automata bound exactly 1 at every `k`.

**The batch verification's counterexample to exact successor capital.**
The fixed-origin words `(1,2,1,1)` at `N=2` and `(1,2,2,2,1,1)` at `N=4`
have respectively `(D,b,b')=(3,25,19)` and `(7,2185,1639)`.  They share the
displayed key `(d,M mod 2,phi,psi,d')=(1,0,1,3,1)`, and the funded twin rail
agrees exactly in both (`psi'=1=psi-2`), but their successor capitals are
respectively 2 and 3.  Thus the laws read the funded rail exactly while the
other rail can depend on deeper digits of `b' +/- 1`.  (Exact recomputation:
`evidence/util/verifier_counterexample_check.py`, 594 twin and 76 plus funded
rides in its exhaustive small-word range.)

## (T3b) Where the parity risk lives -- the capital-2 reading

**Ladder rung: candidate proof awaiting adversarial audit** (complete `v_2`
case analysis over the 16 odd `(d, b mod 16)` rows; every clause is a
regrouping of M1's banked 32-cell census
([[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]),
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
**inside (E3)'s undecided cell and its capital-3 neighbor**, where every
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

**Ladder rung: candidate proof at the rung of its tier-0 inputs
(custody-conditional).**  The identity consumes moved-corner DICT/N1,
endpoint transport, and THEOREM D's all-low endpoint bound as premises;
it does not close above their custody rung.

On a gap-one block word `1^{d_0} 0 1^{d_1} 0 ...` put
`D_N = sum_{i<N} d_i`, `L_N = sum_{i<N}(d_i+1)`, `P_N = 3^{D_N}`, and let
`c_N` be the shortcut carry (`c_0 = 0`,
`c_{N+1} = 3^{d_N} c_N + 2^{L_N}(3^{d_N} - 2^{d_N})`), so that the endpoint at
tape time `L_N` of a seed `n` in the prefix cylinder is `(P_N n + c_N)/2^{L_N}`. Let
`n_N` be DICT's plain cylinder minimum, `n_N^+ = n_N + t_N 2^{L_N}` its augmented
minimum, `x_N^min` the plain endpoint, and `G_N = (P_N n_N^+ + c_N + 2^{L_N})
/ 2^{L_N + d_N}` the augmented endpoint mantissa
([[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
item 5, DICT/N1, tier 0). Then, with the band clock of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/parity_transfer_law/_index|parity_transfer_law]]:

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
[[research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/_index|all_low_endpoint_transport]]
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
`docs/approach_vetting.md` pre-kills any cycle-exclusion use, and the statement is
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
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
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

**Batch-verification adjudication.**  The mathematical identity `b_N = G_N`,
the clock weld, and the parity criterion survived a structurally disjoint
6,152-row reverse enumeration, including the discriminating attack on the
bit at `L_N+d_N` versus either adjacent bit and both sign mutations.  That
enumeration is retained and runnable at
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_b_parity_bit_event/evidence/verify/six_claim_batch/_index|evidence/verify/six_claim_batch/]],
beside the symbolic ledger leg that produced the successor-capital
counterexample below.  The original
rung was nevertheless refuted on proof custody: DICT/N1, endpoint transport,
and THEOREM D's no-wrap bound are load-bearing tier-0 premises.  Agreement of
the filed code paths is corroboration, not N-fold bug-class independence,
because several share band/cylinder/endpoint kernels.  The repaired rung is
therefore custody-conditional at the rung of those inputs; every displayed
identity that survived is retained.  The door page's banked-ground paragraph
carries the corresponding correction.

On 2026-09-22 the literature coordinates recorded between (T14) and (T15)
corrected the consequence attributed to Lagarias's Periodicity Conjecture
from "no divergent trajectories at all" to the Divergent Trajectories
Conjecture for integer trajectories, the consequence the print states (page
18); the batch verification legs retained under `evidence/verify/` predate
that correction, which touches no theorem or evidence of this route.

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
path.

## (T8) What GAP B's target costs, measured against what the kill needs

**Ladder rung: proved, at the rung of its weakest input** — (T6)'s identity
(candidate proof, this page) and DICT's realizability IFF (tier 0, candidate
proof, on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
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
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
(it is where `p*` comes from); the tightness against N3's constant is on
no page (the constant `0.3690702...` appears only on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]],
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

### Door-edit proposal (staged here)

1. **Retune the door's posed target to the seed-support criterion with its two
   window disjuncts.** Replace "prove `b_N` is even infinitely often on every
   residual enemy word" as the *sole* target with: "prove `supp(nu)` is infinite
   on every residual enemy word — sufficient by DICT's realizability IFF — of
   which the GAP-window disjunct is GAP B (`b_N` even i.o., by the seed-window
   identity) and the odd-run-window disjunct is the pincer's `t_j != 0` i.o.
   lead." Both current lanes remain open; the disjunction becomes the bar's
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
   B stays OPEN; clause 1 is unmet by every package filed on this route.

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
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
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

### The deficit lemma — the census's object made combinatorial

**Ladder rung: candidate proof awaiting adversarial audit; Tier 0.** On an
all-odd word every gap digit vanishes (`s_i = 0`), so N1 collapses to
`n_{i+1} = n_i + 2^{N_i} t_i`, whence the closed form

```text
n_j = 1 + sum_{i<j} 2^{N_i} t_i,        0 <= t_i < 2^{d_i^+}.     (ALL-ODD-n)
```

> **Lemma (the deficit is the terminal zero-shift run).** Let `w` be an
> all-odd gap-one word and `i*` the last index below `j` with `t_{i*} != 0`
> (if none, `n_j = 1`). Then
>
> ```text
> N_{i*} + 1  <=  bitlength(n_j)  <=  N_{i*} + d_{i*}^+  <  N_{i*+1},
> ```
>
> so the deficit `N_j - bitlength(n_j)` is the tape length of the terminal
> zero-shift run `t_{i*+1} = ... = t_{j-1} = 0`, up to the last hit's own
> block length.
>
> *Proof.* By (ALL-ODD-n), `n_j = n_{i*+1}`. Lower bound: `t_{i*} >= 1` gives
> `n_j > 2^{N_{i*}}`. Upper bound: the induction `n_i <= 2^{N_i}` (base
> `n_0 = 1 = 2^{N_0}`; step
> `n_{i+1} = n_i + 2^{N_i} t_i <= 2^{N_i}(1 + t_i) <= 2^{N_i + d_i^+} <=
> 2^{N_{i+1}}`) gives
> `n_{i*+1} <= 2^{N_{i*}}(1 + t_{i*}) <= 2^{N_{i*} + d_{i*}^+}`. ∎

**What the lemma buys.** gap_a's Theorem W′ wall
([[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_a_mod8_branch_criterion/_index|gap_a_mod8_branch_criterion]])
lists reopening condition (1′): *a word-uniform pointwise lower bound on the
cylinder minimum*. On all-odd words the lemma makes (1′) combinatorial: a
bound `n_min(w|_j) >= 2^{N_j - c}` holds exactly when the word's zero-shift
runs have tape length at most `c + O(1)`. So the analytic reopening target
and this route's own `t_j != 0` infinitely-often lead — (T8)'s
odd-run-window disjunct, already named above — are ONE statement, with the
constant identified. The enemy sits at the extreme: by (T11)'s dichotomy a
realized word has `t_j = 0` eventually — an infinite terminal zero-shift
run, deficit unbounded — while (T11)'s shift rate is the converse arm
(infinitely many DICT hits force `n_j -> infinity`).

### The measured (1′) rate (computational evidence, fenced)

Re-running the census with the least cylinder minimum recorded at every
sampled horizon, against the cylinder modulus:

| blocks | width | least `n_min` (bits), density >= 9/20 | tape `N` | deficit | terminal zero-run (blocks / tape) | survivors |
|---:|---:|---:|---:|---:|---:|---:|
| 50 | 55 | 120 | 123 | 3 | 1 / 2 | 1 |
| 100 | 166 | 234 | 245 | 11 | 5 / 10 | 55 |
| 150 | 294 | 360 | 372 | 12 | 5 / 11 | 50 |
| 200 | 424 | 481 | 491 | 10 | 3 / 8 | 23 |
| 250 | 533 | 601 | 613 | 12 | 5 / 11 | 62 |
| 300 | 518 | 725 | 735 | 10 | 4 / 9 | 112 |
| 350 | 744 | 840 | 859 | 19 | 7 / 18 | 343 |
| 400 | 632 | 971 | 984 | 13 | 6 / 12 | 232 |

The lemma's bracket and (ALL-ODD-n) are checked at every row. Two readings:

1. The least high-density minimum grows by 114, 126, 121, 120, 124, 115, 131
   bits per 50 blocks — about **2.43 bits per block** — while the least
   minimum over *all* survivors is 1 bit at every horizon (the all-depth-one
   word, realizer 1). The density floor is what creates the growth.
2. The deficit stays in **3–19 bits** while `N` runs 123 -> 984, tracking the
   terminal zero-shift run exactly as the lemma says: the cylinder minimum of
   a high-density all-odd word is not merely large — it is **nearly maximal**
   against its own modulus, uniformly in the horizon.

Extending the same census to 600 blocks on an independent code path
(2-adic lifting; the whole 50–400 table above is reproduced exactly by it,
so the census construction is double-derived):

| blocks | width | max twos | 9/20-band: surv / min-bits / tape / deficit |
|---:|---:|---:|---|
| 450 | 493 | 224 | 214 / 1096 / 1109 / 13 |
| 500 | 530 | 251 | 256 / 1218 / 1227 / 9 |
| 550 | 424 | 274 | 140 / 1337 / 1349 / 12 |
| 600 | 634 | 300 | 203 / 1462 / 1475 / 13 |

- The deficit does not grow: 13 at 600 against 13 at 400; measured maximum
  24 across the bands {9/20, 12/25, 1/2} (at the 12/25 band, 550 blocks).
- **Density-ceiling correction.** The maximum density is NOT capped at 1/2:
  at 500 blocks it is 251/500 = 0.502, and the >= 1/2 band is intermittently
  populated (1 word at 400, 2 at 500, 0 at 450/550, 2 at 600). "Exactly
  200/400 = 1/2 at 400 blocks" stays true as stated above; the honest
  asymptotic language is *fluctuates about 1/2 + o(1), far below
  p* ~= 0.70951*.
- Longest zero-shift run containing a depth-2 block: 9 (all survivors) / 8
  (9/20 band) at 600, against 8 / 7 at 400 — crawling, as the
  bounded-deficit picture predicts.

> **Conjecture ((1′)-sharp) — computational evidence only, offered as a
> target, never as a step.** There is an absolute `c` with
> `n_min(w|_j) >= 2^{N_j - c}` for every all-odd gap-one corner word of
> depth-two density at least 9/20 through `j` blocks; equivalently its
> zero-shift runs have bounded tape length. Measured `c <= 24` through 600
> blocks.

**Fences.** One onset, one horizon family; enters no proof; the 450-hop
sustain brick governs any temptation to read a bounded horizon as forcing.
The 9/20 floor is 0.45, **below** `p* ~= 0.70951`: the enemy's own density
band is unpopulated in this census, so this measures the highest band the
tree reaches and is in no sense a near-miss on `p*`.

### The multi-onset census (computational evidence, fenced)

The fixed-origin fence above is real: the enemy's all-odd tail begins at an
adaptive onset. Rooting the same all-odd corner tree at 120 random 24-bit
parity onsets (last bit 0, so the tail starts at an anchor) and growing 200
blocks, with the rooted deficit-lemma bracket and rooted (ALL-ODD-n)
reconstruction checked at every sampled state (335,060 exact checks):

- **113 of 120 onsets go EXTINCT** — every all-odd corner continuation dies
  (91 within 10 blocks, median death at block 3, latest at 129). The all-odd
  demand is a critical-branching bottleneck at generic onsets, not an origin
  artifact.
- The 7 surviving onsets reach max tail density 0.500–0.580 at 200 blocks.
  An adversarial onset buys real density over the origin's ~0.50 —
  consistent with the 450-hop sustain brick — but the best onset in the
  sample sits at 0.58, far below `p*`, at this horizon.
- **The bounded-deficit phenomenon is onset-uniform in the sample:** every
  surviving onset's 9/20-band deficit lies in [4, 15] — the fixed origin's
  own range. This upgrades the (1′)-sharp measurement from one onset to
  origin + 7 independent onsets, while remaining computational evidence at
  one horizon, sample-based (the adversary picks onsets adaptively), and no
  proof input.

**Evidence for the three subsections above.**
`evidence/util/frontier_rate_probe.py` (the rate table; exact arithmetic),
`evidence/util/resolve_probe.py` (the 600-block extension, the independent
2-adic-lifting reproduction of the census, the deficit bracket on 5,435
rows — printed `RESOLVE PROBE PASS: checks=2362092; teeth=4/4`), and
`evidence/util/multi_onset_census.py` (printed `MULTI-ONSET PASS`). Run each
with `--output` pointing OUTSIDE the evidence tree (scratch), so a re-run
never mutates the committed artifacts.

## (T10) The repetition price on the plus-lane block word

**Ladder rung: candidate proof awaiting adversarial audit; Tier 0** — this
route's own work; nothing here promotes itself. **Novelty scope, stated
first because it governs the section:** the mechanism is BANKED on the
sibling's page
([[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_a_mod8_branch_criterion/_index|gap_a_mod8_branch_criterion]])
— Theorem B(B1/B2)'s pattern-fixed affine return, odd-denominator rational
fixed point and valuation drain, plus Theorem D′'s summable correction. What
is new here is only (i) the statement at **every** pattern rather than a
periodic tail, (ii) its transport to the **full plus lane** (arbitrary
depths and gaps, not the depth-<=2 gap-one corner), (iii) a
**pattern-independent** orbit constant, and (iv) the corner corollary. The
MAC burst theorem of (T12) is the `P = (2,1)` case of (T10-PRICE), filed
there as such, not as an independent theorem.

### Coordinates

Plus lane, shortcut `T(x) = (3x+1)/2` at odd `x`, `x/2` at even. Anchors
`x_j` are maximal-odd-run starts, `d_j = v_2(x_j + 1) >= 1`,
`m_j = (x_j+1)/2^{d_j}`, `g_j = v_2(3^{d_j} m_j - 1) >= 1`,
`x_{j+1} = (3^{d_j} m_j - 1)/2^{g_j}` (L577(D)'s autonomous hop,
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] read live). Write
`D_j = sum_{i<j} d_i`, `N_j = sum_{i<j}(d_i+g_i)`,
`rho_j = lambda D_j - N_j` with `lambda = log2 3`. The coordinate this
section runs in is

```text
U_j := 2 (x_j + 1),        v_2(U_j) = d_j + 1.
```

**(T10-AFF) The hop is affine in `U` with a positive `+1`-born constant.**

```text
U_{j+1} = L(d_j, g_j) U_j + b(g_j),
L(d, g) = 3^d / 2^{d+g},   b(g) = 2 - 2^{1-g} in [1, 2).
```

*Proof.* `x_{j+1} = (3^{d_j}m_j - 1)/2^{g_j}` gives
`U_{j+1} = (3^{d_j}m_j - 1)/2^{g_j-1} + 2 = 3^{d_j}U_j/2^{d_j+g_j} + 2 - 2^{1-g_j}`.
At `g = 1` this is `U_{j+1} = L U_j + 1`. ∎

`b(g) > 0` is the `+1` of the map: on the `3x-1` twin the same computation
in `U^- := 2(x_j - 1)` returns `b^-(g) = -(2 - 2^{1-g})`. **The sign site of
this section is `b`.**

### (T10-PIN) The pattern pin

Let `P = ((e_0,f_0), ..., (e_{p-1},f_{p-1}))` be a block pattern,
`N_P = sum(e+f)`, `D_P = sum e`. Composing (T10-AFF) once around `P` gives
`phi_P(U) = L_P U + c_P` with `L_P = 3^{D_P}/2^{N_P}` and `c_P > 0` (every
summand carries a positive `b`). Its unique fixed point is

```text
U*_P = c_P/(1 - L_P) = M_P / Q_P,     Q_P = 2^{N_P} - 3^{D_P},   M_P in Z,
```

and **`Q_P` is odd**, so `U*_P` lies in `Z_2`.

> **(T10-PIN) Candidate theorem, Tier 0.** Suppose the block word of a
> positive odd anchor contains `P^h` starting at block `j` (`h >= 1`). Then
> either `U_j = U*_P` — and then the orbit is a literal cycle of the
> shortcut map, its word purely `P`-periodic from `j` on — or
>
> ```text
> v_2(U_j Q_P - M_P) = v_2(U_j - U*_P) >= h N_P,   equivalently
> U_j == M_P Q_P^{-1}  (mod 2^{h N_P}),            and
> |U_j Q_P - M_P| >= 2^{h N_P}.
> ```

*Proof.* Put `W_i := U_{j+ip} - U*_P`. Then `W_{i+1} = L_P W_i`, so
`W_h = L_P^h W_0` and `v_2(W_h) = v_2(W_0) - h N_P` (the 2-adic valuation of
`L_P` is `-N_P`; `3^{D_P}` is a unit). Each `W_i = (U_{j+ip}Q_P - M_P)/Q_P`
has odd denominator and integral numerator, so `v_2(W_i) >= 0` whenever
`W_i != 0`. If `W_0 != 0` then `W_h != 0` and `v_2(W_0) >= h N_P`. If
`W_0 = 0` then `U_j = U*_P` and `phi_P(U_j) = U_j`: an actual cycle. ∎

No boundedness, distribution, or limiting interchange is used: this is
gap_a's Theorem B(B2) valuation drain, read at finite `h` and in the `U`
coordinate.

**Sharpening (+2, exact).** For every pattern `P` with first block depth
`e_0`: `v_2(M_P) = e_0 + 1 >= 2` (the deposit terms
`b_i 2^{N_{<=i}} 3^{D_{>i}}` have strictly increasing 2-adic valuation
starting at `e_0 + 1`), and every anchor has `U = 2(odd + 1) == 0 (mod 4)`,
so on every non-cycle `P^h` occurrence in fact

```text
v_2(U_j Q_P - M_P)  >=  h N_P + 2,
```

tight at `+2` (witnesses at the sharp line on both constructed and literal
occurrences; the minimum slack over 14,540 literal-orbit instances is
exactly 2). The statement above keeps the simple `>= h N_P` form; any
sharpness or tooth language must anchor at `h N_P + 2`. The size corollary
gains a factor 4 — immaterial to the corner constants below.

### (T10-PRICE) The Archimedean price, per index

> **(T10-PRICE) Candidate theorem, Tier 0.** On a **divergent** positive
> plus orbit (so no cycle branch survives), with
> `Ehat := sum_i log2(U_{i+1}/(U_{i+1} - b_i)) < infinity` and
> `C := log2 U_0 + Ehat`, every occurrence of `P^h` at block `j` satisfies
>
> ```text
> (h - lambda) N_P  <=  rho_j + log2(4p) + C,      hence
> (h - 2) N_P       <=  rho_j + log2(4p) + C.
> ```

*Proof.* Three ingredients.

1. **Height ledger.** Telescoping (T10-AFF),
   `log2 U_j = log2 U_0 + rho_j + sum_{i<=j} etahat_i` with
   `etahat_i = log2(U_i/(U_i - b_{i-1})) > 0`, because
   `sum_{i<j} log2 L(d_i,g_i) = lambda D_j - N_j = rho_j`. Since `b_i < 2`
   and `U_{i+1} - 2 = 2x_{i+1}`,
   `etahat_i <= log2(1 + 2/(U_{i+1}-2)) <= 1/(x_{i+1} ln 2)`, and
   [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (proved, tier 0,
   read live: every divergent positive T-orbit has
   `sum_p 1/x_p < infinity`) makes `Ehat` finite. So
   `log2 U_j <= log2 U_0 + rho_j + Ehat`.
2. **Size from the pin.** By (T10-PIN),
   `2^{h N_P} <= |U_j Q_P - M_P| <= U_j(|Q_P| + |M_P|)` (using `U_j >= 4`).
3. **Pattern size.** `|Q_P| < 2^{N_P} + 3^{D_P} <= 2^{1 + N_P + (lambda-1)D_P}`,
   and `c_P = sum_{i<p} b_i prod_{k>i} L_k < 2p (3/2)^{D_P}` gives
   `|M_P| = c_P 2^{N_P} < 2p 2^{N_P + (lambda-1)D_P}`. Hence
   `log2(|Q_P| + |M_P|) < N_P + (lambda-1)D_P + log2(4p)`.

Combining, `h N_P <= log2 U_j + N_P + (lambda-1)D_P + log2(4p)`, and
`D_P <= N_P` turns `(h-1)N_P - (lambda-1)D_P` into `(h - lambda)N_P`. ∎

**(T10-CORNER) Corollary on the corner (gap-one, depths in {1,2}).** There
`N_j = 2j + k_j` and `D_j = j + k_j` with `k_j <= j`, so `3D_j <= 2N_j` and
therefore `rho_j <= (alpha/3) N_j` with `alpha = 2 lambda - 3 = log2(9/8)`
(equality iff every depth is two). Hence for every cube-or-higher
repetition (`h >= 3`, so `h - 2 >= h/3`) at block `j`,

```text
h N_P  <=  alpha N_j + 3 log2(4p) + 3C,     alpha = 0.169925...
```

*The tape length of any cube-or-higher repeated factor is at most ~17% of
the tape already read, plus `O(log p)` and one orbit constant.* This is the
quantitative form of the wall duty (bar clause 4): L260/L261's adaptive
aperiodic bulk is priced pointwise, per index, with no aggregate or
distributional step anywhere.

**What (T10) recovers, and the exact accounting.** At `P = (2,1)`
(consecutive depth-two blocks) `Q_P = 2^3 - 3^2 = -1`, `M_P = 8`,
`U*_P = -8`, `N_P = 3`. A MAC run `a_j = ... = a_{j+h} = 2` (see (T12)) is
`h+1` consecutive depth-two blocks, so (T10-PIN) gives
`2^{3(h+1)} | U_j + 8` and the size clause gives
`3(h+1) <= log2(2X_j + 10)`. That is (T12)'s MAC burst theorem up to an
additive constant: at a run start `z_j + 1 = 3(U_j + 8)/32`, so the two
congruences are the same statement shifted by five fixed bits, and the
burst theorem's own size form is sharper by exactly `log2(4/3)` because it
additionally spends the terminal anchor's admission residue. At
`P = (1,1)` (T10) reads `2h <= rho_j + log2 4 + C`, the surplus form of the
depth-one run law ((T13)/RUN). So both banked run laws are one statement
here, and (T10) states it at every pattern and on the whole plus lane.

### Sign, twin, ghost, creature, wall

- **Sign site.** `b(g) > 0`. It is what makes `c_P > 0`, hence
  `U*_P = c_P/(1 - L_P) < 0` for every **supercritical** pattern
  (`3^{D_P} > 2^{N_P}`), which is why the escape branch `U_j = U*_P` is
  vacuous there against `U_j > 0`. Delete the `+1` and `c_P = 0`,
  `U*_P = 0`, and the pin degenerates to `v_2(U_j) >= h N_P` — false beyond
  the first block (tooth `rep_drop_correction`).
- **Twin, and it is exact.** In `U^- = 2(x-1)` the twin's constant is
  `-b(g)`, so `M_P^- = -M_P` and `U*^-_{(2,1)} = +8`. The twin's realized
  cycle `5 -> 7 -> 10 -> 5` has anchor 5, block word `(2,1)^infinity`, and
  `U^- = 2(5-1) = 8 = U*^-`. **The twin's realized cycle IS this theorem's
  escape branch, at the very pattern the plus lane uses.** A sign-neutral
  reading would kill a realized object — pre-killed. Checked as a driver
  leg, not asserted.
- **Ghost.** L34 constant-stride has no `+1` return relation
  (`2*6 != 3*4 + 1`), hence no `U` coordinate, no `b`, no fixed point:
  (T10) does not apply to it and claims nothing about it.
- **Creature.** The affine `3n + 5,077,565` creature carries a different
  deposited constant, so its `b` and every `U*_P` differ; (T10) consumes
  actual orbit values (`U_j`, and `Ehat` through the orbit's reciprocal
  sum), never word statistics alone.
- **Wall.** Not blocked by gap_a's Theorem W′ corollary: W′ walls the
  single-horizon `A_K = 2^{N_{K+1}} u_K` pin, whose whole content is
  `u_K >= 1` plus (V2). (T10)'s valuation object is the **fixed-point
  distance** `U_j - U*_P`, not `A_K`, and it couples a future-run valuation
  demand with a past-ledger size bound — two horizons, which W′'s stated
  scope explicitly leaves outside its wall. It equally does **not** satisfy
  W′'s reopening condition (1′): (1′) demands a word-uniform bound on the
  WORD's cylinder minima, and (T10) bounds a **realized** orbit's value.
  (T10) therefore does not reopen the bounded-reset class, and must not be
  filed as if it did.

### What it does NOT do, stated loud

It does not close GAP B and is not bar-passing. A word whose repeated
factors all have tape length `O(1)` — the balanced adaptive bulk — pays
nothing here: the bound is vacuous as soon as `h N_P <= rho_j`, and
`rho_j -> infinity` on every NT word. It gives no new density inequality,
consumes no equidistribution, and adds nothing to M2. It is a **structure
theorem on the enemy word** — ground for clause 4, partial credit under the
door's bar.

### Evidence

`evidence/util/repetition_price.py` (stdlib only, exact integer/`Fraction`
arithmetic, no float decides anything). Run with `--output` pointing to
scratch, never into the evidence tree:

```sh
python3 evidence/util/repetition_price.py --output /tmp/repetition_output.json
```

Printed on a clean run: `REPETITION PASS: checks=58095; mutations=5`,
exit 0 (one leg of this driver also runs inside `evidence/main.py`). Legs:
(i) `Q_P` odd and the twin sign flip `M_P^- = -M_P` for all **153** patterns
of tape length <= 9 over depths and gaps in {1,2,3}; (ii) (PIN), size, and
the exact multiplicative height ledger on **8,778** literal repetition
occurrences over six patterns; (iii) the corner reduction `3D_j <= 2N_j` on
7,380 corner prefixes; (iv) the twin-cycle escape witness and the ghost's
arithmetic exit. Five mutation teeth, each firing with an exact witness:
`rep_pin_one_period_deeper` (the pin is at `h N_P`, not `(h+1) N_P` — fires
at `x=123, P=(2,1), h=2, v_2 = 8 < 9`; note `8 = h N_P + 2` exactly — the
witness sits at the sharp line of the +2 form), `rep_even_denominator`,
`rep_twin_sign_kept`, `rep_drop_correction`, `rep_no_escape_branch` (the
anchor-1 cycle). Independent paths: `evidence/util/resolve_probe.py` (299
patterns, 58,203 per-block U-law rows, 177 constructed `P^h` occurrences
with the exact transport identity, escape branch = actual cycles only) and
`evidence/util/pin_mac_probe.py` (affine-composition path; 14,540
literal-orbit pin instances, minimum slack exactly 2; printed
`PIN MAC PROBE PASS: checks=4035154; pins=14540; min_pin_slack=2;
mac_steps=459; max_a2_run_h=30`).

## (T11) The corner reduction: the integer branch, the shift rate, and the exact wall

**Ladder rung: candidate proof awaiting adversarial audit throughout;
Tier 0.** Two classes, kept distinct everywhere below: a **binary-depth
gap-one word** is a block sequence with depths `d_j in {1,2}` and one even
step after every odd run (with `n_j` the least positive member of the
prefix cylinder modulo `2^{N_j}`); an **L647 package** is the stronger
object in
[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|L647]]'s
statement (proved, tier 0, read live): NT, the convergent ledger
`sum_j 2^{-rho_j} < infinity`, and `H2_V`. No assertion below imports
ledger convergence for a bare binary-depth gap-one word — the all-depth-one
fence at the end of this section is exactly why.

**(D1) The strong integer-branch dichotomy.** For every infinite
binary-depth gap-one word, the following are equivalent: (1) `(n_j)` is
bounded; (2) `(n_j)` eventually stabilizes; (3) one positive integer
belongs to every prefix cylinder; (4) the 2-adic seed `nu = lim_j n_j` has
finite binary support. If these fail, `n_j -> infinity`. Moreover, at an
individual extension,

```text
n_{j+1} = n_j   <=>   t_j = s_j = 0.                       (D1-cell)
```

*Proof.* Prefix cylinders nest; the least positive member of the refined
class is `n_j + u_j 2^{N_j}` for one integer `0 <= u_j < 2^{d_j^+ + 1}`, so
the minima form a nondecreasing integer ladder; N1 identifies
`u_j = t_j + 2^{d_j^+} s_j`, proving (D1-cell). A bounded nondecreasing
integer ladder stabilizes; a stabilized value is in every late cylinder
and, by nesting, in every earlier one; conversely a positive integer `m` in
every cylinder becomes the least positive representative once
`2^{N_j} > m`. Finally `n_j` represents `nu mod 2^{N_j}`; the tape begins
with an odd step, so `nu` is odd and finite support is exactly a positive
ordinary integer. ∎

*Honesty notes.* The load-bearing mechanism is L647's own ladder argument
plus (T8)(b)/(T8c) above — the increment is the corner packaging in the
`n_min` coordinate and (D1-cell), not new ground. The once-posed reverse
arrow from "`b_N` odd eventually" stays retracted: (T6) gives only
`s_j = 0`, one window digit, never both. Only on a tail that is both
all-odd AND shift-silent do `s_j = t_j = 0`, and D1 then puts that tail on
the integer branch.

**(D2) The corner skeleton is automatic and the shift rate is exponential.**
The [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](B) positional
criterion is automatic on a binary-depth gap-one word (consecutive anchors
are >= 2 tape positions apart while `3(d_k - d_j) <= 3 < 4 <= 2(r_k - r_j)`
for later anchors; clearance is automatic at `V = 2` since `g = 1`,
`d^+ <= 2` give `3d^+ <= 2g + 5V`) — the `H2_2` skeleton holds at every
index. At every DICT hit `t_j != 0`, positivity in the exact DICT display
gives `log2 Z_j > N_j - d_j^+ >= N_j - 2`, and N1 independently gives the
stronger integer-ladder statement

```text
n_{j+1} = n_j + 2^{N_j}(t_j + 2^{d_j^+} s_j) >= 2^{N_j}.        (D2-n)
```

The index `j+1` is essential — the same claim at the current prefix is
false (tooth `current_prefix_rate`). Infinitely many DICT hits therefore
force `n_j -> infinity`, pointwise, with no distribution step. The
qualitative subclass kill ("`t_j != 0` i.o. implies no integer realizer")
is already banked at (T8)(d)+(T8)(b) above; the exact exponential RATE is
the increment. The complementary eventual-zero-shift class is not killed
by D2.

**(BUD) The zero-shift budget is information-free on the integer branch.**
At `t_j = 0`, DICT gives the exact identity
`Phi_j = 2^{d_j^+} Z_j - 2^{-rho_j}` — checked on every zero-shift row of
the finite ensembles (the identity, not a budget bound against an
independent cap; the once-stated "verified budget bound" phrasing
overstated the machine leg, and this sentence replaces it). On an L647
package the storage identity is

```text
Phi_j = n_j + Gamma_j,
Gamma_{j+1} - Gamma_j = 2^{-rho_j} (1 - (2/3)^{d_j^+}) > 0,     (A1)
```

with coefficient <= 5/9 at depths one and two, so the convergent ledger
already gives `Gamma_infinity < infinity`; if a fixed positive integer
realizes the word, D1 gives `n_j = n` eventually and
`Phi_j <= n + Gamma_infinity`. **Bounded `Phi` — and therefore BUD — is
automatic on the integer branch: the budget instrument re-derives a
consequence of the finite bank and cannot price that branch.** The
convergence hypothesis is not decoration: on the all-depth-one
binary-depth gap-one word (realizer 1, NT and the ledger both false)
`Gamma_j = (4/3)^j - 1 -> infinity` exactly — the mandatory fence for any
composition on the bare word class.

**(D3v) DEAD — "divergence forces `Phi_j -> infinity`" as an insertable
lemma.** The obstruction is a THEOREM, not prose judgment: L647 (tier 0)
states outright that, on its package, bounded `Phi` is equivalent to one
positive divergent realizer — so the proposed monotonicity lemma IS the
corner nonexistence target in disguise, and (per BUD above) the budget
coordinate is information-free exactly there. Walling brick: L647's claim
clause. Reopening: a value coordinate not automatically bounded by the
finite bank, or a direct proof of L647's repulsion side.

**Evidence.** `evidence/util/bank_driver.py` (with `attack_core.py`
beside it; stdlib exact arithmetic; run with `--output` to scratch):
printed `BANK PASS` with **496,422 exact checks** — D1/(D1-cell) on the
full corner prefix tree, D2's rate at every DICT hit, the BUD identity on
every zero-shift row, the all-depth-one Gamma fence, the trimmed value
laws of (T13), and literal MAC instances. Mutation teeth via
`evidence/util/run_mutations.py` (14/14 fire, five of them the recovered
teeth: drop `+2^{-rho}`, halve the `2^d` scale, rate at the current
prefix, flip the deposit sign, erase the `+1` in the shift).

## (T12) MAC, the reduced return recurrence, the excess law, and the burst corollary

**Ladder rung: candidate proof awaiting adversarial audit throughout
(computational-evidence items fenced inline); Tier 0.**

**The corner return exponent (forced, not filtered).**

> **Lemma.** Let `X` be a corner-admitted anchor of depth two whose block
> word continues in the corner (gap-one, depths in {1,2}) through `r`
> depth-one anchors to the next depth-two anchor. Then
> `v_2(3X - 1) = 2r + 4` exactly, so `z := (3X-1)/2^{2r+4}` is a positive
> odd integer prime to 3.
>
> *Proof.* Work in `u = x - 1`. Corner admission is `x == 1 (mod 8)` at
> depth one (`v_2(u) >= 3`) and `x == 11 (mod 16)` at depth two
> (`v_2(u) = 1` with gap-one). A depth-one corner hop is `u -> 3u/4`
> ((T13)/DROP), dropping `v_2(u)` by exactly two; a depth-two corner hop
> has `v_2(u') = v_2(3X-1) - 3`. Writing `q = v_2(3X-1)`, the k-th
> intervening depth-one anchor has `v_2(u) = q - 2k - 1 >= 3`, and the
> terminal depth-two anchor requires `q - 2(r+1) - 1 = 1`, i.e.
> `q = 2r + 4`. `z` is odd by exactness and prime to 3 because
> `3X - 1 == -1 (mod 3)`. ∎
>
> Both exits are real: `v_2(u) = 2` (`x == 5 (mod 8)`) is depth one but not
> admitted; odd `q` never lands on `v_2(u) = 1`. On all odd `X < 2^20`:
> 10,923 genuine corner returns, zero with `q != 2r+4`, and 21,846
> depth-two anchors with odd `q` that leave the class.

**MAC and MAC-r.** At consecutive depth-two return anchors `X_i` (with
`r_i >= 0` intervening depth-one anchors), the lemma gives unique positive
odd 3-adic units `z_i` with `3X_i - 1 = 2^{2r_i+4} z_i` and
`X_{i+1} = 1 + 2*3^{r_i+1} z_i`; substitution yields the exact macro
recurrence and, with `a_i = r_i + 2`, its one-index form

```text
2^{2r_{i+1}+3} z_{i+1} = 3^{r_i+2} z_i + 1                        (MAC)
2^{2a_{i+1}-1} z_{i+1} = 3^{a_i} z_i + 1,    a_i >= 2.            (MAC-r)
```

This is pointwise integer algebra on the value orbit; conversely the
positive odd-unit and divisibility conditions reconstruct the admitted
return chain. *Novelty honesty:* the coordinate is gap_a's — its (V3) is
the normal form and MAC is (V3) + DROP + LET composed and solved; the
increment is the closed recurrence and its sign site. With
`lambda = log2 3`, `alpha = 2 lambda - 3`, `beta = 2 - lambda`, the
critical mean is

```text
A* := 1/beta = 2.4094208396...,                                  (Astar)
mean(a) < A*  <=>  depth-2 block density > p*                    (density)
```

(one MAC step spans `a_i - 1` blocks, so the density is `1/(abar - 1)`,
and `1 + 1/p* = 1/(2 - lambda)` exactly — the mean-exponent threshold and
M2's density floor are the same condition in two coordinates), and any
finite prefix with `abar < A*` has `a_i = 2` at frequency
`q > 3 - A* = 0.5905791603...` (integer symbols >= 2). For `h` consecutive
`2 -> 2` edges MAC-r is `8z' = 9z + 1`, whence

```text
8^h (z_{j+h} + 1) = 9^h (z_j + 1),    8^h | z_j + 1.              (REP)
```

An infinite all-`a=2` string has 2-adic limit `z = -1`, anchor limit
`X = -5`: the existing repunit/constant-depth brick made visible in MAC-r,
not a new kill. The sign site is literal: the `3x-1` twin has `-1` on the
right and `(a,z) = (2,1)` is its realized fixed point (`8 = 9 - 1`); the
plus equation would require `8 = 10`. A sign-neutral reading is false.

**The excess law.** With `k_j` the depth-two count, `D_j = j + k_j`,
`N_j = 2j + k_j`, `E_j = k_j - p* j`:

```text
rho_j = lambda D_j - N_j = (lambda - 1) E_j,                      (EX)
ell_j := 2^{-rho_j} < 1  <=>  2^{N_j} < 3^{D_j}  <=>  k_j/j > p*  (EX-one)
sum_j ell_j < infinity   ==>   E_j -> +infinity.                  (EX-sum)
```

(EX) is a polynomial identity in `lambda`; (EX-sum): convergence gives
`ell_j -> 0`, and `lambda - 1 > 0` gives `E_j -> infinity`. **This does not
resurrect the banned M2-versus-N3 squeeze:** M2's `p*` inequality, NT on
the corner, and N3's tape density are ONE inequality — (EX-one), which is
the criticality weld of (T8) restated per index. The new input is the
convergent LEDGER, which upgrades positive excess to unbounded excess. No
second independent density inequality is claimed. *Machine honesty:* the
driver's symbolic `(j,k)` sweep checks the (EX) bookkeeping identity (its
once-stated "proof object" assertion was a tautology and is not cited);
the content-bearing legs are the two teeth (`excess_reverse`,
`excess_wrong_clock`) and the literal-word check (1,520 word-indices from
real orbits, 197 supercritical, 0 failures).

**The burst corollary — the named subclass kill.** Call a tail of the
residual enemy (positive-integer, corner-confined, divergent, all-odd and
shift-silent — D1's integer branch — satisfying MAC-r with
`Delta_j := alpha j - beta sum_{i<j}(a_i - 2) -> infinity` and mean
`<= A*`) **burst-over-surplus** if runs `a_j = ... = a_{j+h} = 2` exist
with `3h - Delta_j` unbounded above.

> **MAC burst theorem (candidate proof awaiting adversarial audit; the
> `P = (2,1)` case of (T10-PRICE), filed at corollary grade).** No
> positive-integer target enemy has a burst-over-surplus tail: on one fixed
> orbit, every such run satisfies
>
> ```text
> 3h - Delta_j <= log2 Y_0 + E* - 2,                              (BURST)
> ```
>
> with `Y_i = (3X_i - 1)/2 = 2^{2a_i-1} z_i`, `E* = sum_i eta_i < infinity`
> the summable correction of `Y_{i+1} = Lambda(a_i) Y_i + 1`
> (`Lambda(a) = 3^a/2^{2a-1}`), finite by
> [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0, read
> live) since `eta_i <= C/X_i` on a divergent orbit.
>
> *Proof.* Telescoping gives
> `log2 Y_j = log2 Y_0 + Delta_j + sum_{i<=j} eta_i` (Yprod). (REP) gives
> `8^h | z_j + 1`, and `z_j > 0` gives `z_j + 1 >= 8^h`; at the run start
> `a_j = 2`, so `Y_j + 8 = 8(z_j + 1) >= 8^{h+1}` while `Y_j >= 8` gives
> `Y_j + 8 <= 2Y_j`. Taking `log2` and applying (Yprod) yields (BURST). ∎

*Novelty, stated so the corpus stays honest:* the mechanism is BANKED on
gap_a's page — (REP) is Theorem B(B2)'s valuation drain at the letter-2
fixed point `z = -1` read at finite `h`, and (Yprod) with `E*` is Theorem
D′'s (V2) verbatim; the page even carries the qualitative content as prose
(the `-5` cylinders' "seed varies with K" stress witness). BURST turns
that sentence into an inequality — a real increment at corollary grade,
never a new mechanism. It does not collide with Theorem W′ (two horizons:
a future run pins its start value, the past ledger bounds it; W′ walls the
single-horizon `A_K` pin only), and it is not a consecutive-run cap (the
allowance grows with `Delta_j`, so the repunit brick is untouched).

*The killed class is genuinely aperiodic.* The power-of-two-spacer profile
(`a_i = 3` at powers of two, `a_i = 2` elsewhere) is aperiodic with both
symbols infinitely often, mean tending to 2, `Delta_j -> infinity`, and
`3h - Delta_j -> infinity` (at `j = 2^m + 1`, `h = 2^m - 2` while
`Delta_j < j/5` since `3^5 < 2^8`): it lies in the killed class and is
neither eventually periodic nor eventually constant, and every finite
prefix retains a positive cylinder representative — this is an infinite
fixed-orbit coherence bound, not a fixed-onset or bounded-horizon
surrogate. **What survives, named:** balanced adaptive `{2,3}` profiles
with bounded 2-runs keep `3h - Delta_j` bounded — equivalently, in (T10)'s
coordinate, tails all of whose repeated factors have tape length `O(1)`.
That is the exact live frontier; the theorem is partial credit and does
not close GAP B.

*Sign/twin/ghost/creature/wall for this section.* The `+1` in MAC-r/Y
creates both the positive correction `eta_i` and (REP)'s `z_j + 1`, whose
positivity is the lower bound; the twin (`8z' = 9z - 1`) bases the
congruence on `z - 1`, which vanishes at its realized fixed point
`(2,1)` — the bound disappears exactly there (tooth
`burst_twin_transport`). L34 has no integral `+1` return recurrence
(`2*6 != 3*4 + 1`) — no `z_i`, `Y_i`, or reciprocal sum exists for it. The
`3n + 5,077,565` creature has a different deposited constant and fails
MAC-r. L260/L261: everything is pointwise on one arbitrary adaptive value
tail — no periodic core, no profile count; the surviving balanced profiles
are named above rather than averaged away.

**Evidence.** `evidence/util/increment_driver.py` (printed
`INCREMENT PASS`, **12,163 exact checks**: MAC/MAC-r from literal anchors,
(Astar)/(density)/frequency, (EX)/(EX-one)/(EX-sum), (REP)) and
`evidence/util/burst_driver.py` (printed `BURST PASS`, **2,998 exact
checks**: (Y), the exact correction product, REP/BURST carriers, the twin
fixed point, the spacer profile), both with `attack_core.py`, both run
with `--output` to scratch; mutations via `evidence/util/run_mutations.py`
(14/14). Independent paths: `evidence/util/resolve_probe.py` (the
(C)-forcing lemma's exit arm on literals — 171 odd-`q` anchors, every one
exits before completing a return; REP/BURST cores to `h = 24` on the
`2^{3K+7} - 5` stress family) and `evidence/util/pin_mac_probe.py`
(valuation-only MAC extraction, REP/BURST cores to `h = 30`).

## (T13) The value-coordinate corroboration record (two lanes, one residue)

**Ladder rung: candidate proof awaiting adversarial audit; integer value
coordinate ONLY; Tier 0.** At a positive odd anchor `x`, checked directly:
**ADM** (admission is `x == 1 (mod 8)` or `x == 11 (mod 16)`); **LET**
(depth one is `v_2(x-1) >= 3`, depth two is `v_2(x-1) = 1`); **DROP**
(depth one sends `x-1 -> 3(x-1)/4`; depth two obeys
`v_2(x'-1) = v_2(3x-1) - 3`, `v_3(x'-1) = 1`); **ODD** (even
`v_2(x-1) >= 4` exits after exactly `(v_2(x-1)-2)/2` steps); **RUN/V3**
(an odd shift valuation gives the exact depth-one run length; after the
initial anchor, the value mod 9 reads the letter). These are gap_a's filed
value laws re-verified on an independent code path — corroboration, not
new ground. **No `Z_2` transport was attempted, and none is claimed.**

**The two-lane record, per the door program's terms.** GAP B's residual
integer branch on the corner — the enemy left standing after (T11) and
(T12) — is the SAME corner-confined divergent positive-integer object that
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_a_mod8_branch_criterion/_index|gap_a_mod8_branch_criterion]]
displays as its own remaining object, with the density refinement imposed
by M2 (equivalently (EX-sum)'s unbounded excess). Two lanes, one residue:
recorded here so the corroboration is on the page before either lane moves
on.

**Evidence.** The trimmed value-law legs run inside
`evidence/util/bank_driver.py` (12,288 admitted anchors from 32,768 odd
values; LET/DROP/ODD/RUN rows exact) and are cross-checked mod 9 (4,095
V3 rows) in `evidence/util/resolve_probe.py`.

## (T14) The all-odd tree's exact local law, the frozen-seed pin's exact wall, and the creature geometry of `p*`

(T9)'s census is a tree because the dynamics does not close at any fixed
modulus. This section writes down the tree's **exact local law** — pointwise,
per index, at growing precision — files the frozen-seed digit pin as a failed
approach with its exact wall, welds the surviving obligation to banked
ground, and pins the one threshold at which a density kill can live. It adds
no kill: it supplies coordinates, corroborates the deficit lemma from a
second direction, and closes a posed mechanism.

### Coordinates

At the boundary after `j` gap-one blocks write `N_j = SUM_{i<=j}(d_i+1)`,
`D_j = SUM_{i<=j} d_i`, `n_j` for the minimal representative of the prefix
cylinder (root convention `n_0 = 0` at the empty prefix, so `n_j >= 1`
exactly from `j >= 1`; (T9)'s (ALL-ODD-n) uses the `1 +` base at the origin
onset — same classes, shifted digit bookkeeping at the root edge only), and

    X_j := (3^{D_j} n_j + c_j)/2^{N_j}   in Z

for the **minimal representative's anchor** — the value the minimal
representative reaches after `N_j` shortcut steps. `X_j` need NOT be odd:
`n_j` realizes only the first `N_j` letters, so the letter at position `N_j`
is unconstrained for it. The refinement to the next block is
`n_{j+1} = n_j + 2^{N_j} u_j`, `0 <= u_j < 2^{d_{j+1}+1}`, with DICT/N1's
splitting `u_j = t_j + 2^{d_{j+1}} s_j`; (T6) reads the gap bit `s_j`
(`b_j` even iff `s_j = 1`), so **all-odd is exactly `s_j = 0` at every block**.

### (T14-LAW) The forced shift, and the complete surviving-cell table

**Statement (rung: candidate proof awaiting adversarial audit).** Appending a
gap-one block of depth `d in {1,2}` forces

    u_j == -3^{-(D_j+d)} (3^d X_j + 3^d - 2^d)   (mod 2^{d+1}).                (L)

`u_j` therefore depends on `X_j` only mod `2^{d+1}` and on `D_j` only mod 2,
because `3^2 == 1 (mod 8)`. Keeping the cells with `s_j = u_j >> d = 0` gives the
complete local law of the all-odd tree (sixteen live cells):

| `X_j mod 8` | `d=1`, `D_j` even | `d=1`, `D_j` odd | `d=2`, `D_j` even | `d=2`, `D_j` odd |
|---:|---:|---:|---:|---:|
| 0 | `u=1` | dead | `u=3` | `u=1` |
| 1 | `u=0` | `u=0` | `u=2` | dead |
| 2 | dead | `u=1` | `u=1` | `u=3` |
| 3 | dead | dead | `u=0` | `u=0` |
| 4 | `u=1` | dead | dead | dead |
| 5 | `u=0` | `u=0` | dead | `u=2` |
| 6 | dead | `u=1` | dead | dead |
| 7 | dead | dead | dead | dead |

*Proof of (L).* MASTER gives `3^{D_j} n_j + c_j = 2^{N_j} X_j`. Substituting
`n_{j+1} = n_j + 2^{N_j} u_j` into `3^{D_{j+1}} n_{j+1} + c_{j+1} == 0
(mod 2^{N_{j+1}})` and using L647's deposited-carry recursion
`c_{j+1} = 3^d c_j + 2^{N_j}(3^d - 2^d)` cancels `2^{N_j}` and leaves
`3^d X_j + 3^{D_j+d} u_j + 3^d - 2^d == 0 (mod 2^{d+1})`, which is (L). The
table is the finite evaluation of (L) over the cells; in closed congruence
form the four columns are `u == 1 - X (mod 4)`, `u == X - 1 (mod 4)`,
`u == 3 - X (mod 8)`, `u == 1 - 3X (mod 8)`. QED

**Three exact readings.**

1. `u_j` is **odd iff `X_j` is even**: the minimal representative's own next
   letter is even where the word demands odd, and the correction flips the seed
   bit at position `N_j`.
2. `u_j = 2` iff `X_j == 1 (mod 4)` and `d = 2`: the letter at `N_j` is right but
   the run length is wrong (`X_j == 1 mod 4` makes `S(X_j)` even), so the
   correction flips the bit at `N_j + 1`.
3. `u_j = 0` iff `X_j` is odd **and** block-admissible (`X_j == 1 (mod 4)` for
   `d=1`, `X_j == 3 (mod 8)` for `d=2`). These four rows are exactly the `u_j = 0`
   slice of the table — i.e. the four-row local pin table in (T14-PIN)'s
   obstruction materials covers **only the frozen row**, and the full all-odd
   law is strictly larger.

### (T14-DEAD) The dead cells

**Statement (rung: candidate proof; the census counts are computational
evidence).** No all-odd continuation of either depth exists from
`X_j == 7 (mod 8)` (either `D_j` parity), from `X_j == 4 (mod 8)` with `D_j` odd,
or from `X_j == 6 (mod 8)` with `D_j` even. Hence an infinite all-odd low-lift
gap-one word never visits those three cells.

*Proof.* The "dead" entries of (T14-LAW)'s table. QED

**What it does NOT do, stated loud.** These cells are avoidable, and the relaxed
automaton in `X mod 8` still admits cycles — the banked mod-`2^k` relaxed-automaton
brick is untouched. (T14-DEAD) supplies pointwise coordinates, never a
contradiction, and no aggregate count over cells is taken anywhere.

### (T14-DEF) The shift/deficit reset, and why it is the deficit lemma again

**Statement (rung: candidate proof).** With `deficit_j := N_j - bitlength(n_j)`:

    u_j != 0  ==>  n_{j+1} >= 2^{N_j}  ==>  deficit_{j+1} <= d_{j+1} <= 2,
    u_j = 0   ==>  deficit_{j+1} = deficit_j + (d_{j+1}+1).

So the deficit **is** the tape length of the terminal zero-shift run, up to an
additive `<= 2`.

**Bearing.** This is the banked **deficit lemma** of this route's (T9) appendix,
reached from the Γ/minimal-anchor direction instead of the combinatorial one —
free corroboration on a second code path, not new ground. Cite the deficit lemma.
The consequence is the standing one: a positive-integer realizer needs an
**infinite** terminal zero-shift run, and by reading 3 above that run is a genuine
divergent low-lift gap-one positive orbit — so "no infinite zero-shift run" is the
original problem, not a reduction of it. That is the same wall the frozen-seed
digit pin hit, stated in the tree's coordinates.

### (T14-PIN) The frozen-seed digit pin: failed approach, and the exact wall

**Ladder rung: failed approach with its obstruction; the identities and the
wall lemmas are candidate proofs awaiting adversarial audit; Tier 0.**

The posed mechanism (a full-force swing at bar clause 1). For the normalized
plus carry `Γ_j = c_j/3^{D_j}` (L647's CONVENTIONS; the deposit recursion
`c_{j+1} = 3^d c_j + 2^{N_j}(3^d - 2^d)` is *derived* from MASTER plus the
word structure, not assumed), exactly:

    v_2(Γ_{j+1} - Γ_j) = N_j ,        ν = -Γ_∞  in Z_2 ,

so a frozen positive seed — a positive integer realizer `n`, all later shifts
silent — demands `Γ_∞ = -n`: the carry's `Z_2` digit tail is eventually ALL
ONES while its real limit is strictly positive (every deposit is positive —
the sign site). With full block width `ℓ = d_{j+1} + 1`, the exact window
integer is

    W_j = 2^ℓ - 1 - u_j      (j >= 1; at j = 0 the no-borrow form W_0 = 2^ℓ - u_0),

the borrow term being `2^{N_j} - n_j`, a genuine borrow exactly when
`n_j >= 1`. The identity is the classical Bernstein–Lagarias inverse
conjugacy in this route's block coordinates (see the literature block below);
what is route-local is the complement-with-borrow window law and the exact
reconciliation of normalizations: DICT/N1's `u_j = t_j + 2^{d} s_j`, (T6)
reads `s_j` alone, and all-odd (`s_j = 0`) is strictly weaker than the
all-ones Γ tail, which additionally needs the integer branch's shift silence
`t_j = 0`.

**The pin, and its wall — exact and threefold.** The proposal was: the
all-ones window demand pins `3^{-D_{j+1}} mod 2^w` — hence `D_{j+1}` through
the multiplicative order `2^{w-2}` of 3 — through a residue stream that a
`{1,2}`-increment depth walk at density `>= p*` cannot follow. It is dead:

1. **Tautology at the frozen row.** By the window law, `u_j = 0 ⟺ W_j = 2^ℓ - 1`;
   and the all-one equation multiplied by the unit `3^{D_{j+1}}` is literally
   the block map's own integrality condition
   `3^d x_j + (3^d - 2^d) == 0 (mod 2^{d+1})` — the mechanism's target
   condition is **implied by its own hypothesis** at every block. There is
   nothing to refine.
2. **Future contamination.** `(Γ_{j+h} - Γ_j)/2^{N_j}` has every deposit a
   2-adic unit, so the tail after the current deposit enters at valuation
   exactly `ℓ_j`: no modulus wider than the current block isolates
   `3^{-D_{j+1}}`, and the growing order of 3 mod `2^w` is never reached.
3. **Grouping recovers the cylinder.** Grouping `h` windows gives exactly the
   length-`h` prefix-cylinder congruence, which the parity-vector bijection
   satisfies for every finite word — the banked mod-`2^k` relaxed-automaton
   brick in these coordinates.

**No finite-index obstruction exists on the integer branch (rung: proved).**
For every `j` the positive integers realizing `w|_j` form a full residue
class mod `2^{N_j}` — an infinite set. Any non-realization proof must be a
genuine limit statement in `j`; per-index contradictions are impossible in
principle. The route's live coordinate is therefore the limit statement
`u_j != 0` i.o. (= (1′) = the bounded deficit), unchanged.

**Dead salvages (rung: failed approach for the uses; the identities are
candidate proofs).** The real-completion identity at low-lift gap-one anchors
(`y = x + 5`: `d=1` sends `y -> (3/4)y + 3/2`, `d=2` sends `y -> (9/8)y`; the
`+1` is spent as a positive deposit; `x = -5` is the depth-two block's exact
fixed point — the `ν = -5` red fixture) becomes EXPANDING exactly at the
M2/`p*` crossing, so it supports growth rather than contradicting it. The
ledger-census escape clock
([[research/spine_potential/g2_prime_top_density_kill_l528/leads/ledger_census_power_saving/_index|ledger_census_power_saving]])
is a lower bound while every finite prefix cylinder is unbounded above — it
removes no profile.

**Reopening condition, sharpened.** Prove the cross-completion coincidence

    (CC)   Γ² ∈ Z   ==>   Γ² = Γ^R

on APERIODIC supercritical gap-one low-lift words, where `Γ²` and `Γ^R` are
the deposit series' 2-adic and real limits ((T14-WELD) banks the
eventually-periodic face). A per-index or finite-precision mechanism cannot
do it (this wall); the missing theorem is a pointwise, sign-consuming,
non-covariant restriction on the growing carry state that does not merely
restate the nested cylinder or the finite support of `ν`.

### (T14-WELD) The eventually-periodic face is banked; the hard core is aperiodic

**Rung: candidate proof for the weld statement; corroboration of banked
ground, NOT new ground.** Setting: the deposit series converges 2-adically
always (increments at valuation exactly `N_j`), and in `R` exactly on
supercritical words; `Γ^R > 0` strictly on the plus lane (every deposit
positive) while a positive-integer realizer needs `Γ² = -n < 0`. So GAP B's
integer branch in this coordinate is exactly: *no supercritical gap-one
low-lift word has `Γ² ∈ Z_{<0}`* — and it follows from (CC).

For an eventually-periodic gap-one low-lift word `w = u·v^∞` the two
completions coincide unconditionally on supercritical tails: the finite-shift
decomposition `Γ*(w) = Γ_u + (2^{N_u}/3^{D_u})·(-x*(v))`, with
`x*(v) = K_v/(2^{N_P} - 3^{D_P})` the period map's fixed point, is BOTH the
2-adic and the real limit, so `ν(w) = -Γ*(w)` is an explicit rational,
strictly negative on the plus lane — no positive integer, indeed no positive
rational with odd denominator, realizes `w`. This is exactly the banked
ground read in Γ coordinates — L260 T1/T2 (tier 0: rigidity, and the
supercritical sign theorem "even eventually") and L11(3) (tier 0) — cited,
never re-proved; periodic words are never critical (`3^{D_P} != 2^{N_P}` by
parity), so the trichotomy is exhaustive. Consequence, exact: **(CC) — and
with it GAP B's integer branch in this coordinate — is equivalent to its
restriction to APERIODIC supercritical words.** The route's wall and L260's
honesty clause ("read the aperiodic bulk") are the same wall, welded.

### (T14-CRE) The creature geometry of `p*`

**(i) The `C_8` creature is low-lift but NOT gap-one (rung: proved).** Its
27-letter cyclic parity word `001011011011011011011011011` has cyclic even runs
`[1,1,1,1,1,1,1,1,2]` and cyclic odd runs `[1,2,2,2,2,2,2,2,2]`: **9 blocks, 8 of
depth two**, so its depth-two BLOCK density is `8/9 = 0.8888...`, which is **above**
`p* = 0.709511`. It is subcritical only because its mean gap is `10/9 > 1` —
exactly `2^26 < 3^17 < 2^27` (block density `8/9 > p*` is the left inequality
in gap-one coordinates; subcriticality is the right). The familiar number
`17/27 = 0.6296...` is the ODD-LETTER density `D/N`, whose criticality
threshold is `1/log2 3 = 0.630930`; it is not the depth-two block density and
must not be compared against `p*`.

**(ii) `gap-one` is what discharges the creature duty here (rung: proved).**
GAP B's density form is stated on gap-one low-lift words. Relax gap-one by even a
single gap of two and the `C_8` creature is a literal counterexample at depth-two
density `8/9 > p*`. So the creature is excluded by the gap-one hypothesis, not by
subcriticality — the hypothesis is load-bearing and may not be weakened.

**(iii) `p*` is exactly the creature-safe threshold, and it is tight (rung:
candidate proof for the two directions; computational evidence for the
witnesses).** From the banked
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]](a) (cited, never
re-proved: a word is realized by a positive cycle of `T_c` iff
`sign(2^E - 3^r) = sign(c)` and `|2^E - 3^r|` divides `|c| R(W)`):

* *No plus-lane creature reaches `p*`.* For `c > 0` every positive `T_c` cycle has
  `2^N > 3^D`, hence on gap-one low-lift words its depth-two density is `< p*`
  strictly.
* *Every subcritical gap-one word IS a plus-lane creature.* Given a gap-one
  low-lift word with `2^N > 3^D`, put `c = 2^N - 3^D`: it is odd and positive and
  divides `c R(W)` trivially, so L268(a)'s criterion holds and a positive `c > 0`
  cycle realizes that exact word.

Hence the plus-lane gap-one creature family fills the whole subcritical region and
`sup = p*`, **not attained**. Witnesses (verified by literal orbit closure and
word match): 60 constructed gap-one plus-lane creatures, every one strictly below
`p*`, the densest at `39/55 = 0.7090...` — within `4.2e-4` of `p*` — with
`N = 149`, `D = 94`,
`c = 6658797337875234031939788887132653648015943` (143 bits) and cycle start
`4205534911418546635823137732141533509847958685` (152 bits).

**(iv) The twin sits on the other side (rung: proved).** For `c < 0`, L268(a)
permits positive cycles with `3^D > 2^N`: the realized `5 -> 7 -> 10 -> 5` is
gap-one, one block of depth two, depth-two density `1 > p*`.

**Consequence for the bar's creature and twin duties.** A density kill whose
threshold is **exactly** `p*` discharges the creature duty for free on the
gap-one class, because no plus-lane creature can reach it. A kill at any threshold
`p* - eps` is **creature-refuted**, with an explicit witness constructible at
every `eps` by the second bullet of (iii). And any such kill must spend `sign(c)`,
since the twin realizes density `1` on the same word class. So M2's floor sits at
the unique creature-safe location, and this route has **no threshold slack to
trade**.

### Sign, twin, ghost, creature, wall

* **Sign site.** The `+1` enters (L) as the deposit `3^d - 2^d in {1,5}`, whose
  oddness is what makes `u_j` a determined unit-scaled residue rather than free;
  it enters (T14-PIN) as the strict positivity of every carry deposit (`Γ^R > 0`
  on the plus lane against the demanded `Γ² = -n < 0` — on the twin the deposits
  are negative and `-Γ_∞` positive is honest, which is why the twin's realized
  cycle carries an all-ones tail without contradiction); and it enters (T14-CRE)
  as `sign(c)` in L268(a), which is the exact site where the plus lane and the
  twin part. Delete the `+1` and (L) degenerates to
  `3^d X_j + 3^{D_j+d} u_j == 0`, whose `u_j = 0` solution is `X_j == 0`, killing
  the odd anchors the class is about.
* **Twin, and it is exact.** (T14-CRE)(iv): the twin's realized `5 -> 7 -> 10 -> 5`
  is gap-one at density `1 > p*`, so nothing in (T14) transports to it as a kill —
  and (T14-CRE)(iii) is the reason: L268(a)'s sign condition flips.
* **L34 ghost.** The derivation begins at MASTER and prefix-cylinder integrality.
  L34's constant-stride labels satisfy no cleared `3x+1` relation (`2*6 != 3*4+1`),
  so they have no integral carry and no 2-adic seed cylinder; the ghost exits
  before (L), with no word-statistics assertion used against it.
* **Creature.** Handled at (T14-CRE), and handled *positively*: the creature is
  what pins the threshold rather than what threatens it — provided the gap-one
  hypothesis stays.
* **Wall.** Everything above is pointwise on one arbitrary adaptive word at
  growing precision: no periodic core, no fixed profile, no fixed-modulus closed
  dynamics (each block consumes `d+1` bits of `X`'s precision while predicting the
  next mod-8 residue needs more, which is exactly why (T9) is a tree), and no
  aggregate or equidistribution step. L260/L261's adaptive aperiodic bulk is
  **not** priced by (T14) — it supplies coordinates for that bulk, and says so;
  (T14-WELD) identifies the surviving obligation WITH that bulk exactly.

### What it does NOT do, stated loud

(T14) proves no "infinitely often" event and no density ceiling. It does not
reopen the frozen-seed digit pin: by reading 3 of (T14-LAW), an infinite
zero-shift run is a genuine positive divergent orbit, so demanding one is the
original problem. It takes no aggregate count. The first-moment estimate that
makes the density form look easy — high-density words number `2^{H(p*)k}` with
`H(p*) = 0.8694`, against a one-bit-per-block all-odd constraint that the tree
shows is balanced, so a first-moment count decays like `2^{-0.1306 k}` — is
recorded on this route only as a **heuristic**, and it is exactly the aggregate
step bar clause 2 forbids and the `L545(d)` equidistribution brick excludes. Its
only legitimate use is diagnostic: it says the density form is expected true with
a wide margin, and that the missing theorem must be pointwise and
sign-consuming — which is what (T14-PIN)'s reopening condition names.

### Fence note (cheap to get wrong)

The all-odd tree **always** contains the `n = 1` branch: all depth one, `u_j = 0`
forever, `deficit = 2k - 1`. That is a genuine infinite frozen all-odd path, so
GAP B's "infinitely often" form is **false** without the density hypothesis: the
density hypothesis is exactly what excludes the trivial cycle. Any pose that
drops or weakens it is dead on arrival.

### Literature coordinates (web sweep, this chain; recorded facts, NOT consumed as steps)

(i) The seed/carry correspondence is Bernstein–Lagarias's conjugacy `Φ` on
`Z_2` (Canad. J. Math. 48 (1996) 1154–1169), whose per-letter series the
block form of (T14-PIN)'s identity reproduces exactly. (ii) The aperiodic
hard core of (CC) is, at rational generality, the open inclusion of
**Lagarias's Periodicity Conjecture (1985)**: `Φ^{-1}(Q ∩ Z_2) = Q ∩ Z_2` —
"no `x ∈ Q_odd` has an aperiodic parity vector" is unsolved; its truth
implies the Divergent Trajectories Conjecture for integer trajectories
(the consequence the print states, page 18). (iii) **Monks–Yazinski (Discrete
Math. 275 (2004) 219–236, Thm 2.7b, peer-reviewed)**: a divergent `Q_odd`
trajectory forces `liminf(h/ℓ) >= ln2/ln3` — the `p*` floor's letter-density
form at rational generality (`(1+p*)/(2+p*) = 1/log2 3` identically).
(iv) **López–Stoll (arXiv:2101.12747, 2021, UNREFEREED; their Sturmian
machinery is peer-reviewed at Integers 9 (2009) A13)** claim Theorem 1:
equality `liminf(h/ℓ) = ln2/ln3` for every divergent `Q_odd` trajectory. If
sound, the strictly-supercritical-liminf integer branch dies at rational
generality and the residual enemy pinches to the exactly-critical shell
`liminf p_j = p*`. **AUDITED AND CLOSED DEAD at (T15)** — their proof is
refuted (their displayed Result 1 — the print's Result 4, page 15, carded
at [[../library/lopez_stoll_2021_divergent_rational_orbits/result_4|Result 4]]
— is false, with witnesses inside this
route's own enemy class); the equality itself remains open, so the
strictly-supercritical-liminf branch stays live and Monks–Yazinski's `≥`
remains the published frontier. Their mechanism does not ride L261's
Theorem Z after all: no three-distance, CF rung, or irrationality-measure
input appears anywhere in their chain.

### Evidence

Three independent code paths agree on the identity chain, the window law
(with the `j >= 1` hypothesis on the borrow form), the frozen tautology, the
(T14-LAW) table (21,982 transitions at 120 blocks, zero disagreements), the
(T14-DEAD) cells, and the (T14-DEF) reset law: the attack's deposit-recursion
driver, a per-letter-series checker, and a MASTER-as-definition verifier —
plus a fourth audit path (pure orbit-parity simulation) added in review.
Filed probes (each takes `--output`; point it at scratch, never into this
tree):

`evidence/util/all_odd_local_law.py` — (L) checked against the
machine-computed shift at every transition of the 120-block origin census
(11,229 transitions, zero disagreements) and again over 600 blocks; 31,244
`X == 7 (mod 8)` nodes with zero children; reproduces (T9)'s census width 241
and max depth-two count 64 at 120 blocks on the per-letter-series path; the
600-block table and 12 literal-integer onsets (8 of 12 extinct within
`<= 41` blocks). Prints
`CENSUS/STRUCTURE PASS: strict_frozen=[4, 3, 2] origin@120: width=241 …`.

`evidence/util/resolve_verifier.py` — the MASTER-as-definition third path:
L647's recursion, the valuation law, the cylinder congruence, the window law
with the `j = 0` no-borrow form asserted and the unqualified form asserted to
FAIL there, the frozen tautology in all three faces, strict terminal frozen
counts `[4, 3, 2]` on the literal seeds `92033/51769/48545`, the fixtures
(`ν = 1`, `ν = -5`, the twin), affine covariance at `k in {5, 5077565}`, and
the (T14-LAW)/(T14-DEAD)/(T14-DEF) battery on an independently built tree
(21,982 transitions, zero disagreements). Prints
`RESOLVE VERIFIER PASS: literal_frozen=[4, 3, 2] tree_width@120=241 …`.

`evidence/util/creature_threshold.py` — the `C_8` block decomposition; the
criticality surface `3^D` vs `2^N`; 60 gap-one plus-lane creatures built
through L268(a)'s forward direction, each verified by literal orbit closure
and word match, all strictly below `p*`, the densest `39/55`; the twin's
gap-one density-1 cycle. Prints
`CREATURE THRESHOLD PASS: creature gap_one=False … found=60
all_below_p_star=True best=39/55 …`.

`evidence/util/two_completion_resolve.py` — (T14-WELD)'s battery: 11 periodic
and 66 eventually-periodic words on both lanes, exact `Fraction` arithmetic;
the closed form `Γ_{kP} = x*(A^{-k} - 1)`, the valuation law, the real/2-adic
limit coincidence on supercritical tails, `ν < 0` on all 24
supercritical-tail pairs with letter-for-letter orbit replay of every `ν`;
anchors `ν([1]·[2]^∞) = -7`, `ν([1]^∞) = 1`. Prints
`TWO-COMPLETION RESOLVE PASS: periodic=11 (supercritical=4) …`.

## (T15) The López–Stoll equality audit: the proof is refuted, and the real-completion bridge is refuted on explicit members of this route's own enemy class

López and Stoll (arXiv:2101.12747, 2021, unrefereed; carded at
[[../library/lopez_stoll_2021_divergent_rational_orbits/_index|López–Stoll (2021)]],
statements checked against the arXiv print, proofs not verified) claim
**Theorem 1**: for
every `ζ ∈ Q_odd` whose `T`-orbit is infinite, `liminf(h/ℓ) = ln2/ln3`. The
`≥` half is Monks–Yazinski (Discrete Math. 275 (2004) 219–236, Thm 2.7b,
peer-reviewed) and is imported; the whole novel content is the exclusion of the
strict `>` branch, which is exactly this route's strictly-supercritical enemy.
This section records the audit's outcome. **The theorem is not disproved. Its
proof is.** Nothing from it is consumed at any rung. Rung of every clause
below: candidate proof awaiting adversarial audit unless stated otherwise;
Tier 0 throughout.

### (T15-REF) Where the proof breaks

The strict branch of their proof reduces to one displayed auxiliary statement:

> **Result 1.** Let `v` be an aperiodic word. If `liminf(h/ℓ) > ln2/ln3`, then
> the limit `Φ_R(v) < -1` exists, and `Φ_R(v) ∉ Q_odd` holds.

Label caution (from the card): the display quoted here as "Result 1" is the
print's Result 4 (page 15), carded at
[[../library/lopez_stoll_2021_divergent_rational_orbits/result_4|Result 4]] with
its Lemmas 23, 24 and 26 — statements checked against the arXiv print, proofs
not verified; the print's Result 1 (page 12) is a different statement, about
`Φ_R(1c_α)` for Sturmian words. The label is kept here, at item (iv) of the
literature block above and in the literature-status line below, as the route
recorded it.

Here `Φ_R(v) = -Σ_i 2^{a_i}/3^{i+1}` is the **real** sum of the conjugacy
series over the 1-positions `a_i`, and the *pseudo-trajectory* of a real `x`
along `v` iterates `T_1(x) = (3x+1)/2`, `T_0(x) = x/2` by the letters of `v`,
ignoring parity. Result 1's `Φ_R(v) ∉ Q_odd` half needs the assertion that a
word whose real Φ-sum lands in `Q_odd` must be that number's 2-adic parity
vector — only then is the pseudo-trajectory a genuine `T`-orbit inside `Q_odd`,
and only then does Monks–Yazinski's Lemma 3.2 (infinite `Q_odd` orbits do not
accumulate) contradict the accumulation their Sturmian lemmas produce.

**That assertion is false, and Result 1 with it.** A second, independent
break sits beside it: the final step reads the diagonal inverse limit
`Φ(v) = (Φ_R(u^{(ℓ)}) mod 2^ℓ)_ℓ` as the 2-adic expansion of the *real* number
`Φ_R(v)`. Real convergence and 2-adic convergence of one rational sequence are
independent; the two limits are different numbers, and the paper's own
displayed conclusion that a convergent real Φ-series cannot lie in
`Q \ Q_odd` is likewise false. The same parity/completion confusion occurs a
third time inside the auxiliary lemma that supplies distinctness of the
pseudo-orbit terms (whose conclusion is therefore unproven in the literature —
do not cite it).

**Fence classification.** Their chain takes **no** equidistribution/Weyl step
and **no** fixed-modulus closed-dynamics premise, and it uses **no**
continued-fraction rung or irrationality-measure input. L261's Theorem Z instruments
(three-distance, the certified CF ladder, Theorem A/B's floors) never reach the
weak joint: the argument dies earlier, at an arithmetic bridge. Consequently no
subclass kill may be consumed from it in either direction.

### (T15-BAR) The barrier: witnesses inside this route's own class

The refutation is not an artifact of high letter density. Witnesses exist inside
the **gap-one low-lift** class — blocks `1^d 0`, `d ∈ {1,2}` only — at depth-2
block density above `p*`.

Work in `y = -ζ`. The letter maps become `g₁(y) = (3y-1)/2`, `g₀(y) = y/2`, and
the two admissible blocks compose to

```
A(y) = g₀g₁g₁(y) = (9y - 5)/8      block 110   (depth-2 letter)
B(y) = g₀g₁ (y)  = (3y - 1)/4      block 10    (depth-1 letter)
```

Code each real start by `G(y) = A(y)` if `y < 7`, else `B(y)`.

- **Invariance.** `A(5) = 5`, `A(7) = 29/4`, `B(7) = 5`, `B(29/4) = 83/16`; both
  branches increase, so `G([5, 29/4]) ⊆ [5, 29/4]`: every **block-start** state
  stays in `[5, 29/4]`. Letter-level states inside a block leave that interval
  (they reach up to `(9y-5)/4 < 58/4` before the closing halving) but stay
  bounded below `58/4`, so the pseudo-orbit is bounded, infinite, and — already
  along the block subsequence — has accumulation points.
- **Supercriticality.** After a `B` the deviation is `δ = (3/4)(y-7) ≤ 3/16`;
  each `A` scales `δ` by `9/8`; `B` fires only at `δ ≥ 2`. The exact integer
  inequality `3·9^20 < 32·8^20 ≤ 3·9^21` forces at least 21 `A`-blocks between
  consecutive `B`-blocks, so `p ≥ 21/22 > p*` and the letter density is
  `≥ 43/65 > 1/log₂3` (certified by `3^43 > 2^65`).
- **Value, and why no Sturmian input is needed.** The telescoping identity
  `y₀ = -Φ_R(u^{(L)}) + (2^L/3^{H_L})·y_L` is exact at every `L`, so
  `(2^L/3^{H_L})·y_L = y₀ + Φ_R(u^{(L)})`. The left side is strictly positive
  (`y_L ≥ 5`), so the partial sums `Φ_R(u^{(L)})` — which are non-increasing —
  are bounded below by `-y₀` and therefore **converge**. Boundedness of the
  coded orbit alone forces the real series to converge; none of the audited
  paper's Section 6 machinery (comparison word, lifting lemma,
  devil's-staircase input) is used. Convergence sends the terms to 0, and since
  zero-runs have length exactly 1 that gives `2^L/3^{H_L} → 0` for all `L`,
  hence `Φ_R(v(y₀)) = -y₀` **exactly** (and, for free,
  `liminf(h/ℓ) ≥ log₃2` — the Monks–Yazinski direction, recovered rather than
  imported).
- **Aperiodicity.** Once a letter state has `v₂ < 0`, every later state has `v₂`
  exactly one smaller. An eventually periodic word would pin the orbit on its
  return map's fixed point `c_w/(3^H - 2^L)`, whose denominator is odd —
  impossible against `v₂ → -∞`. So **one even-denominator state certifies
  aperiodicity forever**.
- **Both arithmetic types, densely.** Every dyadic `a/2^k ∈ [5, 29/4]` gives
  `Φ_R(v) ∈ Q \ Q_odd`; every `a/b ∈ [5, 29/4]` with `b` odd and `a` even gives
  `Φ_R(v) ∈ Q_odd` (spacing `2/b`, so dense); every irrational start gives an
  aperiodic word. Named `Q_odd` witnesses: `-16/3`, `-34/5`, `-44/7`, `-62/11`,
  and the integer `-6`.

**The barrier.** No property of `Φ_R(v)` — rationality, denominator parity,
irrationality, boundedness of the real pseudo-orbit, or existence of
accumulation points — carries any information about whether an aperiodic
supercritical low-lift `v` is the parity vector of a `Q_odd` element. The
genuine `T`-orbits of every named witness are finite (`-6 → -3 → -4 → -2 → -1`,
cycling), so each is a concrete affine pseudo-ghost of exactly the kind L34
predicts.

### (T15-REACH) The barrier persists in every neighborhood above the critical density — theorem

Notation as above, shifted: `u = y - 5`, so `A(u) = (9/8)u` and
`B(u) = (3/4)u - 3/2` (exact block identities `A = g₀g₁g₁`, `B = g₀g₁` in `y`,
machine-checked). For a threshold `t`, `G_t` applies `A` when `u < t`, else
`B`. Constants: `a = ln(9/8)`, `b = ln(4/3)`; note `a + b = ln(3/2)` and the
exact identity

```
p* = (2-λ)/(λ-1) = ln(4/3)/ln(3/2) = b/(a+b)        (λ = log₂3)
```

(the density reconciliation `p ↦ (1+p)/(2+p)` in rotation form). For `t ≥ 2`
set

```
ε_min(t) = ln( 9t/(9t-16) ) > 0,     ε_max(t) = ln( t/(t-2) )   (t > 2),
p_lo(t)  = (b + ε_min)/(a + b + ε_min),
p_hi(t)  = (b + ε_max)/(a + b + ε_max).
```

> **Theorem (T15-REACH).** Let `t ≥ 2` be rational and `u₀ ∈ [0, (9/8)t]`,
> `y₀ = u₀ + 5`. Then:
>
> **(i)** `[0, (9/8)t]` is `G_t`-invariant; the coded word `v(y₀)` is gap-one
> low-lift (blocks `110`/`10` only); every block-start state lies in
> `[5, 5 + (9/8)t]` and every letter state is bounded (below
> `(9t + 40)/4`), so the pseudo-orbit is bounded and has accumulation points
> along the block subsequence.
>
> **(ii)** The depth-2 block density satisfies
> `liminf_N p_N ≥ p_lo(t) > p*`; and if the orbit has infinitely many
> `B`-blocks (automatic for `t > 2`, `u₀ > 0`),
> `limsup_N p_N ≤ p_hi(t)`. Both `p_lo(t) → p*` and `p_hi(t) → p*` as
> `t → ∞`.
>
> **(iii)** `Φ_R(v(y₀)) = -y₀` exactly.
>
> **(iv)** If `v₂(y₀) < 0` (dyadic family) or `v₂(y₀) ≥ 1` (even-over-odd
> family), the word `v(y₀)` is aperiodic. Both families are dense in
> `[5, 5 + (9/8)t]`.
>
> **Corollary (the barrier at the threshold).** For every `δ > 0` there are
> aperiodic gap-one low-lift words with ALL density accumulation inside
> `(p*, p* + δ)` — take `t` with `p_hi(t) < p* + δ` — whose real Φ-values
> realize dense sets of **both** arithmetic types (`Q_odd` and `Q∖Q_odd`).
> Hence the failure of the audited real-to-parity inference persists in
> every neighborhood above the critical density: real convergence,
> boundedness/accumulation of the pseudo-orbit, and membership of the real
> value in `Q_odd` do not identify the prescribed word with that value's
> 2-adic parity vector — exactly where GAP B's residual enemy lives.
> Nothing about the barrier's reach rests on measurement.

**Proof.**

*(1) Invariance and coding.* `A([0,t)) = [0, (9/8)t)` with the exact
endpoint `A(t) = (9/8)t`. `B([t, (9/8)t]) = [(3/4)t - 3/2, (27/32)t - 3/2]`:
the lower endpoint is `≥ 0` iff `t ≥ 2`, and the upper is `< t` (since
`(27/32)t - 3/2 < t` for all `t > 0`). So the interval is invariant, every
`B`-image lies below the threshold (whence at least one `A` separates
consecutive `B`'s), and — since `B` fires only on `[t, (9/8)t]` — **the state
immediately before any `B` lies in `[t, (9/8)t]`**. Blocks are `110`/`10`,
so the word is gap-one low-lift; letter states inside a block are bounded by
the pre-halving value `(9y - 5)/4 < (9t + 40)/4`. ∎(i)

*(2) The log-coordinate ledger.* For `u > 0` write `w = ln u`. An `A`-block
adds exactly `a`. A `B`-block: `B(u) = (3/4)·u·(1 - 2/u)`, so it adds
`-b - ε(u)` with `ε(u) := -ln(1 - 2/u) > 0`. On the `B`-domain
`u ∈ [t, (9/8)t]`: `2/u ∈ [16/(9t), 2/t]`, hence

```
ε_min(t) ≤ ε(u) ≤ ε_max(t)        (ε_max = ∞ at t = 2: B(2) = 0).
```

The deposit `-3/2` — the `+1`'s contribution in this coordinate — is the
sole source of `ε > 0`; the mutation tooth `no_deposit` below kills the
theorem's strictness by deleting it.

*(3) Cycle telescoping.* Let `s_i = w` just before the `i`-th `B` — by (1),
`s_i ∈ [τ, τ + a]`, `τ = ln t` — and let `m_i ≥ 0` be the number of
`A`-blocks between the `(i−1)`-th and `i`-th `B` (`m₁` = blocks before the
first `B`). For `i ≥ 2`: `s_i = s_{i-1} - b - ε_{i-1} + m_i·a`. Telescoping
`i = 2 … I` and using `|s_I - s_1| ≤ a` and the `ε`-bounds:

```
(I-1)(b + ε_min) - a  ≤  a·Σ_{i=2..I} m_i  ≤  (I-1)(b + ε_max) + a .
```

With `K_I := Σ_{i≤I} m_i` (the `A`-count before the `I`-th `B`) and
`K_I - m_1 = Σ_{i=2..I} m_i` this is, exponentiated into exact rational
inequalities (every quantity is a log of a rational):

```
LOWER:  (9/8)^(K_I + 1)        ≥  [ (4/3) · 9t/(9t-16) ]^(I-1)
UPPER:  (9/8)^(K_I - m_1 - 1)  ≤  [ (4/3) · t/(t-2)    ]^(I-1)   (t > 2).
```

Both displays are machine-checked EXACTLY, at every `B`-index of every test
orbit, by the filed probe.

*(4) Density bounds.* Suppose the orbit has infinitely many `B`'s. The
running block density `p_N = K_N/N` has its local minima immediately after
`B`'s (`A`-steps raise it, a `B`-step lowers it), where `N = K_I + I`; the
LOWER display gives `K_I/I → ≥ (b+ε_min)/a`, and `x ↦ x/(1+x)` is
increasing, so `liminf_N p_N ≥ p_lo(t)`. Since `ε_min(t) > 0` and
`x ↦ (b+x)/(a+b+x)` is strictly increasing, `p_lo(t) > b/(a+b) = p*`.
Symmetrically the UPPER display (local maxima just before `B`'s, the fixed
transient `m_1` washed out by `I → ∞`) gives `limsup_N p_N ≤ p_hi(t)`.
If the orbit has finitely many `B`'s: an all-`A` tail multiplies `u` by
`9/8` per block, which exits `[0, t)` in finite time unless `u = 0` — and
`u = 0` is reachable only at `t = 2` (for `t > 2`, `B`-images are
`≥ (3/4)t - 3/2 > 0` and `A` preserves positivity) or from `u₀ = 0`. On
that exceptional branch the tail is all-`A`, `p_N → 1 > p*`, and the
liminf bound holds trivially. Both envelopes `→ p*` as `t → ∞` since
`ε_min, ε_max → 0`. ∎(ii)

*(5) `Φ_R = -y₀` exactly.* The letter-level telescoping identity
`y₀ = -Φ_R(u^{(N)}) + r_N`, `r_N := (2^N/3^{H_N})·y_N`, holds at every `N`
(induction over `g₁`/`g₀`; machine-checked exactly at every block boundary).
The residual `r_N` is **non-increasing letter-wise**: a `g₀` letter leaves it
unchanged (`N+1`, `y` halves), and a `g₁` letter multiplies
it by `(3y-1)/(3y) < 1`. Along block boundaries it tends to 0: summing the
ledger of (2), `ln(3^{H_N}/2^N) = (w_N - w_0) + Σ_{i ≤ M_N} ε_i`, and at any
point after the `i`-th `B`, `w_N ≥ s_i - b - ε_i`, so

```
ln(3^{H_N}/2^N) ≥ (τ - b - w_0) + Σ_{j<i} ε_j ≥ C₀ + (i-1)·ε_min(t) → ∞ ,
```

while `y_N` stays bounded; on the exceptional all-`A` branch the slope
product diverges at rate `9/8` per block directly. Hence `r_N → 0` and
`Φ_R(v(y₀)) = -y₀` exactly. (This subsumes the convergence lemma of
(T15-BAR) for these words, with no monotone-convergence step: the
accumulated deposits force the slope product to diverge at every `t ≥ 2`,
including `t = 2`.) ∎(iii)

*(6) Aperiodicity.* (a) *Descent:* once a letter state has `v₂(y) < 0`,
every later letter state has `v₂` exactly one lower: `g₀` halves; and for
`v₂(y) = -k < 0`, `3y - 1` has an odd numerator over the same `2^k`-part,
so `g₁` also lands at `-k - 1`. (b) *Entry:* the dyadic family starts at
`v₂(y₀) < 0`; the even-over-odd family (`y₀ = 2A/B`, `B` odd — including
even integers like `y₀ = 6`) has first letter `g₁` (every block starts with
`1`), and `3y₀ - 1 = (6A - B)/B` has odd numerator, so `v₂(y₁) = -1`.
(c) *Kill:* were the word eventually periodic with period `(L, H)`, its
density limit equals the period's density, which by (ii) exceeds `p*`, so
`3^H > 2^L` (block density converts to letter density by the exact
`(1+p)/(2+p)` law; the comparison is exact-integer). The period's return map
is affine with slope `3^H/2^L > 1` and rational coefficients; a bounded
orbit of an expanding affine map must sit at its unique fixed point, whose
reduced denominator divides the ODD integer `3^H - 2^L`, so `v₂ ≥ 0` at the
fixed point — contradicting `v₂ → -∞` from (a)+(b). (d) *Density of the
families:* dyadics are dense; for each odd `B` the even-over-odd points are
spaced `2/B` apart in `y`-space, so the union over `B` is dense in
`[5, 5 + (9/8)t]`. ∎(iv), ∎

**Consistency notes (recorded, not needed by the proof).**

- At `t = 2`, `p_lo(2) = (b + ln 9)/(a + b + ln 9) = 0.9547... ≥ 21/22 =
  0.9545...` — (T15-REACH) recovers and slightly sharpens (T15-BAR)'s
  run-length floor on the overlap; the two arguments are independent and
  mutually corroborating.
- Measured threshold-sweep densities sit inside/above the envelope exactly
  as the displays' finite-horizon slack predicts (e.g. a 40 000-block sweep
  at `t = 10^4` measures `p = 0.709675` against
  `[p_lo, p_hi](10^4) = [0.7096..., 0.7096...]`, the excess of order
  `(m₁ + 1)/I` covered by the UPPER display's constant terms). The theorem
  pins each orbit's density only within `[p_lo(t), p_hi(t)]`; measured
  per-threshold values and their monotonicity stay computational
  observations, and nothing here or elsewhere stands on them.

**What this changes for the door (duty lines, per the bar and the lens).**

- **Sign site:** the strict supercriticality of the whole family is carried
  by the `+1`'s deposit alone (`ε(u)` in step (2)); the `no_deposit` tooth
  makes the LOWER display fail within a bounded block horizon (exact failing
  index printed by the probe) — the barrier is not sign-blind, and the `+1`
  enters at a named site. But carrying the `+1` is not enough — the missing
  datum is parity/integrality, not the additive constant.
- **Ghost (L34):** the barrier is the ghost made concrete inside this
  route's class, in every neighborhood above the critical density:
  prescribed threshold words with accumulating bounded pseudo-orbits whose
  `Φ_R` is arithmetically arbitrary; every even-over-odd start is already a
  first-bit parity mismatch (the prescribed word begins with `1`), and the
  five named `Q_odd` witnesses additionally have machine-checked finite
  genuine `T`-orbits. A sign- and integrality-blind step in any divergence
  claim is pre-killed.
- **Twin.** The literal transport `-5 → -7 → -10 → -5` under `3x+1` negates
  to the realized `3x-1` cycle `5 → 7 → 10 → 5`, word `110`. The audited
  argument never reaches an arithmetic sign distinction between the lanes;
  L321's sign data remain necessary and nothing here excludes the realized
  twin.
- **Creature.** No exclusion is claimed at `p*` or below. The witnesses sit
  strictly above `p*` (the envelope's open interval `(p*, ...)` never touches
  `p*` itself); (T14-CRE)'s exactly-`p*` geometry is untouched and both
  gap-one and the density hypothesis stay load-bearing.
- **Wall.** L260/L261's adaptive aperiodic bulk is **not** priced here and is
  not claimed to be. This is a negative result about a method, not a kill:
  the audited argument supplies no valid upper inequality, so there is no
  periodic-core reduction, fixed-profile kill, aggregate law, or
  fixed-modulus premise to inherit.
- **Margin account.** `m₀ + S_N ≥ 2^{H_N}` at an even band index still
  refutes realization; this section supplies no even-index event and leaves
  the account untouched — it is the door's own candidate for the 2-adic site
  the (CC) constraint below demands.
- **Fence.** Explicit pointwise construction, exact arithmetic; no
  equidistribution/Weyl step, no fixed-modulus premise, no CF rung, no
  aggregate step anywhere.
- **The (CC) constraint:** a proof of the route's reopening condition (CC)
  — and any GAP B pinch — cannot close solely on the real-completion
  properties refuted above.  It must consume the 2-adic/integral parity
  relation at a site not implied by real convergence, boundedness,
  accumulation, or rational denominator type.  No universal statement about
  all Archimedean properties, and no exact-density realization theorem, is
  claimed.  The `Γ² ∈ Z` hypothesis must be consumed essentially, at a site
  where 2-adic integrality does work no real-completion datum can do.

### What it does NOT do, stated loud

- It does **not** disprove Theorem 1. The equality stays open, so the
  strictly-supercritical-liminf branch stays **live** and the residual enemy does
  **not** pinch to the shell `liminf p_j = p*`.
- It does **not** advance bar clause 1: no even-index `b_N` event, no density
  kill. GAP B remains open.
- It does **not** touch M2's `p*` floor, which is a necessary-condition
  (lower-bound) statement in the sound direction; every witness here satisfies
  it comfortably.
- It claims no novelty for the coding construction, which is the standard affine
  coding of words onto reals (Bernstein–Lagarias lineage; the affine block pair
  is the same one (T14-PIN)'s dead-salvages note already owns in the `y = x+5`
  coordinate — this section supplies the positive structure theorem that note
  left open). What is recorded as new is the placement of the witnesses inside
  this route's enemy class at every supercritical density, the reading of the
  family as a barrier, the `v₂`-descent aperiodicity criterion, and the (CC)
  constraint.

### Door-edit proposal (staged here)

One new brick for the door's never-re-walk list, plus one literature-status
line. The brick is not specific to GAP B's parity-bit pose: it forecloses an
attack family for both lanes and any future pose on this door.

**SUPERSEDED (T15 retained with scope corrections).**
The brick below is retained as the staged proposal of record but is NOT
filed: the retained result is the route-local corroboration and extension
cross-cite on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/_index|lopez_stoll_criticality_import]]
(the T15 paragraph and the Lemma-24 statement adjudication beside it),
which carries the corrected scope: no "at every exact density" claim, no
"dense values whose true orbits are all finite" claim, and no universal
"information-free" claim — density envelopes converge to `p*` from above,
and the five named `Q_odd` witnesses are the finite-genuine-orbit
exhibits.

Proposed brick text (superseded; see above):

> **The archimedean coordinate is information-free on the residual enemy
> class.** Inside the gap-one low-lift class, at every depth-2 block density
> in `(p*, 1)`, there are aperiodic words whose pseudo-orbits are bounded
> (hence accumulating) and whose real conjugacy-series values `Φ_R` realize
> dense sets of `Q_odd` and `Q \ Q_odd` values whose genuine `T`-orbits are
> all finite. Consequently no property of `Φ_R(v)` — rationality, denominator
> parity, irrationality, boundedness or accumulation of the real pseudo-orbit
> — distinguishes the aperiodic supercritical words that are parity vectors of
> `Q_odd` elements from those that are not. Any pose whose pinch closes on a
> real-completion property of the enemy word is pre-killed; the spend belongs
> on the 2-adic/integral side, where the door's banked certificate
> `m₀ + S_N ≥ 2^{H_N}` lives. This is a barrier on method, not a density
> statement: no exclusion at `p*` or below, no wall pricing, M2's floor
> untouched. Filed at `routes/gap_b_parity_bit_event/` (T15); runnable checks
> `evidence/util/lopez_stoll_barrier.py` and
> `evidence/util/lopez_stoll_reach.py`, exit 0, four mutation teeth each.

Proposed literature-status line:

> **López–Stoll (arXiv:2101.12747, 2021, unrefereed) Theorem 1 — AUDITED,
> PROOF REFUTED, LEAD CLOSED DEAD.** Their equality `liminf(h/ℓ) = ln2/ln3`
> on divergent `Q_odd` trajectories is **not** disproved and remains open;
> their proof fails at a parity/completion bridge (their displayed Result 1
> — the print's Result 4, page 15, carded at
> [[../library/lopez_stoll_2021_divergent_rational_orbits/result_4|Result 4]] —
> is false, with witnesses inside this door's own enemy class). Nothing from
> it is consumable at any rung in either direction; Monks–Yazinski's `≥`
> stays the published frontier; the strictly-supercritical-liminf branch
> remains live.

### Reopening condition

A repair of Theorem 1 must supply a pointwise theorem, on an aperiodic word `v`
with `Φ(v) ∈ Q_odd`, connecting the 2-adic completion's rationality to the real
suffix construction without assuming `Φ_R(v) = Φ(v)`. On the aperiodic rational
branch that is the same hard interface as Lagarias's Periodicity Conjecture
restricted — the interface (T14-WELD) already names — not a consequence of real
convergence. Until such a theorem exists, item (iv) of the literature block
stays closed dead.

### Evidence

`evidence/util/lopez_stoll_barrier.py` — stdlib exact `Fraction`/integer
arithmetic, `--output` to scratch only. Re-derives the audited paper's own
printed tables as convention fixtures (its Example 1 value `-65/27`, and its
Example 2 partial sums and diagonal residues `1, 3, 7, 7, 7, 39, 39, 167, 167,
679, 679, 2727`), then certifies (T15-BAR): the invariant interval by exact
endpoint arithmetic, the `≥ 21` run bound by exact integers, the exact
telescoping identity and value recovery for eight witnesses of both arithmetic
types, the `v₂`-descent aperiodicity certificate, the density of the `Q_odd`
witness family at three cutoffs, and the finiteness of each witness's genuine
`T`-orbit. Four mutation teeth (`drop_plus_one`, `threshold_below_bound`,
`wrong_block_shape`, `subcritical_density`), each exiting 1 with the failure
printed. Prints
`LOPEZ STOLL BARRIER PASS: witnesses=8 (Q_odd=5); p_floor=21/22 > p*; …`.

`evidence/util/lopez_stoll_reach.py` — (T15-REACH)'s battery: exact
invariance endpoints, the LOWER/UPPER displays at every `B`-index of every
test orbit across seven thresholds and four starts each (both witness
families, a generic rational, the top endpoint), exact telescoping at every
block boundary, `v₂` entry and strict descent, residual shrink, and the
period fixed-point arithmetic (odd denominators). Four mutation teeth
(`no_deposit`, `bad_threshold`, `wrong_block_shape`, `swap_branches`). Prints
`LOPEZ STOLL REACH PASS: thresholds=7 orbits=28 lower=10669 upper=10373
blocks=2200`.

The audit chain behind this section ran four independent code paths (the
acquisition drivers, a paper-convention refutation checker, an independent
envelope checker, and a fourth series-direct audit path), all agreeing; the
primary source was fetched twice independently with byte-identical digests.

## (T16) The deposit ledger on the gap-one class

**Standing of every new infinite statement: candidate proof awaiting
adversarial audit, tier 0.**  The machine tables cited below are only
computational evidence on their displayed finite domains.  A shared-nothing
checker rederives the cylinder, carry, threshold, and forecast predicates from
the displayed statements rather than importing the primary driver.  This
section does not close GAP B.

Throughout,

\[
 W=1^{d_0}0,1^{d_1}0\cdots,\qquad d_j\in\{1,2\},
\]

\[
 N_j=\sum_{i<j}(d_i+1)=D_j+j,
 \quad D_j=\sum_{i<j}d_i,
 \quad p_j=N_j+d_j=D_{j+1}+j.
\]

Let \(R_t\in[0,2^t)\) be the least cylinder residue, let \(O_t\) be
the number of odd letters before tape time \(t\), and put

\[
 \Sigma_t:=\sum_{\substack{k<t\\ \omega_k=1}}
       2^k3^{-O_{k+1}},\qquad
 \Phi_j:=R_{N_j}+\Sigma_{N_j}.
\]

The letter \(\Sigma\) is used here to avoid confusing this tape carry with
the band carry \(\mathcal S_j=C_j/3^{D_j}\) in the door's margin account.
Write \(\lambda=\log_2(3/2)\) and

\[
 p_*={2-\log_2 3\over \log_2 3-1}.
\]

### 1. Threshold weld and the two real-completion regimes

#### (T16-I) Deposit ledger

In \(\mathbb Z_2\),

\[
 \boxed{\nu(W)=-1-\sum_{j\ge0}2^{p_j}3^{-D_{j+1}}},\qquad
 p_{j+1}-p_j=d_{j+1}+1\in\{2,3\}.                 \tag{16.1}
\]

The derivation of `confinement_digit_ledger` I.1 transfers verbatim, although
that lead states I.1 on the different depth alphabet `{2,3}`; (16.1) is the
tier-0 scope extension to `{1,2}`.  In
\(z=x+1\) coordinates an odd letter sends \(z\) to \(3z/2\), and the
following even letter sends it to \((z+1)/2\).  Thus

\[
 2^{N_J}z_J=3^{D_J}z_0+
 \sum_{j<J}3^{D_J-D_{j+1}}2^{p_j}.
\]

Now \(v_2(2^{N_J}z_J)=N_J+d_J\to\infty\); no lower bound
\(d_j\ge2\) was used.  Taking the 2-adic limit gives (16.1).

Set

\[
 q_j:=2^{p_j}3^{-D_{j+1}}
      =2^j(2/3)^{D_{j+1}}\quad\hbox{as a positive real number}.       \tag{16.2}
\]

The contribution of block \(j\) to \(\Sigma\) is

\[
 2^{N_j}3^{-D_j}\bigl(1-(2/3)^{d_j}\bigr)
 =q_j\bigl((3/2)^{d_j}-1\bigr),                     \tag{16.3}
\]

and for \(J\ge1\) the exact telescope is

\[
 \boxed{\Sigma_{N_J}=1+\sum_{j<J-1}q_j-q_{J-1}}.    \tag{16.4}
\]

#### (T16-WELD) The number \(p_*\) is exactly the convergence threshold

Since \(\log_2 3=1+\lambda\),

\[
 p_*={1-\lambda\over\lambda}={1\over\lambda}-1,
 \qquad\boxed{\lambda(1+p_*)=1}.                    \tag{16.5}
\]

If \(K_j=\#\{i<j:d_i=2\}\), then \(D_j=j+K_j\).  Hence:

1. If \(\liminf K_j/j>p_*\), there is \(\eta>0\) such that
   \(q_j\le 2^{-1-\eta(j+1)}\) eventually.  Thus
   \(\sum q_j<\infty\) and

   \[
      \Sigma_\infty:=\sum_{\omega_k=1}2^k3^{-O_{k+1}}
      =1+\sum_{j\ge0}q_j<\infty.                    \tag{16.6}
   \]

2. If \(\limsup K_j/j<p_*\), there is \(\eta>0\) such that
   \(q_j\ge2^{-1+\eta(j+1)}\) eventually.  By (16.3), every block
   contributes at least \(q_j/2\), so
   \(\Sigma_{N_j}\to\infty\).

The bound in (16.6) is pointwise, not uniform over the class.  Prefixing
\(M\) depth-1 blocks and then taking only depth 2 leaves limiting density
one, while its largest initial \(q_j\), and hence \(\Sigma_\infty\), grows
without bound as \(M\to\infty\).

#### Critical-shell witnesses

Both behaviors occur when \(K_j/j\to p_*\).  The following are explicit
valid depth words.

*Divergent witness.*  Put \(K_j=\lfloor p_*j\rfloor\) and
\(d_j=1+K_{j+1}-K_j\).  Then
\(-1<K_j-p_*j\le0\), and (16.2), (16.5) give

\[
 q_{j-1}=2^{-1-\lambda(K_j-p_*j)}\ge {1\over2}.
\]

Thus \(\Sigma\) diverges.

*Convergent witness.*  For \(j\ge128\), put

\[
 K_j=\left\lceil p_*j+{2\log_2j-1\over\lambda}\right\rceil.          \tag{16.7}
\]

At \(j=128\) this is at most \(128\).  Before that index choose any
zero-one increment path from \(K_0=0\) to this value.  For \(j\ge128\),
the real expression inside the ceiling is strictly increasing with
increment less than one, so its successive ceiling differences are in
\(\{0,1\}\); hence it defines a depth word.  It has
\(K_j/j\to p_*\), while

\[
 q_{j-1}=2^{-1-\lambda(K_j-p_*j)}\le j^{-2}.
\]

Therefore \(\sum q_j\), and hence \(\Sigma_\infty\), converges.  Formula
(16.7) is implemented without floating point in the probe: \(K_j\) is the
least integer \(k\) satisfying

\[
 2^{2j+k-1}j^2\le3^{j+k}.                            \tag{16.8}
\]

For completeness, the two numerical-looking assertions above have exact
integer witnesses.  From \((3/2)^7=2187/128>16\) one has
\(\lambda>4/7\), hence \(p_*<3/4\); this makes the expression in (16.7)
less than \(96+91/4<128\) at \(j=128\).  Also
\((1+1/j)^j<3<4\) gives \(\log_2(1+1/j)<2/j\), so its increment is less
than \(3/4+(7/2)(2/128)<1\).  The latter bound only improves with \(j\).
Thus no floating-point comparison is hidden in the construction.

The critical shell is therefore not one regime.  It is exactly the
zero-exponential-margin boundary at which subexponential discrepancy decides
whether this coordinate is informative.

### 2. A1 at depth one, and the \(\Phi\)/support equivalence

#### (T16-A1) The valuation collision is harmless

The `confinement_digit_ledger` proof excluded the top residues using
\(v_2(\nu+3)=1\), which indeed collides when \(d_0=1\).  A more primitive
argument removes the issue entirely.

Let \(y_t=(3^{O_t}R_t+C_t)/2^t\) be the canonical cylinder endpoint.
If \(0\le y_t<3^{O_t}\), the seed-bit recursion gives:

- at an even letter, \(y_{t+1}=(y_t+3^{O_t}b_t)/2<3^{O_t}\);
- at an odd letter,
  \(y_{t+1}=(3y_t+1+3^{O_t+1}b_t)/2<3^{O_t+1}\) (strictness is delivered by integrality:
  the numerator is even and at most \(2\cdot3^{O_t+1}-2\), so
  \(y_{t+1}\le3^{O_{t+1}}-1\)).

The inequalities hold for both \(b_t\in\{0,1\}\).  At the initial odd letter,
integrality forces \(b_0=1\), so \(y_1=2>0\), and positivity is then
preserved.  Induction therefore proves, for every nonempty gap-one block
prefix and every \(j\ge1\),

\[
 \boxed{1\le y_{N_j}<3^{D_j}}.                       \tag{16.9}
\]

Since \(C_{N_j}/3^{D_j}=\Sigma_{N_j}\),

\[
 {y_{N_j}\over3^{D_j}}={R_{N_j}+\Sigma_{N_j}\over2^{N_j}},
 \qquad
 \boxed{\Phi_j=R_{N_j}+\Sigma_{N_j}<2^{N_j}}.        \tag{16.10}
\]

Thus A1 transfers with no eventual qualifier and no additive loss; it is in
fact grammar-agnostic.  This is where the apparent \(\nu+3\) collision is
discharged.

The residues \(R_{N_j}\) are nondecreasing, while every new block adds a
strictly positive term to \(\Sigma\).  Hence \(\Phi_j\) is strictly
increasing.

#### (T16-B1) Strictly supercritical equivalences

On \(\liminf K_j/j>p_*\), where \(\Sigma_\infty<\infty\),

\[
\boxed{
 \Phi_j\hbox{ bounded}
 \Longleftrightarrow \nu(W)\hbox{ has finite binary support}
 \Longleftrightarrow W\hbox{ has a positive-integer realizer}.}      \tag{16.11}
\]

Indeed, bounded \(\Phi\) bounds the nondecreasing integer residues
\(R_{N_j}\), so they are eventually constant and their 2-adic limit \(\nu\)
is a nonnegative integer.  The word begins odd, so that integer is positive
and cylinder uniqueness makes it the realizer.  Conversely, if \(n\) realizes
the word, \(R_{N_j}\le n\), whence the sharper pointwise bound

\[
 \boxed{\Phi_j\le n+\Sigma_\infty(W)}                \tag{16.12}
\]

(and therefore the posed weaker \(n+1+\Sigma_\infty\) bound).  No class-wide
constant is asserted.

Consequently, on this class,

\[
 \nu\hbox{ has infinite support}
 \Longleftrightarrow \Phi_j\to\infty
 \Longleftrightarrow R_{N_j}\to\infty.              \tag{16.13}
\]

On the strictly subcritical side, \(\Sigma_{N_j}\to\infty\) and therefore
\(\Phi_j\to\infty\) for every word, independently of support.  The constant
depth-1 word, realized by \(\nu=1\), is the red fixture: finite support and
\(\Phi\to\infty\).  Thus the coordinate is genuinely information-free there.
At the critical shell it is informative on the convergent witness and blind
on the divergent witness; there is no uniform critical-shell implication.

### 3. The kill re-coordinatized and the pointwise 2-adic site

Let \(\mathcal G_>\) be the class of gap-one words with
\(\liminf K_j/j>p_*\).  If a positive integer realizes such a word, then in
\(z=x+1\) coordinates

\[
 z_{N_j}\ge(n+1){3^{D_j}\over2^{N_j}}\longrightarrow\infty;
\]

the factor omitted on the left is a product of terms \(>1\).  Indeed, if
\(L=\log_2 3\), then

\[
 \log_2{3^{D_j}\over2^{N_j}}
 =(L-2)j+(L-1)K_j,
\]

and the right side grows linearly because
\(K_j/j>p_*+\eta\) eventually and
\((L-2)+(L-1)p_*=0\).  Bounded depths then put the resulting divergent
orbit in L528's restricted residual class: the suffix-maximum argument of
I.5 transfers with
\(3\,\mathrm{depth}(k)-2k\le6-2k\), so every tail has a maximizing index
and bounded-depth pd times are cofinal.
Conversely every restricted enemy is exactly such a realizer.  Therefore

\[
\begin{aligned}
 &\text{L528-kill restricted to }\mathcal G_>\\
 &\quad\Longleftrightarrow
   \forall W\in\mathcal G_>,\ \#\operatorname{supp}_2\nu(W)=\infty\\
 &\quad\Longleftrightarrow
   \forall W\in\mathcal G_>,\ \Phi_j(W)\to\infty\\
 &\quad\Longleftrightarrow
   \forall W\in\mathcal G_>,\ R_{N_j}(W)\to\infty.                 \tag{16.14}
\end{aligned}
\]

This is consistent with (T8), but it is the *two-disjunct* target, not the
literal GAP-B gap-window disjunct alone.  (T8) says

\[
 \operatorname{supp}\nu\text{ infinite}
 \Longleftrightarrow
 \bigl[\operatorname{supp}\nu\text{ meets gap positions i.o.}\bigr]
 \ \lor\
 \bigl[\operatorname{supp}\nu\text{ meets odd-run positions i.o.}\bigr].
                                                                    \tag{16.15}
\]

The first is `b_N even i.o.` by (T6); the second is the moved-corner
\(t_j\ne0\) disjunct.  Proving (16.14) kills the class, but proving GAP B
literally requires the first disjunct.

#### (T16-C4) Transfer of the annihilation criterion

For (16.1), let \(u_{j,r}\) be bit \(r\) of
\(3^{-D_{j+1}}\in\mathbb Z_2\), and define

\[
 a_t=\mathbf1_{t=0}+\sum_{j:p_j\le t}u_{j,t-p_j},\quad
 b_t\equiv a_t+\kappa_t\pmod2,\quad
 \kappa_{t+1}={a_t+\kappa_t+b_t\over2},\quad\kappa_0=0.             \tag{16.16}
\]

The invariant

\[
 \sum_{s<t}(a_s+b_s)2^s=2^t\kappa_t                               \tag{16.17}
\]

uses only local finiteness of the columns.  Deposit spacing \(2\) or \(3\)
is more than enough; no depth-\(\ge2\) premise occurs.  Modulo \(2^t\), it
gives
\(\sum_{s<t}b_s2^s\equiv-1-\sum_j2^{p_j}3^{-D_{j+1}}\), so \(b_t\) is bit
\(t\) of \(\nu(W)\), and finite support is equivalent to eventual

\[
 a_t+\kappa_t\equiv0\pmod2,
 \qquad\kappa_{t+1}=(a_t+\kappa_t)/2.                               \tag{16.18}
\]

Equivalently, using the canonical endpoint recursion,

\[
 y_t\equiv\omega_t\pmod2,\qquad
 y_{t+1}=(3^{\omega_t}y_t+\omega_t)/2                              \tag{16.19}
\]

eventually.  Combining (16.13), (16.16)--(16.19),

\[
 R_{N_j}\to\infty
 \Longleftrightarrow \text{(16.18) fails cofinally}
 \Longleftrightarrow y_t\not\equiv\omega_t\pmod2\text{ i.o.}       \tag{16.20}
\]

This is the promised pointwise 2-adic site.  The proposition which would
close the interior-class kill is now displayed without euphemism:

> **Forecast-site nonstabilization (OPEN).**  For every
> \(W\in\mathcal G_>\), the recursively determined canonical forecast
> satisfies \(y_t\not\equiv\omega_t\pmod2\) for infinitely many \(t\).

Restricting those disagreements to the gap sites
\(t=N_j+d_j\) is exactly literal GAP B.  Allowing both tape types is the
weaker two-disjunct L528 kill in (16.14).  No nonstabilization theorem is
claimed here.

#### The door margin account in \((R,\Sigma,\Phi)\) coordinates

Let \(\mathcal S_j=C_j/3^{D_j}\) be the *band* carry, let \(m_0\) be a
purported positive mantissa realizer, and put
\(n=2^{d_0}m_0-1\).  The (T6) carry and clock welds give

\[
 \Sigma_{N_j}=1+2^{d_0}\mathcal S_j-{2^{N_j}\over3^{D_j}},
 \qquad d_0+H_j=N_j+d_j.                                           \tag{16.21}
\]

Write \(n=R_{N_j}+k_j2^{N_j}\).  Then the door's certificate is exactly

\[
\boxed{
 m_0+\mathcal S_j\ge2^{H_j}
 \Longleftrightarrow
 \Phi_j+2^{N_j}\bigl(k_j+3^{-D_j}\bigr)
       \ge2^{N_j+d_j}.}                                             \tag{16.22}
\]

For a fixed positive realizer, \(k_j=0\) eventually.  At a gap-site
forecast disagreement, (T6), at the rung of its tier-0 DICT/N1 and
endpoint-transport inputs, says the corresponding band representative is even, so
(E-prime) supplies (16.22).  But (16.10) makes its left side
strictly less than \(2^{N_j}+2^{N_j}/3^{D_j}<2^{N_j+1}\), while its right
side is at least \(2^{N_j+1}\).  Thus infinitely many gap-site
disagreements refute realization in one line.  This is the same banked
sufficiency certificate, now welded to the forecast site rather than a new
proof of nonstabilization.

The `+1` enters (16.1) as each deposit \(2^{p_j}\), and enters the kill
certificate again through the positive band carry in (16.21).  Delete it and
the block map is no longer integral at the prescribed valuation.  On the
\(3x-1\) twin the deposits reverse sign; the constant depth-2 profile is
positively inhabited by the twin cycle and the plus-lane contradiction does
not transport.  L34's constant-stride ghost has no integral shortcut carry,
no \(\nu\), and exits before (16.1).  The argument is prefix-pointwise and
uses no equidistribution, occupation count, or fixed-modulus dynamics; the
adaptive aperiodic bulk is precisely the open nonstabilization proposition.

### 4. Transferred depth-2 window kill

Suppose a gap-one word contains depth-2 runs \((j_m,r_m)\) such that

\[
 3r_m-D_{j_m}\lambda\longrightarrow+\infty.                         \tag{16.23}
\]

If \(n\) realized the word, its orbit would agree with \((110)^\infty\)
for \(3r_m\) tape steps.  L260(T3), tier 0, gives

\[
 2^{3r_m}\le x_{N_{j_m}}+5.
\]

Odd steps multiply \(z=x+1\) by \(3/2\), while even steps do not increase
\(z\); hence

\[
 x_{N_j}+5\le3(n+1)(3/2)^{D_j}.
\]

These displays bound the left side of (16.23) by
\(\log_2(3(n+1))\), a contradiction.  Therefore (16.23) implies infinite
seed support and no positive realizer.

This is a **subclass kill**, not movement at the bar.  It is
mechanism-disjoint corroboration of (T10)'s 2-adic repetition pin on the same
linear-repetition territory: this proof spends L260's Archimedean defect floor,
whereas (T10) spends divisibility of a repeated affine block.  The residual
enemy has the exact bounded-excess tape

\[
 \sup\{3r-D_j\lambda:(j,r)\text{ is a depth-2 run}\}<\infty;         \tag{16.24}
\]

this does **not** say its raw run lengths are bounded.  Bounded-repetition
aperiodic words remain wholly open.

### Evidence and novelty scope

`deposit_ledger_probe.py` checks (16.1), (16.4), (16.9)--(16.10), the four
density fixtures, (16.16)--(16.17), (16.21)--(16.22), the T6 disjunct
dictionary, and finite (110)-window certificates by exact integer/Fraction
arithmetic.  `t16_run_mutations.py` requires all mutation teeth to fail;
`independent_check.py` supplies the shared-nothing path, and
`v_ledger_check.py` checks the orbit-side reduced ledger used in the
obstruction diagnosis.  The
finite-prefix “realizer” rows are explicitly finite-prefix checks: a
nonvacuous supercritical *infinite* positive realizer would itself be an L528
counterexample and is not silently assumed by the evidence.

The 2-adic parity conjugacy is classical (Bernstein; Bernstein--Lagarias), and
no novelty is claimed for it.  The published density floor remains
Monks--Yazinski's \(p_*\) result.  The bespoke contribution offered for audit
is the exact threshold weld, the depth-1 A1 repair, the margin/forecast site
map, and the transferred window coordinate.  No primary-source novelty audit
of those bespoke formulations has yet been performed.

**Outcome of this section:** ground gained and the pointwise site named.  GAP B
remains open: (16.20)'s nonstabilization proposition is exactly the unresolved
adaptive aperiodic obligation.

## Where the lane stands — GAP B remains open

**Outcome: partial result at candidate-proof rung; work on the lane stopped
here, not because GAP B closed or became theorem-walled.**
The sharpest surviving statement is the forecast-site nonstabilization
proposition in (T16-C4).  On the strictly supercritical gap-one class, allowing
disagreements at both tape types is equivalent to the restricted L528 kill;
restricting them to gap sites is literal GAP B.

### Verdict against the fixed bar

1. **Full quantifier strength — OPEN.**  Neither
   `y_t != omega_t (mod 2)` infinitely often nor its gap-site restriction is
   proved on the adaptive aperiodic class.  The exact missing proposition is

   ```text
   for every W with liminf K_j/j > p*,
   y_t != omega_t (mod 2) for infinitely many t.
   ```

   The depth-two-window theorem (16.23) is only a subclass kill.
2. **Fence legality — discharged at instrument scope, not bar-passing.**  The
   filed identities are prefix-pointwise.  They use no equidistribution,
   aggregate path count, one-hop occupation reading, or fixed-modulus closed
   dynamics.  Adaptive steering is exactly the open forecast proposition.
3. **`+1`, ghost, and twin — discharged at instrument scope.**  The `+1`
   becomes each deposit `2^p_j` and the positive margin carry.  L34 has no
   integral shortcut carry or 2-adic seed and exits before the ledger.  The
   twin reverses the deposits and positively realizes the depth-two profile,
   so the plus contradiction does not transport.
4. **Aperiodic wall and creature — priced, not killed.**  The
   completion-bridge wall and carry-annihilation wall below contain the
   adaptive bulk.
   The identity `log_2(3/2)(1+p*)=1` has zero slack, and explicit legal words
   at density exactly `p*` exhibit both convergence and divergence of the real
   tape carry.  Thus no threshold weakening or word-statistical pinch is used.
5. **Runnable exact evidence — discharged for the filed product.**  The
   primary driver has five mutation teeth; a shared-nothing exhaustive-cylinder
   path checks the ledger, `Sigma`, `Phi`, raw carry, and forecast identities;
   the batch verification's counterexample is independently recomputed.
   These are finite checks only.

### Exact roadblocks

* **Completion-bridge wall.**  Under eventual forecast agreement the formal
  deposit series converges both really and 2-adically, but the two limits live
  in different completions.  Identifying them is invalid and is precisely the
  route’s filed (T15) obstruction.
* **Carry-annihilation wall.**  A new deposit meets every earlier inverse-unit
  column and the unbounded carry.  Even deposits spaced by two or three columns
  can be annihilated; C.4 is a criterion, not a nonvanishing theorem.
* **Capital wall.**  The batch verification refutes “exact successor
  capital”: the funded rail is exact, while the other rail depends on deeper
  digits.  The capital-2 cell remains the local unresolved cell, and no
  local-capital law closes the class-level event.

### Reopening coordinates, ranked

1. **Forecast site.**  Construct a sign-sensitive invariant on the growing
   raw carry that forces cofinal failure of C.4; a proof for both tape types
   gives the restricted kill, and a gap-site proof gives literal GAP B.
2. **Beta-stream fixtures.**  Any proposed carry invariant must survive the
   finite-support `nu=1` depth-one ray and the infinite-support `nu=-5`
   depth-two ray, and must distinguish plus from the realized twin.
3. **Threshold-coded audit instrument.**  Before consuming an Archimedean
   property, test it against the route’s (T15-BAR)/(T15-REACH) prescribed-bit
   constructions; those fixtures realize every supercritical density and
   pre-kill completion-blind arguments.
4. **Primary-source novelty audit.**  The bespoke threshold/deposit packaging,
   depth-one A1 repair, and forecast-margin map remain subject to a dedicated
   literature audit; this affects novelty, not the internal derivations.

### Artifact map

* (T16) statement and proofs: this route page, section `(T16)`.
* Primary exact drivers: `evidence/util/deposit_ledger_probe.py`,
  `evidence/util/t16_run_mutations.py`, and
  `evidence/util/verifier_counterexample_check.py`.
* Shared-nothing checks and audit record:
  `evidence/verify/t16_salvage/`.
* Earlier route coordinates and barriers: `(T6)`, `(T8)`, `(T14)`, `(T15)` on
  this page; banked T6 custody standing is that of its weakest tier-0 inputs.

No door edit is made from this route.  The door page should retain GAP B as
open, record the successor-capital correction, and treat (T16) as ground gained
with no movement at bar clause 1.

## Residual theorem at retirement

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

**The residual enemy after (T10)–(T13), stated exactly.** A
positive-integer, corner-confined, divergent orbit whose tail is all-odd
and shift-silent (D1's integer branch: the word IS the realizer's own orbit
word), whose MAC profile has mean `<= A*` with excess `E_j -> infinity`
((EX-sum)), bounded burst score ((BURST)), and bounded repetition tape
((T10): every repeated factor has tape length `O(1)` once `h N_P <= rho_j`).
The word-side pinch is now one statement in three coordinates: (T8)'s
odd-run-window disjunct = gap_a's reopening condition (1′) = the bounded
deficit (the deficit lemma), with the constant measured `<= 24` through 600
blocks at the origin and in [4, 15] across the 7 surviving random onsets.
What is missing is any pointwise mechanism forcing `t_j != 0` on
high-density all-odd continuations — the `+1`'s pressure shows in the
census (the extinctions, the bounded deficits) but no identity yet converts
it into a quantifier over all onsets and horizons.

**The (T14) coordinate of the same statement.** The integer branch is
exactly: no APERIODIC supercritical gap-one low-lift word has `Γ² ∈ Z_{<0}`
— the eventually-periodic face is banked ((T14-WELD): L260 T1/T2, L11(3)),
per-index obstructions are impossible in principle ((T14-PIN)), and the
reopening (CC) is, at rational generality, the open inclusion of Lagarias's
Periodicity Conjecture. Any density kill must sit at threshold EXACTLY `p*`
((T14-CRE): `p* - eps` is creature-refuted with a constructible witness, and
the twin realizes density 1 on the same class, so the kill must spend
`sign(c)`).

## Evidence stood on

- [[research/spine_potential/g2_prime_top_density_kill_l528/leads/parity_transfer_law/_index|parity_transfer_law]]
  carries the exact canonical correction law and its unbounded-precision rider;
  read its rung live.
- [[research/spine_potential/g2_prime_top_density_kill_l528/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]]
  carries M1's 32-cell census and M2's `p*` floor; the independent refutation
  attempt on M2 failed to refute it, which does not promote its rung here.
- [[research/spine_potential/g2_prime_top_density_kill_l528/leads/shift_coordinate_constant2_kill/_index|shift_coordinate_constant2_kill]]
  carries the pure-2 sustaining set `C(M)`, its own capital formula (pure-2
  sustainment length -- a different quantity from the rail capital above), and
  the R3 theorem excluding an eventually constant-2 all-odd tail.
- [[research/spine_potential/g2_prime_top_density_kill_l528/routes/parity_quota_extinction/_index|parity_quota_extinction]]
  carries the fuel table, the cone cap, and the standing reload-pricing gap.
- [[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]
  carries the (E') sufficiency clause.
- [[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
  item 5 carries DICT (the augmented-minimum shift and the realizability IFF)
  and N1's seed-window split, the (T6)/(T8) seed side; tier 0, composed at
  tier 0.
- [[research/spine_potential/no_divergent_orbit_l529/leads/all_low_endpoint_transport/_index|all_low_endpoint_transport]]
  carries THEOREM D, whose gap-letter specialization is (T6)'s parity half;
  prior art, cited not re-claimed.
- L260/L261, L321, L146/L147, read live in `wiki/lemmas.md`, are wall and sign
  context; they are not silently promoted into proof edges.

## Instrument record

- **Would-deliver.** A class-level bound below `c*` proves the density form of
  GAP B and, with M2 and (E'), refutes positive realization on the residual
  class.
- **Reduction.** Not yet a reduction: (T1) is an exact accounting
  reformulation. (T3) *is* a reduction of the search space -- it localizes the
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

## Reopening coordinates

1. A pointwise mechanism forcing `t_j != 0` infinitely often on
   high-density all-odd continuations from EVERY onset — the (1′)-sharp /
   bounded-deficit statement the deficit lemma makes combinatorial and the
   censuses measure at bounded constant. (The growth-law axis this item
   once named has landed as far as its instruments reach: (T11)'s shift
   rate closes the `t_j != 0` i.o. branch at exponential rate, (T12)'s
   burst corollary kills the burst-over-surplus profiles, and (T10) prices
   every repeated factor — what survives is the balanced adaptive bulk
   with bounded repetition tape, where all three bounds are vacuous. The
   R3-to-(C-cage) transport stays dead as posed — (T7).) The sign site is
   the same `x^min + 1`; wall pricing inherited from (T6)'s pointwise
   form; N5 still bounds ambition — the mechanism must consume NT or the
   margin account, and (BUD) shows the budget coordinate alone is
   information-free exactly on the enemy branch.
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
5. Hunt the 2-adic site where `Γ² ∈ Z` does work no archimedean datum can —
   (T15)'s constraint says any proof of (CC), and any GAP B pinch, must
   consume the integrality hypothesis essentially at every supercritical
   density; the margin account `m₀ + S_N ≥ 2^{H_N}` is the door's own
   candidate for that site. (The López–Stoll audit this item once named is
   executed and closed at (T15): proof refuted, lead dead, equality open.)
