---
name: theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_proof
desc: |
  Proof of L16: the negation isomorphism of level systems, transport
  of game values and certificates, the mixed-moduli extension with
  its growth caveat, the exact T_{-1} cycle and tree-disjointness
  lemmas, and the co-completeness barrier theorem via model
  pullback.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T21:09:48Z
---

# theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_proof

[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|..]]

***

Definitions, axioms (i)-(vii), the split-adversary game, certificates,
and the soundness theorem are those of
[[theory/g2_divergence/c2/L15_congruence_counting_class/_proof|L15's proof page]];
we use its lemma numbering freely. Throughout, N denotes residue
negation N(a) = -a on the relevant modulus.

## 1. The isomorphism

**Theorem A (negation isomorphism).** For every k >= 1, N is an
isomorphism of the level-k system S_{+1}^k onto S_{-1}^k:

(i) availability corresponds: avail_{+1}(a) iff avail_{-1}(N a);

(ii) even edges correspond: N(2a) = 2 N(a);

(iii) odd edges correspond: 3b == 2a - 1 (mod 3^k) iff
3(N b) == 2(N a) + 1 (mod 3^k);

(iv) dead classes correspond: N maps {a == 0 (mod 3)} onto itself.

*Proof.* (i) a == 2 (mod 3) iff -a == -2 == 1 (mod 3), and the -1
availability residue is 2 * (-1) == 1 (mod 3); so the +1 availability
of a is exactly the -1 availability of -a. (ii) -(2a) = 2(-a) in any
ring. (iii) Negate the congruence: 3b == 2a - 1 iff -3b == -2a + 1 iff
3(-b) == 2(-a) + 1, and +1 = -eps' with eps' = -1, so this is exactly
the -1-system edge relation at (-a, -b). (iv) -a == 0 iff a == 0
(mod 3). QED

**Corollary B (transport of game values and certificates).** For
weights c on Z/3^k define (N*c)_a = c_{-a}. Then for all (e, o, a):

W_{N*c}^{(-1)}(e, o, N a) = W_c^{(+1)}(e, o, a),

and (k, +1, e, o, c, r) is a certificate iff (k, -1, e, o, N*c, r)
is one -- the nondegeneracy clause of L15 Definition 4 transports
because N permutes the unit classes. Consequently the best certifiable
exponent at level k is the same for both signs, and every certificate
transports with identical data (e, o, r, and c up to relabeling). The
effective constants (C, x_0) of the soundness theorem depend on the
anchor element of the application and are not claimed equal.

*Proof.* Induction on e + o through the game recurrence (L15
Definition 3). Base: W_{N*c}(0, 0, N a) = (N*c)_{N a} = c_a. Even
term: matches by (ii) and the inductive hypothesis at (e - 1, o).
Odd term: by (iii), N bijects the 3 lifts of a in the +1 system onto
the 3 lifts of N a in the -1 system, so the two mins run over equal
value sets by the inductive hypothesis at (e, o - 1). Availability
gates agree by (i). The certificate condition W_c(e, o, a) >= r c_a
transports pointwise under the relabeling. QED

**Extension to mixed moduli 2^j 3^k.** N(a) = -a on Z/2^j 3^k is an
isomorphism of the mixed-level systems of L15 (Definition 1, mixed
paragraph): the odd-edge relation 3b == 2a - eps (mod 2^j 3^k)
transports by the computation of (iii) verbatim, parity data is
negation-invariant (-1 == 1 mod 2), and availability is a mod-3
condition, untouched by the 2-part. Every TRANSFER statement of this
page extends verbatim to mixed levels. CAVEAT (growth does not): 2 is
not a unit mod 2^j, the doubling orbit stabilizes into classes == 0
(mod 2^j), so the anchor step of L15's soundness proof reaches only
the classes (0 mod 2^j) x (unit mod 3^k); growth certification at
mixed levels needs a restated anchor and is open -- do not apply the
growth theorem there silently.

**Scope remark (what transports).** Theorem A is an isomorphism of the
level DATA -- L15's axioms (i)-(vi) as structures. Therefore every
statement whose defining content is that data -- difference
inequalities, exact identities, bijections between residue-defined
predecessor classes, recursion systems on (modulus, residue) data at
levels 3^k or 2^j 3^k -- transports between the signs with its
derivability status intact. Equalities enjoy no exemption:
residue-functorial is the boundary, not "inequality".

## 2. Ground truth under T_{-1}: three disjoint trees

Work under eps = -1: T_{-1}(n) = n/2 (n even), (3n - 1)/2 (n odd).

**Lemma C (cycles).** The following are T_{-1}-cycles, pairwise
disjoint as sets: {1}; {5, 7, 10}; {17, 25, 37, 55, 82, 41, 61, 91,
136, 68, 34}.

*Proof.* Finite arithmetic: T(1) = (3 - 1)/2 = 1; T(5) = 7, T(7) = 10,
T(10) = 5; and around the 11-cycle: 17 -> 25 -> 37 -> 55 -> 82 -> 41
-> 61 -> 91 -> 136 -> 68 -> 34 -> 17. Disjointness by inspection. QED

**Lemma D (tree disjointness).** tree_{-1}(1), tree_{-1}(5),
tree_{-1}(17) are pairwise disjoint.

*Proof.* Suppose T^i(n) = b and T^j(n) = b' with b, b' in distinct
cycles of Lemma C and i <= j. Then T^{j-i}(b) = b'. But each listed
cycle is T-invariant and closed, so the forward orbit of b stays in
b's cycle forever, forcing b' into b's cycle -- contradicting
disjointness of the cycles. QED

**Lemma E (each tree grows at every certified exponent).** For each
b in {1, 5, 17} and every level-k certificate of the -1 system
(equivalently, by Corollary B, every level-k certificate of the +1
system):

#(tree_{-1}(b) cap [1, x]) >= C x^gamma, gamma the certified
exponent -- with L15's table, gamma >= 283/1000 at k = 2 and
gamma >= 1093/2500 at k = 4.

*Proof.* L15's soundness theorem applies to any base whose tree meets
a unit class mod 3: 1, 5, 17 are units mod 3 themselves. The same
bound holds with gamma = log r / log Bhi for every window-schedule
certificate of
[[theory/g2_divergence/c2/L58_window_schedule_certificates/_index|L58]]
(6887/10000 at k = 9), by L58's sign-uniform soundness theorem, which
covers every base not divisible by 3. QED

Empirical color (motivation only, never load-bearing): a basin census
resolves every n <= 10^6 into exactly one of the three trees, with
shares near 32.8% / 32.3% / 34.9% -- under 3n-1, "the tree of 1"
plausibly has natural density about 1/3. Whether the three basins
exhaust all of N is open; nothing below uses the census or an
exactly-three-basins form.

## 3. The co-completeness barrier

**Model semantics.** A level-k MODEL for sign eps is any assignment of
monotone nonnegative integer counting functions f_a (a in Z/3^k) and
odd-split flows satisfying L15's axioms (i)-(vii) -- including the
anchor (vii); without it the all-zero assignment is a model and every
barrier statement below is vacuous. A statement is level-k DERIVABLE
(for eps) when it holds in every level-k model. L15's soundness proof
shows the true counting data of tree_eps(b), for any b whose tree
meets a unit class, is a model (its Step 1 is exactly the verification
of (vii)); call it the true model of (eps, b).

**Theorem F (barrier).** Let gamma-hat be any exponent certified at
any level for the -1 system (gamma-hat = 1093/2500 via
k = 4, or 6887/10000 via L58's windowed certificate at k = 9; by
Corollary B every +1 certificate supplies the same). Then
for every k >= 1, every delta < gamma-hat, and every constant C, the
statement

"sum_a f_a(x) >= x - C x^delta for all large x"
(co-x^delta completeness of the tree)

is NOT level-k derivable for the +1 system -- although it is TRUE for
the actual tree_{+1}(1) if the Collatz conjecture holds (where the
count is exactly x). In particular no level-k congruence-counting
argument, at any level k, can prove "every positive integer is an
ancestor of 1", nor even "all but O(x^delta) integers below x are",
for any delta < gamma-hat.

*Proof.* Fix k. By L15's soundness argument applied with eps = -1 and
base 1, the true counting data of tree_{-1}(1) forms a level-k model M
of the -1 axioms -- including the anchor (vii), verified by Step 1
(1 is a unit, and its doubling orbit anchors every unit class). Pull
back along Theorem A: define f'_a := f_{N a} and transport the split
flows likewise. Every axiom instance for f' at classes (a, b, ...) is
an axiom instance for f at (N a, N b, ...) by Theorem A (i)-(iv); the
size scales (v) and the cap (vi) are class-blind; and the anchor (vii)
is preserved because it quantifies over ALL unit classes and N
permutes them. (The class-seeing variant would fail exactly here: in
M' the anchor element sits in class -1 mod 3^k, not class 1 -- the B1
boundary made concrete.) So M' = N*M is a level-k model FOR THE +1
SYSTEM, and it is not the all-zero model.

In M', the total count sum_a f'_a(x) equals
#(tree_{-1}(1) cap [1, x]). The complement of tree_{-1}(1) in [1, x]
contains the disjoint union of tree_{-1}(5) and tree_{-1}(17)
(Lemma D), each of size >= C' x^{gamma-hat} (Lemma E). Hence in M':

sum_a f'_a(x) <= x - 2 C' x^{gamma-hat}.

For any delta < gamma-hat and any C, x - C x^delta >
x - 2 C' x^{gamma-hat} for all large x, so co-x^delta completeness
FAILS in the +1 model M'. A statement false in some model is not
derivable. QED

**Remarks.** (1) The theorem self-strengthens: every better certified
exponent raises gamma-hat with no new argument; if the certified
exponents tend to 1, the conclusion becomes that no level-k argument
certifies the complement to be smaller than x^{1-o(1)}. (2) The
pullback of the split flows is the routine half of the argument: the
transported flow assignments satisfy the +1 split axioms because
Theorem A (iii) bijects lift menus; it is stated here explicitly
because a terse version of exactly this point once drew verifier
scrutiny. (3) The barrier caps co-completeness, not density; see the
claim page for the exact reach and the open density door.
