---
name: theory/models_computation
desc: |
  The models-of-computation wing: tag-system and transducer
  formulations of the Collatz system, regularity and definability
  kills for certificate languages, and the survival spectra of
  cousin-map families.
tags: []
sources: []
created: 2026-07-23T16:12:20Z
updated: 2026-10-07T22:08:35Z
---

# theory/models_computation

[[theory/_index|..]]

[[theory/models_computation/L108_denominator_realization/_index|L108_denominator_realization/]]: L108 (denominator realization): exact characterization of the
residues mod M realized by the certificate denominator
d = 2^j - 3^a past the floors (the P2 x P3 admissible set, a
proper subset of Z/M in general), pure periodicity and infinite
distinct unbounded realization along every linear (Parikh)
certificate family, and coverage forcing: covering
n = -1 mod 2^(K+1) for every K forces unbounded-ones valid words.
Proved; sign-blind — the sign lives in rho/threshold.

[[theory/models_computation/L109_all_degrees_annotation_kill/_index|L109_all_degrees_annotation_kill/]]: L109 (all-degrees annotation kill): no fixed-modulus per-residue
POLYNOMIAL family — signatures (j, a_p, val(p)) mod M, forms in
Q[x, y, z] of ANY degrees — represents the certificate annotation
s: p -> s_p on dip words, nor N: p -> N_p, nor the pair, for the
Terras rig and both cousin rigs (verbatim any odd m >= 3,
b = +-1). Exponential-polynomial rigidity (Lemma E) collapses the
coefficients triangularly; the two-row slope comparison kills the
family. Self-contained; proved.

[[theory/models_computation/L114_carry_language_nonregular/_index|L114_carry_language_nonregular/]]: L114 (carry language non-regular): for every rig (m, b) with
m in {3, 5} and b = +-1, and EVERY fixed integer C >= 1, the
carry-bounded language W^(C) of abstract LSB-first parity words
whose carries satisfy |rho_i| <= C 2^i is NOT regular — infinite
Myhill-Nerode index, by a sign-frame reduction, an endpoint orbit
with exact m-power denominators, and a constructive carry-density
pullback. No fixed-carry-budget DFA exists at any C. Proved;
map: shortcut T.

[[theory/models_computation/L115_bounded_excess_fragments/_index|L115_bounded_excess_fragments/]]: L115 (bounded-excess fragments): the height-E truncations of the
survival cocycle, with exact shed/escape ledgers. Per-E all-k
window rate brackets (m = 3, L = 512; m = 5, L = 256); a corrected
anti-coverage theorem for the certified set E in {2,4,5,6} along a
dyadic subsequence (J1 = 18409), uniform-in-E form blocked for
this window mechanism by the crossing E0 = 12; balanced-ray and
all-ones witnesses. b-blind coefficient layer. Proved; map:
shortcut T.

[[theory/models_computation/L127_affine_annotation_kill/_index|L127_affine_annotation_kill/]]: L127 (affine annotation kill): for every rig (m odd >= 3,
b = +-1) the certificate annotation map p -> (s_p, N_p) admits
no fixed-modulus affine-family representation in the word data
(j, a_p, val(p)) — witnessed by an explicit six-word certificate
per modulus on two-ones classes, whose class closed form is a
linear form in two independent exponentials. Single-parameter
subfamilies can be affine; richer inputs are out of scope.
Proved; map: certificate words over cousin rigs (annotation
layer).

[[theory/models_computation/L128_carry_bounded_atoms/_index|L128_carry_bounded_atoms/]]: L128 (carry-bounded atoms): the structure bundle of the fixed-C
carry language W^(C) — live Nerode classes are unions of
binding-endpoint atoms (the exactness converse stays a
conjecture), the language is identical at b = +-1, a
two-sided-margin indistinguishability depth bound, certified
15/41-class Nerode lower bounds with complete pairwise
separation matrices, and the periodic-word carry law pinning a
cycle word's carry fixed point to its base element exactly.
Proved; map: shortcut T.

[[theory/models_computation/L129_dk_machine_rederivation/_index|L129_dk_machine_rederivation/]]: L129 (D_k machine re-derivation): per fixed k, an independent
re-derivation of the descent layer D_k = {n : sigma(n) <= k} under
the shortcut map — two structurally different DFA constructions
machine-checked equivalent (k <= 14 at (3,+1); k <= 12 at (3,-1),
(5,+1)), minimal sizes matching all nine corpus-internal DP-table
values at even k, and the per-class descent trichotomy for both
signs of b, with the b = -1 finite descent pieces made exact.
Proved per fixed k; map: shortcut T.

[[theory/models_computation/L137_macro_step_cone/_index|L137_macro_step_cone/]]: L137 (macro-step cone): the MS certificate class restricted to
per-shape affine measures keyed mod M on the a-count and/or mod M'
on the pair-count is captured EXACTLY by a finite rational cone
system (satisfiable over Q iff the class is nonempty), and the
decision over the seeded 16-mode x 2-system grid is UNSAT in
every cell: 30 cells by on-disk Farkas dual, the j%16 pair by
theorem (L139 Corollary S via L138 on D, L138's D' corollary on
D'). Macro-stepping does not rescue affine or modulus-keyed
measures. Map: shortcut T.

[[theory/models_computation/L138_ms_localization_theorem/_index|L138_ms_localization_theorem/]]: L138 (MS localization theorem): for any map phi from Z_{>=1} into
any well-founded order, a macro-step certificate with boundary
trajectory phi exists iff phi(n) > phi(T(n)) for every n >= 2 —
the macro-step interior absorbs completely, so deciding "MS with
boundary shape X" is exactly deciding "strict T-monovariant of
shape X". Pins the T1-T7 sub-row naming. Corollary: MS of the
3n-1 rig D' is empty outright (the E(5) cycle). Proved; map:
shortcut T.

[[theory/models_computation/L139_tie_forcing_theorem/_index|L139_tie_forcing_theorem/]]: L139 (tie-forcing theorem): every weakly T-monotone
A: Z_{>=1} -> Q_{>=0} that is eventually per-residue polynomial
(any modulus, any degrees) ties exactly, A(n) = A(n/2), on every
edge of a realized halving cycle of classes == 0 mod W, with
full-AP-tail instances n == 0 mod 8 carrying flat 2-adic data. No
3-adic input, no strictness. Corollary S: no strictly T-monotone
map is eventually per-residue polynomial. Proved; map: shortcut T.

[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140_nonaffine_boundary_empty/]]: L140 (nonaffine boundary empty): the two seeded non-affine MS
boundary shapes are decided empty, unconditionally. (a) No MS
certificate has a lexicographic-pair boundary (eventually
per-residue-polynomial primary into Q_{>=0}, secondary any
function of v_2(n+1) into any well-founded order); the same holds
for capped-key secondaries g(n mod Q, min(v_2(n+1), K)). (b) No
MS certificate has a v_2-keyed piecewise-affine boundary, for any
cutoff K. Proved; map: shortcut T.

[[theory/models_computation/L141_threshold_boundary_resolved/_index|L141_threshold_boundary_resolved/]]: L141 (threshold boundary resolved): the third seeded non-affine
MS boundary shape — threshold forms built on descent-certificate
thresholds N_p — is split and resolved. (c-finite): every
threshold form with finitely many polynomial banks is EMPTY
(the absorption lemma folds finite threshold data into a
fixed modulus; L139 Corollary S kills it through L138's
localization). (c-infinite), property (GM): BLOCKED, exact
obstruction stated. Any surviving MS boundary
satisfies (GM). Map: shortcut T.

[[theory/models_computation/L17_tag_system_equivalence/_index|L17_tag_system_equivalence/]]: L17 (tag system equivalence): De Mol's 2-tag system D (P(a) = bc,
P(b) = a, P(c) = aaa) run from a^n computes the shortcut map T
segment-by-segment -- exact word inventories, n steps per even
segment, n+1 per odd, halt word "a" -- and halts iff the T-orbit
(equivalently the charter C-orbit) of n reaches 1. The area's
bridge claim: dependents quantify over D-trajectories through this
inventory. Proved; map: T native, C bridged.

[[theory/models_computation/L18_regular_over_approximation/_index|L18_regular_over_approximation/]]: L18 (regular over-approximation): R = a*(bc)* U (bc)*a* U c(bc)*a*
contains every encoding a^n and is closed under the tag step of
De Mol's system D, so every configuration reachable from an
encoding lies in R. The induced parameter dynamics is an explicit
three-shape counter system, and termination of D on all of R is
equivalent to termination on the encodings alone -- exactly the
conjecture. Proved; map: tag system D, T via the L18 delta clause.

[[theory/models_computation/L19_immortal_tag_configurations/_index|L19_immortal_tag_configurations/]]: L19 (immortal tag configurations): De Mol's system D has immortal
configurations -- two explicit periodic words, periods 4 (from
aabcabcaaa) and 40 (from a^9 bc a^3), minimal -- and all 265,719
nonempty words of length <= 11 are classified (halt /
first-reach-pure-a-then-halt / exactly these two cycles; zero
unresolved). Both cycles avoid L18's invariant R. Corollary: no
GLOBAL termination certificate for D exists; certificate search
must relativize. Proved; map: tag system D.

[[theory/models_computation/L20_dk_exactly_regular/_index|L20_dk_exactly_regular/]]: L20 (D_k exactly regular): for every fixed k >= 1 the descent
set D_k = {n >= 1 : sigma(n) <= k} of the shortcut map T is
exactly a regular language of LSB-first canonical base-2
encodings — no finite correction — with an effectively
constructible complete DFA, exact minimal counts 5, 7, 10, 25,
38, 75, 118, 352, 645 for even k = 2..18, and every threshold
M_c in {0, 1}. Pins the cluster's encoding convention. Proved;
map: shortcut T at (3, +1).

[[theory/models_computation/L21_fixed_level_obstruction/_index|L21_fixed_level_obstruction/]]: L21 (fixed-level obstruction, exact): for the shortcut map T,
never-dipped residue classes mod 2^k are nonempty at every level
k (all-ones class witness; exact DP counts to k = 40,
N3(40) = 6,402,835,000), first dips occur exactly at the Beatty
levels floor(a log2 3) + 1, and a dipped class certifies descent
only for members above an explicit threshold — n = 1 realizes the
obstruction. Proved; map: shortcut T at (3, +1).

[[theory/models_computation/L22_sigma_chi_agreement/_index|L22_sigma_chi_agreement/]]: L22 (sigma/chi agreement through level 30): for the shortcut map
T, sigma(n) = chi(n) for EVERY n > 1 with chi(n) <= 30 — a
per-class certificate over all 1,166,059 residue classes first
dipping at levels <= 30, zero violations, n = 1 the unique
threshold-tight point. Bounded quantifier chi <= 30 explicit:
NOT the full coefficient stopping conjecture. Proved; map:
shortcut T at (3, +1).

[[theory/models_computation/L274_per_r_buchi_definability/_index|L274_per_r_buchi_definability/]]: L274 (per-r Buchi definability): over the committed INTO-1
odd-chain domain at q = 3 (full extraction, orbit words), the
realized register set Real_r^c is defined, for every FIXED
r >= 1 and both signs c = +-1, by one existential FO(N, +, V_2)
formula — hence 2-automatic, with every per-class floor question
decidable. With tower collapse (R-a), positivity automaticity
(R-b), TWIN-DISJ, and the cycle-face reduction CYC-A. No
uniform-in-r claim. Proved.

[[theory/models_computation/L275_per_r_decider_artifact/_index|L275_per_r_decider_artifact/]]: L275 (the definability decider artifact): L274's decision
procedure realized as synchronized 2-track lsd-first automata at
r <= 4, both signs, no length caps; source gates all green
(mu = fixture on 148 cells; V = the committed X2 tables); the
c = -1 cycle face at m <= 7 is SAT at exactly the three known
cycles, the nontrivial c = +1 face UNSAT. Adopted row of record;
the cycle-face headline corroborated in-tree by bounded census.
Map: FO(N, +, V_2), r <= 4.

[[theory/models_computation/L347_automatic_certificate_kills/_index|L347_automatic_certificate_kills/]]: L347 (automatic-certificate uniform kills): threshold pumping turns
finite window UNSATs into all-threshold kills for P1 descent
certificates (padding-stable LSB-first 2-tape DFAs, descent-seed +
inductivity + irreflexivity, complete-DFA state count); no P1
certificate with <= 3 states (solver-free, 4.25M machines) or <= 4
states exists at ANY threshold; the side-condition collapse puts
shared-suffix fooling pairs in bijection with divisibility events
q | RHS — no depth bound. Proved.

[[theory/models_computation/L41_trajectory_forcing_kill/_index|L41_trajectory_forcing_kill/]]: L41 (trajectory forcing kill): any strictly step-decreasing
measure for D on a step-closed set containing the encodings must
decrease across every odd segment and along the 2^k chain, so its
encoding trajectory n -> mu(a^n) is neither eventually monotone
nondecreasing nor eventually periodic. Empties five certificate
classes: additive weights, monotone algebras, standard matrix-N,
arctic and tropical (via Lemma N plus L51). Proved; map: shortcut
T via the L17 bridge.

[[theory/models_computation/L42_cousin_kill_rig/_index|L42_cousin_kill_rig/]]: L42 (the 3n-1 kill rig): flipping one production of De Mol's
system (a -> cb for bc) and shifting the unary encoding by one
gives a 2-tag system D' computing the 3n-1 shortcut T' exactly;
the immortal encoding cycle E(5) -> E(7) -> E(10) -> E(5)
(20 steps) makes termination on encodings FALSE. Sign gate: any
certificate argument for D invariant under [bc -> cb, unit
shift] is unsound. Proved; map: 3n-1 shortcut T' (cousin rig).

[[theory/models_computation/L43_affine_measure_unsat/_index|L43_affine_measure_unsat/]]: L43 (affine measure UNSAT): mod-2-refined per-shape affine
measures (alpha, beta, gamma coefficient banks keyed on the
a-count parity, per shape of De Mol's D) contain no R-relative
termination certificate: the exact linear system (44 constraints
/ 18 vars) is UNSAT over Q, with a 7-constraint minimal core
whose infeasibility is checkable by hand. The c-phase flips
a-count parity every step, welding both parity banks. Proved;
map: 3n+1 shortcut T on a^n.

[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47_survival_sturmian_cocycle/]]: L47 (survival Sturmian cocycle): for the shortcut cousin family
T_{m,b}, the never-dip survival count is exactly a two-matrix
integer cocycle -- fixed 0/1 bidiagonal matrices M_0, M_1, driven
by the Sturmian word of nu_m(j) = least a with m^a > 2^j -- with
the encoding bridge from surviving parity words to never-dipped
residue classes mod 2^k proved over Z, exact per-level sum
identities, and the boundary mass g_j(0) as the entire never-dip
decay. Proved; b enters no defining object.

[[theory/models_computation/L48_b_blindness_theorem/_index|L48_b_blindness_theorem/]]: L48 (b-blindness theorem): the L47 survival structure is blind to
the additive constant -- b appears in no defining object, so every
survival-derived quantity coincides for T_{m,+1} and T_{m,-1}; at
class level the (m,-b) never-dipped set is the exact mod-2^k
negation of the (m,b) set (counts equal; disjoint for m = 3,
k >= 2); so survival-derived statements are structure facts
bounded away from deciding convergence -- the sign lives in the
threshold layer. Proved.

[[theory/models_computation/L491_negation_conjugation_transducer/_index|L491_negation_conjugation_transducer/]]: L491 (negation conjugation transducer): the conjugation
T_{m,-b}(-x) = -T_{m,b}(x) with equal parity words for every
integer, its prefix-relation form R_l^{(m,-b)} =
(neg_l tensor id) R_l^{(m,b)} with neg_l(s) = (2^l - s) mod 2^l
realized by an explicit 2-state LSB-first transducer, and the
sufficient-only fusion principle
for reachable-state count coincidence. The mechanism half of the
negation pairing; the extension-state consequences are L70's. Map:
shortcut T_{m,b}, LSB-first residue words.

[[theory/models_computation/L492_survival_spectral_gap/_index|L492_survival_spectral_gap/]]: L492 (survival_spectral_gap): the certified m = 3 vs m = 5
survival gap for the shortcut cousin family -- for every k,
c5 2^k <= N5(k) <= 2^k while N3(k)^65 <= R^k with
R = 65^65/(24^24 41^41) < 2^65; per-level separation
(2^65/R)^(1/65) > 6721/6500 (~3.5 percent per level,
compounding). b enters no object: the gap holds verbatim for the
3n-1 and 5n-1 rigs, is m-driven (criticality log_m 2 vs 1/2), and
cannot by itself decide convergence. Proved.

[[theory/models_computation/L493_m5_survival_lower_bound/_index|L493_m5_survival_lower_bound/]]: L493 (m5_survival_lower_bound): all-k positive survival for
m = 5 -- the never-dip class fraction N5(k)/2^k of the shortcut
rigs T_{5,b} is non-increasing and bounded below by an explicit
positive rational c5 (display ~0.17319) for every k >= 1, by an
exact weight (supermartingale) bound on the death ledger with
jump census from the single integer inequality 2^30 < 5^13 and
exact base point k0 = 600. b-blind: holds verbatim for 5n-1;
bounded away from convergence. Proved.

[[theory/models_computation/L494_cf_spectral_family/_index|L494_cf_spectral_family/]]: L494 (CF spectral family): for each continued-fraction convergent
p/q of log_m 2 (m in {3, 5}) the slope-p/q periodic rig's
truncated block transfer product Q(p/q, E) has exact algebraic
Perron data -- monic integer char poly, Sturm-isolated dominant
root r_E, certified primitivity -- and the all-heights bracket
r_E <= rho(Q(p/q, E')) <= R(p,q) = q^q/(p^p (q-p)^(q-p)) with R
exactly rational. Slope-only layer: no m, no b in the matrices.

[[theory/models_computation/L495_truncated_spectral_ladder/_index|L495_truncated_spectral_ladder/]]: L495 (truncated spectral ladder): along the rung ladder of
truncation heights E, the CF-convergent block products Q(p/q, E)
of L494 carry per-rung exact Perron data with three strict
certificates -- strict envelope r_E < R(p,q), strict rung
monotonicity r_E < r_{E'}, and the per-rung per-step gap
r_{3,E}^(1/65) < r_{5,E}^(1/7) at the flagships 41/65 vs 3/7 --
plus exact placement of the certified true-word window brackets
against the periodic intervals. Slope-only; sup_E stays open.

[[theory/models_computation/L496_first_dip_automata/_index|L496_first_dip_automata/]]: L496 (first-dip automata family): for rigs (m,b) in {(3,+1),
(3,-1), (5,+1)} and levels j up to 18/18/12, the exact
stopping-level set F_j = {n : sigma_T(n) = j} is regular in base
2 with a certified minimal complete DFA over canonical LSB-first
encodings; two independent constructions isomorphic, partition of
the dip sets certified, emptiness exactly off the Beatty
staircase, survivor complement identity against N3/N5. The drift
layer is sign-blind; six minimal sizes move with b.

[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497_m3_survival_growth_floor/]]: L497 (m3 survival growth floor): certified all-k LOWER bounds on
the never-dip survival counts -- N3(k) >= (19/10)^(k-512) and
N5(k) >= (99/50)^(k-256) for every k >= 1, by the breakpoint
partition of the circle (the L+1 interval blocks exactly cover
all windows of the Sturmian driving word), shift monotonicity of
window column sums, and one integer threshold inequality per rig.
With L498 the m = 3 growth is pinned to [19/10, r3]. b-blind.

[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498_m3_survival_upper_bound/]]: L498 (m3 survival upper bound): all-k upper bound on the m = 3
never-dip survival count -- N3(k)^65 <= R^k with
R = 65^65/(24^24 41^41) < 2^65, by endpoint relaxation, the
rational tilt t = 41/24, and the Beatty floor
65 nu3(k) >= 41k + 1 from the single integer inequality
3^41 < 2^65. The growth rate is at most r3 = R^(1/65), isolated
in (19319/10000, 1932/1000); never-dip class density decays
geometrically. b-blind; upper bound only; matched pair with
L497.

[[theory/models_computation/L50_cousin_rig_state_datum/_index|L50_cousin_rig_state_datum/]]: L50 (the cousin-rig state datum): the saturation caps
ord_{2^j}(m) 2^j agree across the three cousin rigs at every
j >= 1 except j = 2, where (5,+1) separates (8 vs 4), proved for
every j from ord_{2^j}(3) = ord_{2^j}(5) = 2^{j-2} (j >= 3).
Open, not proved in this tree (author-recorded machine data):
the (3,+1) vs (3,-1) reachable-state count identity at
l = 1..24 and the twelve off-by-1 refinement cells. Map: cousin
rigs T_{m,b}.

[[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51_per_residue_affine_impossibility/]]: L51 (per-residue affine impossibility): no termination measure
for D on any step-closed set containing the encodings, with
values in Q>=0, has an eventually per-residue-affine encoding
trajectory t(n) = lambda_r n + c_r (n = r mod M) -- any modulus
M, any rates, any constants. Kills every finite-modulus affine
refinement at once and, composed with L41's Lemma N, the arctic
and tropical classes. Proved; map: shortcut T via the L17 bridge;
the L42 mirror instances run UNSAT likewise.

[[theory/models_computation/L67_transducer_dk_rederivation/_index|L67_transducer_dk_rederivation/]]: L67 (transducer D_k re-derivation): the level-k dipped sets
D_k for the shortcut rigs (3,+1), (3,-1), (5,+1), re-derived
algebra-free from the bit-level one-step relation by generic
composition, comparison, projection, and minimization;
machine-isomorphic per reached k (k <= 6, 6, 5) to the automata
of the parity-prefix-algebra construction, with fresh integer
oracles. Compose wall and exact |R_j| growth data included.
Map: shortcut T_{m,b}, base-2 LSB-first canonical encodings.

[[theory/models_computation/L68_congruence_covering_partition/_index|L68_congruence_covering_partition/]]: L68 (congruence-covering partition): residues mod 2^k partition exactly
into first-dip classes at the Beatty levels plus the never-dipped set
ND_k, machine-certified to k <= 22/12/12 on the rigs (3,+1), (3,-1),
(5,+1), with lattice DP to k = 40; the sign of b enters the partition
sets: full rays for b = +1; for (3,-1) ray covering fails on exactly 48
finite pieces with a dipping member, j <= 12 (repaired after the
refutation of 2026-09-18). Map: shortcut T_{m,b}, LSB-first residue
words.

[[theory/models_computation/L69_terras_coding_nonregular/_index|L69_terras_coding_nonregular/]]: L69 (Terras coding not synchronized-regular): the union
R = union_k R_k of the level-k Terras coding relations of the
shortcut map T — pairs (class, parity word) read in lockstep over
the alphabet {0,1}^2 — is NOT a regular language; and the exact
depth-j Nerode resolution of live prefixes equals the reachable
extension states mod 2^j, saturating ord_{2^j}(3) * 2^j = 2^{2j-2}
for j >= 3. Proved; map: shortcut T at (3, +1).

[[theory/models_computation/L70_negation_pairing_law/_index|L70_negation_pairing_law/]]: L70 (negation pairing law): class negation conjugates the (m,+1)
extension-state rig into the (m,-1) rig exactly -- word transport,
state transport phi(A,u) = (A, A-u) off the unique EXCEPTIONAL
class s = 0, exact reachable-state count identity at every prefix
length, and the mod-2^j boundary deviation law Delta in {-1,0,+1}
pinning every recorded deviation cell for m = 3 and m = 5. Sign
enters state geometry only at the one-point boundary. Map:
shortcut T_{m,b}, residue classes mod 2^l.

[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90_polynomial_trajectory_impossibility/]]: L90 (polynomial trajectory impossibility): no termination measure
for D on any step-closed set containing the encodings, with values
in Q>=0, has an eventually per-residue-polynomial encoding
trajectory t(n) = P_r(n) (deg <= d, n = r mod M) -- ANY degree d,
ANY modulus M, any coefficients. Lifts L51 (the d = 1 case) by
degree monotonicity, degree-drop at chain bottoms, and a
primitive-root flood closure; transfers to MS boundary
trajectories (K3'). Proved; map: shortcut T via the L17 bridge.

[[theory/models_computation/L91_certificate_validity_decidable/_index|L91_certificate_validity_decidable/]]: L91 (certificate validity decidable): for every odd m >= 3,
validity of an NFA-presented certificate family is decidable in
polynomial time by exact integer arithmetic, with a verified
violating witness on failure — even though the valid-word
language and its complement are both non-regular, so no closure
one-liner exists. Validity is b-blind (m-only); annotation
components and certificate semantics are out of scope. Proved;
map: certificate words over cousin rigs T_{m, b}.

***

The models-of-computation area asks what the machines can see: which
tag-system, automaton, and transducer formulations express the Collatz
iteration exactly, which of its orbit languages those machines can
recognize, and how long finite-state predictions survive against the
cousin maps that share its local arithmetic. Its theorems are mostly
kills — proofs that a machine class is too weak to certify descent,
that a coding language is not regular, that a certificate family is
empty — made sharp by exact positive rederivations: what the weak
classes *do* compute is computed exactly, so that what they cannot
compute is a boundary theorem, not a failed search. The area's
mathematics has four strata.

**The tag-system bridge and its kills.** De Mol's 2-tag system D
([[theory/models_computation/L17_tag_system_equivalence/_index|L17]]) computes
the shortcut map T segment-by-segment from the unary encoding a^n, with
exact word inventories — the area's bridge claim, through which
dependents quantify over D-trajectories. On it stand: the regular
over-approximation R
([[theory/models_computation/L18_regular_over_approximation/_index|L18]]),
closed under the tag step, which reduces the conjecture to termination
of D on a regular invariant; the immortal configurations
([[theory/models_computation/L19_immortal_tag_configurations/_index|L19]]) —
two explicit periodic words, both avoiding R — which kill every global
termination certificate for D and force certificate search to
relativize to reachable configurations; the trajectory-forcing kill
([[theory/models_computation/L41_trajectory_forcing_kill/_index|L41]]),
closing the certificate family that would force D-trajectories through
monotone word-class discipline; and the cousin kill rig
([[theory/models_computation/L42_cousin_kill_rig/_index|L42]]), the 3n-1 tag
system D' whose realized cycles arm the sign-blindness falsifier: a
certificate argument blind to the sign of b proves too much and dies on
D'.

**Regularity of the dip sets, exactly.** The level-k descent and dip
sets of the shortcut map are regular — not approximately, and with the
class boundary pinned. D_k is exactly a regular language of LSB-first
canonical base-2 encodings with effectively constructible minimal
automata ([[theory/models_computation/L20_dk_exactly_regular/_index|L20]], the
page that fixes the area's encoding convention); the never-dipped
residue classes are nonempty at every level, with first dips exactly at
the Beatty levels
([[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]); the
stopping-count witnesses sigma and chi agree through an exhaustively
certified horizon
([[theory/models_computation/L22_sigma_chi_agreement/_index|L22]]); and the
same automata are re-derived algebra-free
([[theory/models_computation/L67_transducer_dk_rederivation/_index|L67]]) from
the bit-level one-step relation by generic composition, comparison,
projection, and minimization — machine-isomorphic to the
parity-prefix-algebra construction per reached level, with the compose
wall and exact relation-size growth as data. The two constructions
meeting exactly is the point: the regularity is a property of the map,
not an artifact of either method.

**The language kills.** Level-by-level regularity is where finite-state
expressiveness ends: the languages that would decide descent in one
stroke are not regular. The carry language is non-regular across the
(m, b) rig grid by an explicit fooling family
([[theory/models_computation/L114_carry_language_nonregular/_index|L114]]),
in the exact Pi_1 form the certificate programs would need. This
stratum carries the area's definability boundary — which orbit
predicates are automatic, which are definable in restricted
arithmetics, and where the margin-of-safety certificate family meets
its localization wall — with each kill's exact class boundary fixed on
its own page.

**Survival spectra of the cousin family.** The never-dip survival
count of the shortcut cousin family T_{m,b} is exactly a two-matrix
integer cocycle driven by a Sturmian word
([[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]]), and
the whole structure is blind to the additive constant
([[theory/models_computation/L48_b_blindness_theorem/_index|L48]]): b enters
no defining object, so every survival-derived quantity coincides for
b = +1 and b = -1 and is thereby bounded away from deciding
convergence — the sign lives in the threshold layer the spectra never
read. Against this frame the spectra are certified two-sided: the
m = 3 never-dip density decays geometrically
([[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]])
while the count still grows at rate at least 19/10
([[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]]);
the m = 5 fraction stays above an explicit positive rational forever
([[theory/models_computation/L493_m5_survival_lower_bound/_index|L493]]); the
m = 3 vs m = 5 separation is a certified per-level spectral gap
([[theory/models_computation/L492_survival_spectral_gap/_index|L492]]); and
the continued-fraction spectral family
([[theory/models_computation/L494_cf_spectral_family/_index|L494]]) organizes
the periodic approximants' exact algebraic Perron data under a uniform
rational envelope — with the aperiodic growth rate kept explicitly
outside the reach of any single finite matrix, as claim scope, not as
oversight.

**Conventions.** The T-form shortcut maps are
T_{m,b}(n) = n/2 for even n, (mn + b)/2 for odd n, with m >= 3 odd and
b odd; Collatz is (3, +1). Automata claims read base-2 LSB-first
canonical encodings (nonempty words over {0, 1} ending in 1), pinned by
L20; tag claims read the unary encoding a^n, pinned by L17. Statements
in this area quantify over machine classes, and each claim's page fixes
its class boundary exactly — which encodings, which state counts, which
acceptance conditions, which certified horizon — because the theorems
live or die on those boundaries. Machine evidence is exact integer
arithmetic throughout (no floats in any load-bearing comparison), and
where a search expects to find nothing, a mutation-falsifiability leg
shows the searcher could have found something.

**What stands.** Forty-two claims, every one carried by a statement of
record with its exact class boundary, a self-contained proof page,
and deterministic exact-arithmetic evidence that exits zero. Nine
read tier 1 in the live ledger on refutation reviews filed under
their `evidence/verify/` (L20, L21, L22, L47, L48, L68, L496, L497
and L498; for L20, L22 and L68 it is `refutation_review_2/`, a fresh
blind review of the current statement) and thirty-three read tier 0; L115
returned to tier 0 on 2026-10-07, when its statement was corrected and its
fourth review's grade asserted no tier.
Forty held tier 1 until 2026-09-17T20:31:07Z, when the cards whose
retained evidence did not warrant it were lowered; eight more (L20,
L68, L69, L114, L129, L137, L493 and L496) read tier 1 as of
2026-09-17T23:05:53Z and were lowered on 2026-09-18T00:26:09Z for want
of a retained record of their own; the last three
([[theory/models_computation/L494_cf_spectral_family/_index|L494]],
[[theory/models_computation/L495_truncated_spectral_ladder/_index|L495]],
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]])
read tier 1 as of 2026-09-18T00:26:09Z and were lowered for want of a
retained record of their own, each keeping its reviewer's checker under
`evidence/verify/` as a leg without a report or grade; L20, L68,
L496 and L497 have since returned to tier 1 on filed reviews. Two rows
([[theory/models_computation/L50_cousin_rig_state_datum/_index|L50]],
[[theory/models_computation/L275_per_r_decider_artifact/_index|L275]])
are adoptions of source-registry rows of record, their in-tree
clauses proved or corroborated by exact arithmetic; both are tier 0.
L275 carries its adopted clauses at the source row's recorded
standing; L50 asserts only its in-tree clause (3), the saturation
caps, proved for every level on its proof page, and holds its
adopted clauses (1)-(2) in its statement's open part as
author-recorded machine data. Of the forty,
thirty-seven are described on their cards as having survived an
independent fresh-context verification pass — coding frozen before
any author surface was read, statement-fidelity boundary
re-derivation, independent constructions diffed against the
committed objects, and adversarial legs that in several reviews
pushed past the committed horizons (deeper windows, wider rigs,
composite multipliers) — descriptions that confer no tier, since no
report or grade of any of those passes is retained in this area (the
nine tier-1 rows stand on the later refutation reviews named above).
One refutation was found by such a review and repaired; the repaired
claim's Standing describes that full ledger as card prose, not a
retained record
([[theory/models_computation/L68_congruence_covering_partition/_index|L68]];
the graded reviews that followed — the refutation of its (3, -1)
piece-inventory clause on 2026-09-18T14:25:53Z (`refutation_review/`)
and the acceptance of the repaired statement on 2026-09-19
(`refutation_review_2/`) — are the retained records under its
`evidence/verify/`).
Eleven claims additionally preserve their verifier's independent
machinery under `evidence/verify/` — maintained, never re-derived,
per the corpus law — frozen harnesses, re-run at the ceremonies that
touch their claim; a harness alone confers no tier. The other three
of the forty were reviewed under a residue-verifier charge to refute
— each review returned not refuted with zero findings — and read
tier 0 since 2026-09-17T20:31:07Z:
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]],
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]],
and
[[theory/models_computation/L347_automatic_certificate_kills/_index|L347]],
whose window component at N = 4 is SAT-established with pinned
artifacts and a re-verification door.

**What remains.** The doors carry it exactly: 29 open, 33 dormant, the rest
walled with their bricks named. The principal open directions, thematically: the
A1' converse — live Nerode classes exactly the carry atoms — stands as a
machine-corroborated conjecture that survived a sixteen-cell refutation attack
([[research/models_computation/carry_bounded_atoms_l128/doors/a1_prime_converse/_index|a1_prime_converse]]);
the bounded-excess window frontier is decided everywhere except the single value
E = 7
([[research/models_computation/bounded_excess_fragments_l115/doors/sup_e_uniform_anti_coverage/_index|sup_e_uniform_anti_coverage]]);
non-regularity invites beyond-regular exact tools for coverage at growing carry
bounds
([[research/models_computation/carry_language_nonregular_l114/doors/nonregular_exact_tools/_index|nonregular_exact_tools]]);
the annotation kills extend toward keyed-limit representations consuming the
denominator-realization engine
([[research/models_computation/all_degrees_annotation_kill_l109/doors/keyed_limit_representations/_index|keyed_limit_representations]])
and the one-bit rebound indicator
([[research/models_computation/affine_annotation_kill_l127/doors/boolean_threshold_representability/_index|boolean_threshold_representability]]);
and the automatic-certificate program continues at the N = 5 window
([[research/models_computation/automatic_certificate_kills_l347/doors/n5_window/_index|n5_window]]).
The area's one standing structural conjecture outside its own walls — effective
Diophantine control on the driving Sturmian slope — is held by another area and
enters here only as the named missing input of the walled uniform anti-coverage
mechanism.

**Results carried without a claim folder of their own.** Three
author-recorded results have no claim folder here. The PREPEND
functor probe (language equality at 8/8 tested instances, general r
routed as a named conjecture) and the leg-5 mountain verdict (KILL
AS POSED for a one-sentence uniform floor formalization — dying by
the section bound modulo its named Myhill–Nerode gap, and by the
non-2-recognizability of {3^r}) are probe and verdict records of the
definability-wall program; the rebuilt definability corpus states
its own theorems and verdicts, and neither record has a consumer
here. The verdict's negative content — kill as posed, with exactly
those two named gaps — is what this record preserves. The hailstone
certificate-complexity theorem (verification work V^{0.95±o(1)} for
the survivor-tree certificate, lower bounds independence-hard) is
verification economics orthogonal to the three faces, with no
consumer in this tree; whoever needs certificate-cost accounting
mints it fresh with its own warrant.

**Unbuilt instruments.** One program targeting this area was
specified and never built, and is recorded here with its kill-first
recipe. **The decidable-island program (ISLAND-23)**: hunt a decidable class
of Conway-style maps containing the Collatz map — the ceiling, if
it exists, is an outright decision with a kernel-checkable
certificate either way; the critics' expected outcome is retreat
to a structured subclass. The first mathematical test is
universality cartography: formalize checkable membership in the island, then
attempt to compile Minsky-machine universality INSIDE it — aimed
at the one restriction that can actually hold, 2-adic continuity
(power-of-2 branching moduli) intersected with shift-conjugacy,
and never drift-negativity alone (contracting branches can be
padded onto unvisited residues). Either outcome is informative: success
kills the program; failure-with-reason yields "Minsky
encodings are never power-of-2-modulus shift-conjugate" — the
first brick of an island theorem. Binding
riders carried: the omega-regular-basins variant is dead with a
standing auto-reject (the primitive-root order fact behind that
kill is script-verified); the literature claim placing the
universality construction inside the candidate class was later
verified in the earlier record; and the program's sign story passes
only by construction — an eventual proof must produce a mechanism.
Recorded at author grade; never checked by a gate.

**Unexplored approaches and related constructions.** Two approaches adjacent to
this area have no retained instrument or obstruction: the proof-theory/provability lane (an
information route only, on its own charter unable to complete the mission alone)
and the rational-base-dynamics lane (base-3/2 numeration in the
Akiyama–Frougny–Sakarovitch style; no scope caveat on record). Either is
available for further investigation. A related literature object is the J
machine — the Monks–Yazinski Omega section machine, the exact six-parameter
section machine for J = Q_+^{-1} ∘ C ∘ Q_+ with the denominator theorem
den(J(n)) = 3^{z(n)} — whose rebuilt carrier is the numerator-lawlessness record
on the negation-transducer claim's probe-nulls door
([[research/models_computation/negation_conjugation_transducer_l491/doors/sign_instrument_nulls/_index|sign_instrument_nulls]]);
beyond the denominator law and that lawlessness verdict, no claim of this area
consumes the machine.
