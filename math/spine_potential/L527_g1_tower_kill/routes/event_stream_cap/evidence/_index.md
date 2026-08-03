---
name: spine_potential/L527_g1_tower_kill/routes/event_stream_cap/evidence
desc: |
  Exact evidence for the dead run-cluster RC-cap reading: the event
  dictionary cases, both cluster quotients, unbounded overlap and maximal-pin
  carry families, finite-seed supply absorption, the identification
  criterion with its bounce witness, the parity lock, the lock-margin
  sweep, the exact corridor comparisons, four mutation controls, the
  SUPPLY-ZERO equality-family sweep, and the lock-sign basin family.
tags: []
sources: []
created: 2026-07-31T19:18:38Z
updated: 2026-08-01T02:48:22Z
---

# spine_potential/L527_g1_tower_kill/routes/event_stream_cap/evidence

[[spine_potential/L527_g1_tower_kill/routes/event_stream_cap/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/event_stream_cap/evidence/lock_sign_family.py|lock_sign_family.py]]: Exact controls for the lock dictionary (`lock at N ⟺ k_N even`) and the `−1`-basin family (census 1,316 to `−4000`, deepest 60 lock with `h = −n > 0`, non-basin negatives never lock); two mutations must exit nonzero.

[[spine_potential/L527_g1_tower_kill/routes/event_stream_cap/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/routes/event_stream_cap/evidence/requirements.txt|requirements.txt]]: ...

[[spine_potential/L527_g1_tower_kill/routes/event_stream_cap/evidence/supply_zero_equality_family.py|supply_zero_equality_family.py]]: Exact sweep certifying the weak SUPPLY-ZERO bound is attained exactly on `1 ≤ N ≤ v₂(n)` (18,000 pairs, both proof steps checked pointwise); the single-point sharpness mutation must exit nonzero.

[[spine_potential/L527_g1_tower_kill/routes/event_stream_cap/evidence/verify/_index|verify/]]: Preserved Wave-7 exact verifier and frozen-surface candidate verdict for BUNDLE.

[[spine_potential/L527_g1_tower_kill/routes/event_stream_cap/evidence/wave7_repair_guard.py|wave7_repair_guard.py]]: Exact repaired-face guard for the weak SUPPLY-ZERO boundary and negative lock sign; both frozen defects are firing mutations.

***

## What the main driver checks

`main.py` is a from-scratch, standard-library-only exact-integer driver. It:

1. reconstructs `C_N,O_N,q_N,h_N,k_N` and the cylinder identity on every
   tested clock;
2. verifies the event congruence through `a_N+1` at every selected pd event;
3. reproduces the four genuine orbits, the `2 -> 6 -> 13` borrowing witness,
   the 21/1,361/374 Fibonacci calibration, and clocks 239/240;
4. constructs constant-`h` and whole-run clusters;
5. checks the `D=144,257` unbounded-overlap schedules and `L=145,258`
   full-window carry schedules, including their H1 score certificates;
6. exhausts every seed `1 <= n <= 65535` under the exact supply recurrence
   (983,956 transitions), checking absorption by `bit_length(n+1)+2`;
7. directly recomputes Euclidean pins on all 4,094 parity words of length at
   most 11 (40,962 transitions), exercising every row of the step table;
8. demonstrates a wrong-sign event mutation and a frozen-seed schedule shuffle
   both firing.

## What the residue probe checks

`util/probe_residue_lock.py` is a second standard-library-only exact-integer
driver, independent of the step table (every `(q_N, h_N)` by direct Euclidean
division). It:

1. verifies the identification criterion — `−h_N ≡ nu(w) (mod 2^N)`,
   `−h_N < 2^N`, and `(−h_N = R_N) ⟺ (h_N <= 0)` — at every clock on the
   genuine seeds 27, 703, 26623, 3397045351, and `2^61−27` (952 clocks);
2. checks the LOCAL jump theorem (at `h_N <= 0` and `h_{N+1} <= 0`, an
   `h`-jump at `N` iff `bit_N(n) = 1`) with zero violations, pins the
   persistence counterexample (`2^61−27`: bounce clock 3 after a maximal-pin
   wrap, with no seed bit there), and checks the final-stretch jump-set =
   seed-support equality (stretch starts 3, 7, 12, 4, 4);
3. verifies the parity lock engages exactly at the absorption clock
   (`N_0 = 5, 10, 15, 32, 61` against bounds `7, 12, 17, 34, 63`) and
   recovers each seed from the word alone as `−lim h_N`;
4. runs the lock-margin sweep: 56 H1-admissible gap-one schedules (start
   depths 3–52 × seven ratios in the corridor, all score drops positive),
   444 measured run starts — largest margin `−2`, largest `v_2(q_r)` 8,
   exact histogram `{0: 214, 1: 128, 2: 54, 3: 20, 4: 14, 5: 10, 6: 3,
   8: 1}`;
5. checks the archimedean corridor by exact integer power comparison at all
   seven ratios plus the beyond-threshold control `8/3` (`2^5 > 3^3`);
6. demonstrates a wrong-sign identification mutation (947 of 952 clocks
   reject, plus the word-level `R_N` form) and a depth-shuffle mutation both
   firing.

No floating point is used in any decision. The proofs of the universal step
table, absorption, the identification criterion, the corridor bound, and the
parameterized obstruction families are on the route card; the finite drivers
are corroboration and regression evidence, not extrapolation.

## Run

```sh
python3 main.py --output-dir /tmp/event-stream-cap-check
python3 util/probe_residue_lock.py --output-dir /tmp/event-stream-cap-check
```

Success writes `report.json`, `report.md`, `manifest.json`, and
`residue_lock.json`, prints their digests, and exits zero; the output
destinations are explicit arguments. Expected verdicts: `DEAD-READING` from
the main driver and `RESIDUE-INCREMENT-OK` from the probe, with all four
mutation controls firing.
