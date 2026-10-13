---
name: research/spine_potential/g1_tower_kill_l527/routes/event_stream_cap
desc: |
  Dead route: the event-stream RC-cap reading. Fatal obstruction
  SUPPLY-ZERO: the supply coordinate k_N is absorbed at zero by
  bit_length(n+1)+2 on every positive seed, so every supply-side
  cap is vacuous past that clock — for any quotient or transport
  law. Both cluster quotients kept as word-level records; h_N
  identified with the tracking dictionary's representative
  stream; the residue is the 2-adic pin/address obligation, the
  archimedean size count proved unable to close it.
tags: []
sources: []
status: dead
created: 2026-07-31T11:45:00Z
updated: 2026-10-07T21:07:06Z
---

# research/spine_potential/g1_tower_kill_l527/routes/event_stream_cap

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/event_stream_cap/evidence/_index|evidence/]]: Exact evidence for the dead run-cluster RC-cap reading: the event
dictionary cases, both cluster quotients, unbounded overlap and maximal-pin
carry families, finite-seed supply absorption, the identification
criterion with its bounce witness, the parity lock, the lock-margin
sweep, the exact corridor comparisons, four mutation controls, the
SUPPLY-ZERO equality-family sweep, and the lock-sign basin family.

***

**Status: dead route (tier 0 throughout, author-recorded). Owner: g1 —
walling decision via the pin-deficit dictionary. The event dictionary
remains exact and retained; what is dead is the proposed independent RC-cap
mechanism. The floor face of the same law files on L528's ladder
([[research/spine_potential/g2_prime_top_density_kill_l528/routes/event_stream_reload_floor/_index|event_stream_reload_floor]] —
the SUPPLY-ZERO obstruction below bears on its supply side too); the
value-chart address of both faces is link 5 of
[[research/spine_potential/no_divergent_orbit_l529/routes/residual_region_map/_index|residual_region_map]].
Reopening requires an inter-event theorem that excludes the zero-supply H1
tail by a mechanism not equivalent to the pin-deficit or tracking
dictionary lane.**

**Independent verification status (candidate; frozen on 2026-07-31, verifier
report of 2026-08-01).** Two surfaces are distinguished. The frozen BUNDLE
package was **refuted-as-stated**: SUPPLY-ZERO's proof used a
false strict boundary attained by `(n,N)=(2,1)`, and the positive-realization
equivalence omitted the eventual negative sign, admitting `1^∞` with seed
`−1`. The five-row table, corrected absorption argument, IDENT/local/tail, and
gap-one corridor impossibility were **refutation-failed** under the disjoint
pass. The weak boundary and sign clause below are author repairs. Later bytes
inherit neither candidate verdict and no promotion is asserted. Since the
review, the pin_deficit_ledger quotation in Increment B matches its text,
with that page's non-uniformity caveat; it touches no examined statement,
proof, code or input.

## The event dictionary (retained)

At every positive-depth pd time `N`, with `a_N=v2(x_N+1)`,
`M_N=3^{O_N}`, canonical pin `0<=q_N<M_N`, quotient `h_N`, and
`k_N=(x_N+1-q_N)/M_N`:

```text
v2(x_N+1) >= Lambda
  iff k_N = -q_N 3^{-O_N} (mod 2^Lambda),
2^N k_N = n+h_N.
```

One event type across both horns: H1's depth demands, the g1 pin-deficit
ledger, and the g2p reload phases are the same congruence event read against
the digit supply of `n + h_N`. The independent probe reproduced the four
genuine orbits `27`, `703`, `26623`, `3397045351`; the borrowing chain with
deficits `2 -> 6 -> 13` and anchor 3397045351 is ADMITTED (pins
`424630669 -> 358282127 -> 453450817`, depths `3,4,5`); the Fibonacci
first-ten-run calibration (21 events, 1,361 occurrences, raw union 374); and
the depth-144 clocks `239/240` (overlap 143, `v2(h_240-h_239)=239`). The
wrong-sign mutation fails 18,965 event checks and the frozen-seed schedule
shuffle first fails at clock 238.

## The quotient constructed exactly

Write

```text
A_N=C_N+2^N=M_N h_N+2^N q_N,
x_N+1=q_N+M_N k_N,       n+h_N=2^N k_N.
```

There are two natural cluster relations.

1. **Constant-supply cluster (the opening candidate):** maximal consecutive
   pd events with constant `h_N`. Its representative is its deepest event and
   its window is `[N,N+a_N)`.
2. **Run-tail cluster (the corrected quotient):** maximal consecutive pd
   events in one odd run, regardless of `h_N`. The odd-step law preserves all
   supply bits above the next clock, so this is the minimal quotient that
   removes within-run repeat reads. Its representative is the run start; run
   representative windows are positionally disjoint.

The exact one-step supply law is:

| letter | pin case | `k_{N+1}` | `h_{N+1}-h_N` |
|---|---|---|---|
| odd | `q` even | `k/2` | `0` |
| odd | `q` odd | `(k-1)/2` | `-2^N` |
| even | `q` odd | `k/2` | `0` |
| even | `q` even, `q<M-1` | `(k-1)/2` | `-2^N` |
| even | **`q=M-1`** | **`(k+1)/2`** | **`+2^N`** |

The last row is the unique carry-feedback site. If
`t=v2(k_N+1)`, the added bottom bit carries through `t` consecutive supply
ones and creates a one at the far end; binary popcount changes by `1-t`.

## The obstruction (exact; it forecloses the whole supply side, not one quotient)

The cap's supply coordinate vanishes identically past an explicit clock.
Writing `y_N = n + h_N = 2^N k_N`:

> **(SUPPLY-ZERO)** For every positive integer seed `n` — convergent or
> not — `k_N = 0`, hence `y_N = 0` and `h_N = −n`, for all
> `N >= N_0 <= bit_length(n+1) + 2`.

Two-line proof: `h` moves only by `0, ±2^N` (the one-step table above), so
`|h_N| <= 2^N` and `0 <= k_N = (n+h_N)/2^N <= n/2^N + 1`; the
weak bound is sharp at `(n,N)=(2,1)`, where `h_1=2` and
`k_1=2=n/2+1` — and it is attained exactly on the family
`1 <= N <= v_2(n)`: below the first odd letter `O_N = 0`, `M_N = 1`,
`q_N = 0`, `x_N = n/2^N`, so `k_N = n/2^N + 1` identically; conversely
equality reads `h_N = 2^N`, i.e. `C_N = 2^N(3^{O_N} + q_N − 1)`, while a
first odd letter `e_0 < N` gives `v_2(C_N) = e_0 < N` (the terms of
`C_N` carry pairwise distinct 2-valuations), forcing `3^{O_N} + q_N = 1`
— impossible once `O_N ≥ 1`
(`evidence/supply_zero_equality_family.py`). Once `2^N>n`, its right
side is `<2`, so `k_N ∈ {0,1}`. The value `1` cannot persist: it
survives only through the
maximal-pin even wrap `q_N = 3^{O_N}−1`, which sets `q_{N+1} = 0`, making
`x_{N+1}+1 = 3^{O_{N+1}}` odd, so the next letter is even with
`0 = q < 3^{O_{N+1}}−1`, and the ordinary even row sends `k` to `0`.
(`3^{O_{N+1}} = 1` would give `x_{N+1} = 0`, impossible on a positive orbit.)
`k = 0` is absorbing. No convergence hypothesis is used, so H1 and DIV*
orbits are covered.

**Consequence — the reason no cap of this shape exists.** Past `N_0` the
event dictionary's congruence degenerates:

```text
v_2(x_N+1) >= Lambda  <=>  k_N = -q_N 3^{-O_N} (mod 2^Lambda)
                      <=>  0 = -q_N 3^{-O_N} (mod 2^Lambda)
                      <=>  2^Lambda | q_N,
```

a statement about the **word-determined** pin alone, with no seed content.
Any cap that finances H1's depth demands from digits of `y_N` is therefore
vacuous past `N_0` — for **every** quotient, cluster rule, or inter-event
transport law, not merely the two tested here. The same applies to the
supply side of the floor face
([[research/spine_potential/g2_prime_top_density_kill_l528/routes/event_stream_reload_floor/_index|event_stream_reload_floor]]):
its reload phases pull back to congruences on deficit digits — digits of the
supply integer above the cylinder window — and under its own realizer
hypothesis (`nu(w) ∈ Z_{>=0}`, the zero seed excluded by DIV*) those digits
are identically zero past `N_0`.

**Walling brick: (SUPPLY-ZERO)** — a theorem, elementary, not prose
judgment.

## What the two cluster quotients add (kept, demoted)

Both are correct and both are *word-level*: they defeat particular
quotients on parity words, and they do not exhibit positive-integer H1
orbits. They are no longer the obstruction; they record that no
**word-level** cluster-additivity lemma can ignore maximal-pin even gaps.

1. **Constant-`h` clusters.** Prefix `101` gives `(M_3,q_3,h_3) = (9,3,−1)`;
   along a following odd run the pin ratio alternates `1/3, 2/3`, so a
   constant-`h` boundary falls at clock 3 and the representative windows
   `[3,3+D)`, `[4,3+D)` overlap in `D−1`. With gap one and
   `d_{i+1} = floor(3 d_i / 2)` from clock 2 on, every run-start score drop
   `Delta_i = 5 d_i + 2 − 3 d_{i+1} >= d_i/2 + 2` is positive, so the pd
   times in run `i` are `r_i + j` for `0 <= j <= floor(Delta_i / 5)` and the
   minimum pd depth is `>= 0.9 d_i − 0.7 -> infinity`: the word is H1. No
   gap clock is ever pd (its score `−2N` is below the next run start's
   `3d' − 2r'`), which H1 needs. Executed at `D = 144, 257`: overlaps
   143, 256.
2. **Whole-run clusters.** Inside an odd run the table only holds `y` or
   clears its bottom one-bit at position `N`, so higher window bits
   transport and run-start representative windows `[r_i, r_i+d_i)` are
   pairwise disjoint. One even gap destroys it: on `1,0,0,1^{L−1},0` clock 2
   has `q = M−1 = 2`, the wrap fires, and since
   `n = 2^{L+2} − 3 (mod 2^{L+3})` gives `v_2(k_2+1) = L`, the carry flips
   **every** bit of the following depth-`L−1` representative window from one
   to zero. Executed at `L = 145, 258`: 144/144 and 257/257 window bits
   resupplied.

## Identification (exact; sharpens a filed congruence into a criterion)

[[research/spine_potential/no_divergent_orbit_l529/routes/residual_region_map/_index|residual_region_map]]
link 5 records `R_N ≡ −h_N (mod 2^N)`, machine-verified at 24/24 block
boundaries, with the note that the literal pin/cylinder identity is
falsified at all 24. The criterion behind that is exact:

> **(IDENT)** For every parity word `w` and every clock `N`:
>
> * `−h_N ≡ nu(w) (mod 2^N)`;
> * `−h_N < 2^N` — always;
>
> hence `−h_N = R_N` (the least nonnegative cylinder representative)
> **iff** `h_N <= 0`. In particular `−h_N = R_N` for every `N >= N_0` on a
> positive-integer orbit, where `h_N = −n`.

Proof. Reducing `C_N + 2^N = 3^{O_N} h_N + 2^N q_N` mod `2^N` gives
`C_N = 3^{O_N} h_N (mod 2^N)`; since `nu(w) = −C_N 3^{−O_N} (mod 2^N)`,
`nu(w) = −h_N (mod 2^N)`. And
`−h_N = (2^N q_N − C_N − 2^N)/3^{O_N} < 2^N` because `q_N < 3^{O_N}` and
`C_N + 2^N > 0`. As `−h_N < 2^N` always, `−h_N` lies in `[0, 2^N)` — i.e.
equals the least nonnegative representative — exactly when `h_N <= 0`. ∎

Two consequences are theorems, and the tempting third is **not**:

* **(IDENT-local)** at every clock `N` with `h_N <= 0` and `h_{N+1} <= 0`,
  `h` jumps at `N` iff `bit_N(nu(w)) = 1` — the criterion at both ends
  makes the `h`-jump an `R`-jump.
* **(IDENT-tail)** on a positive-integer orbit the final
  nonpositive-`h` stretch carries the seed exactly: from its first
  clock on, the `h`-jump set equals `supp(n)` (and past `N_0` both
  sides are exhausted — `h ≡ −n`, `R_N ≡ n`).
* The naive strengthening — coincidence "from the FIRST clock with
  `h_N <= 0` onward" — is **false**: `n = 2^61 − 27` has `h_2 = −1`, the
  maximal-pin wrap fires at the even letter `w_2` and lifts `h_3 = +3 > 0`,
  and the `h`-jump at clock 3 carries no seed bit (`3 ∉ supp(n)`).
  `h <= 0` is not persistent; only the local form is a theorem.

Exact check (`evidence/util/probe_residue_lock.py`): on seeds 27, 703,
26623, 3397045351, `2^61−27` — the congruence, the bound, and the criterion
hold at every clock (952 clocks); the local theorem has zero violations;
the final stretches start at clocks 3, 7, 12, 4, 4 with bounce sets
`(), (), (), (), (3,)`; the `R`-jump set equals the seed's binary support
exactly on all five.

## Why the identification is bookkeeping, not a route

It means this face's supply coordinate `h_N` **is** the tracking
dictionary's representative stream — not a cousin of it. Combined with
[[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/_index|tracking_dictionary_excess_census]]'s
already-filed `bit_N(nu(w)) = b_N XOR omega_N` and "tracking freezes the
least representative (… `R` changes exactly at non-tracked letters, by
`+2^N`)", an `h`-jump **is** a non-tracked letter, bit for bit, wherever
the criterion applies. That face already keeps an identification class
("the two entries are one instrument, never to be counted twice", for
itself and `tape_bit_dictionary`); this adds a third member. The value is
sequencing hygiene — three faces are one instrument — and nothing here is
a new lane.

Corollary worth stating, because it is the same fact in this face's own
coordinates and it is a **restatement, never a reduction**: a word is
realized by a positive integer iff `h_N` is eventually constant and
negative, and then `n = −lim h_N`; equivalently iff eventually `q_N` is
even at every odd letter and odd at every even letter **and the eventual
constant `h` is negative**. The sign clause is sharp: `w=1^∞` has
`q_N=0` and `h_N=+1` at every clock, so the pin-parity lock holds but
`ν(w)=−1` and its unique seed is not positive. Sharp, and a family,
not a point: at `Λ = 1` the dictionary reads
`ω_N = 1 ⟺ k_N ≡ q_N (mod 2)`, so the lock at `N` is exactly "`k_N` is
even", and `h` is eventually constant iff `0 ≤ x_N + 1 < 3^{O_N}`
eventually — among negative seeds that forces the orbit into the fixed
point `−1`, so the lock holds with a **positive** eventual constant
`h = −ν(w)` on exactly the words of the `−1` basin. `w = 1^∞` is that
basin's fixed point; `−3, −11, −43, −171, …` and every `−2^k` are
further members, and negative seeds outside the basin never lock
(`evidence/lock_sign_family.py`). This is
[[research/spine_potential/g1_tower_kill_l527/routes/pin_deficit_ledger/_index|pin_deficit_ledger]]
item 4's "the horn in deficit form" in the pin-parity coordinate, and it
is filed as such — not as a new statement.

## The residue, in the coordinate the successor branch works in

Past `N_0` the only live datum is `q_N = x_N + 1 < 3^{O_N}` with
`v_2(q_N) = a_N`. On a gap-one schedule the demand at run `i` (start `r_i`,
depth `d_i`) is exactly

```text
v_2(q_{r_i}) >= d_i      on the WORD-DETERMINED pin q.
```

**Increment A — the archimedean size count can never close it (proved,
gap-one).** The demand forces `2^{d_i} | q_{r_i}` with
`0 <= q_{r_i} < 3^{O_{r_i}}` (`q = 0` is the `x = −1` shadow, excluded on
positive realizations since `x = q − 1`), hence the necessary size
condition `2^{d_i} < 3^{O_{r_i}}`. For a gap-one word of asymptotic
run-depth ratio `rho`, `O_{r_i} = sum_{j<i} d_j`, so
`O_{r_i}/d_i -> sum_{m>=1} rho^{−m} = 1/(rho − 1)` and the condition
becomes

```text
rho − 1 < log2 3,     i.e.   rho < 1 + log2 3 = 2.5849...
```

The H1 gap-one corridor is `rho <= 5/3` (forced by `Delta_i > 0`), far
inside. Checked by exact integer comparison `2^{p−q} < 3^q` at
`rho = 9/8, 5/4, 4/3, 7/5, 3/2, 8/5, 5/3`, with the beyond-threshold
control `8/3` failing it (`2^5 > 3^3`) — the count never closes at any
admissible rate, and the threshold is real. No truncated `log2(3)`
anywhere; every corner sign is an integer power comparison. Scope: gap-one
words; the multi-gap analog of `O_{r_i}/d_i -> 1/(rho−1)` is not
established.

**So the residual obligation is a 2-adic digit statement, not a size
estimate.** That is the reason the archimedean deficit reading on
`pin_deficit_ledger` cannot finish alone, stated as a bound rather than an
impression.

**Increment B — how far the demand is from being met (measured).**
Deterministic sweep, no RNG: 56 H1-admissible gap-one schedules (start
depths 3, 4, 6, 9, 14, 21, 33, 52 × ratios 9/8, 5/4, 4/3, 7/5, 3/2, 8/5,
5/3, every one with `Delta_i > 0` confirmed), 444 measured run starts,
words up to 3,882 clocks, pins by direct Euclidean division at every
clock:

* **largest lock margin `max_i (v_2(q_{r_i}) − d_i)` over the whole sweep:
  `−2`.** The demand needs `>= 0`. It never came within 2 of being met, at
  any depth or ratio.
* largest `v_2(q_r)` seen anywhere: **8**, against depths up to 1,095.
* distribution of `v_2(q_{r_i})`: counts `214, 128, 54, 20, 14, 10, 3`
  for `v_2 = 0..6` and one occurrence of `v_2 = 8` — the geometric
  `2^{−(j+1)}` shape.
* on the four named H1 witnesses (Fibonacci gap-one; the `D = 144`
  constant-`h` schedule; the `L = 145` carry-feedback schedule; a
  ratio-9/8 slow-growth word) the `h`-jump density is `0.49 ± 0.02` and
  the last jump sits at the final clocks of the tested prefix: the demand
  is unmet everywhere, throughout.

This is corroboration for the shape and size of the obligation — the
demand is `d_i` twos, the supply is `O(1)` twos — and it is **not** a
proof. The failure mode is stated on its face: the H1 word set is
uncountable and the pin sequence deterministic, so a distributional
reading transfers nothing (the standing no-measure fence). Numbers of this
kind are already on `pin_deficit_ledger` in the archimedean coordinate
("Designed gap-1 schedule words run `δ ≈ 0–4` bits indefinitely",
measured there to `3^2364` moduli across four families, a reading that
page's adaptive hunts show is not uniform over designed schedules); this
is the same phenomenon in the 2-adic coordinate, independently measured,
and it is filed as a second coordinate on that lane, never as a new one.

**The next increment (stated, not run).** Force `v_2(q_{r_i})` from the
word's arithmetic. The pin recursion is an explicit automaton (this face's
five-row table), so `q_N mod 2^j` is a finite automaton state over the
word; the obligation is to prove that state cannot sit in `2^{d_i} | q` at
all but finitely many run starts of an H1 schedule. That is the
named successor branch (2-adic digit forcing), reached here with the
archimedean leg proved insufficient — which is the only thing this route
contributes to it.

## Reopening condition

A cap that charges the **pin** `q_N`, not the supply `y_N` — i.e. the
address lane — or a word-level argument that never passes through
realizability. **NZR** ("every H1 word has infinitely many pd run
representatives with `k_N mod 2^{a_N}` nonzero") must not be opened as a
parallel route: it is sufficient-only for TIF*_min (by SUPPLY-ZERO, a
finite seed contradicts it; no converse, since infinite binary support
need not place a one inside those windows), and its content is the
tracking-support question in block form.

## Lens accounting

The `+1` is spent in `A_N=C_N+2^N` and `x_N+1=q_N+M_Nk_N`; it creates
`h_0=1`, the event valuation, and the maximal-pin wrap. Ghost: there is no
integral `q+Mk` event stream. Twin: the `b=1` ray remains the recorded
infinite valuation degeneration. Exact integer arithmetic throughout; the
two completions meet on the one quotient division above.

## How to verify

From this directory after the evidence files are installed:

```sh
python3 evidence/main.py --output-dir /tmp/event-stream-cap-check
python3 evidence/util/probe_residue_lock.py --output-dir /tmp/event-stream-cap-check
python3 evidence/repair_guard.py /tmp/event-stream-cap-guard.json
! python3 evidence/repair_guard.py /tmp/event-stream-cap-strict.json --require-strict-bound
! python3 evidence/repair_guard.py /tmp/event-stream-cap-lock.json --accept-lock-as-positive
python3 evidence/supply_zero_equality_family.py /tmp/event-stream-cap-family.json
! python3 evidence/supply_zero_equality_family.py /tmp/event-stream-cap-family-mut.json --claim-single-point
python3 evidence/lock_sign_family.py /tmp/event-stream-cap-basin.json
! python3 evidence/lock_sign_family.py /tmp/event-stream-cap-basin-mut1.json --treat-lock-as-positive
! python3 evidence/lock_sign_family.py /tmp/event-stream-cap-basin-mut2.json --claim-lock-only-at-one-inf
```

Both drivers accept their output destination as an argument and write exact
JSON records there. Expected: the first prints `"verdict": "DEAD-READING"`
with both mutation counts nonzero; the second prints
`"verdict": "RESIDUE-INCREMENT-OK"` with both of its controls firing. The
universal absorption proof, the two counterexample-family proofs, and the
identification criterion are written out on this card and in the evidence
index; the finite runs corroborate them and demonstrate all four required
mutations firing.
