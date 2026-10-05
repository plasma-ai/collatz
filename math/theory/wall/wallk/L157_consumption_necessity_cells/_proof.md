---
name: theory/wall/wallk/L157_consumption_necessity_cells/_proof
desc: |
  Proof of L157 (consumption necessity per cell): the lap recursion
  and cycle equation, the mirror bijection and its fiber
  B-isomorphism, the necessity theorem by evaluating any B-derivation
  of NoPos+ over the minus fiber, the witness-free divisibility
  certificates, and the localization equivalence with its
  constructive witness.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/wallk/L157_consumption_necessity_cells/_proof

[[theory/wall/wallk/L157_consumption_necessity_cells/_index|..]]

***

Notation as on the claim page: cell (m, A) = compositions of A into
m positive parts; D = 2^A - 3^m; rho(V) = sum_{j=1}^{m} 3^{m-j}
2^{E_{j-1}} with E_j = e_1 + ... + e_j, E_0 = 0.

**The lap form and the cycle equation.** Iterating x -> 3x + c then
e_j halvings around one lap of V from an abstract start x, the
elementary recursion (an odd step at accumulated halving depth e
sends the additive term rho to 3 rho + 2^e; a halving leaves rho
unchanged and raises e by one) gives after m odd steps and A
halvings

    lap(x) = (3^m x + c rho(V)) / 2^A,

with rho(V) as displayed -- c-free, and rho >= 1 since every term is
a positive integer. A rational x is a fixed point of one V-lap iff
lap(x) = x, i.e., clearing 2^A,

    x (2^A - 3^m) = c rho(V),   that is   x D = c rho(V).   (CE)

**(I) Mirror lemma.** The involution mu: (c, x, V) -> (-c, -x, V)
maps the solution set of (CE) bijectively to itself: x D = c rho iff
(-x) D = (-c) rho, and rho is c-free, so V's data do not move.

Classify the atoms of solution data. The sign-blind class B: V and
all word data; |x|; integrality of x; every divisibility statement
about (D, rho(V)). Each B-atom is preserved by mu. The oriented
atoms: sign(x); the fiber label c; their product c sign(x). Under mu,
sign(x) and c are each anti-invariant, while c sign(x) IS
mu-invariant -- and is nevertheless sign-carrying: restricted to
either fiber it determines sign(x) outright. mu-invariance alone
therefore does not draw the blindness line; the atom classification
does.

**Corollary 1 (fiber B-isomorphism).** For each cell (m, A), mu
restricts to a bijection from the c = +1 solution fiber onto the
c = -1 solution fiber preserving every B-atom: mu maps (+1, x, V) to
(-1, -x, V), preserving |x|, integrality, and all word and
divisibility data. A statement built from B-atoms alone (quantifiers
over the cell's finite inventory and over fiber solutions) evaluates
identically along this bijection, so it holds over the c = +1 fiber
iff it holds over the c = -1 fiber. [Per ONE fixed cell; nothing
here quantifies over all cells at once.] QED.

**Boundary example (why the line is atoms, not invariance).** In the
witness cell (2, 3) the sentence "every integral solution satisfies
c x < 0" is mu-invariant and TRUE over both fibers, and together
with the triviality "at c = +1, x > 0 iff c x > 0" it DOES exclude
positive integral solutions on the +1 fiber. Nothing is wrong:
c sign(x) is an oriented atom -- reading it is reading positivity
jointly with the fiber label, exactly the consumption Theorem 1
localizes. Any formalization of "sign-blind refutation" must
therefore exclude the oriented atoms, not merely demand
mu-invariance.

**(II) Theorem 1 (consumption necessity, per cell).** Let (m, A) be
a minus-witness cell: (CE) with c = -1 has a positive integral
solution x_0 (equivalently, under mu, (CE) with c = +1 has a
negative integral solution). Consider

    NoPos+ = "(CE) with c = +1 has no positive integral solution
              in cell (m, A)".

NoPos+ is TRUE: the witness forces x_0 D = -rho(V) < 0, so D < 0,
and then any c = +1 solution x = rho(V)/D is negative -- note this
little argument itself reads sign data through the equation, exactly
as the theorem predicts a proof of NoPos+ must. Its sign-swapped
image NoPos- ("no positive integral
solution at c = -1") is FALSE: x_0 witnesses the minus fiber. By
Corollary 1 every B-statement takes the same truth value over both
fibers. Suppose some collection of B-truths entailed NoPos+
semantically. Evaluated over the c = -1 fiber, the same B-truths
hold (Corollary 1), so the same entailment yields the corresponding
fiber statement there -- NoPos- -- which is false. No such
collection exists. The fiber-separating content of NoPos+ is
therefore carried entirely by non-B atoms, and the mirror lemma's
classification lists what those are: sign(x), c, c sign(x). In any
sound derivation system, derivable-from-B implies semantic
B-consequence, so the contrapositive transfers the impossibility to
every sound derivation: some predicate must read an oriented atom.
QED.

**(III) Theorem 2 (witness-free sufficiency, per named cell).** In
each of (2, 5), (3, 5), (4, 7), (5, 8), (3, 7) -- with D = 23, 5,
47, 13, 101 respectively -- |D| divides rho(V) for NO V in the full
finite inventory (machine-checked exhaustively; the inventory is a
complete enumeration of compositions, so the check IS the proof).
Any integral solution of (CE) would force D | c rho(V), i.e.
|D| dividing rho(V); hence "no integral solution x != 0 at either
sign" holds in these cells with a B-only certificate: pure
divisibility data, no oriented atom read. In particular NoPos+ holds
there sign-blindly. QED.

**Contrast check.** In the minus-witness cell (7, 11), |D| = 139 and
the inventory has C(10, 6) = 210 words. Divisibility |D| | rho(V)
fails at every word EXCEPT the 7 rotations of the 17-cycle's word,
where rho takes the values 139 x {17, 25, 37, 41, 55, 61, 91}
(rho = 2363 = 17 x 139 at the 17-start rotation). The obstruction to
a sign-blind refutation in a witness cell is not an accident of
method -- it is the witness itself.

**(IV) Localization theorem.** In any cell (m, A) with A >= 1:

    (exists V in the inventory with |D| dividing rho(V))
        <=>  (CE) has a positive integral solution at c = sign(D).

Reverse direction: definitional -- x D = c rho with x integral
forces |D| to divide rho (rho is c-free). Forward: given |D|
dividing rho(V), set c = sign(D) and x = c rho(V)/D = rho(V)/|D|, a
positive integer solving (CE) for that V. Note D is odd for every
(m, A) with A >= 1 (even minus odd) and never zero. Contrapositive:
every cell witness-free on BOTH signs carries the full-inventory
nondivisibility certificate -- the B-only certificate of Theorem 2,
now at every such cell, no fence needed. Combined with Theorem 1:
sign-consumption is necessary for cycle exclusion exactly on the
witness cells -- necessary there by Theorem 1, unnecessary elsewhere
by this equivalence. QED.

**Remark (what divisibility cannot see).** The localization theorem
says the sign-blind divisibility data of a cell detects THAT a
witness exists and even exhibits one -- but the witness it
constructs sits on the sign(D) fiber by construction: which fiber a
given divisibility hit witnesses is read off sign(D) and the sign of
x, oriented atoms both. This is the exact sense in which the
boundary between Theorem-1 and Theorem-2 terrain is B-computable
while the refutation of the +1 fiber in witness territory is not.

**Remark (2-adic completions refute nowhere here).** D is odd, hence
a 2-adic unit, so dividing by D is always possible in Z_2: the
mod-2^K congruence relaxations of (CE) are satisfiable for BOTH
signs at every cell, with 2-adic witness x = c rho(V)/D in Z_2. The
witness-free certificates of Theorem 2 are odd-modulus divisibility
facts, invisible to any mod-2^K relaxation by construction. The two
sublanguages of B partition the labor: the 2-adic congruence
sublanguage refutes nowhere; the full class B still refutes on
doubly-witness-free cells, via exactly the odd-modulus atoms the
completion inverts away.
