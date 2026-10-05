---
name: theory/spine_potential/L143_negation_mirror_transfer/_proof
desc: |
  Proof of L143 (negation mirror transfer): the mirror facts
  (conjugacy, word correspondence with the cross-sign determinism
  lemma, the realized 3n-1 falsifier), the certificate and mirror
  substitution definitions, the written-out assembly of a valid
  certificate through the abstract schema at arbitrary odd step
  data, and the fixed-point argument with its two corollaries.
tags: []
sources: []
created: 2026-07-23T13:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/spine_potential/L143_negation_mirror_transfer/_proof

[[theory/spine_potential/L143_negation_mirror_transfer/_index|..]]

***

Throughout, step data (a, b) has a, b odd, and the shortcut (T-form)
map is T_{a,b}(x) = x/2 for even x, (a x + b)/2 for odd x, on Z or on
Z_{>=1} as stated; T = T_{3,1}, T' = T_{3,-1}. The parity word of x
(to depth k) is the sequence of parities of x, T_{a,b}(x), ...,
T_{a,b}^{k-1}(x). Machine witnesses for every fact below live in the
claim's evidence (legs cited in place); every fact is proved here in
full, and no claim rests on a swept range alone.

## The mirror

**Fact A (conjugacy).** With s(x) = -x, on all of Z and per parity
branch as an identity of affine forms:

s . T_{a,b} . s = T_{a,-b}.

*Proof.* Odd branch: -((a(-x) + b)/2) = (a x - b)/2, and a x - b is
a x + (-b); even branch: -((-x)/2) = x/2. Both sides preserve parity
of the argument since s does. (Evidence leg A: coefficient-exact and
swept to |x| <= 10^5 on (3, 1), (3, -1), (5, 1).) QED

The identity, and the reading of 3n-1 on Z_{>=1} as 3n+1 on the
negatives, are classical; everything below is about certificate
machinery, not orbits.

**Lemma (cross-sign cell determinism).** For every k, the depth-k
parity word of x under T_{a,b} is a function of x mod 2^k, over all
of Z (both signs of representative).

*Proof.* Induction on k. For k = 1 the word is x mod 2. Let
x = y mod 2^k. Their parities agree; on the even branch
T(x) - T(y) = (x - y)/2, on the odd branch T(x) - T(y) =
a (x - y)/2; in both cases T(x) = T(y) mod 2^{k-1} (halving one
factor of 2, then multiplying by the odd a at worst). By induction
the depth-(k-1) words of T(x) and T(y) agree, hence the depth-k
words of x and y do. (Evidence leg B checks representatives r,
r + 2^k, and r - 2^k for every cell.) QED

**Fact B (parity-word correspondence).** For all x != 0 and all i,
T_{a,-b}^i(x) = -T_{a,b}^i(-x); since parity(-y) = parity(y), the
T_{a,-b}-parity word of x equals the T_{a,b}-parity word of -x,
entry by entry. Consequently the word of the cell r mod 2^k under
(a, -b) equals the word of the cell (-r) mod 2^k under (a, b).

*Proof.* Iterate Fact A. The cell form follows from the pointwise
form via the determinism lemma: the cell (-r) mod 2^k contains the
negatives of the members of cell r, and the word is
residue-determined across signs. (Evidence leg B.) QED

**Fact C/E (the falsifier).** On Z_{>=1}, T' has the cycles {1},
{5, 7, 10}, and one of length 11 through 17; the T'-orbit of 5 is
exactly the cycle {5, 7, 10} and never reaches 1, and T'(1) = 1.
The negated members of each cycle form T-cycles on the negatives.

*Proof.* Finite exact computation (evidence legs C and E; leg G3
checks the contrast: the T-orbit of 5 does reach 1). The mirror
image statement is Fact A pointwise on the cycle members. QED

## Certificates and the mirror substitution

**Definition 1 (descent certificate over ING).** The ingredient
dialect ING and the certificate datum (well-ordered W, finite cell
partition, base set, per-cell window rules with firing and margin
sentences among the checks, per-cell decrease obligations) are as in
the claim statement on the
[[theory/spine_potential/L143_negation_mirror_transfer/_index|claim page]].
The CHECK SET of C is its finite set of universally quantified ING
sentences; C is VALID when every check is true. Validity uses nothing
about b beyond what the checks assert.

**Lemma (assembly).** For every odd step data (a, b) with a >= 3,
b >= -1: a valid descent certificate C for (a, b) on Z_{>=1} with
target 1 implies that every T_{a,b}-orbit on Z_{>=1} reaches 1.

*Proof.* Apply [[theory/spine_potential/L24_windowed_descent_schema/_index|L24]],
which is stated for an abstract map on an abstract set and reads
nothing of b. Take S = Z_{>=1}, F = T_{a,b}, t = 1. F maps Z_{>=1}
to itself: for even x, x/2 >= 1; for odd x >= 1,
(a x + b)/2 >= (3 x - 1)/2 >= 1 with equality at x = 1, and
a x + b is even (odd times odd plus odd). Take m(n) as follows: for
n in a cell with a fixed-length rule, the window length; for n in a
cell with a stopping rule, the firing time of the rule on n's parity
word -- finite because the firing sentence for n's cell is among C's
checks and true; for n in the explicit-orbit base set, its verified
number of steps to 1. Take Phi = the certificate's potential, valued
in the well-ordered W (well-ordered is stronger than the
well-foundedness L24 needs). Dichotomy: if 1 appears within n's
window, alternative (a) of L24 holds; otherwise the cell's decrease
obligation -- a true check quantified over the cell's members --
gives Phi(F^{m(n)}(n)) < Phi(n), alternative (b); amortized
obligations fold into m(n) by taking the netted multi-window as THE
window. A zero-length stop cannot occur where obligations are
strict, since Phi(n) < Phi(n) is false and would contradict
validity, so m(n) >= 1 throughout. L24's conclusion is the claim.
QED

The assembly is (a, b)-uniform: no step of it reads the sign of b.
That uniformity is the joint the whole transfer stands on, which is
why it is written out here rather than compressed into Definition 1.
The range hypothesis a >= 3, b >= -1 is load-bearing, not decorative:
T_{3,-3}(1) = 0 exits Z_{>=1}, and T_{3,-3}(3) = 3 is a fixed point
other than the target, so at general odd step data no assembly of
this shape exists and the claim statement asserts the assembly
conclusion on this range only. The theorem needs it at (3, 1) and
(3, -1), both inside the range. (Evidence in the mirror facts: leg C
and leg E exercise both maps; the out-of-range witnesses are one-line
exact computations.)

**Definition 2 (mirror substitution mu).** mu rewrites every sentence
of C simultaneously by: r -> (-r) mod m in every cylinder constant
(cells and in-window predicates); c -> -c in every valuation anchor
(v_2 and v_3); b -> -b in the step data. W, the order, margins,
window lengths, rule text (the word-reading automaton), magnitudes,
and all rational constants are unchanged. mu is an involution. Orbit
expressions re-expand under b -> -b as the (a, -b) iteration, so
mu(C) is a certificate datum for step data (a, -b); by Fact B its
word-reading rules read the same realized words on mirrored cells,
and negation is a bijection on residues mod m (evidence leg F), so
mu(C)'s cells partition Z_{>=1}. mu(C) is therefore a well-formed
descent-certificate datum for (a, -b) over ING.

**Definition 3 (sign-invariant).** C is sign-invariant when
mu(C) = C AS A CHECK SET: mu permutes C's sentences, each mu-image
coinciding with a sentence of C as a numerical statement. Two things
are deliberately separated here: the certificate CLASS being closed
under mu (which carries no weight -- every class defined by shape
is), and the individual check set being fixed by mu, which is where
the theorem lives.

**Example (b-blind certificates are sign-invariant).** Say C is
b-blind when its base is the bare target, its obligations are
assigned per cell as a function of the cell's parity word alone, and
every sentence reads only the word and word-derived counts, to a
fixed finite depth within its cell's modulus (refining the partition
until each cell's modulus covers its reading depth) -- never b,
never an orbit value, anchor, or cylinder constant outside the word.
For such C, the sentence attached to cell r reads only the realized
word of r; its mu-image sits on cell -r and reads the (a, -b)-realized
word there through the same predicate text -- which by Fact B is the
(a, b)-word of cell r. Both cells are nonempty in Z_{>=1}, so the
quantifiers stay non-vacuous, and the mu-image expresses the same
proposition as the original sentence: mu permutes the check set,
mu(C) = C. The depth scoping is load-bearing: Fact B's cell form
operates at the cell's own depth, and the transfer of a sentence
reading the word to unbounded depth (a stopping rule with no a-priori
firing bound) is not cell-level -- the positive members of the
mirrored cell are not the negatives of the original cell's positive
members. Witness the all-ones word, realized on Z_{>=1} by T' at 1
while its mirror point -1 lies outside Z_{>=1}. Such sentences are
outside this Example (inside a full certificate they remain covered
by the Theorem itself, whose firing sentences transfer with the
check set). The count certificate of evidence leg D
(obligation 2^e >= 3^p per word) is a machine-checked instance: its
pass/fail tables for (3, 1) and (3, -1) coincide cell-for-cell under
r -> -r at k = 6, 8, 10, with both verdicts realized, so the
agreement is not vacuous -- and leg G1 confirms a b-READING check
breaks the agreement, so the b-blind hypothesis is load-bearing.

## Theorem

**Theorem (negation mirror transfer).** No valid descent certificate
for (3, 1) on Z_{>=1} over ING is sign-invariant.

*Proof.* Suppose C is valid and mu(C) = C. By Definition 2, mu(C) is
a well-formed descent-certificate datum for (3, -1); well-formedness
uses Fact B for the word alphabet on mirrored cells, and FIRING is
not argued from Fact B -- the firing sentences are among the checks
by Definition 1, so they transfer with the check set. The bare
target is coherent on the mirrored side since T'(1) = 1 (Fact C/E).
mu(C)'s check set equals C's check set, whose sentences are all true
(validity of C); so mu(C) is a VALID descent certificate for (3, -1)
on Z_{>=1} with target 1. The assembly lemma at (a, b) = (3, -1)
yields: every T'-orbit on Z_{>=1} reaches 1. Fact C/E exhibits the
T'-orbit of 5 cycling through {5, 7, 10}, never equal to 1.
Contradiction. QED

**Corollary 1 (b-blind kill).** No valid descent certificate for
(3, 1) is b-blind in the Example's sense (word-only reading to fixed
finite depth). In particular no obligation family assigned per
parity word from step counts alone -- pure (e, p) counting,
drift-style word budgets, any word-function potential over fixed
windows -- is a valid certificate; each of these reads its word to
the finite depth of its own window.

*Proof.* b-blind implies sign-invariant (the Example). QED

**Corollary 2 (search pruning; budget form).** A valid descent
certificate over ING, if one exists, contains at least one check
moved by mu. Operationally: a candidate row whose check set is
mu-fixed is dead by this theorem without further search, and a
surviving row records WHICH check moves -- the mu-breaking clause it
will have to spend.

**Remark 1 (the two mu-breaking channels).** A check can move under
mu in exactly two ways, since mu touches only (r, c, b): through
b-dependence of an obligation or window sentence -- after orbit
expansion, dependence on the SIGN of the additive orbit term -- or
through map-dependent base checks beyond the bare target (explicit
small-orbit verification, i.e. basin anchoring). Cylinder and anchor
swaps alone never obstruct fixedness, since constant sets can be
chosen symmetric. Sign-invariant certificates are exactly those
consuming neither channel, and the theorem says those consume too
little.

**Remark 2 (necessity, not location; binding on citations).** The
theorem proves NECESSITY of a mu-breaking check. It does NOT locate
the break. Any localization -- e.g. that live candidates route their
mu-break through a value-floor or funding channel -- is evidence
outside this page, and citing this claim for "the break must be the
value floor" is a misquote.

## What this adds, and what it does not

Versus the classical mirror remark: the orbit-level fact (3n-1 on Z_{>=1} equals
3n+1 on the negatives) constrains nothing about certificates; this page's
fixed-point form constrains CHECK SETS, covers unbounded-anchor valuations and
magnitudes (both s-invariant ingredients), and needs no hull or finite-level
hypothesis -- s extends to an automorphism of every abelian hull, so for whole
descent certificates over ING this subsumes abelian-hull blindness. What it does
not do is reach inside mixed certificates or non-descent conclusions: see the
[[research/spine_potential/negation_mirror_transfer_l143/doors/component_level_blindness/_index|component_level_blindness]]
door for the two loci left open, and the
[[research/spine_potential/negation_mirror_transfer_l143/doors/locate_the_break/_index|locate_the_break]]
door for the localization program Remark 2 fences off.
