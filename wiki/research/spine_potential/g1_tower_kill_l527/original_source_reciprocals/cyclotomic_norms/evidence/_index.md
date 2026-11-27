---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence
desc: Exact full source norms, entire CRT images, coherent alphabets, affine secants, complete contents and original integer controls.
tags: []
sources: []
created: 2026-10-30T01:41:47Z
updated: 2026-10-30T12:19:30Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/main.py|main.py]]: ...

***

This finite author checker supports the constructions in
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/_index|the full argument]].
It supplies neither independent review nor a cofinal H1 estimate.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/main.py
```

Default and `--quick` use the same complete finite domain and take a few
minutes. Arithmetic is Python integers and `Fraction`; SymPy supplies a
separate resultant comparison. The implementation normalizes that
comparison to the required positive leading coefficient, so a resultant
sign convention is not confused with the monic product. Logarithms are
diagnostic output only. Every failed mathematical check raises explicitly,
including under optimized Python; the shared `Checker` checks the domain
and named witness before reporting success.

The ordinary source controls start at 62,27,7,1 for the positive ternary
map, 5 and 1 for the signed ternary map, and 1 for the positive quinary
map. Complete even blocks are read while the starting step counter is
below75; a final block is completed. All retained norm cuts have odd
ordinal at most18. Dyadic norm degrees are1,2,4,8. There are264 eligible
strict-valuation comparisons,188 positive ternary centered-norm calls,
and164 eligible comparisons against the next doubled degree. Repeated
parameter calls are controls, not distinct independent samples.

The 16 separate resultant comparisons use degrees1,2,4,8 on the complete
polynomials 1+2z^3, 3+4z^2+8z^5, z^2+2z^4 and
1+2z^8+12z^9. Every coefficient is compared, not just its degree or
valuation. The scalar source evaluations, primitive coefficient contents,
least odd denominators, power-independent content formula and quadratic
affine factorizations are recomputed.

The three finite unit-reset words are
product_(j=0..n-1)(O^(j+3) E), followed by OE, for n=3,5,7.
Each word gets one ordinary source, verified by replaying every parity.
The 13 eligible adjacent unit-block comparisons check the entire signed
affine image, its content one, its exact source valuation and its strictly
larger norm than the old complete prefix. These finite sources are not one
infinite integer orbit and establish no H1 acquisition.

The retained overlap witness is reconstructed from the full word
E O^8 E O E^2 O E. Its source C=30207, original polynomial coefficients
(15277675,30937302,14348907), complete clearing content27, extra content3
relative to the squared linear clearing, and squared gain ratio7841/7724
are pinned as exact mathematical values. The same source supplies the
binary run length, following depth and ternary congruence. Its primitive
affine factors (9121,6561) and (1675,2187) are checked explicitly.

The signed fixed point retains its zero norm value. The prescribed
source-seven expression still vanishes at seven. Actual fixed-integer
polynomial size is checked on the positive ternary norm cases. The
finite checks cannot replace the proof of uniformity over all norm
orders, nor prove an eventual or cofinal claim about H1.

The multiple-deposit checks support the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/frobenius_difference|Frobenius-difference argument]].
They use positive ternary seeds 1,7,19,26,38,62,305,30206, complete
blocks read with starting step counter below75, and odd ordinals at
most18. Every available consecutive window of 2,3,4,6 blocks is tested
at primitive root orders4,8,16, of polynomial degrees2,4,8. This gives
1116 component calls:1106 nonrational and10 rational. For each
nonrational call, the entire primitive content times the binary value
power is checked to divide the conjugate-difference norm. All211
eligible cases B<1+a test the exact rational power version of the
mass bound. All364 nonrational quadratic calls test the global half-bit
ceiling. Rational calls test exact primitive affine powers. These are
finite parameters, with repeated values where an orbit enters a cycle.

Norms in the quotient by Z^n+1 use a negacyclic even/odd elimination,
not a floating root calculation. Nine additional full coefficient
comparisons use SymPy resultants on the words
O E O E^2 O E^6 O and E O^H E O E^2 O E^6 O for H=8,24, each at
root orders4,8,16. The last word's two-deposit window has
C=98616475647, denominator3^24, full quartic content81, and source
order109, with B<a/4. It checks the theorem in a genuinely nonunit
content case. The ordinary seed26 separately checks the positive-gain
large-mass component (X+1)^4+256; it is outside B<1+a.

The coupled signed family uses kappa=1,2,3,4. A bounded exact search
for the least positive even r with v3(2^(r+2)-7)=kappa+1 gives
r=2,32,14,68. Set H=4r+8 and d=kappa+2; replay every letter of
E O^H E O E^r O^d E at its ordinary finite realizer. Check the full
primitive affine coefficients, removed content3^kappa, exact run
length r and following depth d, original-source order H+4, and the
coefficient inequality giving the three-bit ceiling. The sources are
separate finite witnesses, not an infinite H1 orbit. The quinary
control records that its Frobenius fixes i and that -1 is a square
modulo five, so the ternary nonvanishing and inert-prime conclusions
are not transported to it.

Twelve full-product checks use root orders2,4,8,16 at three windows:
the H=24 content witness's two deposits, seed26's first two blocks,
and seed305's blocks with zero-based indices5 and6. The primitive
component product is compared coefficient by coefficient with the
complete cyclic norm, and the bound
product ||J_i||_1 <= 2^(total degree) ||product J_i||_1 is tested.
This supports the one-bit bound on cancellation between components;
the separate all-mass test below pays each nonrational component.

The all-mass and trace helper uses seeds1,7,19,26,27,38,62,305,30206,
complete blocks with starting step counter below75 and odd ordinal at
most18, consecutive window lengths1,2,3,5 and primitive orders4,8,16.
Its1275 calls include1145 nonrational components, of which681 have
B>=1+a. It checks the ENTIRE content and source precision against the
Frobenius-difference norm, its complex bound, the primitive leading
coefficient, and the exact rational form of g<=log2(2B). All1275
normalized traces are computed from their full power-basis coefficient;
1209 changed traces check the first-mismatch order and66 reduce to the
old prefix. Finite no-repeat prefixes from the same seeds, stopping at
300 states or the first repeat, give897 exact tail-product comparisons.
The formal ramp O^2 E O^3 E ... is checked through35 deposits for its
score decrease and summable ratio, never as an ordinary integer orbit.
These tests support the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/summable_sources|complete-source argument]],
whose convergence deduction uses the proved reciprocal estimate rather
than an observed finite tail.

The original implementation performs11650 explicit mathematical checks;
the additional helper performs10981, before the two projected-family helpers below. The combined entry point
has nineteen shared driver/coverage checks in total, including the constructions below. Repeated identities are not independent samples. The
old complete-prefix domain is unchanged. Logs and larger discovery
scans are not required inputs.

The projected-period helper uses ordinary starts1 through300 and
2^d-k for d=16,32,64,96 and k=1,2,3,5,9,17,33. It reads complete
blocks whose starting step is below160 and odd ordinal at most110,
stopping the endpoint loop at the first repeated even starting state.
Every available window of1,2,3,5,8 blocks is tested. All13,469
nonrational projected forms retain both full rational coordinates,
the clearing factor5*3^h, all three coefficients, complete gcd content,
original source value and first altered clock. The helper performs81,195
explicit checks. Exactly one tested form violates the old literal-norm
bound; its unchanged source2^64, block18, content243 and entire rational
comparison are reconstructed from the actual orbit. This supports the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/projected_periods|projected-period argument]],
not an asymptotic supplier.

The phase helper uses ordinary starts7,19,26,27,38,62,305,30206 and
2^d-k for d=16,32,64,96 and k=1,2,3,9. Complete blocks have starting
step below180 and odd ordinal at most125; endpoint iteration stops at
the first repeated even starting state. Every available window of
1,2,3,5 blocks is tested at all eleven normalized period shifts.
There are18,632 changed shifts,17 of which escape the old literal
mass bound. Every complete single block is also tested for ALL unit
exponents1 through64, giving35,392 calls,471 at resonance and229
with content beyond3^m. Every excess is resonant. All full gcd contents,
binary orders including ties, nonresonant uniform rational inequalities,
and eligible late local-content formulas are checked. These are finite
checks of the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/unit_phases|unit-phase argument]],
not proof by enumeration of its all-exponent decay.

The same helper checks the quadratic period identity and both Frobenius
actions modulo the complete eleventh cyclotomic polynomial, the unit
precision formula through64, mixed-conductor CRT actions for
0<=s<=4 and0<=r<=3 except conductor one, the exact683 order
certificates, and the unchanged C28 resonant polynomial. An independent
SymPy resultant verifies every coefficient of that cleared quadratic.
There are365,415 explicit phase-helper checks. All source integers and
polynomials are rebuilt; cached discovery output and private paths are
not inputs. Finite source gains are diagnostics only.

## Resonant source relations and complete repairs

The same entry point runs seven additional helpers. All required inputs
are constructed from the declared integers below, and helper paths are
resolved relative to this evidence directory. No scratch output, external
database, cached success or private artifact is an input. Every new
obligation remains active under `python -O`.

The `resonant_source` helper checks 6144 local triples: 1<=r<=12,
odd following state 3 through33, and 1<=m<=32. It checks all62 proper
subsets of each six-term relation. Terminal controls use1<=r<=24 and
1<=m<=48 and retain the actual r2,m1 degeneracy. Full source forms use
starts7,19,26,27,38,62,305,30206 and2^d-k for d=16,32,64 and
k=1,2,3,9, complete blocks beginning before step180 and stopping at
the first repeated even state. At cuts where both rational prefix and
deposit have nontrivial ternary denominators, all exponents1 through64
are retained. The27072 original forms include371 resonances. All
primitive coefficient contents and the part of the source value coprime
to six are recomputed; the C28 polynomial is an exact named witness.

The `source_windows` helper uses starts27,2^16-1,2^32-1; starting
block indices0,3,6; lengths1,2,3; and three explicit sets of independent
unit/period weights. All proper subsets are examined only when the
declared small-tail condition holds, giving81 cases. Growing common-phase
windows of1,2,3,4,6,8 blocks from2^128-1 use the proved distinct-clock
and strict-mass certificate, not exponential subset enumeration. Their
nondegenerate relation lengths are6,10,14,18,26,34. These tests support
the local algebra in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/resonant_sources|S-unit proof]];
they do not prove the cited external finiteness theorem.

The `rational_circle` helper scans coprime1<=p<=12,1<=q<=32 and
the explicit binary ladder p1,q=2^j at j=0,1,2,K-2,K-1,K,K+1
(negative j is replaced by zero). Sources are7,27,62,2^16-1,
2^32-1,48,3*2^58, with complete blocks starting before step180 and
no repeated even starting state. The23890 forms test all varying-prime
content, exact binary ties, strict positivity and the prime59 witness.
This scan alone supplies no global parameter optimum.

The `circle_optimization` helper DOES cover all positive coprime p,q
at C8/block1, C28/block3 and C49/block0. The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/rational_circle|maximal-minor bound and exact binary strata]]
prove finite exclusion ellipses. Integer/rational comparisons exhaust
every possible improvement, with72,8827,6 primitive pairs in those
ellipses after initialization. Exact maximizing coefficients and ratios
are checked. The `circle_geometry` helper retains the entire binary and
ternary congruence lattice at(C,block)=(8,1),(28,3),(49,0),(28,0),
(28,2),(63,2),(65536,3). It checks index, both congruences, all content
and full primitive price. Axis outputs are retained and identified.

The `growing_digits` helper retains every branch of its2^k ternary tree
at start block3: C28 with k=2,4,6,8,10,12 and C65536 with k=4,8,12.
It checks all coordinate denominators, exact content and complete source
order. The `two_channel_digits` helper retains every branch of its3^k
simultaneous tree at the same starting block for C28,C65536 and
k=2,4,6,8. Each step verifies all three lifts, both binary residue
directions and ternary contact. The final primitive inequality is checked
as an exact rational inequality. These tests support the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/simultaneous_digits|simultaneous lift and complete price identities]],
not a cofinal H1 estimate.

The seven helper counts, in the order just described, are205762,504,
95561,11116,49,105897,147744. Repeated invariants within a finite tree
are not independent samples or additional proof strength. Logarithms
only label diagnostic gains; the optimizer and all certified inequalities
use exact integer/rational arithmetic. The default still runs the full
finite domain, with nineteen shared driver checks and explicit failure
propagation. Finite no-root checks are not substituted for the stated
late nonroot proof.

## Complete arithmetic source images

Five owner-relative helpers support
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/source_image_prices|the exact complete-image price argument]].
Their inputs are explicit ordinary seeds, windows, schedules and small
exact witnesses in the retained code. They reconstruct every image and
original lift; no discovery output is required. All inherited controls
remain in the same default entry point.

The arithmetic-lift helper compares exact nearest points with larger
integer boxes at rational denominators2,3,7,11 and checks the sharp
Voronoi vertex. It runs72 bulk schedules on seeds27,2^16-1,2^32-1,
72 constant/nonuniform weight schedules,216 proposed initial clocks,
and2048 paid windows on seeds1 through256. It checks every original
coordinate denominator, both ternary orders, ENTIRE content and exact
integer consumer. Failed clocks remain rejected, and actual gains above
the covering ceiling prevent that lower guarantee from being misread
as a bound on the selected family.

The full-image helper propagates every point of each allowed correction
disk at starting block3, seeds27 and2^16-1, lengths2 and4, digit pairs
(1,1),(1,2),(2,1), and three clocks starting at the generic paid clock
or zero if that is larger. All36 domains complete; the total final
image count is912. Three have surviving complete paths after the
specified greedy path fails. A state cap reports an incomplete domain
and makes the main coverage check fail; it never returns a beam as a
complete image. One original correction history is reconstructed per
distinct final value. Deduplication is valid for the fixed per-block
budgets used here.

The direct witness helper checks the full CRT index for1<=b,s<=6
and independently substitutes the C28 four-block non-greedy correction
sequence from
[[theory/g1_tower/L13121_greedy_source_image_counterexample/_index|the exact greedy counterexample]].
It reconstructs the entire prefix, full contact, every disk payment,
greedy minimum and the primitive value11*2^38.

The affine-secant helper uses four complete clouds at starting block3,
length4, real weight5, with(C,b,s,t0) equal to(28,2,1,8),
(28,1,2,11),(65536,1,1,31),(65536,2,1,30). Their final sizes are
46,2,345,4 and ALL60382 pairs are checked. It reconstructs the
FULL normalized integral lattice with Bezout lifts, verifies all
original columns, pays every binary and odd content factor, and keeps
the unique nonzero source-root secant X-28. The odd-determinant cases
retain explicit original lifts of their complete positive
COMMON-contact optimum. This is distinguished from actual extra
source precision in both the checker and its output field.

Three40-block coherent paths use seeds27,2^16-1,2^32-1 from block3.
They test the full local conditions, displacement, two-term Mersenne
expansion and norm prices. Some fixtures repeat states. They do not
establish the infinite summability hypothesis or the published S-unit
theorem used in
[[theory/g1_tower/L13138_coherent_source_gain_gaps/_index|the non-syndeticity proof]].
The small separate control helper checks the complete nineteen-point
alphabet, directly substitutes the root secant, and exhausts78
positive affine-congruence minima, two large levels for each C=2..40.

The five explicit helper counts are24979,648098,352,594124,178.
These counts pin the declared finite coverage, not independent evidence
weight. The entire source-root, signed and quinary controls are retained.
Every theorem-critical comparison is exact and remains enabled under
Python optimization. Output JSON is disposable, never a premise.
