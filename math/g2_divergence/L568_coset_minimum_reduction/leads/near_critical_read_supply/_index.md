---
name: g2_divergence/L568_coset_minimum_reduction/leads/near_critical_read_supply
desc: |
  At near-critical rungs — (2^{v+1} - 1)|2^A - 3^K| < 2^A, exactly where
  zero_read_depth_persistence's no-dip lemma dies — the local supply law
  still fails: a universal principal-sheet boundary ray has zero reads
  at its designated height-A state and at every actual orbit visit, for
  every odd conductor, so near-criticality plus principal-sheet local
  admissibility does not force a read, and any surviving supply law
  needs a genuinely orbit-global gate.  Beside the refutation, an exact
  classification of every lowest-endpoint read: head/carry coordinate
  (h, B, j), converse parametrisation, exact multiplicity, and the
  weighted keyhole mass identity.  Tier-0 author-recorded.
tags: []
sources: []
status: open
created: 2026-08-01T01:52:47Z
updated: 2026-08-01T02:07:15Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/near_critical_read_supply

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/near_critical_read_supply/evidence/_index|evidence/]]: Five drivers behind the near-critical supply dichotomy, dispatched by
main.py with bound exits and required verdict lines: the CV1-clean
cofinality enumerator (exact convergent certificates, the fifteen
coprime K <= 1000 cells), the lowest-endpoint class-theorem battery
(biconditional, converse, multiplicity, the exact counts at
(84,53)/(233,147), witnesses, exponent-window fractions), the
two-quantifier thread census with the boundary-ray rows and the
quantifier-splitting pins, an independent no-import boundary replay,
and five planted mutation controls, each measured to move content and
die.  Stdlib only; exact integers decide every verdict; outputs are
regenerate-on-demand under output/.

***

**Status: open.**  This lead settles, negatively, the question
[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
poses in its closing clause: whether the reads its clause 1 cannot exclude at
near-critical rungs are the ones a supply law needs.  At the precise
finite-local scope — near-criticality of the rung plus principal-sheet local
admissibility — they are not: the supply lower bound is zero there too, under
both visit quantifiers, and the refutation is a theorem, not a census.  What
survives is sharper: any positive supply statement must add a genuinely
orbit-global gate (clause 5).  The lead also records the exact
lowest-endpoint read classification (clause 1), which names the carry
coordinate any surviving nonlocal law must act on.

**Coordinate.**  That of
[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/_index|endpoint_height_reach]],
used verbatim: at a rung `(A,K)` put `D = |2^A - 3^K|` (odd) and
`H = <2> <= (Z/DZ)^*`; for a height-`A` state `m = 2^A + R` (`0 < R < 2^A`)
put `X = [D R]_{2^A}` and `b = [-X]_D`, with `B_0 = b` and
`B_{s+1} = (B_s + (B_s mod 2) D)/2`, so `B_s = [b 2^{-s}]_D`.  With `v = 6`,
endpoint `s` is a **dip** when `s >= v`, `B_s` is odd and `2^v B_s < D`, and
a **read** when it is a dip whose tape block on `[s-v, s]` equals `0^v 1`.
Only L568's unconditional dictionary is used; refuted L419 is not used
anywhere.  A rung is **near-critical** when `(2^{v+1} - 1) D < 2^A` — at
`v = 6`, `127 D < 2^A` — the exact regime where
[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
clause 1's hypothesis fails.

**1. The exact lowest-endpoint class theorem.**  Let `A >= 1`, `D >= 3` odd,
`m = 2^A + R`, `h = v_2(R)`, and put

```
L = 2^(A-h),   rho = R/2^h,   x = [D rho]_L,   B = [-x]_D,   j = (x+B)/D.
```

Then `x` is odd in `[1, L-1]`, `j` is a positive integer, and

```
m reads at its lowest endpoint h   iff   h >= v, j even, 0 < B < D/2^v
                                   iff   h >= v, B odd,  2^v B < D.
```

The **criterion direction is
[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
clause 1's**, in the same coordinate (`x' = x`, `B_{h_0} = jD - x'`, the same
parity equivalence and automatic-tape step, the same `(84,53)` sharpness
witness below); it is restated here only so the new content composes.  New
here:

- **the biconditional packaging** (clause 1 states the necessary direction;
  its proof steps are each equivalences, and the converse is made explicit);
- **the converse parametrisation**: for `h`, `1 <= B < D`, and `j >= 1` with
  `0 < jD - B < L` and `j` even iff `B` odd, the residue
  `rho = [D^{-1}(jD - B)]_L`, `R = 2^h rho` is the unique height-`A` residue
  with valuation `h` and endpoint head `B`;
- **the exact multiplicity**: with `J_h(B) = floor((L+B-1)/D)`, the number of
  represented residues at head `B` is `c_h(B) = floor(J_h(B)/2)` (`B` odd) or
  `ceil(J_h(B)/2)` (`B` even);
- **the sheet transfer**: `b = [2^h B]_D`, so in the unit case
  `b in +-H iff B in +-H` — the endpoint head sees the principal sheet;
- **the weighted keyhole mass identity**: the principal-sheet
  lowest-endpoint supply at scale `h` is exactly
  `sum_{B in (H u -H), B odd, 2^v B < D} c_h(B)` against the corresponding
  full sum — a coordinate identity, not an equidistribution assertion.

*Proof sketch (each step an equivalence).*  `X = 2^h x`; `B_h = [-x]_D`; the
tape clause at `h` is automatic for `h >= v`; `B = jD - x` with `D, x` odd
gives `B odd iff j even`; `b = [-2^h x]_D = [2^h B]_D` and multiplication by
`2^h` fixes `H`-cosets; odd `D` permutes odd residues mod `L`, which gives
the converse and the count.  []

**2. Exact evaluation at three different near-critical margins.**  The
near-critical rungs with `K <= 1000` (coprime pairs; clause 4) begin
`(84,53), (233,147), (317,200)`, with margins `2^A/D` = `478.397...`,
`137.738...`, `192.863...` — all in the band `2^{v+1} < 2^A/D < 2^{v+3}`.
With `D_84 = 3^53 - 2^84 = 40432553845953101497907` and
`D_233 = 2^233 - 3^147` (a 227-bit integer), the class theorem's counting
formula gives, before any sheet restriction:

| rung | endpoint | reading height-`A` residues | per-head multiplicity |
|---|---:|---:|---:|
| `(84,53)` | `h=6` | `947637980764525816356` | `3` |
| `(84,53)` | `h=7` | `315879326921508605452` | `1` |
| `(84,53)` | `h>=8` | `0` | — |
| `(233,147)` | `h=6` | `782933359827393401844917277564447409110759290358188704743027425756` | `1` |
| `(233,147)` | `h>=7` | `0` | — |
| `(317,200)` | `h=6` | `10815551673742116879659306526674902313317286259274220850040931552226365791233482488168451743` | `1` |
| `(317,200)` | `h>=7` | `0` | — |

The class structure changes with the margin (two readable scales at
`(84,53)`, one at the others; multiplicity 3 vs 1), so the additional rungs
are not cosmetic repeats.  The construction `x = 2D - 1` (head `B = 1`,
quotient `j = 2`) pins existence at every near-critical rung: read sets
`{6, 35, 57}` at `(84,53)`, `{6, 173}` at `(233,147)`, `{6, 123, 181}` at
`(317,200)`, each entering with carry exactly one.  Existence does not imply
supply.

For sheet-restricted sampling the factor-free census is the standing datum:
over the explicitly indexed coordinate window `0 <= t < 200000`, heads
`B = [2^t]_D` (plus) and `B = [-2^t]_D` (twin), counted with the
represented-state multiplicity `c_6(B)`, the read fractions are exactly
`4755/747461` and `4659/747448` at `(84,53)`, `1569/215289` and
`1590/215087` at `(233,147)`.  These are restricted exponent-window values,
never asymptotic densities.  A separate small-head census (`1 <= B <= 65535`)
exists in the evidence; it is **not comparable** to the exponent-window
census and must not be read beside it: at `(84,53)` the small-head window
lies entirely below the dip threshold `D/2^v`, so every odd head there reads
(plus-sheet fraction `3051/7971`, more than a third), whereas `+-2^t` heads
are spread over `[1,D)` and read at `4755/747461` (well under one percent).
The small-head census is non-load-bearing and
conditional on its embedded factor/order table (the table's products are
checked exactly in the driver; its primality entries are data); nothing
below depends on it.

**3. The universal zero-read boundary ray: the local supply law is false.**
For every `A >= 7` and every odd `D >= 3`, let `m_A = 3 * 2^(A-1)`,
`N_A = 3 * 2^A`.  Then:

1. `m_A` is a height-`A` window state whose normalized base is a unit on the
   twin (or merged) principal sheet — exponent certificate
   `b = [-2^(A-1)]_D`, no factorization needed;
2. `m_A` has no `v = 6` read: its only tape-eligible endpoint is `A-1`
   (endpoint `A` is blocked by the set bit at `A-1`; all lower positions
   have closing bit zero), and there `B_(A-1) = [-1]_D = D - 1`, **even** —
   no dip, no read;
3. the actual `T`-orbit of `N_A` visits the height-`A` window exactly once,
   at `m_A`, and reaches `1` after exactly `A + 5` shortcut steps.

So the read count is zero under **both** quantifiers — at the designated
state, and at every actual orbit visit to the required height — for every
odd conductor, in particular at every near-critical S-unit rung.  The
statement "near-criticality plus principal-sheet admissibility forces a read
at some mandatory height-`A` visit" is **false**, and not by a sporadic
counterexample: the obstruction is a universal ray.

**Provenance, stated plainly.**  The ray, its endpoint failures, and its
orbit length are already recorded on
[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]
as the `q = 3072` pure-run ray; no novelty is claimed for the ray.  What this
clause adds: that page's read-free **criterion** is gated on
`127 D >= 2^A`, while the ray's argument never uses that hypothesis — the
ray extends into exactly the near-critical regime the criterion excludes
(verified for every odd `D`, not only near-critical ones); the
single-visit-at-`A` fact the every-actual-visit quantifier needs; and the
explicit pins at three near-critical rungs.  Because the deciding argument
is uniform in `D`, the near-critical regime was never a candidate supply
source at this local scope — the refutation does not need near-criticality,
which is the sharpest way to state it.

**Finite thread-family replay (both quantifiers, executable).**  The family
`1 <= B <= 1023`, `h = 6`, principal sheets, all parity-compatible
quotients, seeded at twice the designated state:

| rung | threads (plus/twin/merged) | designated-zero | every-visit-zero | actual visits |
|---|---:|---:|---:|---:|
| `(84,53)` | `408` (`360/48/0`) | `120` | `117` | `453` |
| `(233,147)` | `40` (`40/0/0`) | `11` | `11` | `40` |

All `448` trajectories reach `1` by direct iteration.  The two quantifiers
cannot be collapsed: exactly three `(84,53)` rows are designated-zero yet
read on a later actual visit — `(B,j) = (648,1)` and `(864,1)` (second visit
reads at endpoint `75`) and `(972,3)` (eight visits; reads at `65, 75, 40,
20`).

**4. Near-critical rungs are cofinally nonvacuous (CV1-clean).**
`log_2 3` is irrational (a rational identity would give `2^p = 3^q`,
contrary to unique factorization), so its continued-fraction convergents
`A/K` are infinite and satisfy `|K log_2 3 - A| < 1/K`.  For
`delta = K log_2 3 - A` with `|delta| <= 1`, the mean-value theorem gives
`|2^A - 3^K|/2^A = |1 - 2^delta| < 2|delta| < 2/K`, so every convergent with
`K > 254` is near-critical; `D` is odd always, and `D >= 3` for `K > 254`
since `|2^A - 3^K| = 1` has only its small classical solutions.  Convergent
denominators are unbounded and convergents are in lowest terms, so the
family is cofinal and coprime.  Only the elementary convergent theorem is
consumed; no anchored effective-irrationality input (CV1 respected).  The
tier-2 CF ladder carried by L261 supplies standing context: its certified
convergents include `84/53`, `485/306`, `1054/665`.  **`(233,147)` is a
semiconvergent, not a convergent** (`233/147 = (2*84+65)/(2*53+41)`); it is
genuinely near-critical (`127 D_233 < 2^233`, exact integers), but the
cofinality proof does not produce it, and neither it nor `(317,200)` is on
L261's certified list.  Exhaustively, the **coprime** pairs with
`K <= 1000` satisfying `127 D < 2^A`, `D >= 3` are exactly fifteen:
`(84,53), (233,147), (317,200), (401,253), (485,306), (569,359), (653,412),
(737,465), (821,518), (886,559), (1054,665), (1222,771), (1287,812),
(1371,865), (1539,971)`.  Without the coprimality restriction there are
twenty-two: the seven extras — `(168,106), (252,159), (802,506), (970,612),
(1138,718), (1306,824), (1455,918)` — are all integer multiples `d(A,K)` of
coprime near-critical cells; near-criticality persists under
`(A,K) -> d(A,K)` while the margin contracts by roughly the factor `d`
(exact statement: `|1 - (3^K/2^A)^d| ~ d |1 - 3^K/2^A|` for small
deviations; the enumeration is the exact record).

**5. The L582 boundary and the surviving statement shape.**  L582
(`proved | 2`) realizes every finite nonzero parity word by a positive
integer orbit that reaches `1`, so no fixed finite parity/residue proxy can
imply divergent residual membership.  The class theorem evades L582's
finite-word scope — near-criticality is a property of the external rung
`(A,K)`, not of any finite parity word — but clause 3 shows rung
nonlocality alone is still insufficient.  Any positive supply statement that
remains possible must therefore add an orbit-global gate which

1. follows from the residual `DIV*/H1` enemy class or an all-rung coherence
   theorem;
2. is independently nonvacuous;
3. excludes the terminating boundary ray without inserting nontermination
   or the read conclusion by definition; and
4. forces the weighted small-odd-head mass of clause 1 along actual
   mandatory visits.

No such gate is constructed here, and no claim is made that one exists.
The aggregate head-density route is a lossless reformulation, not a bound:
extrapolating the exponent-window fractions would merely rename the missing
windowed-coset repulsion.

**Lens.**  Completion pair: the tape (bit positions, the `0^v 1` block) is
the archimedean side, the carry `B_s` the 2-adic side; the ray fails on the
2-adic side (`D-1` even) at the unique tape-eligible endpoint, while the
witness `x = 2D-1` succeeds on both.  Sign-site: the `+1` enters through the
carry recurrence `B_(s+1) = (B_s + (B_s mod 2) D)/2`; the readable witness
takes the odd carry at head `B = 1`, the ray's sole endpoint declines it at
`B = D-1` — the refutation spends the sign-site and is not a tape-only
heuristic.  Kill tests: the L34 constant-stride ghost has no positive
integer window state and cannot instantiate the ray; affine covariance has
no scaling variable in the exact residue/carry equations.  Plus and twin
sheets are computed separately throughout.

**What is not claimed.**  No divergence, cycle,
residual-class-membership, shell-kill or Collatz implication; no asymptotic
density and no equidistribution; no statement about divergent orbits — the
ray terminates, and it refutes only the stated local law while proving a
nonlocal gate indispensable.  The exact counts are exact finite censuses.
Clause 4's enumeration is of coprime pairs (the stated scope); the
non-coprime extension is recorded beside it.  The general-endpoint
extension of clause 1's coordinate (every endpoint, not only the lowest) is
[[g2_divergence/L568_coset_minimum_reduction/leads/endpoint_height_reach/_index|endpoint_height_reach]]'s
lane; the tape-rigid designated-state family and the gap-criterion converse
are
[[g2_divergence/L568_coset_minimum_reduction/leads/zero_read_depth_persistence/_index|zero_read_depth_persistence]]'s.
Cross-link
[[g2_divergence/L568_coset_minimum_reduction/leads/mandatory_visit_supply_obstruction/_index|mandatory_visit_supply_obstruction]]:
its finite-local zero persists at near-critical rungs, by the universal ray
rather than the three-rung family.  Cross-link
[[g2_divergence/L568_coset_minimum_reduction/leads/window_zone_localization/_index|window_zone_localization]]
only as the posed Zone-II question; refuted L419 is never cited as support.

**Evidence** (`evidence/`): stdlib-only dispatcher `main.py` binding five
drivers — near-critical rung enumerator, lowest-endpoint census,
mandatory-visit thread census, independent no-import boundary verifier, and
mutation controls (five planted mutations, each measured to move content and
exit nonzero) — plus the shared module `keyhole_common.py`.  The boundary
verifier recomputes the deciding facts from the statements alone, importing
nothing from the census drivers; every advertised number above is reproduced
by at least two independent implementations inside this package.  Run
`python3 evidence/main.py` (bare python3; outputs land under
`evidence/output/`, regenerate-on-demand).
