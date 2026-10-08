---
name: research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport
desc: |
  Open lead: Kaliszewski-Omland-Quigg a-adic duality gives an
  explicit imprimitivity bimodule exchanging a finite-adele
  (sign-blind) crossed product with a crossed product over R -- the
  one known functor moving solenoid-grade data to archimedean-grade
  data. Open question: does it transport the orbit partition, whose
  class spans are, by Mori's Lemma 4.2.2, reducing subspaces of the
  concrete representation? P_+ sits outside the C*-diagonal, so
  transport of the pair (rep, P_+) is the entire content.
tags: []
sources:
  - https://arxiv.org/abs/1211.4806
  - https://doi.org/10.1006/jfan.1994.1031
  - https://arxiv.org/abs/math/0508025
research_state: candidate
review_status: unreviewed
created: 2026-07-27T00:00:00Z
updated: 2026-10-07T20:42:08Z
---

# research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport

[[research/wall/foundations/no_affine_linearization_l66/leads/_index|..]]

[[research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport/evidence/_index|evidence/]]: Exact finite controls for the repaired component-defect and run
statements: the symbolic collision family at increasing depths, the
three positive 3n−1 component run counts through 10^3/10^4/10^5,
the one-run T_{+1} boundary, and explicit failing mutations.

***

**Status: open.**

**The question.** Kaliszewski-Omland-Quigg a-adic duality (source
above; hypotheses unaudited against this use) gives an explicit
imprimitivity bimodule exchanging a crossed product over a
finite-adele -- hence sign-blind -- side with a crossed product
over R: the only known functor in this territory that moves
solenoid-grade data to archimedean-grade data. The open question
this lead records: does that bimodule transport the ORBIT PARTITION
-- whose class spans Mori's Lemma 4.2.2 (see
[[research/wall/foundations/no_affine_linearization_l66/leads/mori_reducing_subspaces/_index|mori_reducing_subspaces]])
shows are reducing subspaces of Mori's concrete representation, read
here as that representation's reducing-subspace lattice -- from the
blind side to the archimedean side? Lemma
4.2.2 is transcribed at
[[../library/mori_2025_collatz_operators/lemma_4_2_2|the card's Lemma 4.2.2 page]]:
the print gives each orbit-class span as a reducing subspace but does
not print that every reducing subspace is a sum of class spans, and the
lemma is stated for the Collatz map, the 3n − 1 transfer resting on the
paper's general Lemma 5.1.7. A proved transport would supply the first
representation-relative invariant candidate that the
[[research/wall/foundations/no_affine_linearization_l66/doors/nonabelian_home/_index|nonabelian-home
door]]'s wake condition demands: a rigidity mechanism whose
conclusion is pointwise on the integer basis or a countable trace.

**Why the pair, not the algebra, is the object.** The sign first
exists in the pair (concrete representation, positivity projection
P_+). In the (2,3) Cuntz-Li ring algebra on l^2(Z) the Collatz
contraction is the explicit element
V_+- = s_2^*(P_even + u^{+-1} s_3 P_odd); the flip
W: delta_n -> delta_{-n} normalizes the algebra and carries V_+ to
V_-, while P_+ (the indicator of Z_{>0}) lies in the l^infinity
diagonal and NOT in the C*-diagonal -- it is not continuous on the
profinite completion. Morita equivalence canonically matches
representation categories, but the orbit partition is defined via a
concrete representation plus a projection outside the C*-diagonal;
proving the bimodule sees that non-canonical datum is the entire
content.

The same concrete object -- V_+-, the flip W, and P_+ outside the
C*-diagonal -- is the mechanism paragraph of the sibling
[[research/wall/foundations/no_affine_linearization_l66/leads/covariance_flip_no_go/_index|covariance-flip
lead]], which reads it in the opposite direction: there it shows the
functorial layer cannot see the sign at all. Stated against that
card, the question here is whether the a-adic bimodule can transport
the pair (representation, P_+) that no functorial invariant
distinguishes -- so a positive answer must come from the bimodule's
concrete action on the diagonal, never from a functorial property it
enjoys.

**The external-index reading is closed at this interface, and the closure
has a capacity form.** Everything in this section is author-recorded
(tier 0). A fresh-context refutation attempt returned
`refutation-failed` on the first three capacity statements below and on the
fifth conditional statement, and `refuted-as-stated` on the
component-defect and run-count statements; the latter two are repaired on
this face. This is a candidate-verdict record, not a tier move. Beyond the
retained `collision_components.py` run counts (below), no finite corroboration
is claimed: the former window-6144, sixty-word, and period-8 sentences had
no committed rerun artifact and are withdrawn rather than cited.

Call a substitution operator S: delta_n -> delta_{f(n)} CUT-PRESERVING when
1_{f(n) > 0} = 1_{n > 0} for every integer n. Both twin operators V_+- are
cut-preserving (T_c fixes 0 and preserves the sign of every nonzero
integer), as are s_2, s_3, and n -> 3n - 1; every diagonal operator commutes
with P_+ outright. Comparing P_+ S delta_n with S P_+ delta_n
coordinatewise, P_+ commutes with every cut-preserving substitution, hence
with the whole *-algebra generated by the profinite C*-diagonal, the
component projections, and the transported functional-graph operators — and
with its weak closure. The positive component projections in the stated
generator inventory have strong sum P_+, so P_+ also belongs to that weak
closure and is CENTRAL there (candidate proof). Three consequences: every
odd-cocycle expression
Tr(a_0 [P_+, a_1] ...) vanishes identically on that algebra; every
invertible in it has Toeplitz index zero; and a Fredholm-pair index of P_+
against a projection there, when defined at all, is a bare difference of two
diagonal counts with no relative-position content. The sentence the
preceding paragraph ends on — a positive answer must come from the
bimodule's concrete action on the diagonal — is therefore closed, not merely
unproved: the diagonal is exactly where the P_+ defect is zero.

**The pinch was a conflation, and naming it is the fence.** Two properties
of P_+ must be kept apart. EXTERNALITY: P_+ is not in C(Z_2 x Z_3) — true,
and it is what discontinuity on the profinite spectrum gives.
NON-COMMUTATION: [P_+, a] != 0 for some a in the algebra — what an index
pairing actually consumes. The profinite diagonal is diagonal, so
externality never yields non-commutation: every diagonal projection,
continuous or not, commutes with it. Any instrument whose sign resource is
"P_+ is external to the C*-diagonal" is pre-killed unless it also exhibits a
generator with nonzero net flux across the positivity cut (below).

**The archimedean footprint of the +1 is one matrix entry, and the map
deletes it.** The unrestricted affine branch n -> 3n + 1 fails
cut-preservation at exactly one integer, n = 0 (image 1); the unrestricted
twin branch n -> 3n - 1 fails nowhere. Since 0 is even, the parity
restriction P_odd inside V_+ = s_2^*(P_even + u s_3 P_odd) deletes precisely
that one violation. The entire order-theoretic trace of the +1 in this
representation is the single matrix entry E_{1,0}, and the map's own parity
restriction excises it.

**The capacity of the minimal escape is one integer** (candidate proof on
cited classical inputs). An instrument sees P_+ only through a cut-crossing
generator, and the minimal named enlargement of the profinite diagonal is by
the bare translation. Let A = C^*(C(Z_2 x Z_3), u) in this representation.
The +1 action of Z on Z_2 x Z_3 is minimal (Z is dense) and free (the group
is torsion-free), so the crossed product is simple and this nonzero
representation is faithful: A is C(Z_2 x Z_3) crossed by Z — the
Bunce-Deddens algebra of type 6^infinity. Pimsner-Voiculescu with K_1 = 0
for AF algebras gives K_1(A) = ker(1 - alpha_*) on the locally constant
integer functions; an invariant continuous function on a minimal system is
constant, so K_1(A) = Z, generated by [u] (dually K_0(A) = Z[1/6], the
level cokernels being Z via the sum map with connecting map x6). F = 2P_+ - 1
is an odd Fredholm module over A: diagonal commutators vanish and [P_+, u]
is the rank-one matrix unit E_{1,0}. The pairing sends [u] to -1, because
P_+ u P_+ compresses to the unilateral shift on l^2(Z_{>0}). So the pairing
<[P_+], .> : K_1(A) -> Z is an isomorphism, and every value it can return is
the NEGATIVE of the K_1-coefficient in the declared orientation
x = k[u], because the value on [u] is -1 — never a computed component datum.

**The bound is universal: the P_+ datum is one linear functional** (candidate
proof). For ANY C*-algebra B of operators on l^2(Z) whose commutators with
P_+ are compact — the recorded interface enlarged by u qualifies: every
generator's P_+-commutator is zero or rank one — the compression
phi(b) = P_+ b P_+, taken modulo compacts, is a *-homomorphism into the
Calkin algebra of the positive ray; K_1 of that Calkin algebra is Z via the
Fredholm index; and the index pairing of F with K_1(B) is the composite of
phi_* with that index. So the P_+ datum is ONE group homomorphism
K_1(B) -> Z — one integer per class, never a component-resolved family — and
every class with a representative in the commuting algebra above lies in its
kernel. Concretely the homomorphism is the NET FLUX across the cut: for a
bounded-displacement bijection w of Z,
index(P_+ w P_+) = #{n > 0 : w(n) <= 0} - #{m > 0 : w^{-1}(m) <= 0}. Hence
every involution pairs to zero (index(w) = -index(w^{-1}) = -index(w)): the
resource is not crossing the cut but carrying nonzero net flux across it.
Finite transpositions and equal-moduli class transpositions cross the cut
and still pair to zero; u^k pairs to exactly -k. The calibration's demanded
degeneration on the G_5 control is therefore a theorem, not an observation —
G_5's generators are class transpositions, hence involutions — and the same
forcing applies to every rcwa involution.

**Four standard receptions fail concretely** (candidate proofs; the named
instantiations, each dead by its own mechanism as well as by centrality).
An ASS relative index of P_+ against a projection Q in the profinite
C*-diagonal is undefined: such a Q is periodic on the integer basis, so the
Fredholm-pair kernel or cokernel is infinite, and P_+ - Q has infinitely
many diagonal entries of modulus one, so no Schatten-ideal regularization
exists either. A nonzero component projection Q_C is NEVER in the profinite
diagonal (a nonempty periodic subset of Z is unbounded in both directions,
while every nonzero component lies inside one open ray). Its global defect
requires a case split. If C lies in the negative ray, then C is infinite and
Q_C has infinite mismatch with P_+. If C lies in the positive ray, then

    P_+ - Q_C = Q_{Z_{>0} minus C}.

The complement is empty or infinite: if it were finite and contained n, a
sufficiently large doubling 2^j n would lie in C, and the halving edges
would force n into C, a contradiction. The empty case for the {1,2}
component of T_{+1} is exactly the positive-connectedness formulation of
Collatz and is explicitly UNEXCLUDED. Thus an infinite global defect is
proved only for a negative component or for a positive component with
nonempty complement. Compressed to its own component the pair is (I, I)
with zero relative class; finite truncations that appear to separate the
three 3n - 1 atoms are raw component size, which is excluded data. The
concrete functional-graph operator is not Breuer-Fredholm: every
y = -c mod 3 gives the sibling collision T_c(2y) = T_c((2y - c)/3) = y, so
every nonzero cyclic component carries an infinite orthogonal family of
collision kernel vectors, and the von Neumann algebra generated by the
profinite diagonal and u is all of B(l^2(Z)) (congruence projections shrink
strongly to matrix units), whose only faithful normal semifinite traces are
multiples of the counting trace. The canonical P_+-cocycle has zero defect
on V_+- because [P_+, V_c] = 0 at both signs; the noninjective V_c is no
K_1-unitary, the natural Fredholm replacement is blocked by the collision
kernel, the ambient translation contributes only the global Toeplitz bit,
and genuine Dixmier traces vanish on the finite-rank commutators. And the
imprimitivity bimodule does not carry P_+ by the formal rule
x tensor xi -> x tensor P_+ xi: descending to the balanced tensor product
forces [P_+, pi(a)] = 0 for every represented a (fullness plus
nondegeneracy), contrary to the rank-one [P_+, u]; abstract KK transport of
the class neither realizes a concrete positivity representative nor
transports the orbit partition nor manufactures pre-realization component
classes.

**The algebra-level specialization is available — the obstruction is
genuinely pair-level.** For the bi-infinite alternating a-adic sequence
2,3,2,3,..., one has N = Z[1/6], Delta = Z_2 x Z_3, prime set {2,3}, and
S = H = <2,3>, so KOQ Theorem 4.1 applies (hypotheses checked against the
source: P nonempty, H a nontrivial subgroup of S; here a* = a, so both sides
carry the same Z[1/6] semidirect <2,3>), and the paragraph following their
Example 2.10 places the case in the prime-set/stabilized Cuntz-Li family.
The remaining gap is not applicability of the algebraic duality; it is the
concrete corner/pair reception — exactly the transport-of-the-pair question
this entry records.

**What survives, and the interface condition is now named.** Over A
the demand for "a pinned external pairing not reducible to the global
translation bit" is unsatisfiable; over any compact-commutator B the
pairing contributes exactly one integer per class. All component
resolution must therefore be produced by the class-construction map
w -> x_w, none by the pairing — for the P_+-index reading, the
external computation cannot be the sign-consuming step.

The condition on interface-fed class constructions is the pair-form
theorem
[[theory/wall/foundations/L586_recorded_transport_pair_form/_index|L586]] (tier
1). On cycle-bearing components the recorded interface carries precisely
the primitive component-word partition and the single global bit c;
moreover (E, k, rho_w) reconstructs the full parity word. Conditional
on L586, every **component-local** interface-fed class construction, and
hence every value obtained by applying the one fixed index homomorphism to
it, is a function of (E, k, rho_w, c). If a class at w is permitted
to inspect the entire disconnected interface, the exact factorization is
instead through (w, I_c, c), where I_c is L586's FULL realized
tail-class inventory, including aperiodic classes; it is still
component-partition-determined. A finite inventory of primitive cycle words
would not suffice for this global sentence. The index contributes no new component
coordinate and cannot be the sign-consuming step. This names the formerly
unnamed interface condition with its locality quantifier made explicit; it
does not cover a class genuinely computed outside, and not determined by,
the recorded interface. Such a non-factoring construction remains the live
wake shape, with the five-clause condition below unchanged. If L586 is
refuted, the five-clause condition below becomes the live wake condition
again and the K_1 computation named after it is the first gate.

**The bare-translation escape is not Fredholm under the exact same-ray
hypothesis** (candidate proof). Let C be an infinite component in one open
ray and suppose another infinite component D lies in that SAME ray. Then C
has infinitely many maximal consecutive runs. Indeed, if it had finitely
many, one run would be infinite and would contain a final segment in the
positive ray (or an initial segment in the negative ray); the doubling chain
in D is unbounded in that direction and gives a contradiction. Hence both
defect counts #{n in C : n - 1 not in C} and
#{n in C : n + 1 not in C} diverge.

The old sign-blind hypothesis "another nonzero cycle component exists" is
not sufficient: for T_{+1}, the positive {1,2} component and the distinct
negative fixed cycle {-1} satisfy it but provide no second positive
component. The case C = Z_{>0} would have one run and is exactly the
unexcluded positive-connectedness formulation of Collatz. On the 3n - 1
side the three recorded positive atoms do satisfy the corrected same-ray
hypothesis.

Finite corroboration only: `evidence/collision_components.py` finds run counts
160/1430/13166, 143/1350/13027, and 151/1456/14004 for the three positive
3n - 1 components through 10^3, 10^4, and 10^5, while the checked positive
T_{+1} prefix has one run through 10^5. These finite values prove no
asymptotic statement; they are retained as boundary and mutation controls.

For a finite set, starts and ends balance after the SET itself is
truncated. That does not automatically equal truncating the two defect sums
defined against the full C: a run crossing the window boundary can leave an
imbalance. No regularized infinite index is inferred from either convention.
The corrected result is therefore a same-ray obstruction, not a
sign-uniform theorem. The structure that would carry the information is the
structure that destroys the index.

**A residual computation, no longer decisive.** For
B = C^*(C(Z_2 x Z_3), u, V_{+1}, V_{-1}, {Q_C}), computing K_1(B) would say
which integers the one functional attains — worth knowing, no longer
deciding whether the shape survives. Existing technology suffices (Cuntz-Li
ring-algebra K-theory, Pimsner-Voiculescu, the Cuntz-Pimsner/Exel-Pardo
machinery shelved on the sibling
[[research/wall/foundations/no_affine_linearization_l66/leads/exel_pardo_selfsimilar_home/_index|self-similar
home]]). K_1(B) is not computed here and nothing is asserted about it.

The amenability side of this fence is already recorded: the
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/odometer_full_group_boundary/_index|odometer
full-group boundary]] lead reaches the same message by Juschenko-Monod
([[../library/juschenko_monod_2013_cantor_systems_amenable/theorem_a|Theorem A]],
carded with its statement checked against the print and proof not
verified; the odometer embedding is that lead's own argument) — a
translation-only reading stays mean-blind; a sign-seeing instrument must
consume expansion data. The capacity statement above is the
operator-K-theoretic half of that message, and it supplies the quantity the
amenability side does not: the translation-only capacity is exactly one
integer.

**Instrument record — the five-clause external class, recorded so it is not
proposed again.**

- **Would-deliver:** a component-resolved, externally computed integer
  received through a-adic duality, constraining which primitive cycle words
  occur.
- **Reduction:** weaker-but-informative until the final implication is
  proved; pair transport alone implies no Collatz fragment. The bridge
  obligation is a non-tautological theorem from the pinned pairing to L526.
- **First increment:** not an index computation. Exhibit a
  class-construction map w -> x_w that provably does not factor through the
  component-word multiset plus sign(c) — the pairing side is settled (one
  functional), so the increment lives entirely in the construction. The
  secondary increment is K_1(B) (which values are attainable).
- **Kill tests:** a profinite-diagonal Fredholm pair (inadmissible); an
  infinite-trace kernel; a zero P_+-commutator; a global translation
  character; balanced net flux (every involution pairs to zero); any class
  requiring the realized census; any value that factors through the
  component-word multiset.
- **Sign story:** the pairing itself cannot consume the sign — it is one
  fixed homomorphism to Z. Consumption, if any, happens at
  class-construction time, and whether the interface data suffice for that
  is the D1-D3 obstruction question, conditional as recorded there.

**The import shelf,** with each entry's standing attached -- pointers to
check, never facts, until re-derived or re-verified:

- Bratteli-Jorgensen permutative-representation theory
  (recalled from memory, unverified): the canonical branching system is
  computed to live on the tail-saturation of Z in Z_2, exactly
  Z[1/3] intersect Z_2 -- an elementary computation to re-derive
  from scratch, never to assume as recorded here.
- Kennedy's wandering-vector dichotomy for free semigroup algebras
  (recalled from memory, unverified).
- Laca-Raeburn KMS structure on the Toeplitz algebra of
  N semidirect N^x (the paper stands; whether its hypotheses apply
  here is unaudited).

**Instrument import, not a reformulation.** Constructing or citing
the bimodule alone implies nothing about Collatz; the bridge
obligation is the transport theorem itself, and the door's wake
condition states what it must deliver.

**Upgrade condition.** Meet all five clauses: (1) a defined transport of the
external P_+ Fredholm/KK datum, not merely the algebra; (2) component/word
classes constructed without the realized census; (3) a pinned pairing value
beyond the global translation bit and beyond affine word data — noting that
over A = C^*(C(Z_2 x Z_3), u) this clause is unsatisfiable and over any
compact-commutator algebra the pairing is a single homomorphism to Z, so the
clause can only be met at class construction, never by the pairing; (4)
three-class 3n - 1 separation, G_5 degeneration, and a CONSUMING verdict on
the L333-style flip battery at the instrument's declared sign-site; (5) a
non-tautological implication to the positive cycle kill. Algebra-level
transport is killed by the flip; the canonical P_+ pairing is killed by
centrality; component projections supplied after realization are killed as
census re-encodings; balanced-flux unitaries (all involutions, including
every rcwa class transposition) are killed by the net-flux formula.
