---
name: theory/wall/sign_datum/L146_additive_sign_datum/_proof
desc: |
  Proof of L146 (additive sign datum): family well-posedness; P1 by
  solving the branch congruence; P2 by telescoping the chain
  relations and factoring the cocycle; P3 by induction on the orbit
  with the c-free rho recursion; Proposition 1 by reading the three
  displays against each other; Lemma D by soundness in the two sign
  structures, with the interpreted-c fence.
tags: []
sources: []
created: 2026-07-23T20:15:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/sign_datum/L146_additive_sign_datum/_proof

[[theory/wall/sign_datum/L146_additive_sign_datum/_index|..]]

***

Notation as on the claim page: F = M_{q,c}, q odd >= 3, c in
{+1, -1}; backward chains (v_0, ..., v_r) with q v_{j+1} + c =
2^{sigma_j} v_j and E = sum sigma_j; forward orbits with odd-step
count a_j, halving count e_j, and channel magnitude rho_j.

**Well-posedness of the family.** For n odd, qn is odd (q odd), so
qn + c is even for either sign of c: the parity alternation odd ->
even is well-defined. Positivity: qn + c >= 3n - 1 >= 2 for odd
n >= 1, so M_{q,c} maps Z+ to Z+. QED.

**(P1) Backward-pointwise.** Fix even z. An odd u with qu + c = z
exists iff z == c (mod q): the congruence qu == z - c (mod q) is
0 == z - c, and when it holds u = (z - c)/q is the unique solution.
That u is odd: z even and c odd make z - c odd, and an odd number
divided exactly by odd q has odd quotient.
Conversely z = qu + c is even for odd u, so the branch nodes -- even
z carrying an odd preimage under the odd step -- are exactly the
even z == c (mod q), each with the single odd preimage u. (The other
F-preimage of z is 2z, which is even: no collision.) The
displacement identity u - z/q = -c/q is qu = z - c divided by q.
Children sit below the q-division point z/q for c = +1 and above it
for c = -1: the displacement's sign is -c. QED.

**(P2) Chain-cocycle.** Multiply the chain relations
q v_{j+1} + c = 2^{sigma_j} v_j over j = 0..r-1:

    prod_{j=1}^{r} (q v_j + c) = 2^E prod_{j=0}^{r-1} v_j.

Factor each left factor as q v_j (1 + c/(q v_j)):

    q^r (prod_{j=1}^{r} v_j) P_F = 2^E prod_{j=0}^{r-1} v_j,
    P_F = prod_{j=1}^{r} (1 + c/(q v_j)).

Cancel the common v_1 ... v_{r-1} (all positive):

    q^r v_r P_F = 2^E v_0,

and clearing P_F's denominators back out returns the displayed
cleared law. Side of 1: v_j >= 1 gives |c/(q v_j)| <= 1/q < 1, so
every factor is positive, and every factor is > 1 iff c = +1: the
product's side of 1 is uniform, equal to sign(c). Multiplicativity
under concatenation is immediate from the product form.
Value-dependence (P_F is not a function of the exponent word): the
chains (1, 1) and (7, 9) at (q, c) = (3, +1) share the word (2) --
3*1 + 1 = 4 = 2^2 * 1 and 3*9 + 1 = 28 = 2^2 * 7 -- yet
P = 4/3 != 28/27. QED.

**(P3) Orbit-affine.** Induction over the forward orbit. Base
j = 0: (a, e, rho) = (0, 0, 0) and x_0 = (q^0 x_0 + c*0)/2^0. Odd
step from x_j = (q^a x_0 + c rho)/2^e:

    x_{j+1} = q x_j + c = (q^{a+1} x_0 + c (q rho + 2^e)) / 2^e,

matching rho -> q rho + 2^e, a -> a + 1. Even step:
x_{j+1} = x_j / 2 = (q^a x_0 + c rho)/2^{e+1}: rho unchanged,
e -> e + 1. The recursion never reads c or x_0, so rho_j is
word-determined and c-free; rho becomes positive at the first odd
step (rho -> q*0 + 2^e = 2^e > 0) and stays positive
(q rho + 2^e > 0). QED.

**Proposition 1 (one exact object).** (a) The constants attached to
c in the three displays are 1/q (P1's displacement), 1/(q v_j)
(P2's factor deviation), and the increment weight 2^e against q rho
(P3's odd-step update) -- each positive and word/value-determined.
Conversely one odd step's exact triple (v_{j+1}, sigma_j, v_j)
determines c = 2^{sigma_j} v_j - q v_{j+1}; likewise one branch
node's (z, u) pair (P1) or one odd step's (x_j, x_{j+1}, e-change)
(P3). (b) Given a backward chain (v_0, ..., v_r), the forward
F-orbit of v_r retraces it: from x_0' = v_r, the P3 data after the
segment of r odd steps and E halvings (odd step at v_{j+1},
then sigma_j halvings down to v_j, taken in reverse chain order)
lands at v_0 with a = r, e = E, so P3's display reads
2^E v_0 = q^r v_r + c rho. Substituting q^r v_r = 2^E v_0 - c rho
into P2's cleared law and expanding P_F's numerator shows the two
identities are the same integer equation: P2 read backward is P3
read forward. (The evidence checks the two computations agree on
every enumerated chain.) (c) Every display above is an identity in
Z or Q: no inequality, limit, or approximation was used anywhere.
QED.

**Lemma D (degeneracy, structure-relative form).** Work in the
family language: c is a designated constant symbol, interpreted +1
by the structure for F and -1 by the structure for sigma(F), the
two structures sharing their arithmetic reduct. Let B be a set of
sentences each true in BOTH structures, and S a single sentence
whose truth values in the two structures differ. Then B entails
neither S nor (not S). Proof: each structure is a model of B; S is
false in one and true in the other; both entailments fail by
soundness of first-order consequence. QED.

**The interpreted-c fence.** Lemma D is about one sentence read in
two structures -- the c-symbol reading -- and it gives NOTHING at
interpreted c, where the grades of clause (III) live. An
interpreted statement such as "v2(3^N + 1) <= 2 for all N" is a
sentence of the shared arithmetic reduct, true in both structures,
and a sign-blind fragment can prove it outright:
[[theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_index|L159]] Theorem 1
is exactly such a proof, with zero port instances. A broader
reading of Lemma D -- "any sign-blind theory is barred from every
c-variant consequence, interpreted or not" -- is therefore FALSE,
and the fence is where the true boundary runs: the bridge between
the two readings is the diagram axiom c = <value>, an oriented
conjunct, never part of any sign-blind B. Attaching a c-free
arithmetic theorem to the map's own datum consumes that one
oriented atom at generation 0. Sign-free and port-depth-0 are
different properties; a depth-0 verdict counts dynamical port
instances only, and the attachment step sits outside the blindness
theorems' scope by grammar (they quantify over oriented-atom-free
sentences), not by depth. The two verdicts -- fragment entailment
at depth 0, and one-oriented-atom attribution -- sharpen rather
than contradict each other.
