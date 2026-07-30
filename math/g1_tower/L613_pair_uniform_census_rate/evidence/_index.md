---
name: g1_tower/L613_pair_uniform_census_rate/evidence
desc: |
  Exact checks for the pair-uniform census and its rate ceiling: the ESS
  tuple ignores the endpoint mantissas, the orbit-free word count with its
  realized dynamical counts, nondegeneracy over identity-satisfying words,
  the refutation control showing the bridge identity is load-bearing, the
  diversity pigeonhole on real windows, the record inequality, and the
  Eulerian extremal word that saturates the pigeonhole.
tags: []
sources: []
created: 2026-07-30T08:07:16Z
updated: 2026-07-30T08:30:00Z
---

# g1_tower/L613_pair_uniform_census_rate/evidence

[[g1_tower/L613_pair_uniform_census_rate/_index|..]]

[[g1_tower/L613_pair_uniform_census_rate/evidence/main.py|main.py]]: Deterministic standard-library driver: fourteen checks in three parts
plus the price display.

[[g1_tower/L613_pair_uniform_census_rate/evidence/results.json|results.json]]: Recorded run output; carries zero evidentiary weight — re-run the
driver.

[[g1_tower/L613_pair_uniform_census_rate/evidence/verify/_index|verify/]]: The keeper harness of the pooled independent docket pass whose
adversarial audit adjudicated the pre-repair card refuted-as-stated
-- clause (f)'s even-M threshold was only sufficient, not exact, and
the finite Eulerian word does not by rotation prove an
infinite-sequence onset/rarity no-go -- while the orbit-free pair
count, vertical-family bound, orbit census, diversity inequality,
window-record law, finite Eulerian sharpness construction, and
square-root ceiling survived; the repaired card consumed those
findings.

***

The driver is deterministic and standard-library-only; every check
decision is exact (`int`, `fractions.Fraction`, `math.isqrt`). The price
DISPLAY alone is float-priced (`math.log`/`math.log2`) — the decimal
price statement is carried by the independent rational-enclosure leg
under `verify/`, which encloses `log 2` between exact rational partial
sums. The driver performs fourteen exit-determining checks.

**The vertical-family check gates the realized count itself.** The
`Cp_vertical_family_low_landings_are_few` gate is `max < 40` over the
260-depth scan (the realized maximum is 11), so it has a genuine failing
input: a family in which every sampled depth lands low (count 260) fails
the check.

**Bank-freeness is checked structurally, not statistically.** The tuple
constructor `phi(ds, gs)` takes no mantissa argument at all, so the group
cannot see the endpoints; the checks confirm that re-labelling the endpoint
mantissas to arbitrary odd values moves the coefficients and leaves the
tuple fixed, while the true coefficients still solve the equation exactly.
The real-orbit battery exercises mantissas up to `7838755`, far outside any
low bank.

**Orbit-freeness is checked on identity-satisfying words.** An exhaustive
depth scan `d <= 260` over odd `(a,b)` in
`{1,3,5,7,9,11,13,15,4097}` and `W <= 3` produces the words; each is
confirmed to satisfy L580(b)'s bridge identity, and every one with `W <= 2`
gets a full `2^(2W+2)` proper-subset scan for a vanishing subsum. The
realized dynamical counts are reported (maximum 4, histogram
`{1:36, 2:1090, 3:3, 4:9}`) — they record how loose `B_W` is and are not
used to infer anything.

**The refutation control is the sharpest check here.** Over words that do
NOT satisfy the identity, vanishing proper subsums genuinely occur (17
found in the box; the first is `W=1`, `a=b=1`, `z=(2,1,2)`, terms
`8, 1, -9, -4`, subsum `8+1-9=0`). So the three-case nondegeneracy argument
is not vacuous: its third case really does consume the identity, and a
version of the claim over arbitrary words would be false.

**The pigeonhole is tested at the realized multiplicity** of each window
rather than at `B_1`: at `B_1` the inequality `N <= D^2 B_1` is vacuous on
any window a machine can build, so testing it there would verify nothing.
The sharpness construction is the falsifier that matters — it exhibits, for
every `(D,B)`, a word attaining `N = D^2 B`, which is what makes the
square-root rate a ceiling rather than an artefact of the argument.

The run checks finite algebraic and combinatorial seams only. It neither
proves the imported ESS theorem nor infers anything about divergent orbits
from finite ones.
