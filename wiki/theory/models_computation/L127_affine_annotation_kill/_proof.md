---
name: theory/models_computation/L127_affine_annotation_kill/_proof
desc: |
  Proof of L127 (affine annotation kill): the threshold formula and
  the b = -1 trivialization, the two-ones closed form
  s = 2^{q-1} U(g) and its constant-k strata (a linear form in two
  independent exponentials), the six-word certificate defeating
  every fixed-modulus affine family by a second-difference
  argument, the extension from s to N via the t = 0 bound, and the
  standing assessments: the TYPE gate and the composite leg-(iii)
  status with its three binding consumption caveats.
tags: []
sources: []
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T22:41:46Z
---

# theory/models_computation/L127_affine_annotation_kill/_proof

[[theory/models_computation/L127_affine_annotation_kill/_index|..]]

***

Conventions as on the claim page: rig (m, b), m >= 3 odd, b = +-1;
words are LSB-first parity prefixes; j = |p|, a_p = #ones,
val(p) = sum w_i 2^{i-1}, d_p = 2^j - m^{a_p}; rho_p by the signed
recursion (letter 1 at position i: rho <- m rho + b 2^{i-1}); the
prefix identity T^j(n) = (m^{a_p} n + rho_p)/2^j on the class of p
(induction on j: an even step halves both sides; an odd step at
position i sends (A, rho) to (m A, m rho + b 2^{i-1})); s_p in
[0, 2^j) the Terras-bijection class of p.

## 1. Threshold formula and the trivial cases

On the class of a dip word p, T^j(n) - n = (rho_p - n d_p)/2^j, so
T^j(n) < n iff n d_p > rho_p; N_p is the least class element n >= 1
past that cut, and it exists since d_p > 0.

- **b = -1:** every recursion step rho <- m rho - 2^{i-1} only
  decreases rho from 0, so rho_p <= 0 and n d_p > rho_p holds for
  every n >= 1: N_p = s_p (or s_p + 2^j when s_p = 0, the all-zero
  word). The threshold layer of the (m, -1) rigs is TRIVIAL — a
  sign-seeing datum: thresholds are a b = +1 phenomenon.
- **b = +1:** rho_p >= 0 and thresholds can exceed the class
  representative (the t = 1 exhibits of sec. 5).

## 2. Two-ones classes: the closed form and its two scales

For 1 <= q < j write W(q, j) for the word with ones exactly at
positions q and j (so a = 2), and g = j - q >= 1.

**Claim.** The class of W(q, j) under rig (m, b) is
s = 2^{q-1} U(g), where U(g) = (m^{-1} mod 2^{g+1}) (2^g - b) mod
2^{g+1}.

*Proof.* Membership constrains n in [0, 2^j) by: (i) the prefix
0^{q-1} 1 forces n = 2^{q-1} u with u odd; (ii) after the odd step
at position q the value is (m u + b)/2, and the suffix 0^{g-1} 1
forces its 2-adic valuation to be exactly g - 1, i.e.
m u + b = 2^g (mod 2^{g+1}), i.e. u = m^{-1} (2^g - b)
(mod 2^{g+1}). This pins u modulo 2^{g+1}, and
2^{q-1} 2^{g+1} = 2^j, so exactly one residue mod 2^j satisfies
both constraints: s = 2^{q-1} U(g) with U(g) the unique
representative in [0, 2^{g+1}); U(g) is odd. QED.

For m = 3, b = 1 the parity forms are U(g) = (2^g - 1)/3 for even g
and U(g) = (5 2^g - 1)/3 for odd g — division-by-3 churn in closed
form.

**Constant-k strata.** Let k(g) in [0, m) be the unique index with
U(g) = (2^g - b + k(g) 2^{g+1})/m. Since k(g) depends only on
2^g mod m (and b), it is periodic in g with period ord_m(2). On a
stratum of constant k = k(g), multiplying out:

    m s = 2^{q-1} (2^g - b + k 2^{g+1})
        = (1 + 2k) 2^{j-1} - b 2^{q-1}.                    (*)

On each stratum, s is an exact LINEAR FORM in the two independent
exponentials 2^{j-1} and 2^{q-1}, with distinct rational
coefficients alpha = (1 + 2k)/m and beta = -b/m — while
val(W(q, j)) = 2^{q-1} + 2^{j-1} is their SUM. One affine slope
cannot see two slopes; the six-word certificate makes that exact.
(For m = 3, b = 1: even g has k = 0, alpha = 1/3; odd g has k = 2,
alpha = 5/3; beta = -1/3. For m = 3, b = -1: even g has k = 2,
alpha = 5/3, beta = +1/3.)

**Thresholds on two-ones words.** The signed recursion gives
rho = b (m 2^{q-1} + 2^{j-1}) exactly (the one at q acquires the
factor m from the later one; the one at j contributes b 2^{j-1}).
For b = +1: if m 2^{q-1} + m^2 <= 2^{j-1} then rho < d — the
rearranged inequality m (2^{q-1} + m) < 2^{j-1} follows since
equality would make the odd m >= 3 divide a power of 2 — so the cut
sits below 1 and N = s (s >= 1 since a >= 1). Call this the t = 0
bound. For b = -1, N = s unconditionally off the all-zero word
(sec. 1).

## 3. The six-word certificate (proof of the theorem)

Fix a rig (m, b) and suppose (M, {L_r}) represents s on dip words.

**Choice of parameters.** Let e2 = v_2(M) and let pi be the
multiplicative period of 2 modulo the odd part of M (pi = 1 if that
part is 1). Set D = lcm(2 ord_m(2), pi, M), q0 = e2 + 2, and take
g = 0 (mod 2 ord_m(2)) large enough that all six witnesses below
are dip words within the t = 0 bound (g = 3D + 4 ord_m(2)
suffices); j0 = q0 + g. Any D with ord_m(2) | D, pi | D, M | D
works — k-constancy across the grid needs only ord_m(2) | D. For
b = -1 the chosen even-g stratum has k != 0 (for m = 3: k = 2),
which the argument needs; for b = +1 any k works. The six witnesses
are (q, j) in {q0, q0 + D} x {j0, j0 + D, j0 + 2D}.

**Step 1 (co-cell).** All six share a = 2; all j-values are
congruent mod M (D = 0 mod M); all val = 2^{q-1} + 2^{j-1} are
congruent mod M — modulo 2^{e2} every term vanishes
(q - 1 >= e2 + 1), and modulo the odd part the exponents differ by
multiples of pi. So all six witnesses carry the SAME signature r0,
and the single form L = L_{r0}, say L(x, y, z) = c1 x + c2 y +
c3 z + c5, must fit all six points (j, 2, val) -> s. All six gaps j - q
are congruent mod 2 ord_m(2), so all six words lie on ONE
constant-k stratum and (*) holds with the same alpha, beta.

**Step 2 (three j's at fixed q kill the exponential).** Fix q = q0
and let j run over {j0, j0 + D, j0 + 2D}. By (*), the fit equation
L(j, 2, val) = s rearranges to (alpha - c3) 2^{j-1} =
c1 j + [2 c2 + c5 + (c3 - beta) 2^{q0-1}], a fixed affine function of j. The
left side is A lambda^t on three points of a geometric progression
(lambda = 2^D > 1, t = 0, 1, 2); the right side is affine in t. An
identity A lambda^t = P t + Q at t = 0, 1, 2 forces the second
difference A (lambda - 1)^2 = 0, so A = 0. Hence c3 = alpha; then
c1 D = 0 from the first difference, so c1 = 0, and the bracket is
zero.

**Step 3 (the second q-row forces the contradiction).** Compare the
two rows at any fixed j: subtracting L at (q0, j) from L at
(q0 + D, j), with c1 = 0 and c3 = alpha, gives
alpha (2^{q0+D-1} - 2^{q0-1}) = s(q0 + D, j) - s(q0, j)
= beta (2^{q0+D-1} - 2^{q0-1}) by (*) at fixed j. Hence
alpha = beta, i.e. 1 + 2k = -b. For b = +1 this is impossible
(1 + 2k >= 1 > -1). For b = -1 it means k = 0, excluded by the
stratum choice. Contradiction: no (M, {L_r}) represents s.

**Step 4 (N and the pair).** On all six witnesses N = s (b = +1:
the t = 0 bound; b = -1: unconditional). So a family representing N
represents s on the witness set, and Steps 1-3 apply verbatim: no
family represents N. A family representing the pair map yields one
for each coordinate: a fortiori none exists. QED.

The machine evidence constructs exactly this certificate per
modulus and rig (with the smaller valid D' = lcm(2, ord_m(2), pi,
M)-shaped parameters admitted by the "any D" clause), asserts every
side condition per witness — dip validity, co-cell membership,
constant k with k != 0 at b = -1, the identity (*), and N = s — and
proves each six-point system exactly infeasible by Gaussian
elimination over Q, with every 2x2 subgrid feasible (the three-j
leg is load-bearing) and the population census showing all 64
signature cells mod 4 over the full dip-word population to level 16
at rig (3, +1) already infeasible for N.

## 4. Independence notes

- **Independence from the coding-relation kill.**
  [[theory/models_computation/L69_terras_coding_nonregular/_index|L69]]
  kills synchronized REGULARITY of the coding relation; this claim
  kills AFFINE FORMULAS for the annotation. Neither implies the
  other: regular relations need not be affine graphs, and affine
  maps need not be synchronized-regular in a padded pair encoding.
  Together they wall off the two natural cheap descriptions of the
  annotation layer.
- **Thematic kinship only.** Affine linearization of the MAP on the
  2-adics (a separate collapse result, the wall area's
  L66 row) concerns the map, not the annotation of certificate
  words; kinship (division by 3 against 2-adic structure) is
  thematic, not logical.

## 5. The TYPE gate and the t = 1 exhibits

**TYPE gate.** The certificate route carries no per-residue
polynomial termination measure anywhere in its design: the only
n-indexed objects in the route are applicability GATES — {0,1}-
valued observations "n >= N_p" attached to class membership — with
no decrease semantics along orbits. The polynomial-trajectory kill
(
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]],
another cluster's row) kills per-residue polynomial
trajectory MEASURES for every modulus and degree; the gate objects
escape that killed class by TYPE, not by degree. No
non-polynomiality claim is available or needed for the n-indexed
threshold function: the observed effective thresholds are 0 or 1
class steps ([[theory/models_computation/L20_dk_exactly_regular/_index|L20]]'s
M_c in {0, 1} at even k <= 18, extended by
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22]]'s audit
of all 1,166,059 first-dip classes through level 30 with n = 1 the
unique tight point), so that function is plausibly eventually
constant — degree 0. Two escape modes, one type gate:
rewriting-side certificates die by IMPOSSIBILITY (the object exists
and the polynomial kill applies); measure-shaped spectral objects
die by NON-MATERIALIZATION (no such object exists to be killed).
The affine kill above closes the remaining word-side flank: even
the certificate ANNOTATIONS, the only numeric functions the route
does carry, admit no per-residue affine form.

**t = 1 exhibits.** Thresholds strictly above the class
representative occur infinitely often at b = +1: the class-1 spine
(s = 1) has N = 1 + 2^j at every level j >= 4 (T^j(1) in {1, 2}
never drops below 1 — the classical unique tight point); and
rebound classes exist off the spine, e.g. s = 7 at j = 8:
T^8(7) = 8 >= 7 while 3^5 = 243 < 256, so the class of 7 certifies
only from N = 7 + 256 = 263 (a = 5, rho = 347, d = 13 — all exact).
With s granted as an input, the residual question "is the BOOLEAN
t = [N > s] representable per residue" is OPEN and not claimed
either way (see the doors); the exhibits show both values occur on
structured infinite families.

## 6. Composite leg-(iii) status: denominator realization

A companion composite statement — that the realized denominators
d_p along any linear Parikh component of an automatic family with
infinitely many valid words meet every residue class they touch
infinitely often, with pairwise-distinct unbounded values,
simultaneously for every modulus M — is CLOSED for the m = 3 rigs
(both signs, the denominator being sign-blind) by
[[theory/models_computation/L108_denominator_realization/_index|L108]] (a
sibling cluster's claim; its clause (iii-c) pumps a compatible period
supplied by (iii-a) by its residue-period from (iii-b), clause (ii)
supplies the admissible-set characterization and clause (iv) the
unbounded-ones forcing). L108 treats only d = 2^j - 3^a, so for odd
m >= 5 the composite is not covered by it.
The composite inherits the standing of L108; nothing on this page
promotes it. Three binding consumption caveats on any use of L108
here:

- **(a) Word class.** L108's forcing clause (iv-b) assumes the
  parity-prefix word class with validity 3^{a_p} < 2^{|p|}, verified
  compatible with this page's class at m = 3; any generalization of
  the class re-opens the forcing clause, not the pumping clause.
- **(b) Realized set.** Along ONE component the realized residues
  form the orbit of a cyclic walk — possibly a PROPER subset of the
  admissible set A(M); every quantifier in the composite statement
  ranges over the realized set, never all of A(M).
- **(c) Sign soundness.** d_p is sign-blind (identical for b = -1),
  so a denominators-only composite would certify nothing the mirror
  rig falsifies; the rho/threshold side of this page's construction
  is load-bearing in the composite statement.

**Fixed-weight special case (independent cross-check).** Along any
FIXED-a subfamily (e.g. the two-ones plane, a = 2),
d = 2^j - m^a is strictly increasing in j: infinitely many realized
values, elementarily — the alpha = 0 special case of the pumping
clause, derivable without L108.

**Pillai, demoted.** Pillai's theorem (finitely many (j, a) with
2^j - m^a = c per fixed c; classical, ineffective — effective forms
via Baker; external citation) is not needed anywhere in the
composite statement for the m = 3 rigs, the case L108 closes (for
odd m >= 5, which L108 does not cover, nothing is claimed here): it
remains relevant ONLY to the GLOBAL
level-set form (a single value c recurring with unbounded a), which
stays external-conditional with an elementary in-tree replacement
open (see the doors).
