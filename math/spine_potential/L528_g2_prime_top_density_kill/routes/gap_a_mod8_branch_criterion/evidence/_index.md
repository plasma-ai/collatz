---
name: spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence
desc: |
  Twenty-nine independent exact-arithmetic drivers for the route's candidate
  theorems: the valuation/renewal identities, forced-letter law, series
  identity and all-period census legs (main.py); the corner valuation
  laws with the exhaustive confinement census (corner_law.py); the
  depth-2 return system, the exact (TRI-ret) readout with its modulo-27
  spent-side shadow, in-domain F4
  witnesses, divergence price, DICT readings and bounded-reset
  cylinders (return_system.py); the mod-8 return
  criterion with its eight-cell exit table and the unconditional
  descent/price/rate corollaries (mod8_return_criterion.py); the two
  dead-route probes (dead_route_probes.py); the two-completion seed
  legs — W′'s valuation law, H's ledger/series term identity, B″'s
  periodic sign law, E′'s sharp display (two_completion_seed.py); the
  COVER window-partition census (digit_cover.py); RATE-OCC's weld and
  occupancy transport with the sharp-cap crossing certificate
  (window_rate_floor.py); the occupancy floor, BLOCK-MEET, profile
  dictionary and reach ladder (occ_reach.py); the (RUN2) depth-2 run
  law and mod-3 confinement invariant (y_coordinate.py); the
  general-r paired demand (probe_paired_demand.py); and the
  reset-event system's five — the event census with (E-map)/(E-domain),
  the sibling comparison and the creature certificates
  (event_system.py); EVENT-FLOOR's elementary cap, effective charge,
  clock inequality and the (E-F2) tables and pins
  (event_floor_effective.py); the (E-F2c) rotation table
  (reset_readout.py); the third implementation from the ADM/LET
  primitives alone with (E-READOUT) and the B=1 telescope
  (resolve_event_system.py); and the code-independent census
  cross-check (independent_checks.py); and the event-clock thirteen —
  the cylinder-minimum carrier with exhaustive residue census
  (event_cylinder_minimum.py); the readout laws (TAU-LIMIT)/
  (NJ-UNIQUE)/(DIGIT)/(SEED-T)/(MIN-FLOOR)/(TRI)/(BIJ)
  (event_clock_readout.py); the raw-orbit grounding of the carrier
  (event_raw_grounding.py); the cylinder-DFS depth census
  (b1_cylinder_depth.py) with its complete anchor-scan cross-check
  (b1_depth_census.py) and the uniform-window census with the
  stability sweep (b1_census_uniform_window.py); jump-stream
  profiles (jump_stream_profile.py); the periodic-seed closed form
  (periodic_seed_closed_form.py); the coordinate weld
  (event_weld_check.py); the zero-jump run laws, steering family,
  universality and 3-adic gate (event_zero_run_transport.py); the
  independent third-implementation audit with raw-orbit teeth
  (event_clock_independent_audit.py); and two measurement
  appendices without teeth (frontier_entropy.py,
  covering_probe.py).  Deterministic, stdlib only, byte-identical
  JSON across runs.
tags: []
sources: []
created: 2026-07-31T00:00:00Z
updated: 2026-08-01T08:31:18Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/b1_census_uniform_window.py|b1_census_uniform_window.py]]:
stdlib only, exact integer arithmetic; the second, independent Z(B)
census DFS with an explicit UNIFORM relative window W applied to every
child (the jump-free child included) — the window-semantics study: at
W = 20 it reads Z(88) = 3 (a binding window truncates the measured
quantity), the sweep W = 25..40 is stable at every B; positional args
B W [H_CAP]; exits nonzero if the (MIN-FLOOR) band fails.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/b1_cylinder_depth.py|b1_cylinder_depth.py]]:
stdlib only, exact integer arithmetic; the cylinder-DFS depth census —
L(B), the trailing jump-free run Z(B), and node counts over B=1 event
words with minimum below 2^B; window semantics declared in the header
(jumping children only; the jump-free child is never windowed, so the
trailing-run measurement is never truncated); asserts the (MIN-FLOOR)
band at every B; exits nonzero on any violation.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/b1_depth_census.py|b1_depth_census.py]]:
stdlib only, exact integer arithmetic; the complete anchor-scan
cross-check of the cylinder DFS — every anchor below 2^B walked
literally (no caps, no windows); agrees with b1_cylinder_depth.py at
every exhaustively scanned B; exits nonzero on disagreement with the
baseline band.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/corner_law.py|corner_law.py]]:
stdlib only, exact integer arithmetic; exits nonzero if any corner law
disagrees with the literal shortcut map, if any even-valuation anchor fails
to exit at the predicted step, if the census or counting law misses, or if
any of the three mutations fails to turn red.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/covering_probe.py|covering_probe.py]]:
stdlib only, exact integer arithmetic; MEASUREMENT APPENDIX, no
mutation teeth — it grounds no law.  The (COVER-Q) probe: coverage of
residues mod 2^M by terminal carrier states of words of cost <= Q,
compared against the random-image model 1 - exp(-n/2^M).

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/dead_route_probes.py|dead_route_probes.py]]:
stdlib only, exact integer arithmetic; re-runs the two dead-route probes —
no forbidden reset transition at census scope, and the width-2/width-3
non-locality of the reset-to-window translation; exits nonzero if either
probe's conclusion fails.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/digit_cover.py|digit_cover.py]]:
stdlib only, exact integer arithmetic; checks COVER's window partition and
every finite-tail equivalence over all 1,024 reset words in `{0,1}^10`,
with DICT's shift read at its literal `+1`; two executed coordinate-mutation
witnesses and one would-fail witness; exits nonzero on any disagreement.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/event_clock_independent_audit.py|event_clock_independent_audit.py]]:
stdlib only, exact integer arithmetic; the independent
third-implementation audit — the carrier rebuilt from the (ADM)/(LET)
primitives alone with the RAW odd-Collatz orbit as ground truth
(S1-S13: carrier vs brute-force minima, (DIGIT)/(SEED-T)/(MIN-FLOOR),
the weld, (E-CONST-RUN)/(E-STEER)/(E-UNIV)/(E-GATE),
(RENORM)/(DESCENT)/(CONST-CAP)/(COUNT)/(ENTROPY) row, the C_8 facts);
two self-consistent mutants (--mutate tau_offset / pin_short) die by
raw-orbit disagreement, exit 1; prints INDEPENDENT AUDIT PASS, exit 0.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/event_clock_readout.py|event_clock_readout.py]]:
stdlib only, exact integer arithmetic; the readout laws on the
cylinder-minimum carrier — (TAU-LIMIT), (NJ-UNIQUE) exhaustive at its
stated scope, (DIGIT), (SEED-T) literal-vs-closed-form on every test
word, (MIN-FLOOR), (TRI), (BIJ) with the gate scan below 200,000; six
mutation teeth, each must go red; exits nonzero on any disagreement.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/event_cylinder_minimum.py|event_cylinder_minimum.py]]:
stdlib only, exact integer arithmetic; the cylinder-minimum carrier —
all nine complete B=1 words with K <= 22 censused exhaustively against
the literal event map (4,409,408 odd residues), 13 jump rows, the
(1,2,2,1) non-jump witness, 27 general one-step triples / 147,168
normalized residues, the 258-event Champernowne stress, the twin
control; four subprocess mutation teeth (tau_sign, target_one,
transport_exponent, drop_deposit), all must exit nonzero.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/event_floor_effective.py|event_floor_effective.py]]:
stdlib only, exact integer/`Fraction` arithmetic; checks EVENT-FLOOR's
elementary value cap (`z+8 <= (9/8)^k (z_0+8)`, exact), the effective charge
`10·2^{3h} <= z` on every completed block, the event-stream clock inequality
`K_{i+1} <= q* K_i + C/3` with zero violations, the LTE identity, the (E-F2)
trichotomy and exit alternative, the death tests, and the mod-12/mod-24
pins; seven mutation teeth at five distinct witnesses (incl. `ef_ratio` red
at `X = 123` — the `9/8` is exactly sharp — and `ef_drop_r` red at
`X = 38827`); exits nonzero on any disagreement.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/event_raw_grounding.py|event_raw_grounding.py]]:
stdlib only, exact integer arithmetic; the code-independent grounding
of the carrier in the RAW odd-Collatz orbit x -> oddpart(3x+1) — the
nine K <= 22 minima re-derived three ways (carrier / composed pin /
raw-orbit brute force), 774 multi-step general-r words (97
brute-forced), (SER-B1) exact on every word; two self-consistent teeth
red by raw-orbit disagreement.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/event_system.py|event_system.py]]:
stdlib only, exact integer arithmetic; the reset-event census below `2^20` —
every completed block walked literally against the corner map and compared
with (E-map)'s closed form, (E-domain) validity split, (E-aff) and low-bit
checks, the sibling `d=2`/`d=3` edge sweeps, nine constant-`d=2` finite
cylinders, and the creature certificates through `n = 8`; five mutation
teeth (three firing at the shared witness `X = 619` — independence thinner
than the count, see the route page's evidence paragraph); exits nonzero on
any disagreement.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/event_weld_check.py|event_weld_check.py]]:
stdlib only, exact integer arithmetic; the steady-drift coordinate
weld (W1)-(W4) — z+4 = X+5 on the shared face over 125,000 object
rows, the P5 CRT table reconstructed without importing it, Theorem F's
mod-8 shadows, the run-law counting-convention shift on 71,429 run
rows; three mutation teeth red; exits nonzero on any disagreement.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/event_zero_run_transport.py|event_zero_run_transport.py]]:
stdlib only, exact integer/Fraction arithmetic; the event-clock
zero-jump laws — (E-Z1)/(E-CONST-RUN) on 277,775 fixed-law rows, the
(E-NOAFFINE) mixed witness, eight (E-STEER) steering certificates with
full carrier integers through r = 3, (E-UNIV) on all 39 words over
{1,2,3} through length three, 426 exact 3-adic carrier rows and 324
suffix-forgetting checks for (E-GATE), and a declared cylinder census
at B = 28..48; three mutation teeth red.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/frontier_entropy.py|frontier_entropy.py]]:
stdlib only, exact integer/Fraction arithmetic; MEASUREMENT APPENDIX,
no mutation teeth — it grounds no law.  The (COUNT) word-count
recurrence against brute enumeration, the (ENTROPY) first-moment model
row against the census, and the (RENORM)/(DESCENT)/(CONST-CAP)
assertions re-checked at driver scope; the law-grade checks live in
event_clock_independent_audit.py.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/independent_checks.py|independent_checks.py]]:
stdlib only, exact integer arithmetic; the second, code-independent census
reproduction, written from the (ADM) primitives alone — event sources,
completed blocks, (E-domain) split, (charge-1), (E-aff)/(E-demand), and the
floor constant recomputation; exits nonzero on any disagreement with the
recorded figures.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/jump_stream_profile.py|jump_stream_profile.py]]:
stdlib only, exact integer arithmetic; jump-stream profiles c_0, c_1,
… to depth 120 for named words (all_h1/2/3, alternations, the
Champernowne creature) with the zero-pattern statistics and the
2^{-(3h+2)} heuristic printed beside the measurements; one mutation
tooth red.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/main.py|main.py]]:
stdlib only, exact `int`/`Fraction` arithmetic on every decisive path; exits
nonzero on any identity failure, any forced-letter ambiguity, any periodic
census survivor, or if either subprocess leg fails to turn red.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/mod8_return_criterion.py|mod8_return_criterion.py]]:
stdlib only, exact integer/`Fraction` arithmetic; checks Theorem F's
eight-cell exit table pure on the census and equal to the congruence-only
prediction, F1/F1′'s constraints and floors, the twin transport, and
Theorems G1–G3; three mutation teeth with a discriminating gate (a
surviving mutation exits 0 and fails the run).

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/occ_reach.py|occ_reach.py]]:
stdlib only, exact integer/`Fraction` arithmetic; checks BLOCK-MEET on
realized corner prefixes, the profile-to-occupancy dictionary on exact
feedback words, the universal floor (FLOOR) with its exact `1/alpha`
bracket certificates, the square-index frontier, and the reach ladder as
exact integer inequalities; five discriminating mutation teeth; exits
nonzero on any disagreement.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/out/_index|out/]]: Output artifacts — the green-run JSON reports of corner_law.py
(census bits 24), return_system.py and mod8_return_criterion.py
(census bits 18), two_completion_seed.py, digit_cover.py,
window_rate_floor.py, occ_reach.py, y_coordinate.py,
probe_paired_demand.py, event_system.py and resolve_event_system.py,
the three corner_law red-mutation reports, the return-system
mutation reports under mutations/, and the event-system red-tooth
logs under event_system.mutations/; all deterministic, regenerated
byte-identically by the cards' commands.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/periodic_seed_closed_form.py|periodic_seed_closed_form.py]]:
stdlib only, exact Fraction arithmetic; (PER) — the closed form of the
canonical 2-adic seed on constant and eventually periodic words, the
sign law (positive iff h <= 2), never-an-integer, and the 2-adic
congruence against literal minima; three mutation teeth red.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/probe_paired_demand.py|probe_paired_demand.py]]:
stdlib only, exact integer arithmetic; checks the general-`r` paired demand
exhaustively on every admitted `v_2(X+5) = 4` anchor under `2·10^7` — one
fresh valuation governs admission, run-completion, and run length, with the
ultrametric interlock to the door's demand and the exact density
bookkeeping; three mutation teeth with exact witnesses; exits nonzero on
any disagreement.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/reset_readout.py|reset_readout.py]]:
stdlib only, exact integer arithmetic; verifies `ord(9 mod 2^k) = 2^{k-3}`
for `3 <= k < 64` by the two-sided power test and the (E-F2c) rotation
table through `rho = 6` (admitting-class count equals the `h`-period at
every `rho`); exits nonzero on any inconsistency.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/resolve_event_system.py|resolve_event_system.py]]:
stdlib only, exact integer/`Fraction` arithmetic; the third implementation,
written from the filed ADM/LET primitives alone (shares no code with the
other drivers): census agreement, the literal block walks against the
paired-demand prediction, (E-aff)/(E-demand)/(E-Bgen), both charges, the
full (E-F2)/(E-F2b) tables and pins, (E-READOUT)'s joint class on every
valid target with six exact rotation-period certificates, the exact value
cap at 15,427 anchors, the B=1 per-edge identity and 42 composed
telescopes, the three sibling mod-16/32 face sweeps, and the creature
certificates; six mutation teeth (incl. `charge_129_9` red exactly at
`X = 38827`); exits nonzero on any disagreement.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/return_system.py|return_system.py]]:
stdlib only, exact integer/`Fraction` arithmetic; checks Theorem C's return
coordinates and recurrence on every census chain, the corrected C3 table,
Theorem D's telescope and window identity, the `(F1'-27)` spent-side law
and its exact form `(TRI-ret)` — `v_3(z_next-1) = r_prev + 2` with cofactor
`u_prev` — on every sustaining census edge,
in-domain F4 noncongruence witnesses, finite DICT readings, and the 494
bounded-reset cylinders; six mutation teeth with a discriminating gate (a
surviving mutation exits 0 and fails the run).

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/two_completion_seed.py|two_completion_seed.py]]:
stdlib only, exact integer/`Fraction` arithmetic; checks Theorem W′'s
valuation law and low-bit recursion on realized returns, Theorem H's
ledger/series term identity, Remark B″'s periodic sign law against
independently computed affine fixed points, and E′'s sharp escape bound on
every nonzero DICT shift; four mutation teeth with a discriminating gate
(a surviving mutation exits 0 and fails the run).

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/window_rate_floor.py|window_rate_floor.py]]:
stdlib only, exact integer/`Fraction` arithmetic; checks RATE-OCC's weld and
`z`-to-`X` occupancy transport on realized corner orbits, the `c = 251/250`
slow-word controller with both tracking bounds at every step, and the
`H = 64` crossing certificate against the SHARP cap by exact 200th-power
integer comparison (previous family member verified not to cross); four
discriminating mutation teeth; exits nonzero on any disagreement.

[[spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/y_coordinate.py|y_coordinate.py]]:
stdlib only, exact integer arithmetic; checks (Y1)–(Y5) — the depth-2 run
law and the mod-3 confinement invariant in the `x+5` coordinate —
exhaustively under `2·10^7`, including the (Y5) exclusion sweep over every
`v_2(X+5) in {5,6}` anchor; four mutation teeth (rival coordinates carry no
run information); exits nonzero on any disagreement.  See the card notes on
its internal key numbering and the visit-tally histogram.

***

**Per-clause coverage map for the repaired C/F/G/D package.**  No finite
census proves an infinite clause; the page's exact derivations remain the
warrant.  The machine legs watch the decisive identities as follows:

- `return_system.py`: C1/C2 and the corrected C3 table, C4's finite cylinder
  inhabitants, D's exact telescope, the exact `(TRI-ret)` readout and its
  `(F1'-27)` mod-27 shadow, and F4's
  constructive witnesses inside the F1+F3 domain;
- `mod8_return_criterion.py`: F1, F1' modulo 9, F2, F3, and the exact G1–G3
  arithmetic;
- the prose proofs: C0's infinite recurrence, C4's exponent and periodic
  disposal, the all-`m` progression argument in F4, and every infinite-orbit
  consequence.

Thus no single driver is advertised as a C–G gate.  The two named drivers
jointly watch every repaired finite identity, and each new repair has a
discriminating red mutation.

**What `main.py` checks.** Theorem A's valuation/exactness equivalence, the
correction identity `2^{e_N} b_{N+1} = A_N + j_N 3^{D_{N+1}}` and the shift
renewal `(U)` as exact `Fraction` identities at 480 canonical hops (three
live corner words, 160 hops each; exact sites 14 / 9 / 12); the forced-letter
law at every exact read; deposit-deletion sensitivity (70/480 hops change
classification); the series identity `(SER_n)` exactly and modulo `2^{E_n}`
on four synthetic exact tails (40 + 12 + 10 + 9 hops — **the 40-hop tail is
the trivial cycle `(d,m) = (1,1)`, flagged as such in the output; the
non-trivial exact tails are 12, 10 and 9 hops**); the forced-choice census
over 4,096 odd local sources (1,536 admit an exact continuation, 1,024 force
letter 1, 512 force letter 2, 0 ambiguous — admission rate exactly `3/8`);
and all 126 depth patterns of period `<= 6` (21 supercritical, 105
subcritical, 0 critical) with 372 exact valuation-drain identities.

Two subprocess legs must exit nonzero.  `deposit_sign` is a genuine mutation
of the load-bearing composition — `compose_pattern` is re-run with the
deposit `-1`, giving `(a,c,q) = (9,-1,8)`, `y* = +1`, and the realized `3x-1`
cycle `5 -> 7 -> 10 -> 5`.  `drop_supercriticality` is a
**hypothesis-necessity control, not a mutation**: it evaluates the unmutated
`+1` composition on the subcritical pattern `(1)` and reports `y* = 1` with
the plus cycle `1 -> 2 -> 1`.  Both exit 1.

The JSON field `supercritical_eventually_exact_periodic_survivors: 0` is an
invariant asserted live (`assert ystar < 0` inside the census), not a
computed count; the lines that look like the count are unreachable.

**What `corner_law.py` checks.** (ADM) exhaustively on all 2,048 odd residues
mod `2^12`, comparing the congruence prediction against the literal shortcut
map re-run step by step; (LET) at every admissible residue; (DROP) at 2,047
letter-1 and 1,024 letter-2 hops below `2^14`, including the closed form;
(ODD) at 682 even-valuation anchors below `2^14`, each exiting at exactly the
predicted step `(v_2(x-1)-2)/2`, with least witness `2^V+1` at every even
`V` and synthetic checks to `V = 40`; (V3) at 456 letter readouts and 205
`v_3` run identities; (CEN) the exhaustive confinement census (default bits
20; `--census-bits 24` reproduces the filed 15-step maximum); (CNT) the exact
survivor count `2^{K-1}(3/8)^n` asserted for every `4n <= K` (per-code pin:
one class modulo `2^{n+Delta_n+1}`); (E1*) the realization identity, the
exact `R_N` recursion, the tight `1/3` contraction and the `log_3 m_0` onset
on six seeds; (NTS) the subcritical NT leg on all 2,046 patterns of period
`<= 10` (9,285 tame-membership checks); and (TWIN) the twin control — the
`3x-1` anchor form run against the literal minus map, confirming that the
realized twin cycle `5 -> 7 -> 10 -> 5` **satisfies** ODD, so ODD is
necessary and never a kill.

Three legs of load-bearing code, each required to exit nonzero:

- `odd_law` — asserts that even `v_2(x-1)` survives; refuted by the real
  step function at `x = 17`;
- `adm_law` — widens admission to `x = 3 (mod 16)`; refuted by the real hop
  at `x = 3` (`d = 2`, `g = 3`);
- `onset` — sharpens the `1/3` contraction to `1/4`; refuted by the trivial
  cycle, which attains `1/3` exactly.

**What `return_system.py` checks.** Theorem C's return coordinates
`3X-1 = 2^{2r+4}u`, run lengths, and recurrence `(C-rec)`/`(C-aff)` against
the literal shortcut map on every census chain below `2^18` (2,897
sustaining return edges, each an exact multiplicative window of Theorem D's
identity); the corrected C3 exit table on 30 synthetic valuation classes
`q = 2..31`; D's sharpness exhibit for the abstract affine recurrence;
finite DICT readings on realized and killed prefixes; and all 494
bounded-reset cylinder words (`B <= 3`, length `<= 4`) from their least
positive representatives; the exact modulo-27 spent-side split on every
sustaining edge, including `(0,47)->(0,53)` and `(1,5)->(0,17)`; and 24
constructive in-domain F4 witness pairs, for `3 <= m <= 14` and both reset
parities.  Six mutation teeth — `deposit_sign`
(`+1 -> -1`, refuted at `x = 107` while the twin fixed point `z^- = 8`
survives), `demand_parity` ("even `v_2` sustains", refuted at valuation 3),
`drift_constant` (`c` sharpened by `1/100`, refuted by `3^12 > 2^19` vs
`3^241 < 2^382`), `spent_mod27_blind` (the zero-reset lift is `19`, not `1`,
modulo 27), `f4_stride_doubled` (the doubled step misses the exact
valuation-three class), and `tri_ret_offset_shifted` (the shifted offset
`r_prev + 3` refuted at `v_3(136-1) = 3`) — each exhibits an exact refuting
witness; the gate discriminates (a surviving mutation exits 0 and fails the
run) and requires the `MUTATION FIRED` line.

**What `mod8_return_criterion.py` checks.** Theorem F's eight-cell
`(r mod 2, u mod 8)` exit table, computed from the congruences alone in a
function that walks no orbit, then confirmed pure on all 10,922
even-`q` depth-2 anchors below `2^18`; the mod-24 admitted classes
`{23}`/`{5}`;
F1's `u = 5 (mod 6)` and the attained floors `z >= 40`, `>= 160` at
`r >= 1`; F1′'s mod-9 rigidification (general anchors carry all of
`{2,5,8}` in every `r mod 3` class, return images exactly the predicted
single residue); the twin transport (the realized twin cycle occupies the
twin's admitted cell `(r,u) = (0,1)`, a plus-lane exit cell); G1's descent
arithmetic; G2's constants in exact rational input; and G3's identity as an
exact rational identity on four synthetic reset streams.  Three teeth
(`mod8_swap`, `descent_threshold`, `u_mod3_free`), discriminating gate.

**What `dead_route_probes.py` checks.** Probe 1: every odd seed below
`2^20` walked on the literal map; all four reset-parity transitions and all
eight parity triples occur; the `(r_k, r_{k+1})` pair counts fall in the
geometric ratio 4 per unit of reset.  Probe 2: for every reset word in
`{0,1,2}^4`, the return-block window integers `t_j` computed from the
nested cylinder minima; every width-2 and width-3 reset window is
multi-valued (no bounded-window translation at tested widths); the
constant-reset word gives `t_j = 7` at every boundary (the letter-2 fixed
point `-5` read in 3-bit windows).

**What `two_completion_seed.py` checks.** VAL/SER: on 248 realized returns
from admitted census anchors, the exact valuation law
`v_2(P_K z_0 + C_K) = 3K + 2R_K + 2r_K + 3` with odd part `u_K`, the
low-bit recursion `A_{K+1} = 3^{r_K+2} A_K + 2^{v_2(A_K)}` with the mod-8
letter reading (`lowbit_recursion_holds`), and the term identity
`Q_j/P_j = 2^{-rho_j}` between the seed series and the convergent ledger.
PER: the sign law on 8 purely periodic and 3 eventually periodic reset
words — supercritical periods (`Delta_P > 0`) have negative 2-adic seeds,
subcritical positive, each checked against the independently computed
affine fixed point, with the 2-adic residual valuation strictly increasing
(to 80/277/472 over the checked horizons).  DISP: E′'s bound
`Z_j > 2^{N_j - d_{j+1}}` at all 2,040 nonzero DICT shifts over 2,816
corner block transitions, min slack `3527560040/3486784401` (tight to
about 1.2%), with the Ψ page's weak form also confirmed.  Four teeth —
`deposit_sign` (the twin's `-1` breaks `A_K = Q_K z_K`), `sign_law`
(flipped periodic sign law), `dict_plus_one` (the shift read off `x^min`
instead of `x^min + 1`), `sharp_bound` (one more power of 2) — each exit
1 with a discriminating gate.

**What `digit_cover.py` checks.** COVER on all 1,024 reset words in
`{0,1}^10`: the carry data `2^N x_N = 3^D n + c` against brute cylinder
minima, the N1 digit identification (DICT's `t_j = -(x^min+1)3^{-D}` with
its literal `+1`) at 15,360 block transitions, the window partition
`covered == range(N_first, N_full)` asserted literally, and every
finite-tail COVER instance (15,360).  Teeth: the stacked return-window lift
confused with the DICT shift (executed witness), the gap window started one
bit left (executed witness), and a zero-width gap window (a would-fail
witness — it records the position the mutated partition misses rather than
executing the mutant).  Run with `--reset-depth 10`.

**What `window_rate_floor.py` checks.** RATE-OCC's three legs.  TRANSPORT:
75 exact return edges on 24 freshly walked realized corner orbits — the
weld `Q z = P z_0 + C`, `z = (P/Q)(z_0+S)`, and the occupancy implication
`X <= z <= 2^{J+H}` at `J = ceil(Delta_K)`.  CONTROLLER: 256 exact
decisions of the `c = 251/250` slow word (`(P/Q)^{250} <= ((M+k)/M)^{251}`
as a pure integer comparison) with both tracking bounds
(`e_k <= alpha`, `e_k > -(b+d)`) asserted at every step.  CERTIFICATE: the
`H = 64` crossing at `m = 349`, `J = 87600`, `K = 16(2^{87250}-1)`, decided
against the SHARP cap `32(H+1)2^{199H/200}(J+1)2^{199J/200} + 2^{29}` by
exact 200th-power integer comparison; the previous family member `m = 149`
verified NOT to cross; the integer weak bound `32(H+1)2^H` recorded beside
it (margin floor 1).  Teeth (4): deposit `+1 -> -1`; `3X+1` in the `z`
coordinate; dropped orbit constant `H` (cylinder lifted by direct
re-extraction to `X_0 = 4295072875`, `z_1 = 5435951608 > 2^{29}` at
`J = 29`); exponent `199/200 -> 1` (refuted against both cap forms).  Run
with `--certificate-h 64`.

**What `occ_reach.py` checks.** BLOCK-MEET on 12 realized corner prefixes
(49 factor-2 steps, 6/6 spanned blocks met, observed maximum 5 returns in
one dyadic block, at `X_0 = 322667`, `q = 18`); the profile dictionary on
exact 20,000-step feedback words (logarithmic `c = 251/250`, power
`theta = 1/2`, linear `gamma = 1/10`, and the extremal `r = 0` word
attaining (FLOOR) exactly — 589/2354/9416 at `J = 100/400/1600`); the
universal floor `F(J) >= floor(J/alpha)+1` with `1/alpha` bracketed by the
exact certificates `9^{5884} < 2^{3·5884+1000} < ... < 9^{5885}`-side
comparisons; the square-index frontier excesses 46/88/171 at
`J = 50/200/800`; and the reach ladder as exact integer inequalities
(including the sharpened-vs-filed crossing `m = 15749` vs `15949` at
`H = 4000`).  Teeth (5), each discriminating.

**What `y_coordinate.py` checks.** (Y1)–(Y5) exhaustively under `2·10^7`:
138,888 corner chains, 166,657 depth-2 anchors ((Y1)/(Y2) at every one),
20,831 `r = 0` transfers (`Y' = 9Y/8`) and 5,210 `r = 1` transfers
(`Y' = (27Y+48)/32`), 12,888 completed runs obeying
`run = (v_2(X+5)-4)/3` and the mod-3 invariant, and all 468,750 anchors
with `v_2(X+5) in {5,6}` shown to have inadmissible successors; the count
of `v_2 = 4` anchors equals the count of length-0 completed runs (41,659).
Teeth (4): rival coordinates `x-1`/`x+3` carry no run information; run
divisor 3 not 2; invariant mod 3 not mod 2.  Two card notes: the driver's
internal JSON keys swap the (Y4)/(Y5) numbering (the printed
`Y1/Y2/Y3/Y5` line labels the (Y4) `r = 1` transfer count as "Y5" and the
`Y4_run_law_and_mod3` key carries the (Y5) content — every assertion tests
the right law; do not match counts to clause numbers by key name); and
`valuation_histogram` is a visit tally over overlapping walked chains, not
a residue-class density.  Run with `--limit 20000000`.

**What `probe_paired_demand.py` checks.** The general-`r` paired demand,
exhaustively on all 208,329 admitted `v_2(X+5) = 4` anchors under `2·10^7`
(resets observed to `r = 9`; the sweep is over the residue class with the
anchor's own admission tests, not conditioned on chain survival):
`Y' = 6(1+3^r u)` with `v_2(Y') = 1 + v` exactly; admission iff `v >= 3`;
the ultrametric interlock through `8·3^r u` (valuation exactly 3; cases
156,245 / 26,040 / 26,044); completion iff `v = 0 (mod 3)` with length
`(v-3)/3` (29,761 / 14,883 / 7,440); the `r = 1` display
`v_2(9w+1) = v + 2`; and the exact density bookkeeping on `2^{19}` odds
(pair `74,898/524,288 ≈ 1/7`, reset-1 exactly `1/4`).  Teeth (3):
admission threshold lowered to `v >= 2` (witnessed non-anchor successor);
completion read mod 2 (an even `v = 1 (mod 3)` witness dies at valuation
5); the `r = 1` display shifted by one.  Run with `--limit 20000000`.

**What this does not check.** No finite run bears on the route's open content
— the adaptive aperiodic exact bulk.  The confinement census is
bounded-horizon **computational evidence** and the counting law is
**aggregate** — neither is a step in any argument on the route page.  The
period censuses corroborate the symbolic all-period proof; they are not its
warrant.  The return-system and mod-8 censuses corroborate Theorems C–G at
finite scope; the congruences and identities, not the censuses, carry the
candidate proofs.  The (Y) censuses corroborate laws whose proofs are
two-line valuation computations; the paired-demand densities are heuristic
calibration, never a measure claim.
