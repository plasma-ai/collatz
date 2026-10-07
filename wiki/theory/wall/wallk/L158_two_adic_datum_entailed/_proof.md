---
name: theory/wall/wallk/L158_two_adic_datum_entailed/_proof
desc: |
  Proof of L158 (2-adic datum entailed): the datum's two-line
  derivations in modular exponent arithmetic (closure from
  3^2 == 1 mod 8, cap from residues mod 8, ruler by
  lifting-the-exponent), sigma-variance by direct truth-value flip,
  the port-depth-zero reading, and the per-family expressibility
  rows with the per-instance/universal split.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:13:35Z
---

# theory/wall/wallk/L158_two_adic_datum_entailed/_proof

[[theory/wall/wallk/L158_two_adic_datum_entailed/_index|..]]

***

**The datum's proofs (modular exponent arithmetic only).**

*Closure and dichotomy.* 3^2 = 9 == 1 (mod 8), so the image of <3>
in (Z/8)^x is {1, 3}. For k >= 3 the reduction
(Z/2^k)^x -> (Z/8)^x is a homomorphism, so every power of 3 mod 2^k
reduces to 1 or 3 mod 8; conversely the subgroup of (Z/2^k)^x of
units == 1, 3 mod 8 has index 2 (order 2^{k-2}), and 3 generates it
because the order of 3 mod 2^k is exactly 2^{k-2} (the standard
product-tower induction: v_2(3^{2^j} - 1) = j + 2 for j >= 1, from
3^{2^{j+1}} - 1 = (3^{2^j} - 1)(3^{2^j} + 1) with the second factor
== 2 mod 4). Hence the closure of <3> in Z_2^x = the units == 1, 3
mod 8. In particular -1 == 7 mod 8 is not in the closure; +1 is.

*Cap.* 3^N == 1 or 3 (mod 8), so 3^N + 1 == 2 or 4 (mod 8):
v_2(3^N + 1) <= 2, with the value 2 exactly when 3^N == 3 mod 8,
i.e. N odd, and 1 when N even.

*Ruler.* For odd N, 3^N - 1 == 2 mod 8, so v_2 = 1. For even N,
lifting-the-exponent at p = 2: v_2(3^N - 1) = v_2(3 - 1) +
v_2(3 + 1) + v_2(N) - 1 = 1 + 2 + v_2(N) - 1 = 2 + v_2(N) --
unbounded along N = 2^j.

**(V1) Sigma-variance.** The own-map sentence "v_2(3^N + c) <= 2
for all N >= 1" (c the map's interpreted sign constant) is true at
c = +1 (the cap) and false at c = -1 (the ruler: v_2(3^4 - 1) = 4
already exceeds 2). Truth flips under sigma. QED.

**(V2) Entailment at port-depth zero.** Every derivation above is a
theorem of exponent arithmetic mod 2^k: finite residue computation
plus induction over exponent inventories. No chain, no cycle, no
orbit, and no port axiom (integrality or rho-positivity instance)
appears anywhere. Hence in any certificate grammar whose arithmetic
fragment A_F contains exponent arithmetic mod 2^k, the datum is
derivable with zero port instances consumed -- it adds nothing as
an axiom. The pair decision procedure therefore returns NOT
beyond-port: condition (1) holds (V1) but condition (2) fails. QED.

*Why both procedure parameters matter.* With c symbolic the port
schema is satisfied by both sign structures, so no sigma-variant
sentence is entailed at any depth and the procedure is vacuous:
entailment must be judged from Port(c := +1) plus blind data.
And "entailed" is a function of the pinned fragment A_F: the same
datum is a depth-zero theorem where A_F carries exponent
arithmetic, out of reach where it cannot even be expressed --
which is exactly the (V3) content.

**The faces are port faces.** *Catalan face.* |2^A - 3^m| = 1 makes
D = 2^A - 3^m a unit, so every word of the cell (m, A) yields an
integral solution x = c rho(V)/D of the cycle equation: the
integrality port is void exactly there. The cells with |D| = 1 are
(1, 2) for D = +1 and (1, 1), (2, 3) for D = -1 -- by Mihailescu's
theorem (Catalan's conjecture) plus the classical small cases,
these are all -- and the root of the 2:1 asymmetry is the cap: 3^m + 1
= 2^A forces m = 1 because v_2(3^m + 1) <= 2. These are the
witness-versus-witness-free cell data of
[[theory/wall/wallk/L157_consumption_necessity_cells/_index|L157]] on the
|D| = 1 cells: there the dichotomy decides where sign-blind
refutations can exist (L157's witness cell (7, 11), D = -139, and
the lap multiples lie off this face).
*Halo face.* The residual 2-adic integrality statistics of the two
systems differ only through their realized cycles' word halos --
which integers get shadowed is which cycles exist, the positivity
and witness data again. Both faces reduce the datum's dynamical
content to the two named port inputs.

**(V3) Per-family expressibility.** Column convention: PER-INSTANCE
= each fixed-parameter instance (fixed level k, fixed exponent N)
provable in the grammar; UNIVERSAL = the single uniform sentence
(all k, or all N, at once) provable in the grammar.

- **F7 (congruence counting; full residue arithmetic mod 2^j 3^k
  with level quantification).** Expresses the datum (closure mod
  2^k is residue data). Proves it per level -- the two-line
  derivation runs inside residue arithmetic at each k. The single
  UNIVERSAL cap sentence quantifies over the EXPONENT N while the
  pinned machinery quantifies over LEVELS k -- distinct quantifiers,
  so the universal cell is bridge-pending: the missing bridge
  (3^N mod 2^k is eventually periodic in N, e.g. 3^{N+2} == 3^N mod
  8) is itself exponent arithmetic, and the cell upgrades on a
  committed level-to-exponent sentence in the family's grammar.
- **F2 (joint/positional word cylinders; exact mod-2^N class labels
  at every N, no exponent induction in the grammar's sentence
  class).** Expresses and proves every fixed-N face (finite residue
  computation). The uniform statement is a schema over N at the
  meta level, not one grammar sentence: universal NO. Fixed-N
  truncations of the datum sit inside the blind classes; the
  datum's uniform form exceeds the FRAGMENT, not the port.
- **F1 (word statistics at parity-measure grade; no value-residue
  atoms beyond parity).** Cannot EXPRESS the datum: the 2-adic
  order of VALUES is not a word statistic -- the datum concerns
  which integers carry which words (the conjugacy), not the word
  measure. The wall at this datum is INEXPRESSIBILITY, sharper than
  unprovability; there is nothing there to consume.
- **F4 (automata/spectral; transducer states carry fixed-k residue
  data).** Expresses and proves fixed-k faces; a finite-state
  grammar has no unbounded-k sentence, so the unbounded closure is
  out: same split as F2 -- bounded faces in-grammar, the uniform
  datum beyond the fragment.

Blindness is not breached anywhere: the fact pair "v_2(3^N + 1) <= 2"
AND "v_2(3^N - 1) unbounded" is provable together in one grammar,
and the sigma-image of each theorem is the other theorem -- proving
sigma-asymmetric-LOOKING theorems about both maps is compatible
with grammar-level blindness. QED.

**(V4) Fragment first, depth never.** Against the pinned fragments,
the conjecture that the attached datum ("-c not in the closure of
<3>", own-map c) is entailed only through an unbounded-depth port
channel fails: for F7 the datum is proved at port-depth zero (V2),
and for F2/F4 what blocks the uniform sentence is the grammar's
fragment boundary (fixed-N versus schema), with zero port axioms
either way. The correct summary: this datum separates families by
their arithmetic fragment, and port depth never enters. Depth
remains the right tool for consequences that genuinely consume port
axioms; it is the wrong lens for arithmetic-true data. QED.
