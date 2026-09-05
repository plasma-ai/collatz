---
name: theory/spine_potential/L62_t_gauge_capstone/_proof
desc: |
  Proof of L62 (t-gauge capstone): periodic (v, t)-words and their
  shadow cylinders (both directions of the cylinder fact), Lemma A
  (an expanding word planted inside every residue class), the case
  dichotomy with an explicit realization chain for the (O2)
  violation, Lemma B' (single-orbit form for arbitrary moduli, with
  the CRT planting note), and the gaps closed by name.
tags: []
sources: []
created: 2026-07-23T13:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/spine_potential/L62_t_gauge_capstone/_proof

[[theory/spine_potential/L62_t_gauge_capstone/_index|..]]

***

Conventions: maps as in
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]]; (v, t)-symbols,
landing classes, and transition constraints as in
[[theory/spine_potential/L37_vt_transition_structure/_index|L37]]; schema-v2
certificates -- potential (P), partition (K), stopping rule (S), obligations
(O1) firing, (O2) one uniform margin q < 1 above per-class inclusive thresholds,
(O3) base cases with N* = sup N_c finite -- as in
[[theory/spine_potential/L38_schema_v2_reduction/_index|L38]]. Everything is stated and
proved for the Syracuse map Syr; the charter bridge is L38's own.

## Periodic words and their shadows

A **periodic (v, t)-word** is a pair (t_0, blocks) with blocks = ((v_1, t_1),
..., (v_p, t_p)), t_p = t_0, read: from an odd point with t-symbol t_{i-1}, one
Syracuse block of valuation v_i lands on t-symbol t_i. The word is
**admissible** when every step obeys L37's transition constraints: t_{i-1} >= 2
forces (v_i, t_i) = (1, t_{i-1} - 1) (spine), and t_{i-1} = 1 forces v_i >= 2
(branch -- L37's biconditional t(n) = 1 iff v(n) >= 2). Over one period the
value map is the affine x -> (3^p x + rho)/2^sigma with sigma = v_1 + ... + v_p
and rho > 0 by composition (the affine window forms of
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]], in cyclic form). The
word is **expanding** iff 3^p > 2^sigma.

**Cylinder fact (both directions).** For odd integers m, y:

- (forward; the shadow-forcing congruence of
  [[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]], verbatim for
  rational periodic points) if m = y (mod 2^{sigma L + t_max + 1}) and y
  realizes L periods of the word, then m realizes the same L periods, all
  t-reads included;
- (converse) if m and y share their first j blocks -- equal
  valuations AND equal landing t-symbols -- then
  m = y (mod 2^{V_j + t_j + 1}), where V_j = v_1 + ... + v_j.

*Proof of the converse,* by induction on j. For j = 1: the odd
points with valuation v_1 and landing symbol t_1 form ONE residue
class mod 2^{v_1 + t_1 + 1} (L37's landing classes), containing both
m and y. Step j-1 -> j: the last shared block gives
Syr^{j-1}(m) = Syr^{j-1}(y) (mod 2^{v_j + t_j + 1}); the first j-1
shared blocks make Syr^{j-1} the SAME affine map
x -> (3^{j-1} x + rho_{j-1})/2^{V_{j-1}} on both points, so
3^{j-1} (m - y)/2^{V_{j-1}} = 0 (mod 2^{v_j + t_j + 1}), and since 3
is invertible modulo every power of 2,
m = y (mod 2^{V_{j-1} + v_j + t_j + 1}). QED.

(Domain remark. t is undefined at the fixed point -1 -- it would read
v2(0); L37 records the exception. This costs the converse nothing:
the blocks alone determine the affine map, and 3^j x + rho_j = -2^{V_j}
has one root, so two points sharing their valuations cannot both land
on -1 unless they are equal -- the induction never reads t at -1.)

Consequently, for an admissible word realized by some point, the set
of odd integers realizing its first j blocks is exactly one residue
class mod 2^{V_j + t_j + 1} (the **cylinder**). Every admissible
extension is realized (L37: all landing classes are nonempty and
tile), so the cylinders of an admissible word are nonempty at every
length. The depth-D **shadow class** of the word
(D >= sigma L + t_max + 1) is the cylinder pinning L periods; its
positive members are unbounded (a full residue class), and along
them, by the affine form with rho > 0, for every whole number of
periods j <= L:

  Syr^{pj}(n)/n > (3^p/2^sigma)^j,  t(Syr^{pj}(n)) = t(n),

so for every alpha > 0 and every gauge g the potential ratio over j
periods is the value ratio to the alpha power -- the gauge cancels
exactly at period marks.

(The 2-adic limit of the nested cylinders is the word's unique
periodic point x_W = rho/(2^sigma - 3^p), a rational with odd
denominator, NEGATIVE exactly when the word is expanding; the
evidence computes shadow representatives from x_W and verifies the
symbols by direct integer iteration, which is the fact actually
used.)

## Lemma A (in-class expanding words)

**Lemma A.** Let (r, d) be any residue class of odd integers (r odd,
d >= 1). There is an admissible expanding periodic word W(r, d)
whose one-period cylinder is contained in {n = r (mod 2^d)}, with
period ratio 3^p/2^sigma >= 2.

**Construction and proof.** Let y be the least positive odd
y = r (mod 2^d).

1. *Prefix.* Follow y's actual Syracuse itinerary, recording blocks
   (v_i, t_i), until V_s = v_1 + ... + v_s >= d. (The orbit may
   enter the trivial cycle; blocks keep consuming depth, so
   V_s >= d is reached, in at most d blocks.) These blocks are
   admissible (real orbits obey L37's constraints). By the cylinder
   converse, any n sharing them satisfies
   n = y (mod 2^{V_s + t_s + 1}), which refines n = r (mod 2^d)
   since V_s >= d.
2. *Spine to the branch point.* If t_s >= 2, append the forced
   blocks (1, t_s - 1), (1, t_s - 2), ..., (1, 1) -- admissible by
   construction, ending at t = 1.
3. *Recharge padding.* From t = 1 the branch constraint forces
   v >= 2: flat expansion is impossible, and expansion is bought by
   spine runs. Append m copies of the loop (2, 2), (1, 1) -- the
   itinerary pattern of the (-5, -7) recharge cycle, per-loop value
   ratio (3/4)(3/2) = 9/8 > 1 -- with m minimal so that the CLOSED
   word's ratio (including step 4's block) is >= 2. Each loop
   multiplies the ratio by 9/8 > 1, so m is finite (m = O(d): the
   prefix deficit is at most 2^{-V_s}).
4. *Close.* Append the single block (2, t_0), t_0 = t(y), returning
   to the start symbol. Admissible: it leaves t = 1 with
   v = 2 >= 2; and the wrap is admissible because the word's first
   block is y's real first block (if t_0 >= 2 it is the forced
   (1, t_0 - 1); if t_0 = 1 it has v >= 2 -- both because y's real
   orbit obeys L37).

The word is admissible and expanding with ratio >= 2 by
construction; its cylinders are nonempty (admissibility) and its
one-period cylinder refines (r, d) (step 1). QED.

## The dichotomy theorem

Fix a schema-v2 certificate datum for (P): partition (K), rule S
(case II: rules S_c), margin q < 1, thresholds with
N* = sup N_c < infinity ((O3)).

Fix any residue class C = (r, d) of the partition (for parametric
families: any single member class -- one fixed parameter value; the
family's uniform obligations restrict to it). Let W = W(r, d) from
Lemma A, with period p, valuation sum sigma, ratio
R = 3^p/2^sigma >= 2, phase symbols tarr[0..p-1] (tarr[0] = t_0) and
phase valuations varr[0..p-1].

**Phases and the rule's phase function.** For a symbol-reading rule S', let
F_{S'}(phi) in {1, 2, ...} u {infinity} be the first position at which S' fires
on the word's infinite periodic symbol stream started at phase phi. S' reads
symbols only ((S) of L38), so F is well defined. For case II the rule seen at a
phase must be pinned: deep shadow members' phase-phi iterates all lie in the
residue class of the word's phase-phi point at depth D - (consumed bits), so
once that exceeds the partition's maximal modulus (finitely many residue
classes), the phase-phi iterates of all deep-enough members lie in ONE fixed
partition class C_phi (the pigeonhole of
[[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]]; for 2-power moduli --
arbitrary moduli go through Lemma B' below); set F(phi) = F_{S_{C_phi}}(phi). In
case I, F(phi) = F_S(phi) with no constancy needed.

**Case i: some phase phi* reachable from phase 0 under iterated firing has
F(phi*) = infinity.** (Phase 0 itself is in C by Lemma A; phase iteration is phi
-> phi + F(phi) mod p while finite.) Then the certificate's firing obligation
dies exactly as in [[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]],
applied to W's shadows in class C_{phi*}:

- (a) *Bounded (O1) false at every bound.* For every B, take a
  shadow member deep enough that its phase-phi* iterate m still has
  B blocks of forced word-symbols ahead: S (resp. S_{C_{phi*}})
  does not fire from m within B blocks, while over each period the
  potential grows by R^alpha >= 2^alpha (the gauge cancels at
  period marks). Such m are realized above every threshold (shadow
  classes are full residue classes; intermediate dips are bounded
  by the explicit constant c_W below).
- (b) *Unbounded (O1) undischargeable from the certificate's data types.* Never
  "(O1) is false": for particular rules finite firing can even follow from the
  conjecture (L39's give-back example); for others S may simply never fire and
  (O1) is false outright -- the certificate cannot distinguish which without new
  arithmetic. Congruence data cannot certify firing: non-firing prefixes are
  realized at EVERY depth inside one fixed class (shadow forcing).
  Prefix-density data cannot either (conditionally on L31, the conditionality
  inherited from [[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]]'s
  density prong and carried here explicitly): W is expanding, and expanding
  words are exactly the words with charter ones-density p/(p + sigma) >
  log2/log6 (integer-exact: 3^p > 2^sigma iff 6^p > 2^{p + sigma});
  admissibility (v_i >= 1) gives density <= 1/2 -- so W-shadow prefixes sit
  INSIDE the divergence-compatible density window [log2/log6, 1/2] at every
  length, exactly the window against which density input is silent.

**Case ii: every reachable phase fires finitely.** Iterating
phi_{k+1} = phi_k + F(phi_k) (mod p) from phi_0 = 0 on the finite
set Z/p, the boundary phases enter a cycle: a transient of finitely
many windows, then a recurring phase cycle
phi*_1 -> phi*_2 -> ... -> phi*_m -> phi*_1 with window lengths
L_j = F(phi*_j). The cycle's total length L_1 + ... + L_m returns to
the same phase, hence equals P' p for a whole number P' >= 1 of word
periods.

Consider the m fixed **window patterns**: pattern j starts at phase
phi*_j, runs L_j blocks, with exact affine data
(3^{L_j}, rho_j, 2^{s_j}) (s_j = the sum of its valuations) read off
the word. For an integer m_j realizing pattern j,
Phi(end)/Phi(m_j) > (3^{L_j}/2^{s_j})^alpha *
g(tarr[phi*_{j+1}])/g(tarr[phi*_j]). Around the closed cycle the
g-factors telescope to 1 and the value factors multiply to
R^{alpha P'} >= 2^{alpha P'} > 1. Therefore **at least one pattern
j\* has realized potential ratio > 1** (which one depends on g and
alpha; existence does not).

*Realization above every threshold.* Take shadow members n of depth
D covering (transient + P' + 1) periods; let m be n's iterate at the
first occurrence of phase phi*_{j*} past the transient. Then: (1) m
is an odd integer whose next L_{j*} blocks follow pattern j*
(shadow forcing, with depth to spare); (2) m lies in a fixed
partition class (case I: whichever class contains it -- (O2)
quantifies over every class member as a window start; case II: the
constant class C_{phi*_{j*}}, whose rule's first fire from m is
exactly L_{j*} -- so the window IS an S-stopped window from its
class); (3) m exceeds every threshold: with
c_W := min over j <= (transient + P' + 1) p of 3^j/2^{B_j} > 0
(B_j = bits consumed in j blocks -- an explicit rational constant of
the finite pattern), every iterate of n in range exceeds n c_W, and
shadow members n are unbounded, so choose n > N*/c_W. Then (O2) for
m's class demands Phi(end) <= q Phi(m) with q < 1, while the
realized ratio exceeds 1: **the obligation is violated by the
explicit witness m.** The certificate is invalid. QED (both cases).

## Lemma B' (single-orbit form, arbitrary moduli)

The phase-cycle argument needs per-phase class constancy, which the
pigeonhole delivers ONLY for 2-power moduli: 2-adic congruence never
determines an odd-modulus residue -- depth-D shadows of any word
realize ALL residues mod 3 at every D, by CRT. The single-orbit form
removes that need and proves (I.a)/(II) for finite residue
partitions of ARBITRARY moduli.

**CRT note (planting inside any-moduli classes).** For a partition
class C of modulus M = 2^a M' (M' odd), apply Lemma A to the 2-power
part (r mod 2^a) and pick shadow members inside C by CRT -- shadow
classes are 2-power classes, and every 2-power class meets every
mod-M' class; depth-D shadow members exist inside C for every D.
(For a = 0 use W(1, 1) -- any expanding word -- and CRT alone.)

**Lemma B'.** Let the partition (K) consist of finitely many residue
classes (any moduli), with a symbol-reading rule S_c per class (a
global S is the constant assignment). Let W be an expanding
admissible word (ratio R >= 2) with deep shadow members inside some
class C (CRT note). Then for every certificate datum (q < 1,
thresholds with N* < infinity) one of:

- (i') there are window starts, lying in ONE fixed class of (K),
  from which the class's rule does not fire within B blocks, for
  every B -- with the potential growing along the non-fired stretch
  (prong (a) for that class; prong (b) verbatim);
- (ii') some class's rule generates an S-stopped window with
  realized Phi-ratio > 1 from a start above every threshold ((O2)
  violated).

**Proof.** Take shadow members n of depth D (inside C), D -> inf.
Run the certificate's own windowing along n's orbit: the current
point m_0 = n is an integer in a definite class c(m_0); its rule
either never fires within the remaining pinned depth, or fires,
producing m_1 = Syr^{L_1}(m_0), again an integer in a definite
class; iterate while depth remains. Case analysis on the D -> inf
behavior:

- If for arbitrarily deep members some reached window start fails to
  fire within the remaining depth: those starts are non-firing
  within B(D) -> inf blocks; they are integers in classes of (K),
  and (K) is FINITE, so one fixed class hosts non-firing starts with
  unbounded non-firing lengths: (i'). (Growth along the stretch: the
  stretch follows W's symbols, so the value grows by more than R per
  period with the gauge bounded on the word's finite t-alphabet.)
- Otherwise, for all deep members the windows tile arbitrarily long
  prefixes of the shadow: J(D) -> inf complete windows. The product
  of the J realized Phi-ratios telescopes to
  (value ratio)^alpha * g(t at last boundary)/g(t at n). Let T be
  the tiled block count (T >= J, so J -> inf forces T -> inf). The
  tiled stretch decomposes into floor(T/p) whole word periods, each
  contributing value factor exactly R, plus one partial period whose
  dip is bounded below by the word's one-period dip constant c_W, so
  the value ratio exceeds R^{floor(T/p)} c_W -> inf. (The dip factor
  is NOT optional: admissible expanding words with c_W < 1/R exist,
  and for them short tilings realize value ratios below
  R^{floor(T/p)} alone -- the evidence carries an explicit witness
  word with p = 20, sigma = 29, c_W = 3/2^10. The product still
  diverges, which is all the argument needs.) The g-ratio is bounded
  below by min g / max g OVER THE WORD'S FINITE t-ALPHABET -- a
  constant of W. So for D large the product exceeds 1, hence some
  single window has realized Phi-ratio > 1. Its start m_j is an
  integer in its own definite class, the window IS the
  S_{c(m_j)}-stopped window from m_j, and m_j clears every threshold
  for n chosen > N*/c_W (c_W as in the main proof): (ii'). QED.

The phase-cycle form remains the EFFECTIVE version (it names the
violating pattern and its exact ratio); Lemma B' trades
effectiveness for scope.

## The gaps, closed by name

- (a) **Transient effects.** The transient is finite (each F of a
  reached phase is finite in case ii) and needs NO explicit bound:
  the violating pattern recurs in the phase cycle, and depth D is
  chosen after the transient length is known -- a per-(S, W)
  constant. No uniformity in (S, W) is required anywhere; S need not
  even be computable (F is a function, not an algorithm; the
  dichotomy is a mathematical disjunction, not a decision
  procedure).
- (b) **The violating window is a window of the certificate.** Its
  start m lies in a partition class ((K) covers the odd integers;
  case II adds per-phase class constancy via the pigeonhole), the
  window is exactly the S-stopped window from m (its symbol prefix
  matches the word stream), and m clears every threshold via the
  explicit constant c_W and (O3)'s finite N*.
- (c) **alpha != 1.** All ratio comparisons are raised to the alpha
  power; > 1 and >= 2 are preserved for every rational alpha > 0.
  Exact arithmetic: cross-multiplication of integer powers, no
  logarithms load-bearing.
- (d) **Depth smuggled through the partition.** Refining the
  partition never escapes: Lemma A runs INSIDE every residue class
  (r, d) at every depth d, so every class of every refinement hosts
  its own expanding word and its own dichotomy. Parametric families
  in case I are handled per member class; case II's
  residue-partition hypothesis is where per-phase rule constancy
  comes from.

## Remarks

1. **Residual gaps (stated, not killed).** (1) Class-adaptive rules over
   UNBOUNDED parametric families (per-member rules S_k): per-phase class
   constancy can fail, and Lemma B''s finite pigeonhole is unavailable. Families
   whose membership is symbol-determined within a bounded horizon ARE covered
   (shadow iterates freeze the symbols); the gap is families reading unboundedly
   much non-symbol structure. (2) HISTORY-READING global rules over parametric
   families carrying PER-MEMBER firing bounds B(k): the never-firing prong can
   scatter its witnesses across ever-deeper members -- a legitimate
   symbol-reading rule exists that fires from phase 0 yet is dead only at a
   nonzero reachable phase (realized in the evidence), which is exactly the
   scattered shape. Whether per-member (O1) data is admissible certificate data
   is [[theory/spine_potential/L38_schema_v2_reduction/_index|L38]]'s (O1)
   family-uniformity convention: (O2) carries an explicit family-uniformity
   clause, (O1) does not, and L38 (its _proof.md Remark 4) settles the reading
   as per-member finiteness with ONE uniform-in-parameter discharge and NO
   demand for a uniform bound on firing lengths. Under that settled reading,
   per-member bounds B(k) proved uniformly are admissible certificate data, so
   gap (2) is genuine, not definitional; the dichotomy itself does not need the
   convention, and the honest boundary of the mechanism lies exactly there.
2. **What the kill does not touch.** Potentials reading more than the t-symbol
   (positional/size data, mixed 2-adic/3-adic statistics) are outside (P);
   stopping rules reading the VALUE rather than symbols evade (S) of
   [[theory/spine_potential/L38_schema_v2_reduction/_index|L38]] by definition. Both
   are design questions beyond schema v2, not instances of this theorem.
   Sign-blindness is the structural reason: every ingredient of the dichotomy
   runs verbatim on the 3n-1 side with its positive cycles as the shadow germs,
   so no symbol-stream argument of this shape can distinguish the two maps.
3. **Relation to the route ledger.** Case i is
   [[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]]'s two-pronged kill,
   generalized from the two recharge-cycle words to Lemma A words in every
   class; the density prong stays conditional on L31 exactly as it is there, and
   the route-2 question (a new pointwise exit bound discharging (O1)) is
   untouched by L62 and remains open on L39's page. L62 closes L39's route 1
   (class-adaptive escape) for finite residue partitions of any moduli, and
   closes the route-1' family escape (the distance-to-shadow family) for
   memoryless rules: each family member class hosts its own expanding word by
   Lemma A, and the give-back rule is memoryless, so the case-i kill runs inside
   the escape family's member class (realized in the evidence on member_6 of x =
   -5, class 59 mod 128).
4. **Remark (the branch constraint is load-bearing).** A padding
   gadget built from flat (1, 1) self-loops from t = 1 VIOLATES the
   branch biconditional (t = 1 forces v >= 2); Lemma A's gadget is
   therefore the (2, 2), (1, 1) recharge loop. The constraint is
   exactly why expansion must be bought through spine runs and why
   9/8 is the natural per-loop margin quantum. The evidence keeps a
   mutation leg in this shape (a branch-blind admissibility checker
   accepts the flat gadget; the true checker rejects it).

## Audit self-check

Every load-bearing step is a congruence, an affine form with rho > 0, a finite
pigeonhole, or an exact integer inequality; the only quantifier over infinite
data is the case split on F, which is a disjunction, not a computation. Density
appears ONLY inside case i(b) as a negative (what density input cannot do),
conditional on L31 as in
[[theory/spine_potential/L39_negative_cycle_shadows/_index|L39]]. The (O1) phrasing
follows L39's two-pronged discipline exactly; "(O1) is false" is never asserted
for the unbounded form. Certificate-side family uniformity is where the residual
gaps live: Lemma A's and the dichotomy's own constants are per-instance (m =
O(d), period O(d), (S, W)-local), but (O2) is family-uniform by L38's definition
while (O1) is settled by convention -- the scope statements track that asymmetry
explicitly. No orbit statistics appear anywhere.
