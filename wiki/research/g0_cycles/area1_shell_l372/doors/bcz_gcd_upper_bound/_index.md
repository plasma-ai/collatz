---
name: research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound
desc: |
  Open question for positive shortcut cycles. Can a primitive
  word for a nontrivial candidate have full conductor gcd?
  Repetitions and even some primitive words rule out a
  uniform small log gcd on the unrestricted cells. Compare
  the reduced-cell target and the fixed-circuit estimate.
tags: []
sources: []
status: open
created: 2026-07-23T23:01:20Z
updated: 2026-12-16T21:07:10Z
---

# research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound

[[research/g0_cycles/area1_shell_l372/doors/_index|..]]

***

**Target.** For a mixed shortcut word $w$ of length $A$ with $K$
odd departures, let $D=2^A-3^K$ and $\rho$ be the affine
numerator in [[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|L14023]].
The periodic rational point is $\rho/D$. Its reduced denominator
$q=|D|/\gcd(\rho,|D|)$ is invariant under rotation and repetition.
Indeed, if $b$ is the first bit, a rotation by one step satisfies
$2\rho'=3^b\rho+bD$. Both 2 and 3 are units modulo $|D|$.
Repetition leaves the periodic point unchanged.
For positive integer cycles it suffices to show $q>1$ on primitive
words with $D>0$ other than rotations of $10$. One can restrict
further to cells and words satisfying necessary conditions for a
nontrivial integer cycle. Indeed, take a least period. A proper
word power would already return at its shorter period since the
shorter affine map and its iterate have the same unique fixed
point. Clearing the denominator gives a cycle for $3x+q$ on the
positive side. Coprimality after clearing is distinct from the
least-period condition on a word.

**Obstructions to a stronger target.** An estimate
$\log\gcd(\rho,|D|)\le\varepsilon A$ with a fixed
$\varepsilon<\log 2$ cannot hold uniformly after excluding
only powers of the ordinary necklace. For $(100)^j$ the
single-copy point is $1/5$, hence $q=5$ and
$\gcd(\rho,D)=(8^j-3^j)/5$. Its log divided by $3j$ tends
to $\log 2$.

Even primitivity and $0<A-K\log_2 3<1/4$ together do not
suffice. [[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520(b)]]
gives primitive saturated words in this window with $q>1$ and
$\log q=o(A)$. By
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
$\log D=A\log2+O(\log A)$ there. Thus the same limiting log gcd
ratio occurs without repetition. These rational examples do not
supply an additional integer cycle.

**A sufficient quantitative version.** With $g=\gcd(A,K)$,
[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761(b)]]
gives $A/g>3611\log_2(2A)$ on any nontrivial positive integer
cycle in least period. A proved lower bound
$\log_2 q\ge c A/g-C\log_2(2A)$ with $c>0$ and $C/c\le3611$
on those candidate words would therefore suffice. The reduced
length matters. L14023 fixes the number of circuits and has no
uniform effective error in that number. To finish an eventual
exclusion by enumeration one needs an effective threshold and
coverage of the remaining range. For $D<0$, changing sign gives the $3x-1$
problem with its own known cycles and exclusions. The positive
criterion above does not apply to that problem.

**Why this is the subspace theorem's shape.** gcd(2^A - 3^K, rho)
with rho a 2-3-power sum is the moving-target form of the
Bugeaud–Corvaja–Zannier / Levin gcd problem (Levin, Invent. Math.
215 (2019), Theorem 1.1, p. 494, fixes f and g and varies only u
in Gamma; neither print has a moving-target theorem). For fixed cyclic run count,
[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|L14023]]
bounds the common factor on the exceptional translates as well,
with ineffective constants depending on that count. The
growing-count question remains. Possible tools include a Vojta
pencil with explicit r(k), gcd bounds via explicit Pade
approximants at (2, 3) with geometric coefficients and the subsum
floor of [[theory/g0_cycles/L184_cycle_subsum_nondegeneracy/_index|L184]],
and restrictions on exceptional families from word rigidity.

**Recorded calibration.** The original finite census found full gcd
on powers of the ordinary necklace and on rotations of the twin
17-cycle word. Its sampled maximum log gcd ratio fell from 0.70
to 0.21 as K went from 20 to 60. In the retained twin cell
$(K,A)=(7,11)$ the conductor is $-139$. Seven rotations start
with an odd departure. Counting every binary cut gives eleven
distinct rotations, all with full gcd. The fraction $11/7$ is
not a continued-fraction convergent of $\log_2 3$. The sample
gives no uniform decay estimate.

**Literal parse instrument and its scope.** The gap this door owns on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|s_unit_ascent_path]]
link 7 — a finite rank/run decomposition writing every remaining
cycle-shaped rho(w) as a controlled moving-target S-unit sum — has an exact
conditional instrument in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/_index|literal parse reconstruction]].
For a supplied concatenation of u = s_{r-1} and v = s_{r-2}, set
W = D(v) rho(u) - rho(v) D(u), and let S_u sum
2^{P_h} 3^{K-Q_h-|u|} over the u-block starts (Q_h,P_h). Telescoping gives
D(v) rho(w) - rho(v) Delta = W S_u. With M' equal to the number of
u-blocks and T = 3^K/Delta, the full corridor E_i < i alpha + 1 implies
nondivisibility when Delta > 0, M' > 0 and
q_{r-1} > log_3(2 M' T). The proof and 300 deterministic checks are
author-recorded. The cap consumes the Archimedean corridor and closure
divisibility together.

This instrument does not complete link 7. At a fixed basis, the literal
term count and normalized positive sum are unbounded even in the corridor,
and T is unbounded along positive convergent cells. At every depth and cut,
the parser accepts only letters 1 and 2, hence only m = A-K. An explicit
cofinal omitted family meets every fixed m, including m >= 92, outside the
small shells. For m >= 2 this omitted family is a one-defect circuit word,
whose integer realizations are excluded by the source-qualified
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integral circuit argument]];
it is not a surviving integral complement. Conversely, the cap excludes
s_5^6 s_4^5 at (306,485), whose
minimum necklace height area is 6 and whose rational cycle spans more than
a factor of 2: top-band containment cannot be strengthened to containment
in the small shells. These statements concern the literal parser, leaving
other representations and solutionhood-dependent reductions open.

The reconstruction names four cells and checks both adjacent parse bases
there, including a 120/120 missed-cap control. The recorded 119/119
exclusions and 120/120 misses at four unnamed cells do not specify their
populations; the new table neither identifies nor refutes them. The
function-field comparison preserves the identity, with its extra Wronskian
factor 1+t, but the cap's domain and corridor do not hold for the committed
witnesses at (7,14) and (15,30).

The next global interface remains the general 1-run formula on the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/_index|quotient_t_slice_pipeline]]
route: it accepts the omitted larger letters, but needs a theorem controlling
its unbounded number of terms or its exceptional families.

**Sign stratification.** D > 0 is the Collatz fiber; the
exceptional locus at the odd-branch fixed point is x = -1
(negative, excluded) versus x = +1 for the 3n-1 twin; the subspace
leg consumes Archimedean smallness of 2^A 3^{-K} - 1 on the D > 0
side.

**Source comparison and next test.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/source_comparison|quantifier-gap memo]]
gives the fixed-K specialization of Levin's Theorem 1.1 (claims checked),
including the origin and coprimality hypotheses and its unclassified
exceptional union. It supplies no uniform result for growing K or effective
threshold. The same account proves an elementary effective K = 2 bound:
for n = |A-2b| > 0, gcd(2^b+3,2^A-9) < 6^{floor(sqrt(2n))}; on A = 2b
the gcd is exactly 2^b+3. Its mechanism is a second independent
multiplicative relation modulo the gcd. The next discriminating test is
whether the K = 3 carry and conductor force an analogous small
multiplicative group outside explicit exceptional exponent planes. No such
relation or unbounded-rank theorem is supplied by the literal parse.
For candidate words left by the integer-cycle restrictions above,
a sufficient test for link 7 would give a relation modulo the
whole word's gcd with nonzero determinant bounded by C A^{2-delta},
for effective C and delta > 0 independent of the number of runs,
and control the exceptional class. The elementary group bound
would then give a sublinear logarithmic gcd bound on the regular
class. A result confined to three-letter subwords does not provide
this interface, since their carries need not share the whole word's gcd.

**A reported form with constants.** In this door's letters, with
g = gcd(A, K), the floor DEN asks that log2 q >= c A / g - C log2(2A)
for every primitive word of a cell with 0 < A - K log2 3 < 1/4. As
reported, and not derived, DEN would give L526 when C/c <= 2500, and a
quadratic form at q = 1 would give it for every constant up to
183.56;
[[research/g0_cycles/integer_root_arithmetic/denominator_floor|the page on the denominator floor has both thresholds with their argument, and the one norm lemma reported for the floor]].
