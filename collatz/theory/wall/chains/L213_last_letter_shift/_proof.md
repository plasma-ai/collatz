---
name: theory/wall/chains/L213_last_letter_shift/_proof
desc: |
  Proof of L213 (last-letter shift): Lemma L by 2 being a
  primitive root mod 3^r; Theorem S by transferring every suffix
  congruence of the L212 tower simultaneously under the exponent
  shift delta_3(r); Theorem S+ by the isomorphism on the unblocked
  part plus the positivity bound rho <= 2^E - 3^r on the +1 side;
  Corollary B by combining S.3 with the completion congruences.
tags: []
sources: []
created: 2026-07-23T20:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/chains/L213_last_letter_shift/_proof

[[theory/wall/chains/L213_last_letter_shift/_index|..]]

***

Notation as on the claim page; the realization tower and the peel are
[[theory/wall/chains/L212_chain_structure_theorem/_index|L212]] Theorems T and D.

**Lemma L.** (i) 2 is a primitive root modulo 3^r (its order is
2 * 3^{r-1}: 2 is a primitive root mod 3 and mod 9, and a primitive
root mod 9 remains one mod every 3^r), and -1 is the unique element
of order 2 in the cyclic group (Z/3^r)^*, so
-1 = 2^{(1/2) ord} = 2^{3^{r-1}}, and the full solution set of
2^x == -1 (mod 3^r) is the coset x == 3^{r-1} (mod 2 * 3^{r-1}),
whose minimal positive element is delta_3(r) = 3^{r-1}.

(ii) Write 3^{r-1} = 3^{s-1} * 3^{r-s} with 3^{r-s} odd. Then
3^{r-1} == 3^{s-1} (mod 2 * 3^{s-1}) (both congruent to 3^{s-1}
times an odd number), so reducing the exponent modulo
ord(2 mod 3^s) = 2 * 3^{s-1} and applying (i) at level s gives
2^{3^{r-1}} == -1 (mod 3^s).

*Canonicity.* An E-shift delta with sign flip preserves the
completion congruence rho == c 2^E (mod 3^r) classwise only if
2^{E + delta} == -2^E (mod 3^r) for the relevant E, i.e.
2^delta == -1 (mod 3^r); by (i) the admissible shifts are exactly
the AP, and delta_3(r) is its minimal positive element. QED.

**Theorem S.** (1)-(2). By
[[theory/wall/chains/L212_chain_structure_theorem/_index|L212]] Theorem T,
realization at sign c is the conjunction over i = 0, ..., r-1 of
2^{S_i} == c rho_i (mod 3^{r-i}). Under Phi every suffix sum S_i
shifts by delta_3(r) (the last letter belongs to every suffix), while
every suffix rho_i is unchanged (no rho_i reads e_{r-1}: the last
letter enters no prefix sum E_{i-1} of any suffix word). By Lemma
L(ii), 2^{S_i + delta_3(r)} == -2^{S_i} (mod 3^{r-i}) at every level
i simultaneously (the modulus at level i is 3^{r-i} with
r - i <= r), so each level's congruence at sign c holds iff the same
level's congruence at sign -c holds for the shifted word. Letters
stay >= 1 going up always, and going down iff
e_{r-1} >= delta_3(r) + 1 -- exactly the unblocked condition.
Injectivity: Phi is injective on words, and by Theorem D words are
chains. rho-preservation is the parenthetical above.

(3). Blocked means e_{r-1} <= delta_3(r) at the shifted class, i.e.
E_{r-2} = (E + delta_3(r)) - e_{r-1} >= E; the single i = r-1 term
of rho's word formula already gives rho >= 2^{E_{r-2}} >= 2^E. For
r = 1 there is no prefix and the (shifted) last letter is
E + delta_3(1) = E + 1 >= 2 > delta_3(1) = 1: no blocked chains. QED.

**Theorem S+.** "<=": apply S.1 to a minimizing chain of the realized
(r, E, +1) class; its Phi-image realizes (r, E + delta_3(r), -1) with
the same rho, so the target class is realized and
mu_- <= mu_+(r, E).

">=": let rho* be any element of S_-(r, E + delta_3(r)). If its
chain is unblocked, Phi^{-1} places rho* in S_+(r, E), so
rho* >= mu_+(r, E). If blocked (possible only for r >= 2), S.3 gives
rho* >= 2^E, while positivity on the +1 side bounds every element of
S_+(r, E): the margin identity rho = 2^E - 3^r v_0 with v_0 >= 1
gives rho <= 2^E - 3^r < 2^E, so rho* > mu_+(r, E). Either way
rho* >= mu_+(r, E), hence mu_- >= mu_+.

For r = 1 both realized rho-sets equal {1} (rho = 1 identically at
r = 1; realization is the parity condition 2^E == c mod 3), and
delta_3(1) = 1 flips the parity of E to match the flipped sign. QED.

**Corollary B.** mu_+(r, E + delta_3(r)) <= mu_-(r, E) is S.1 applied
to a minimizing -1 chain. Strictness holds iff some chain of
(r, E + delta_3(r), +1) has rho* < mu_-(r, E) -- and such a chain
cannot be unblocked, since unblocked chains descend to S_-(r, E) with
the same rho, contradicting minimality; so strictness is exactly a
BLOCKED undercut. By S.3 a blocked undercut forces
mu_-(r, E) > rho* >= 2^E: only HIGH classes (mu_- > 2^E) can carry
one.

*Congruence pinning of candidates.* A candidate rho* satisfies the
completion congruence at its own class,
rho* == 2^{E + delta_3(r)} (mod 3^r), and
2^{E + delta_3(r)} == -2^E (mod 3^r) by Lemma L(ii); while
mu_-(r, E) == -2^E (mod 3^r) by the completion congruence at
(r, E, -1). So rho* == mu_-(r, E) (mod 3^r): candidates live on the
lattice mu_-(r, E) - t 3^r (t >= 1) intersected with
[2^E, mu_-(r, E)). In particular, on any high class where
mu_-(r, E) - 2^E < 3^r, the candidate set is empty and Direction B
closes there outright -- the mechanism
[[theory/wall/chains/L216_direction_b_confinement/_index|L216]] sharpens (parity
halves the lattice, and the floor rises an octave) and applies.

*Non-vacuity.* High classes exist: the machine census within the
caps r <= 4, E <= 20 finds exactly the 9 listed on the claim page --
the all-ones 1-loop classes E = r are the extreme case, with
mu_- = bar_3(r) > 2^r. So Direction B is a genuine question, not a
vacuous one. QED.
