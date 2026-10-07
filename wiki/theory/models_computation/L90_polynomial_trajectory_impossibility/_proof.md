---
name: theory/models_computation/L90_polynomial_trajectory_impossibility/_proof
desc: |
  Proof of L90 (polynomial trajectory impossibility): leading
  coefficients are positive; the halving chain separates values;
  degree monotonicity and equal-degree amplification along T-steps;
  chain families drop the degree at the bottom; a primitive-root
  flood covers every coprime-to-3 class each pass, so the maximal
  good-class degree strictly decreases until the endgame
  contradiction with the halving chain. K1'/K2'/K3' corollaries
  with the MS class definition restated.
tags: []
sources: []
created: 2026-07-23T18:25:00Z
updated: 2026-10-07T22:43:26Z
---

# theory/models_computation/L90_polynomial_trajectory_impossibility/_proof

[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|..]]

***

Throughout, "class" means a residue class mod the current modulus.
Values t(n) are defined and in Q_{>=0} for all n >= 1; the
polynomial form holds for n >= N0. Every limit argument runs inside
a fixed class with n -> oo, so the threshold never interferes and
is not mentioned again. The map convention is the L17 bridge: T is
the shortcut map, computed natively by D, with the segment
inventories (i) (even: a^n -> a^(n/2) in n steps) and (ii) (odd
n >= 3: a^n -> a^((3n+1)/2) in n+1 steps), every pre-step word of
length >= 2 and every intermediate word in S by step-closure
([[theory/models_computation/L18_regular_over_approximation/_index|L18]]).

**Refinement.** Replacing M by any multiple P preserves the
eventually-per-residue-polynomial form: each class mod P inherits
the polynomial (hence the degree and leading coefficient) of the
class mod M containing it. The SET of (degree, leading coefficient)
pairs realized by classes never grows under refinement. For a class
s write d_s = deg P_s (degree of a constant = 0) and, when
d_s >= 1, lambda_s for the leading coefficient of P_s.

**Step -1 (leading coefficients are positive).** If d_s >= 1 and
lambda_s < 0 then t(n) -> -oo along s, contradicting values in
Q_{>=0}; lambda_s = 0 contradicts d_s = deg P_s. So every class of
degree >= 1 has lambda_s > 0, and every degree-0 class is a
constant c_s >= 0.

**Step 0 (the halving chain is injective on values).** Exactly as
for the affine case: for k >= 1, the L17 inventory (i) gives the
run a^(2^k) -> a^(2^(k-1)) in exactly 2^k steps, every pre-step
word of length >= 2, all inside S (step-closure); mu decreases
strictly at each step, so t(2^k) > t(2^(k-1)) for every k >= 1 and
the values t(2^k), k >= 0, are pairwise distinct. (For the MS
transfer K3' the same conclusion follows from one strict drop per
segment.)

**Step 2 (degree monotonicity and equal-degree amplification).**
Let s be a class mod P (P a pure-parity refinement chosen below)
and n -> oo along s.

(a) s odd: T(n) = (3n+1)/2 lands, for n = s + jP, in class
(3s+1)/2 mod P (j even) or (3s+1)/2 + P/2 mod P (j odd), each hit
infinitely often. Strict decrease across the odd segment (L17 (ii),
n >= 3, all intermediate words in S) gives t(n) > t(T(n)) for all
large n in s; inserting the polynomial forms, for each image class
s': P_s(n) - P_s'((3n+1)/2) > 0 for infinitely many n -> oo. If
d_s < d_s', the left side is dominated by
-lambda_s' ((3/2) n)^(d_s') -> -oo — impossible. Hence d_s >= d_s'
for BOTH image classes s'. If d_s = d_s' = e >= 1, a negative
leading coefficient of the difference drives it to -oo, so
lambda_s >= (3/2)^e lambda_s'.

(b) s even: T(n) = n/2 lands in s/2 or s/2 + P/2, each hit
infinitely often; the same argument on the even segment (L17 (i))
gives d_s >= d_s' for both image classes, and at equal degree
e >= 1, lambda_s >= (1/2)^e lambda_s'.

The only facts used are segment-level strict decrease and
positivity of values — (a)/(b) hold verbatim for MS boundary
trajectories (K3').

**Step C (coprime-to-3 closure).** If 3 does not divide n, it does
not divide T(n): for n odd, 2 T(n) = 3n + 1 = 1 (mod 3); for n
even, T(n) = n/2 and 3 | n/2 would give 3 | n. Every 2^k is coprime
to 3. (Evidence fact 3.)

**Step P (2 is a primitive root mod 3^B).** Claim:
v_3(2^(2 3^j) - 1) = j + 1 for all j >= 0. Induction: 2^2 - 1 = 3;
and if 2^(2 3^j) = 1 + 3^(j+1) u with 3 not dividing u, cubing
gives 2^(2 3^(j+1)) = 1 + 3^(j+2) u' with u' = u (mod 3). Hence
ord(2) mod 3^B divides 2 3^(B-1) but not 2 3^(B-2) (the claim at
j = B - 2), and no odd order is possible (2^odd = 2 mod 3). So
ord(2) = 2 3^(B-1) = phi(3^B): the subgroup <2> is the FULL unit
group of Z/3^B. (Evidence fact 2.) Consequently "the 3^B-component
of x is a power of 2" says exactly "x is coprime to 3" — the flood
in Step F covers every coprime-to-3 class.

**Step 1 (setup and the descent quantity).** Suppose t is
eventually per-residue polynomial mod M. FIRST refine once, before
anything is defined: replace M by the base modulus
M0 = lcm(2, 3, M) (Refinement; degrees and leading coefficients
inherited). Now 3 | M0, so "coprime to 3" is a property of a whole
class mod M0 — call such a class *good* — and since every further
refinement P below has M0 | P, goodness is classwise at every
stage. Set B = v_3(M0) >= 1; B is fixed for the rest of the proof
(later refinements multiply by powers of 2 only). The classes of
2^k are good (Step C). Define, at the current base modulus,
e* = max { d_s : s a good class }. If e* = 0, go to the Endgame;
otherwise run a Pass. (Defining e* only after the preliminary
refinement matters: at v_3(M) = 0 goodness is not classwise and the
extrema below would not be well defined; every extremum comparison
routes through container classes, using only the inheritance
direction.)

**Step 3 (Pass: chains drop the degree at the bottom).** Let
lambda+ = min { lambda_s : s good, d_s = e* } > 0 (a finite
nonempty set at the current base modulus, by Step -1) and
lambda_max the maximum of the same set. Choose K >= B + 1 with
(3/2)^(K-1) lambda+ > lambda_max, and refine to
P = 2^(K+2) (current base modulus) (pure-parity classes; goodness
classwise since M0 | P; degrees and coefficients inherited). For
m >= 1 and i = 1..K set n_i(m) = 3^i 2^(K+1-i) m - 1. Direct
computation (evidence fact 1): every n_i is odd, n_i = -1 (mod 3)
for every i >= 1 (all chain classes are GOOD), and
n_(i+1) = T(n_i) for 1 <= i < K. Fix the class of m mod P: each n_i
sits in a fixed class rho_i mod P with n_i -> oo as m -> oo. Each
rho_i inherits degree and leading coefficient from its container
class at the base modulus, and that container is good; so
d_(rho_i) <= e*, and whenever d_(rho_i) = e*, lambda_(rho_i) is one
of the finitely many base values over which lambda+ and lambda_max
were taken.

By Step 2(a), d_(rho_1) >= d_(rho_2) >= ... >= d_(rho_K). Two
cases. If some i has d_(rho_i) < e*, then d_(rho_K) < e* by
monotonicity. If all d_(rho_i) = e* >= 1, composing the
equal-degree inequality K - 1 times gives lambda_(rho_1) >=
(3/2)^((K-1) e*) lambda_(rho_K) >= (3/2)^(K-1) lambda_(rho_K); but
lambda_(rho_1) <= lambda_max < (3/2)^(K-1) lambda+, so
lambda_(rho_K) < lambda+ — contradicting the minimality of lambda+
over good degree-e* classes (rho_K is good of degree e*).
Impossible. So d_(rho_K) <= e* - 1 for EVERY chain. As the class of
m ranges over all classes mod P, the bottoms 2 3^K m - 1 realize
exactly the classes in the AP
{ x : x = -1 mod gcd(2 3^K, P) }; all have degree <= e* - 1.

**Step F (flood: the degree bound covers every good class).** Note
v_3(P) = B (P adds only powers of 2 to the base modulus). One
application of Step 2(a) from the bottom classes: their T-images
are the classes of T(2 3^K m - 1) = 3^(K+1) m - 1 with m free over
classes mod P; since gcd(3^(K+1), P) = 3^B (as K + 1 > B), these
realize exactly the classes x = -1 (mod 3^B) with the 2-part and
all other components free. All are good, and all have degree
<= e* - 1 (Step 2 monotonicity from degree-<= e*-1 sources). Now
iterate Step 2(b) exactly as in the affine case: if every good
class whose 3^B-component lies in a subset U of the unit group of
Z/3^B has degree <= e* - 1, the same holds for U 2^(-1): a target
good class x with component in U 2^(-1) is a halving image (hit
infinitely often) of the even class s = 2x, which is good with
component in U, so d_x <= d_s <= e* - 1. Starting from U_0 = {-1}
and iterating, the union of the U_j is (-1) <2> = <2> = the full
unit group (Step P; in particular -1 in <2>). Every unit is
covered, and a class is good exactly when its 3^B-component is a
unit: EVERY good class has degree <= e* - 1.

**Step I (iterate).** Every good class mod P now has degree
<= e* - 1, so e* strictly decreased; repeat the Pass with P as the
new base modulus (M0 | P, so goodness stays classwise; each pass
re-chooses K and refines again; refinement preserves goodness,
degrees, coefficients). After at most d passes, e* = 0.

**Endgame.** Every good class is a constant. The classes of 2^k
(all k past the final threshold) are good, and there are finitely
many classes mod the final P, so { t(2^k) : k large } is finite —
contradicting Step 0's pairwise distinctness. QED.

## Corollaries

**(K1') Per-residue polynomial state measures, every modulus, every
degree.** A measure on the
[[theory/models_computation/L18_regular_over_approximation/_index|L18]]
canonical states with mu(shape(i, j)) polynomial in (i, j) of
degree <= d and rational coefficients keyed on
(shape, i mod M, j mod M') is, on the encodings (state S1(n, 0)),
per-residue polynomial with modulus lcm(M, M') exactly (threshold
1), so the lemma applies. The whole polynomial-refinement ladder
over [[theory/models_computation/L43_affine_measure_unsat/_index|L43]]'s
per-shape affine class dies at once, for all moduli and degrees.

**(K2') Subsumption.** d = 1 is exactly
[[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51]]
(the affine case; at d = 1 the argument even simplifies L51's
dichotomy step, since a degree-1 class has a genuinely nonzero
leading coefficient). L51 stays on its own page as the separately
proved base instance (author-recorded at tier 0); nothing above
depends on L51's proof.

**(K3') MS transfer.** Class MS (restated from the seeded
definition, relative to which this corollary is stated): one tag
segment of D is the run a^n -> a^(T(n)); inside the reachable set,
every segment ends with exactly one application of a re-entry row
into the pure-a states (under the split-row reading of the step
table: T5 = the S2 j=1 re-entry, T7 = the S3 j=0 re-entry). A
macro-step certificate is a map Phi: R -> (W, <) into a
well-founded order with (i) Phi non-increasing at every tag step
(rows T1, T2, T3, T4, T6) and (ii) Phi strictly decreasing at
every application of T5 and T7. The boundary trajectory
phi(n) = Phi(S1(n, 0)) of any Phi in MS satisfies
phi(n) > phi(T(n)) for every n >= 3 and strict descent along the
2^k halving chain: each full segment is a non-increasing Phi-chain
with at least one strict drop, by MS (i)+(ii) and the boundary rows
firing exactly once per segment. For the polynomial form to be
meaningful, phi must take rational values with W's order agreeing
on them — the same factoring proviso the lemma itself carries.
Under that reading the proof consumes exactly three things: the two
segment-level facts (Steps 0 and 2) plus one well-foundedness
substitute for Step -1 — a class of degree >= 1 with negative
leading coefficient would give phi-values strictly descending along
an increasing sequence inside that class, an infinite descending
chain in (W, <), contradicting well-foundedness — so leading
coefficients are positive exactly as Step -1 concludes. Hence NO MS
certificate has an eventually per-residue-polynomial boundary
trajectory. K3' extends routinely to relaxations of MS allowing
finitely many non-decreasing segments: those break Step 0's strict
links only finitely often, leaving infinitely many distinct t(2^k),
and Step 2 needs only all-large n — same conclusion, shifted
threshold. Relaxations allowing infinitely many non-decreasing
segments are genuinely out: they break Step 0 outright and are not
sound relativizations in the first place.

## Where the +1 enters

Same fingerprint as the affine case, one degree higher: the chain
families n_i = 3^i 2^(K+1-i) m - 1 exist because n = -1 (mod 2^j)
makes j consecutive odd T-steps computable in closed form — the +1
of 3n+1 is what closes 3n + 1 = 2 (next) over these classes. The
proof must consume the polynomial FORM essentially, and does:
Steps -1/2/3 manipulate degrees and leading coefficients of the
assumed polynomial pieces; no step derives unconditional descent
(existence of SOME measure on the reachable set is equivalent to
the conjecture itself, per the
[[theory/models_computation/L41_trajectory_forcing_kill/_index|L41]]
setting). The mirrored statement for the 3n-1 rig D' of
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]] is TRUE but
vacuous-compatible (D' has immortal encodings, so no measure exists
there at all); running the steps on D' derives nothing false — the
chain families for T' use n = +1 (mod 2^j) classes and the flood
goes through mutatis mutandis. Sign enters through WHICH arithmetic
progression carries the chains (-1 for D, +1 for D'), the
sign-gate-visible datum. (Evidence fact 1 carries the -1 chains under
T and fact 4 the +1 chains under T', with the first-step break of the
-1 chain under T'; mutation control 5(a) shows the first-step break
of the +1 chain under T.)

## Scope and honesty notes

- NOT covered (the exact residual gap, extending L51's):
  trajectories with non-integer growth exponents (n^alpha, alpha
  not in N), exponential or otherwise super-polynomial forms, forms
  mixing polynomial pieces with unbounded 2-adic data (coefficients
  keyed on v_2(n+1) with unboundedly many keys are not a
  finite-modulus form), lexicographic/ordinal-valued targets, and
  any measure whose trajectory does not factor through Q_{>=0}. The
  live search space after this claim: surviving per-step or MS
  boundary shapes must consume data no fixed modulus captures
  (unbounded 2-adic keying, for one), genuine non-polynomial growth,
  or values that do not factor through Q_{>=0}.
- The polynomial pieces are per-residue with one FIXED modulus M
  and finitely many classes; that finiteness is load-bearing three
  times (finite degree multiset, finite lambda extrema, finitely
  many classes at the Endgame).
- Step F's flood needs only -1 in <2> to start; the primitive-root
  fact (Step P) is stronger and is what makes the ITERATION close:
  every good class is covered on every pass, so e* is a
  well-founded progress measure on passes — the one place this
  proof needs more than the affine case did. At B = 1, the unit
  group of Z/3 is {1, 2} = <2> directly.
- Q_{>=0} is used exactly twice: Step -1 (sign of leading
  coefficients) and Step 2 (differences bounded below by strict
  decrease; positivity of VALUES is not otherwise used). Rational
  coefficients are never needed beyond ordering; real coefficients
  would work identically. Integer values are never assumed.
