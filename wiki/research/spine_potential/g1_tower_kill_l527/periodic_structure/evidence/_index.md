---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence
desc: |
  Exact author evidence for periodic closure, inverse arithmetic, norm obstructions, and complete finite complement tests.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-29T07:41:49Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
```

The full deterministic check uses Python integers and `Fraction`, the standard
library, and the shared `tools.Checker` harness. Descriptive logarithms never
decide acceptance. It has no external data or
private-path dependency. Allow a few minutes on one core; no quick mode reduces
its declared finite domains. Every obligation remains active under `python -O`,
and a failed obligation produces a nonzero exit. Reproducible diagnostic JSON
files go only to ignored `output/`; cached success output is not evidence.

These are author checks of the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|periodic
construction argument]], not independent verification or a finite proof of an
infinite assertion. In particular, they do not prove or refute the open target
L10771. The all-parameter arguments live on the proof pages of L10762–L10770
and L10772–L10785. The
numerical logarithm measure used in those arguments is imported through L328;
this evidence does not re-prove that published premise. L10774 also uses
published finite-rank unit-equation finiteness; the checks here verify its
specialization on controls, not the external theorem. L10775 additionally
imports the published Bugeaud--Laurent two-logarithm bound, as does L10779; L10776 and L10780 use the
classical fixed-field Subspace Theorem. Their parameter specializations
are written on the respective proof pages; these finite checks do not
re-prove either source theorem.

## Checked clauses and domains

| Leg | Exact coverage and role |
| --- | --- |
| `util/closure.py` | 2000 seeded composition, rotation, gcd, and repetition tests; all eight retained integer cycles; two primitive rational cofactor fixtures; every edge of the native equal-clock ordering counterexample; integer numerical anchors |
| `util/balanced.py` | 3000 seeded balanced primitive-denominator and rotation-difference tests; finite classification check for depths 1–10 and periods 1–30 in both three signs and positive-five |
| `util/block_traps.py` | Exact interval and entry-residue certificates for five fixed rational alphabets, plus the positive five-map alphabet control; exact rational valuations on their concatenations |
| `util/paired_doubling.py` | Three exact fixtures and 1500 seeded three-level product/gcd checks; exact floor-composition ratio comparisons |
| `util/elementary_substitutions.py` | 9432 seeded numerator-gcd cases for the five elementary operations; six Fibonacci levels on four equal-clock fixtures |
| `util/sparse_defect.py` | 1688 admissible primitive three-term relations, including the nonzero residual and exact powered size inequality; 931 perturbed repeated-word repunit checks |
| `util/height_and_strips.py` | Integer-prefix injection on the eight control cycles, the exact depth-2048 comparison, and 1200 rational discrepancy/range tests using powered rational inequalities |
| `util/phase_slips.py` | Regenerates the finite clock input selection through period 20000; checks every allowed adjacent unit transfer only on selected clocks of period at most 1500, with all other clocks explicitly skipped |
| `util/prefix_strips.py` | Complete maximal floor-safe strips on 345 selected clock/floor cases, 241 entry sources; only the five named clocks of period over 5000 are omitted, and no source interval is truncated |
| `util/circle_order.py` | 1500 integer dyadic-order tests, the primitive rational boundary fixture, and direct exhaustive prefix-choice comparisons against the decoder in 64 short cases |
| `util/large_excursions.py` | Whole-prefix clock injection on six nontrivial/control fixtures, exact one-drop anchors, run-sum gcds, and all admissible two-drop excess splits in 161 selected clock/floor cases; 2,714,969 word checks after gcd rejection, 46 declared large-clock skips, twelve one/two-drop hits |
| `util/run_cofactors.py` | Run identities on eight admissible integer control/floor pairs and 3127 positive rational word/floor pairs; all ten integer control-run nondegeneracy checks; the rational integer-size counterexample and negative-sign one-unit counterexample; 24 retained monotone-tail certificates plus the short depth-213 certificate; 33536 pure-power growth checks; 1360 complete numerator decoder tests; four fixed-seed partner exclusions, four controls, and 36 growing one-run seeds |
| `util/inverse_complements.py` | Two retained false-sufficiency segments with every exact edge and failed decoder trace; 48 positive and 53 negative binomial identities, 7168 quadratic-tail checks; 4176 first-difference valuations; the depth-256 and period-tail anchors; 5440 exact binary lifts; five integer repeated-complement controls; all 69 clocks in the declared reduced-binomial domains |
| `util/arithmetic_checks.py` | 27648 exact continued-fraction determinant and endpoint checks; counterexamples to the weakened threshold and unconditional product-valuation claims; an exact odd-quotient product inverse; 5184 repetition-valuation checks; five retained integer controls with count/modulus ratio below 1/256 |
| `util/arithmetic_clocks.py` | All 321 retained clock/floor inputs with exact product windows, inverse interval, next bit, bank congruence and full decoding; the 115 declared short-relation clock domains with exact gcd elimination and factor coverage |
| `util/pell_powers.py` | All 4096 prime-coordinate and fixed binary-valuation checks on eight Pell units, powers 1–256 and primes three and five |
| `util/norm_repairs.py` | 32767 odd square parametrizations; 640 complete root-class comparisons; exact integer tail anchors; 273 signed-three clock and height checks; 321 free-kernel identity tests; all 2016 retained clock/kernel pairs, 1634 local root branches, and six fully decoded controls |
| `util/factor_checks.py` | 5400 all-parity inverse identities; the nonperiodic rational factor fixture; six complete minimum-bank clock exclusions and five positive control clocks |
| `util/full_factor_test.py` | 4090 distinct-factor clocks with both sign splittings (8180 inputs), all quotient parities, and 2048 split-factor identity pairs |
| `util/repunit_factors.py` | 2332 whole-block repunit inputs and all 2009 admitted nearest clocks in the declared domain; exact valuation, size, bank and decoder filters kept separate |
| `util/formal_and_tail.py` | 112 formal-divisor/alphabet checks, including 57 nondegenerate equalities and nine singleton exceptions; 512 root-trace checks and exact height-tail anchors |
| `util/clock_intervals.py` | All 20080 clocks in 351 complete whole-block intervals, nested least residues, monotone size endpoints and four full-decoder controls |
| `util/partial_power.py` | All 30270 clocks in 1217 full-prime-cut intervals; lifted second factors; two exact controls and equivalence of common-start and full-numerator decoding |
| `util/interface_checks.py` | 26962 first-drop bank cases, 8256 modular and 129 rational recurrence checks, all ten carry values, and integer anchors for the partial cut |
| `util/repunit_scope.py` | Checks the declared finite counts and outcomes after the preceding legs recompute them; reads only this run's generated diagnostics, never retained verdicts |
| `util/cyclotomic.py` | Complete specified equal-clock pair alphabets and the two native arbitrary-half domains, with proper-factor cancellation and full closure separated |
| `util/factor_collisions.py` | Ten explicit alphabets, including all 480700 native seeds at Q=9,u=8,n=26,h=1; 310 distinct collisions and no full closure there; inadmissible clocks explicitly marked |
| `util/recurrence_lift.py` | 9600 square identities, 399 critical valuations, 3405 exact three-adic lifts, full parity images for precisions 2–9; 3000 five-adic recurrence/lift tests and full five images for precisions 1–6 |
| `util/local_residues.py` | 24 CRT constructions with exact local valuations and cyclic residues; genuine cycles explicitly distinguished from quotient-equality countermodels |
| `util/toll_lattice.py` | Nine explicit multiplier/letter patterns and natural-unit toll bounds 1,11,47; all 27 boxes, exact closure counts, actual bank replay and finite residue collision probabilities |
| `util/power_lifts.py` | 56320 polynomial norms, including 5280 eligible exact three-adic valuation formulas; 65408 positive square-lift coefficient checks and integer tail anchors; declared higher-power samples and both controls |
| `util/parity_repunit.py` | All clocks and coefficients in the finite d=1–8,h=1–2,e=1–64 domain, both excess parities and both factors; 14374 native, 3508 negative and 25740 five clocks; all four admitted control representations fully decoded |
| `util/selection_scope.py` | Checks freshly recomputed counts and the named proper-factor, residue-only and odd-excess control witnesses; no cached verdicts |

All pseudorandom seeds and sampling domains are fixed in the corresponding
leg. Pseudorandom tests support identity checking, not probabilistic claims
about integer cycles. Every retained hit is checked through its actual edge
equations, positivity, unit conditions, and exact valuations.

## Exact inputs and finite scope

`assets/clocks.json` holds the selected integer clock pairs, not cached
successes. For each $(q,\sigma)=(3,+1),(3,-1),(5,+1)$ and depth $1$ through
$12$, the generator takes up to the first three pairs $(N,t)$ with
$t\le20000$, $\gcd(N,t)=1$, and $N$ the nearest integer to $t\log_2(q^d)$
on the indicated side. It checks the product window by integer powers:

$$Q^t<2^N\le(Q+1)^t\quad(\sigma=+1),\qquad
(Q-1)^t\le2^N<Q^t\quad(\sigma=-1).$$

The regeneration leg compares this exact selection to the retained inputs.
Subsequent legs use the same inputs with their explicit period cutoffs. The
excursion leg additionally includes the negative-three seven-bank control at
$(N,t)=(11,7)$. It does not add an orbit census.

The control cycles are $(Q,\sigma)=(3,+1)$ at word $(2)$;
$(3,-1)$ at words $(1)$, $(1,2)$ and $(1,1,1,2,1,1,4)$;
$(9,-1)$ at word $(3)$; and $(5,+1)$ at words $(1,4)$, $(1,1,5)$ and
$(1,3,3)$. Their exact banks and the rational counterexample fixtures are
retained as explicit integer literals in the checking code and explained in
the mathematical pages.

The finite tests find no new native cycle. That absence is used neither as
an unbounded absence claim nor as a random-residue model. The uniform
obstructions depend on the filed proofs. The two-drop supplier is excluded
by L10772; the unrestricted small-inverse and complete-decoding selection
remains open.

## Run certificates and complement inputs

`assets/bounded_drop_certificates.json` retains the 24 exact tuples
$(h,R,d_0,M_0,T_0)$ used in
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/certificates|the
bounded-drop certificates]]. Every base inequality and every stated
monotonicity hypothesis is checked afresh with integers and rational bounds.
The file is input, not a cached verdict; changing a cutoff or a tuple changes
the checked assertion. No finite range is substituted for the written
infinite-tail argument.

`assets/failed_partner_fixtures.json` retains the exact sources, words,
endpoints, closure data, interval bounds and decoder failures at $Q=9,27$.
The checker reconstructs every field. It performs no orbit search to
rediscover these witnesses.

The run-identity rational domain has $(Q,s,h)$ equal to
$(3,1,1),(9,1,1),(9,1,2),(27,1,2),(3,-1,1),(9,-1,1),(5,1,1),(25,1,2)$,
lengths 1 through 4, and letters $h$ through $h+4$, retaining the positive
transformed-bank cases. The pure-power domain is all three natural maps,
$1\le d\le16$, $1\le r\le128$, $1\le h\le8$ with $q^d>8d2^h$.
These tests support identities and exact counterexamples, not a cycle census.

The fresh-partner fixed seeds, 36 growing seeds, unique decoder domain and
false-sufficiency witnesses are specified on the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements|complement
page]]. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/cofactor_repairs|cofactor
page]] specifies every reduced-binomial seed and clock, plus the full binary
recurrence test domain. The 69 compatible clocks all fail the numerator
interval, and the checker compares the exact source progression with the
independently derived cofactor-congruence progression. No period or candidate
interval is silently truncated. These finite failures exclude only those
parameters.

## Arithmetic selection and norm inputs

`assets/arithmetic_clocks.json` retains only the seven integer input fields
$(q,s,d,h,u,N,E)$ for 321 distinct cases. A 100-digit continued-fraction
proposal calculation for $\log_2 q$ supplied convergents and intermediate
convergents with denominator at most 100000; depth divisors were restricted
to 1–16 and floors to 1–4. The evidence rechecks each retained integer
window and every claimed outcome. It does not certify completeness of the
real continued-fraction proposal calculation. These inputs are distinct
from the independently regenerated `assets/clocks.json` domain.

The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/arithmetic_selection|arithmetic
selection page]] specifies the continued-fraction, inverse-product and
short-relation domains and counterexamples. Its inverse tests find one
native, three negative-three and two natural-five complete controls.
The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/norm_repairs|norm
page]] specifies the eight Pell bases and the 18 squarefree kernels.
The kernel test uses every one of the 112 retained inputs with $E\le1024$.
All local root classes are enumerated. At those clocks $Z<H^2$ is checked
exactly, excluding all nonminimal divisible lifts; hence the finite kernel
test has no unreported truncation. The six surviving controls have every
partner edge checked, including its exact valuation and natural-unit bank.

Changing clocks or square classes remains outside these finite conclusions.
The fixed-square-class finiteness is the written published-theorem
specialization, with no effective cutoff or changing-field inference.

## Repunit and formal-factor domains

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/factor_scope|factor-scope page]]
states the full distinct-factor and formal-alphabet domains, the six clock
inputs and their exact minimum-bank bounds, and the all-parity identity.
The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|repunit selection page]]
states the whole-block nearest-clock test, complete whole-block intervals,
relaxed full-prime-cut intervals, first-drop tests and recurrence domains.
Their exact parameters and control banks are integer literals in the checking
code; no scratch inputs or cached success files are required. The full run
recomputes every leg before checking its output counts.

The large-depth theorems for three use published logarithm and Subspace
premises, with full specializations on L10779 and L10780. The finite tests do
not prove those external theorems, the target supplier, or any absence beyond
the stated parameter domains. The full prime-power repair remains open at
arithmetic selection and the separate decoder.

## Coupled selection inputs

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/coupled_selection|coupled selection page]]
states the factor-correlation domains, exact counterexamples, recurrence
images, norm and square-lift hypotheses, and parity/factor scope. Required
inputs are explicit integer tuples in the corresponding helpers and
`util/selection_scope.py`; no private scratch data are read. The whole-square
inequality is proved for all positive coefficients in L10784, while the
additional powers three and four in the probe remain finite tests only.

The parity/factor test requires Q>A and, for the negative sign, Q-1>A.
The excluded equality has an unbounded clock interval; it is not called
empty. Every coefficient in the allowed residue class up to the exact
size endpoint is tested. Arithmetic admissions, bit and bank conditions,
first drop, and complete return remain distinct checks. The only successes
are the four control representations stated on the research page, including
the five-map odd-excess word (1,4,1,4). All are integer unit cycles.

The norm controls also run on negative three and natural five. Only the
three-adic formula is used in L10783, and the large-depth native size cap
in L10784 is not asserted for five. The finite native absence proves
nothing about unbounded depth or other factorizations.

## Primary lifts and distinct factors

The restricted command, run from the repository root, checks the retained
primary-lift material in about ten seconds:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py --lifts-only
~~~

It runs every leg in the following table, in order. The default command also
runs these legs after all the older domains. The restricted command omits
those older domains; it is not a fresh verification of the entire archive.
All output JSON is regenerated in this invocation before a later leg reads
it. No cached verdict or private scratch input is consumed.

| Leg | Checked scope |
| --- | --- |
| `util/primary_identity.py` | The exact primary-lift substitution for q=3,5, e=2--59 and m=2--39; 4408 cases |
| `util/denominator_lifts.py` | 65496 preferred even-coefficient denominator cases and 10240 exact primary-part/minimal-denominator identities |
| `util/extended_height.py` | 196168 either-sign, either-factor height cases, both small and large branches, the exact missing-bit counterexample and coefficient-cap anchors |
| `util/dual_selector.py` | The deterministic continued-fraction clock proposals at h=1, d=1--12 and denominator at most 2048; exact signed clocks, both factors, every coefficient up to the actual size cap, and all admitted control returns |
| `util/primary_transfer.py` | Every new clock at the depths d,d+1,2d for the three even-excess admitted controls; exact primary preservation, reduced denominator, bit, size and bank filters |
| `util/bilinear_complement.py` | 15542 positive distinct-factor identities, 183 central control cases, 61 shared-primary repair cases and the complete-tail numerical anchors |
| `util/lift_scope.py` | Fresh finite counts and the named missing-bit, native size-ratio, pure-primary control and common-factor witnesses |

The denominator domain has e=6--14 and
1<=D<=min(64,2^e/64). Its preferred coefficient v runs through 1--64
and the positive integers at offsets -1,0,1 from floor(2^e/(24D)).
The extended coefficient c runs through 1--128 and the analogous offsets
from floor(2^e/(12D)); both signs and both old/new factors are checked,
subject to the old bit. Exact inverse congruences supply the least positive
new coefficient in each tested class. These finite checks do not substitute
for L10787's all-parameter proof.

The distinct-factor identity domain has e=2--10, a=1--128, j=-4--4,
both signs, and retains every positive b,c. Its central and shared-primary
specializations cover e=4--64. The two full tails are proved in L10788;
enumeration supplies only the stated finite checks and witnesses.

The [[research/spine_potential/g1_tower_kill_l527/periodic_structure/primary_lifts|primary-lift analysis]]
states the exact equations, control outcomes and remaining coupled selector.
The logarithms propose clocks only; integer inequalities decide every
acceptance. Completeness of a real continued-fraction algorithm is not
claimed. The controls with old F=9,27,125 have no coprime factor to cancel,
so their failed transfers are not evidence against every larger-denominator
construction. No native admission is found in this finite proposal set.
All-floor existence and the separate full return remain unresolved.
