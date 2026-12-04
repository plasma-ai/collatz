---
name: research/record_depth_duality/evidence
desc: |
  Exact finite checks for native languages, odd-count and mechanical
  windows, guarded maps, return exclusions, native annular reductions,
  spatial gap controls and real-shadow counterexamples.
tags: []
sources: []
created: 2026-10-27T13:35:37Z
updated: 2026-12-04T04:00:12Z
---

# research/record_depth_duality/evidence

[[research/record_depth_duality/_index|..]]

[[research/record_depth_duality/evidence/main.py|main.py]]: ...

***

The focused source-descent, correction-memory and shadow checks can be run
from the repository root without the older census legs:

```sh
uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py --correction-memory-only
```

This option checks `util/return_shortening.py`, `return_halving.py`,
`quotient_carries.py`, `fast_shadow.py`, `real_cocycle.py`, `phase_policy.py`,
`phase_repetition.py`, `phase_coboundary.py` and `phase_defects.py`. Their
exact scopes are the shortened rank constructions at M24,96,384,1536;
complete balanced-division masks modulo27 and81 and the retained rounded
division counterexamples; six specified original control trajectories and
207 odd-time error products; all allowed policy words through length10
and all true phase factors of lengths4,8,16,32,64; every phase factor at
length2q+8 for q2,5,17,22,127; exact rational decomposition for the policy,
its negative, the fixed core1 and zero corrections, and all243 assignments
from {-1,0,1} on four-letter future cylinders; single-defect sources for
memory lengths1,2,4,8,16; 6786 one-step residue-pair checks and40 ordered
single-defect polynomial checks. Required constants and constructions are
embedded in these modules; no scratch output is read. The focused run
takes a few seconds and comfortably fits below1 GiB. All obligations raise
explicit exceptions on failure, including with `python -O`.

These checks support the author arguments for
[[theory/models_computation/L7974_finite_phase_memory_boundedness/_index|finite-memory boundedness]]
and [[theory/models_computation/L7975_finite_quotient_shadow_obstruction/_index|the finite/infinite quotient-policy separation]],
plus the scope-limited identities in
[[research/record_depth_duality/annular_cycles/source_descent|source descent]],
[[research/record_depth_duality/annular_cycles/correction_memory|signed correction defects]],
and [[research/record_depth_duality/fast_shadow|the FAST shadow split]].
They do not establish unrestricted native lifetime or either original
depth/FAST exclusion. The default full command includes these checks too.

Run the complete finite check from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py
```

It uses only integer and rational arithmetic for decisions. The default
run enumerates every binary word of lengths 1 through 12 for each of
$3x+1$, $3x-1$ and $5x+1$, compares endpoint classes through 512 with
independent native inverse trees to depth 12, and computes the exact
suffix-language dynamic programs through depth 200. The minus harmonic
language is checked as a word language; cycle endpoints remain in the
native census and are not asserted to be literal.

The same entry point checks the retained literal, crossing, lane-charge
and return-word witnesses; the finite swap constructions for L7951;
every class of the L7952 block family through 30 blocks for $a=3$ and
12 blocks for $a=5$; and native reset and subcritical-penalty examples
for L7953. For each block minimizer it independently checks every native
bit and the floor or ceiling guard. The saved expected values are compared
with fresh computations, not treated as success receipts.

The same entry point additionally checks the following finite obligations:

- Every literal inverse path with endpoint $2\le y\le256$, including
  empty paths, for the three maps: 479, 491 and 481 paths respectively.
  It checks L7954's code injection and intermediate inequalities.
- The complete residual interval $1\le x\le130$ in the contracting
  $F(8,5)$ reduction, the native control cycles, and the exact invariant
  real interval for $F(5,4)$. It also checks every expanding $F(5,4)$
  starting class through seven blocks, totaling 78125 at the last level.
- L7958's reset cylinders for $N=1,2,3,4,5,8,12,24$, including the
  all-even exit and every periodic pole through six blocks (19530 poles).
  The all-period estimate is supplied by its proof, not this catalogue.
- Full mechanical map composition through 12 blocks for both signs at
  three and five blocks for plus-five: 309, 309 and 86 native classes
  across their respective levels. It checks 3616 CRT joins, exact
  correction polynomials, phase advancement and 120 phase cells at the
  continued-fraction levels $1,2,5,12,41,53$. Large correction sets
  are represented by their factors, not expanded.
- All restricted windows on the retained minimizer paths through the
  existing census ranges, and 426 small ordered composition queries.
  Ordered queries also reproduce the retained plus-three minima at
  $q=5,12,20,30$; the last query uses 1152 component branches and 30281
  certified order jumps, without expanding all 131072 combined branches.
- L7956's gap dynamics on 268 native adjacent pairs and 9982 cyclic
  correlation entries for both signs, plus 56 repeated-window bridges
  on literal paths. The multiplier-five failure is checked explicitly.
- L7957's first test on every gap $1\le d\le2048$ and all 121 exact
  phase cells for length 120, with no output-size cutoff, together with
  the valuation-reset examples $h=1,3,5,9,21,41$. The largest finite
  survival is 21, and 12 at the original phase.

The additional gap and record-return checks have these exact scopes:

- The native gap domain equals the signed direct sum for all 54 critical
  factors through length nine, with all residues modulo $3^k$ tested.
  Forward/backward maps are mutual native inverses through input 9999.
  The recurrence formula is tested on every required phase cell for
  $1\le k\le30$, and each shorter length has a failing factor.
- Every pair of the 70 increasing partial maps on four states is tested
  on all 81 critical length-80 factors. The 3953 pairs with no common
  fixed point have maximum observed survival 19. Negative controls drop
  order, injectivity, irrationality, or the fixed-point exclusion.
- Exact confined gap maxima through $M=8192$ use every length-100 factor
  and every positive input in each declared box. The two native return
  loops at 24 and their exact wider-strip bounds are replayed, including
  200 greedily balanced blocks. The infinite extension has a written proof.
- All critical return words of lengths 1 through 64 are checked over the
  complete word-specific input bound, totaling 366091 inputs. Independent
  signed-pole enumeration checks every factor through length ten. Complete
  forward and backward common-domain periods are tested through length eight,
  together with the finite-fibre and rational-loop counterexamples.
- Every augmented no-$AA$ graph state and edge through 65536 is generated;
  a decreasing acyclic rank is checked on each edge. Exact maximum path
  lengths are checked for six boxes from 64 through 65536. Stronger local
  critical languages of window lengths $3,5,7,8,12,16$ are tested through
  2048. These are finite cycle exclusions, not an all-integer proof.
- The three long-survivor inputs $68132050,76648556,114972834$ are replayed
  over all 121 length-120 phase cells, with exact maximum durations
  $60,62,63$. The length-five palindrome extremizer failure is recomputed
  from its complete residue sets.
- Forty-five native first-record reset paths cover both signs at three
  and plus-five, with $k=1,\ldots,5$ and $B=20,40,80$. A finite set
  of seven rational poles is checked at $B=20,40,80,120$, retaining every
  intermediate value and verifying that the terminal record is the first.

The return-spacing and annular checks add the following complete finite
certificates and first tests:

- L7964's native minimum certificate enumerates all 61 length-60 critical
  factors. Prefix sharing gives 18 groups and 540002 lifted positive
  candidate pairs at most 68132050; only that input survives, ending at
  127337333. Exact integer return ceilings for $60\le p<14936$ stay below
  the minimum. The seven necessary primitive-square candidate periods
  from 14936 through 111202 have a common length-60 prefix with no
  positive survivor through their common ceiling 12045419531. The
  Stern–Brocot comparisons use integer powers, and complete phase
  enumeration tests the combinatorial classification through period 100.
- The return probes replay the rational-residue two-cycle $4/7,3/7$,
  near-return correction witnesses, and a length-17 rational return
  that repeats a state with the same length-12 future without giving a
  return of length at most 12. The real-shadow counterexample of L7966
  is tested on 414 prescribed parity bits for all three controls.
  Floating-point growth diagnostics are not used for certificates.
- Every literal inverse tree through endpoint 4096 for $3x+1$, and
  through 1024 for the two controls, supplies its exact maximum depth.
  Direct forward search independently agrees through endpoint 128.
  The five-excursion path from 32758 to 59039 is replayed with every
  parity and record guard.
- The first native annular compression is checked on 43947 inputs for
  every even $2\le m\le1024$ against direct inverse traversal; 14712
  defined returns use at most three inverse steps. Its exact residue
  masks modulo 8 and 32 are enumerated.
- The inverse of that compression is checked on 43946 inputs for every
  even $4\le m\le1024$. The second compression checks 16576 inputs
  against literal traversal, including 1300 defined returns. Its
  residue masks modulo 243 and 2187, the small cases in the all-$m$
  return-length proof, the moving-cut witness at $m=30,32$, and the
  false cycle produced by dropping a native mask are retained.
- Spatial gap tests include 5000 native pairs, the bounded selector for
  all 984 no-$AA$ words through length 12, 1024 exact telescoping carry
  sums, and the small native residue obstruction to three consecutive
  overlapping gaps. These tests reject the bare gap relaxation;
  they do not prove the proposed sum-of-gaps bound.

The anchored-cut and coherent-spatial checks have these additional scopes:

- Complete original even-input cylinders through 4,000,000,000, with
  at most 531441 simultaneous rows; direct iteration cross-checks every
  even input through 20000 at each length through 18. They reproduce
  the stated survivor minima and the 41-to-53 plateau at 68132050.
- Every cut index 0 through 199 is covered for all even original
  m>=4 by the exact rational envelope. Its largest finite residual
  ceiling is 4633; only m=8,12 at index 4 require literal checks.
  The m=2 exception and the convergent-interval certificates are checked.
- Native common-cut pair lifts at lengths 5 and 8; 3960 independent
  literal triple edge tests; complete anchored tuple lifetimes for
  three points at diameters 6,12,24,48,96,192,384 and four points
  at diameters 12,24; complete original residue masks through length 17.
- Complete rational phase-cell partitions certify all-phase triple
  lifetimes 9,9,20,23,65 at diameters 6,12,24,48,96, respectively.
  Pair diameter 3 survives all 251 phase cells at length 250.
- Exact log enclosures certify ten partial quotients and the shifted
  characteristic-prefix identities through length 31867. At diameters
  48 and 96, whole block relations through length 53 are constructed
  both recursively and letterwise and compared exactly, including
  their fixed tuples and cyclic strongly connected components.
- The rational relative-cycle triples of periods 5 and 12 are
  replayed with native rational residues. Their selected pole searches
  cover complete row sets for the declared small words, not every
  word of those periods. The positive common-cut triple at m=410,
  the zero-sum false spatial cycle at m=12, the AB/BA common-domain
  failure and the parity-history failure are checked explicitly.
- Five symbolic record-rate blocks give 2160 bits and 1029 records.
  Every record inequality is checked with integer powers, while
  terminal times 50,1047,1561 supply exact finite shadows and affine
  identities. Length-60 native parity prefixes are constructed for
  both signs at three and plus-five.

These checks are implemented by `util/spatial_certificates.py` and its
local helpers. All complete domains are generated from their definitions;
required witness integers, words and expected finite values are embedded
in the code. No successful output file is an input to a later check.
The characteristic identity uses the source convention and qualifications
in the linked mathematical account. The executable tests require no PDF.

The [[theory/models_computation/L7971_characteristic_relative_return_exclusion/_index|cyclic carry theorem]]
and [[research/record_depth_duality/annular_cycles/carry_kernels|open tuple transport]]
have these additional exact checks, in `util/carry_kernels.py` and
`util/tuple_transport.py`:

- The complete correction-code kernels for characteristic block lengths
  5,12,41,53,306,665, using the derived carry bounds
  14,122,513,3592,42701,2169450. Direct enumeration of the entire
  correction cube also agrees for lengths 5 and 12. Every compatible
  triple in these two controls is replayed as native rational paths.
- Complete carry boundary graphs for lengths 41,53,306, with every
  integer source in the corresponding symmetric bound. Their only
  cyclic components are the five loops at -2,-1,0,1,2, each with one
  code. The proof, rather than a finite list of repetitions, extends
  this certificate to every power of these three fixed blocks.
- Exact base-class counts compared with literal enumeration for all
  62 binary words of lengths 1 through 5 at diameter 5; anchored
  triple lifetimes through diameter 768; and the universal finite
  zero-correction family at lengths 1 through 30 and three positive
  base multipliers.
- Complete endpoint-mass dictionaries from open carry compression
  compared with letterwise transport in 522 cases, including words
  with consecutive A's. These cover all words beginning with B of
  lengths 1 through 8 at diameters 6 and 12, and the characteristic
  blocks of lengths 5,12,41,53 at diameters 24,48,96.
- The common-cut relative triple return from 410,412,424; five
  unbounded-valuation-refund witnesses; 2002 signed native-map checks;
  native five-map gap-one pairs for all 126 words on exponents 2,3
  through length 6 and anchored lengths 5,20,100; the unequal five-map
  gap witness; and the native minus-three and plus-five cycles.

These are author checks. Agreement between the two implementations
does not supply an independent verification tier. All correction
codes, graph states and source classes needed by the certificates
are generated from the definitions; no discovery log is an input.

The A-return and rank-loss modules add these finite checks:

- `util/transport_checks.py` verifies the translated span dictionary for
  gaps1..1000, all62 binary words through length5 at diameter8 against
  literal bases, the one-letter reverse relation, and a repeated
  zero-correction pattern through two length41 blocks.
- `util/induced_returns.py` compares every pair and triple residue and
  multiplicity for BA and BBA with literal even lower bases. It certifies
  masks19/81 and349/729, all18 false pairwise V admissions, strict order
  and translation through10000, the contracting UVU return, coalescing
  histories and valuation refunds. Anchored source ranges through98304
  and complete all-phase ranges through1536 reproduce the displayed
  unconfined finite lifetimes without height pruning.
- `util/ordered_returns.py` checks all91 phase factors of lengths0..12,
  exact first-return partitions and free-group generation by independent
  folding. It tests native phase-memory graphs on3..1536, the four
  displayed nested source-rank constructions, all ordered partial-map
  pairs on chains of sizes1..4, complete common-domain commutators
  modulo243, and the explicit valuation, zero-error and translation
  controls. Its finite tests do not certify the published source theorem
  or an asymptotic lifetime estimate.

`--quick` reduces only the complete block census to 12 blocks for $a=3$
and 8 for $a=5$; the other checks retain these ranges. The full run takes
seconds to a few minutes on a typical current machine and uses below
1 GiB for these declared ranges. The shared `Checker` owns the entry point; every mathematical
obligation uses an explicit exception-producing check, including under
`python -O`. The endpoint modules read `assets/expected.json` for retained minima,
reconstructing their native paths. The gap-return modules generate their
complete finite inputs from exact rational phase partitions and the stated
bounds; the few explicit witness integers and loops are embedded in them. They
read no private discovery files and write no products beside the code.

These checks are author evidence for finite constructions and reported
counts. They do not establish the proposed logarithmic depth or gap-survival
bounds, exponential least-input growth, unbounded gap termination, the
all-integer no-$AA$ or critical-square cycle exclusion, all-annulus
acyclicity, FAST, or an infinite pole supremum.
The linked claim proofs supply the proved power bounds and other infinite
assertions. All required inputs are retained under this owner.

The digit and fixed-shadow repairs add two exact modules:

- `util/digit_shadow_checks.py` compares balanced and inverse U/V rules
  on all2001 signed inputs in[-1000,1000], exhausts correction histories
  for true phase factors of lengths1..4, and verifies the shared endpoint
  graph. It checks finite dyadic descent counts for both signs of three
  and plus-five, first-hit fibres on five named distinct finite paths,
  literal record-excursion inequalities,68 expanding periodic symbolic
  shadows, native all-odd mass controls and exact rational rate geometry.
- `util/shadow_repairs.py` checks global cone conditions by one exact
  period, the failure of finite-to-fixed error transfer at four block
  lengths, six specified oscillating blocks and positive finite prefix
  lifts for all three controls. It verifies620 expanding-power and95
  ordered forward-defect cases, retains the minus-three positive pole,
  and constructs seven whole native source-memory counterfamilies.

Their full focused command, from the repository root, is:

```sh
uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py --shadow-repairs-only
```

The same command with `python -O` retains every check. Both modules also
run in the default full battery. The focused mode runs only these two
modules, ordinarily in a few seconds, with exact integer and rational
arithmetic and no external files beyond the owner's existing assets.
Every required word, input family and witness is constructed in the
retained source. Finite symbolic shadows and varying positive lifts
are explicitly not claims of an infinite positive integer realization.
The mathematical accounts are
[[research/record_depth_duality/annular_cycles/digit_graphs|the native digit graph]],
[[research/record_depth_duality/fast_shadow|the fixed real and 2-adic shadow]],
and [[research/record_depth_duality/shadow_repairs|its tested transfer repairs]].
The summability input itself is L6000, with its own full evidence entry
point; these checks do not award it a new verification tier.

`assets/README.md` and `util/README.md` describe the files in those
folders.
