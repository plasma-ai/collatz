---
name: theory/wall/chains/L212_chain_structure_theorem/_proof
desc: |
  Proof of L212 (chain-structure theorem): (D) by the strict
  2-adic staircase inside rho's word formula (the peel), (T) by
  the backward walk from 1 with integrality the only obstruction
  (oddness, positivity, and full extraction are automatic), (V)
  by reading the margin identity modulo 2^k, modulo 3^{r+j}, and
  exactly; the corollaries are direct.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/chains/L212_chain_structure_theorem/_proof

[[theory/wall/chains/L212_chain_structure_theorem/_index|..]]

***

Notation as on the claim page: charter family at q = 3, sign c,
INTO-1 odd chains, ORBIT words; for V = (e_0, ..., e_{r-1}) with all
e_i >= 1, prefix sums E_i = e_0 + ... + e_i (E_{-1} = 0, E = E_{r-1}),
rho(V) = sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}}, and the margin
identity 2^E - 3^r v_0 = c rho on realized chains. (The identity
itself is one induction: a single step v -> (3v + c)/2^e multiplies
the running 2-power by 2^e and books one 3-power against v, and
unrolling r steps to v_r = 1 collects exactly the rho sum. It is
re-verified per chain in the machine evidence.)

**Theorem D (determination).** The prefix sums form a strict
staircase 0 = E_{-1} < E_0 < ... < E_{r-2} (each letter is >= 1). In

    R_i = sum_{k=i}^{r-1} 3^{r-1-k} 2^{E_{k-1}}   (i = 1, ..., r-1),

the leading term k = i has 2-exponent E_{i-1}, strictly the smallest
in the sum, and its cofactor 3^{r-1-i} is odd; every later term is
divisible by 2^{E_i}. Hence v2(R_i) = E_{i-1} exactly. Subtracting
the identified term gives R_{i+1}, and the recursion consumes the
terms of R_1 = rho - 3^{r-1} one per step (the k = 0 term
3^{r-1} 2^0 was removed at the start), recovering
E_0 < ... < E_{r-2} in order and terminating with R_r = 0. The
letters follow by differencing, e_{r-1} = E - E_{r-2} uses E, and
v_0 = (2^E - c rho)/3^r is the margin identity solved for v_0. For
r = 1 the statement is trivial: rho = 1 always and the word is (E).
Injectivity is immediate: the peel is a left inverse. QED.

*Remark (both coordinate systems).* (v_0, r) also determines the
chain -- the forward map is deterministic. The content of Theorem D
is the converse direction: margins know values. Note E is not
redundant given rho: rho never reads the last letter, so (r, rho)
leaves e_{r-1} free.

**Theorem T (realization tower).** Walk backward from v_r = 1. Given
odd positive v_{i+1}, the predecessor along letter e_i is
v_i = (2^{e_i} v_{i+1} - c)/3, and four properties decide whether the
walk stays in the domain:

1. *Integrality* of v_i for i = r-1, ..., 0: applying the margin
   identity to each suffix chain (the chain from v_i to 1, with word
   the suffix (e_i, ..., e_{r-1}), suffix sum S_i, suffix rho_i),
   integrality at every level is equivalent to the displayed
   congruences 2^{S_i} == c rho_i (mod 3^{r-i}).
2. *Oddness is automatic*: the numerator 2^{e_i} v_{i+1} - c is even
   minus odd, hence odd (e_i >= 1), and an odd number divided by 3 is
   odd when integral.
3. *Positivity is automatic*: the numerator is >= 2 - 1 = 1 at
   c = +1 and >= 2 + 1 at c = -1, so v_i >= 1 whenever integral.
4. *Full extraction is automatic*: 3 v_i + c = 2^{e_i} v_{i+1} with
   v_{i+1} odd forces v2(3 v_i + c) = e_i exactly.

So the backward walk produces a realized INTO-1 chain iff every level
congruence holds; forward determinism gives uniqueness, and
v_i = (2^{S_i} - c rho_i)/3^{r-i} is each suffix's margin identity.
Level i = 0 is the completion congruence rho == c 2^E (mod 3^r). QED.

**Theorem V (value-residue collapse).** All three clauses read the
margin identity 3^r v_0 = 2^E - c rho in one ring each: modulo 2^k
(3^r is a unit there; for k <= E the 2^E term vanishes, which is
exactly the simplified form's range -- for k > E it does not, and the
unconditional form is the statement), modulo 3^{r+j} (the left side
is divisible by 3^r exactly, so v_0 mod 3^j is the stated quotient of
the excess congruence data of 2^E - c rho beyond the mod-3^r pin of
tower level 0), and exactly over Z. QED.

**Corollary VR.** Fix a floor from any of the four menu classes. Its
reading of v_0 -- a residue mod 2^k, a residue mod 3^j, a residue mod
a bounded mixed m (split m into its 2-part and 3-part and any part
coprime to 6; the coprime part is determined by the other data since
v_0 itself is), or a size bracket -- is by Theorem V an explicit
function of (r, E, rho, c), the same formula on every realized chain.
Substituting that function into the floor produces a floor F' reading
only (r, E, rho, c) with identical truth values on all realized
chains. A per-class rho-floor is valid iff its bound is at most every
element of S_c(r, E), i.e. at most mu_c(r, E); the maximal valid
per-class floor is the mu table itself. QED.

**Corollary A.** For k <= E the simplified form of V.1 gives
v_0 == -c 3^{-r} rho (mod 2^k), so v_0 == -1 iff rho == c 3^r
(mod 2^k). A bar-attaining +1 chain has rho = bar_3(r) = 3^r - 2^r ==
3^r (mod 2^k) for every k <= r, hence v_0 == -1 (mod 2^k) there. QED.

*Consequence used downstream.* For any fixed k, a VR1 floor with
g(-1 mod 2^k) > 0 is refuted at every r >= k by that r's
bar-attainment witness (its rho is exactly bar_3(r) and its v_0 is
== -1 mod 2^k) -- the anchor pre-test face that
[[theory/wall/chains/L214_vr1_kill/_index|L214]] systematizes. Attainment of the
bar at c = +1 in every class of its arithmetic progression of E's is
the content of the attainment claim L185 (cited as context; the kills
that need it re-prove what they use).
