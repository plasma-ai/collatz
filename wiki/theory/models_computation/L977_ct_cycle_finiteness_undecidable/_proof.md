---
name: theory/models_computation/L977_ct_cycle_finiteness_undecidable/_proof
title: Proof of L977 (cycle finiteness in CT(Z) undecidable)
desc: |
  Proof of L977: complete reversible counter machines compiled into words
  in class transpositions through prime-exponent payloads and two
  interleaved copies, so that periodicity of the machine becomes "only
  finite cycles" (primes 2, 3) and a periodic configuration becomes a
  finite cycle (odd payload 2x + 1, primes 3, 5, 7); Kari-Ollinger's
  Theorems 3 and 6 then give (i) and (ii).
tags: []
sources: []
created: 2026-11-03T17:47:04Z
updated: 2026-11-03T17:47:04Z
---

# Proof of L977 (cycle finiteness in CT(Z) undecidable)

***

## Conventions

For 0 ≤ r < m, r(m) = {r + km : k ∈ Z}, and for disjoint classes r1(m1) and
r2(m2) the class transposition τ_{r1(m1),r2(m2)} sends r1 + k·m1 to
r2 + k·m2 and back for every k ∈ Z and fixes every other integer; it is an
involution. A word acts letter by letter, its left letter first. A product of
class transpositions with pairwise disjoint supports is an involution that
acts on each support as the letter owning it.

Counter machines are those of
[[../library/kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_3|Kari
and Ollinger, as carded]]: a k-counter machine has states S = {0, …, s − 1}
and instructions (i, u, ℓ, φ, j) with a zero pattern u ∈ {0, +}^k, a counter
ℓ and φ ∈ {−1, 0, +1}; the instruction applies to a configuration (i, c),
c ∈ N^k with N including 0, exactly when the zero pattern of c is u, leads to
state j and changes counter ℓ by φ, and no instruction decrements a counter
its pattern reads as zero. A complete deterministic machine has, for every
state i and pattern u, exactly one instruction from i with pattern u, so its
steps form a total map T on S × N^k; a reversible one has a deterministic
reverse machine, which makes T injective. The proof uses only that T is total
and injective and that every step changes one counter by at most one. A
configuration z is periodic when T^t(z) = z for some t ≥ 1, and the machine is
periodic when every configuration is. Since T is injective, a configuration
that is not periodic has a forward orbit z, T(z), T²(z), … of pairwise
distinct configurations: T^m(z) = T^n(z) with m < n would give
T^{n−m}(z) = z.

## 1. Compiling a machine into residue classes

Fix distinct primes p_1, …, p_k and put D = p_1 ⋯ p_k. A payload x ∈ Z
carries counters through a payload value e(x), in one of two modes:

- mode P: e(x) = x, for x ≠ 0;
- mode O, with every p_ℓ odd: e(x) = 2x + 1, for every x.

In either mode e(x) is nonzero and factors uniquely as
e(x) = u · p_1^{c_1} ⋯ p_k^{c_k} with gcd(u, D) = 1; the integer u (of either
sign, odd in mode O) is the label of x, and c(x) = (c_1, …, c_k) its counters.
Since e(x) ≡ e(r) modulo every p_ℓ when x ≡ r (mod D), counter ℓ of x is
positive exactly when p_ℓ divides e(r) for the residue r of x modulo D: the
zero pattern of x is a function of its residue.

For an instruction (i, u, ℓ, φ, j) put a = p_ℓ, b = 1 when φ = +1; a = 1,
b = p_ℓ when φ = −1; and a = b = 1 when φ = 0. For each residue 0 ≤ r < D
whose zero pattern is u, the **branch** of the instruction at r is the map
r + Dn ↦ r′ + D′n (n ∈ Z) with D′ = aD/b and

- mode P: r′ = a·r/b;
- mode O: r′ = (a(2r + 1)/b − 1)/2.

**Lemma 1.1 (branch arithmetic).** In both modes b divides e(r), r′ is an
integer with 0 ≤ r′ < D′, and the branch is the bijection r(D) → r′(D′)
that multiplies the payload value by a/b: e(x′) = a·e(x)/b for x in r(D) and
x′ its image.

*Proof.* A decrement occurs only where u reads counter ℓ as positive, so
b | e(r), and b | D. Mode P: r′ = a·(r/b) is a nonnegative integer, and
r < D gives r′ < aD/b = D′; for x = r + Dn, a·x/b = r′ + D′n. Mode O:
(2r + 1)/b is a positive odd integer, so a(2r + 1)/b is too and r′ is a
nonnegative integer, while 2r′ + 1 = a(2r + 1)/b < 2aD/b = 2D′ gives r′ < D′;
for x = r + Dn, a(2x + 1)/b = a(2r + 1)/b + 2D′n, so
(a(2x + 1)/b − 1)/2 = r′ + D′n. In both modes the map takes r(D) onto
r′(D′) in order. ∎

Let T̂ : S × Z → S × Z send (i, x), x ≡ r (mod D), to (j, x′) by the branch
at r of the instruction from i whose pattern is that of r.

**Lemma 1.2 (the compiled map).**
(a) For each state i, the source classes of the branches from i are the D
residue classes modulo D, each exactly once; so T̂ is total.
(b) For a fixed label u, the payloads with label u correspond bijectively to
N^k through their counters, and T̂ restricted to them is a copy of T: if
T̂(i, x) = (j, x′) then x′ has the label of x and
(j, c(x′)) = T(i, c(x)). Every label u with gcd(u, D) = 1 (odd in mode O)
and every counter vector occur, so in mode O every integer is a payload
with a label, and in mode P every nonzero integer is.
(c) For each state j, the target classes of the branches into j are
pairwise disjoint, and T̂ is injective.
(d) In mode P, T̂ maps S × {0} into itself and permutes this finite set.

*Proof.* (a) Each residue r has one zero pattern, and completeness and
determinism give exactly one instruction from i with that pattern. (b) By
Lemma 1.1 the branch multiplies e(x) by a/b = p_ℓ^φ, which keeps u, changes
c_ℓ by φ and moves to state j: exactly the step of T from (i, c(x)), whose
instruction is chosen by the same zero pattern. Conversely a label u and a
counter vector c give the payload x = u·∏ p_ℓ^{c_ℓ} in mode P (nonzero) and
x = (u·∏ p_ℓ^{c_ℓ} − 1)/2 in mode O (an integer, the product being odd).
(c) Two residue classes that intersect meet in a residue class, which is
infinite; so if the target classes of two branches into j met, they would
share a point y with y ≠ 0. Its preimages x_1 and x_2 under the two branches
have the label of y by (b), and T sends their configurations to (j, c(y));
since T is injective, the two configurations coincide, so x_1 = x_2 with the
same state, which by (a) means the same branch. Each branch is a bijection
onto its target class (Lemma 1.1), so T̂ is injective. (d) Every branch sends
0 to 0 in mode P (x ↦ a·x/b), so T̂ maps the finite set S × {0} injectively,
hence bijectively, into itself. ∎

## 2. The word

Let M be even with M ≥ 2s, and code the two copies of S × Z by
[i, x, +] = 2i + Mx and [i, x, −] = 2i + 1 + Mx (0 ≤ i < s, x ∈ Z). Every
integer is one of these or has an unused code, a residue modulo M in
[2s, M). For the branch of an instruction from state i at r, with target
state j and target class r′(D′), take the letter

τ_{(2i + Mr)(MD), (2j + 1 + Mr′)(MD′)}.

**Lemma 2.1.** These letters are class transpositions with canonical
classes, and their supports are pairwise disjoint.

*Proof.* 0 ≤ 2i + Mr ≤ (M − 2) + M(D − 1) < MD and
0 ≤ 2j + 1 + Mr′ ≤ (M − 1) + M(D′ − 1) < MD′. The first class of the letter
is {[i, x, +] : x ∈ r(D)}, the second {[j, y, −] : y ∈ r′(D′)}; the first
lies in the residue class 2i and the second in 2j + 1 modulo the even M, so
they are disjoint. The first classes of two letters are disjoint, being in
different states or, by Lemma 1.2 (a), in disjoint classes of one state; the
second classes are disjoint by Lemma 1.2 (c); and a first and a second class
lie in different copies. ∎

Let A be the product of these letters, in any order, and
B = ∏_{0 ≤ i < s} τ_{(2i)(M),(2i + 1)(M)}. The word is the letters of A
followed by those of B, so g acts as A and then B.

**Lemma 2.2 (action of g).** For z ∈ S × Z,

- g[z, +] = [T̂(z), +];
- g[z, −] = [T̂^{−1}(z), −] when z is in the image of T̂, and [z, +] when not;

and g fixes every integer with an unused code. Hence the positive copy is
invariant, and a negative-copy orbit either runs T̂ backwards forever or
enters the positive copy once and stays there.

*Proof.* A sends [z, +] to [T̂(z), −] through the letter of the branch at z,
sends [w, −] to [T̂^{−1}(w), +] when w is in the image of T̂, and fixes [w, −]
for every other w and every unused code; B exchanges [z, +] and [z, −] for
every z and fixes the unused codes. ∎

The moduli of the word are M, MD and the MD′ = aMD/b.

## 3. Proof of (i)

Take k = 2, the primes 2 and 3, mode P, and M the least power of 2 with
M ≥ 2s. Every modulus is M, 6M or MD′ with D′ ∈ {2, 3, 6, 12, 18}, so it has
no prime factor other than 2 and 3. We show: T is periodic exactly when g has
only finite cycles.

If T is periodic, T is surjective, every configuration being the image of
its predecessor on its cycle. Then by Lemma 1.2 (b) and (d) T̂ is a bijection
of S × Z all of whose points are periodic: on each label it is a copy of T,
and on S × {0} it permutes a finite set. By Lemma 2.2, g acts as T̂ on the
positive copy and as T̂^{−1} on the negative copy and fixes the unused codes,
so every cycle of g is finite.

If some configuration (i, c) is not periodic, its forward orbit consists of
pairwise distinct configurations. Take the payload x = 2^{c_1}·3^{c_2}, of
label 1, and n = [i, x, +]. By Lemma 2.2 and Lemma 1.2 (b), g^t(n) is the
positive-copy code of the label-1 payload of T^t(i, c), so the g^t(n) are
pairwise distinct and the cycle of n is infinite.

The word is computable from the machine's table. By
[[../library/kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_3|Kari
and Ollinger's Theorem 3]] it is undecidable whether a reversible two-counter
machine is periodic; periodicity is defined for complete machines, and the
instances the theorem concerns are complete two-counter machines of the
instruction form above. An algorithm deciding "only finite cycles" for words
with {2,3}-smooth moduli would therefore decide periodicity, which proves (i).
∎

## 4. Proof of (ii)

Take k = 3, the odd primes 3, 5 and 7, so D = 105, and mode O. First let s′
be the least power of 2 with s′ ≥ s and add states s, …, s′ − 1, each with
the instruction (t, u, 1, +1, t) for every pattern u. The padded table is
still complete and injective; a configuration in a new state never changes
state and its first counter grows at every step, so it is not periodic, and
the configurations of the original states keep their steps. So the padded
machine has a periodic configuration exactly when T does. Take M = 2s′, a
power of 2, so that no code is unused. Every modulus is M, 105M or MD′ with
D′ ∈ {15, 21, 35, 105, 315, 525, 735}, so it has no prime factor other than
2, 3, 5 and 7.

The periodic integers of g are exactly the codes [z, +] and [z, −] of the
z = (i, x) whose configuration (i, c(x)) is periodic. On the positive copy
g^t[z, +] = [T̂^t(z), +], so [z, +] is periodic exactly when z is periodic
under T̂, which by Lemma 1.2 (b) means its configuration is periodic under T.
On the negative copy, if T̂^{−1} is defined along the whole backward orbit of
z, then g^t[z, −] = [T̂^{−t}(z), −], periodic exactly when T̂^t(z) = z for
some t ≥ 1. Otherwise the orbit of [z, −] reaches a point [w, −] with w
outside the image of T̂, moves to [w, +] and stays in the positive copy, so
it never returns to [z, −]; and then z is not periodic either, since every
point of a finite cycle of the injective T̂ has its predecessor on the
cycle. There are no unused codes and, by Lemma 1.2 (b), no payload without a
label. Hence g has a finite cycle exactly when the padded machine, or T,
has a periodic configuration.

The word is computable from the table. By
[[../library/kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_6|Kari
and Ollinger's Theorem 6]] it is undecidable whether a complete reversible
three-counter machine has a periodic configuration. So it is undecidable
whether a word with {2,3,5,7}-smooth moduli has a finite cycle, and equally
whether it has none. Having a finite cycle is recursively enumerable:
enumerate the pairs (n, t) with t ≥ 1 and test g^t(n) = n, computing g from
the word. The words with {2,3,5,7}-smooth moduli form a decidable set, so if
those without a finite cycle were also recursively enumerable, running both
enumerations would decide the property. This proves (ii). ∎

## 5. An example

The one-state machine with one counter that always increases, the
instructions (0, 0, 1, +1, 0) and (0, +, 1, +1, 0), compiles in mode O with
p_1 = 3 as follows. Here D = 3, the residue 1 is the one whose payload value
2r + 1 is divisible by 3, and every branch is r ↦ 3r + 1 with D′ = 9:
0(3) → 1(9), 1(3) → 4(9) and 2(3) → 7(9). With s = 1 and M = 2 the three
letters τ_{0(6),3(18)}, τ_{2(6),9(18)} and τ_{4(6),15(18)} act together as
τ_{0(2),3(6)}, and B = τ_{0(2),1(2)}; so g sends n to 3n + 2 on 0(2), to n/3
on 3(6) and to n − 1 on 1(6) and 5(6). As Section 4 predicts for a machine
without a periodic configuration, g has no finite cycle: an odd value is
divided by 3 while it is ≡ 3 (mod 6) and then lowered by one to an even
value, and on even n, g(n) + 1 = 3(n + 1) with n + 1 ≠ 0, so the even values
grow in absolute value without repeating.
