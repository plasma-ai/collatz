---
name: theory/wall/chains/L214_vr1_kill/_proof
desc: |
  Proof of L214 (VR1 kill): Lemma M by the lifting-the-exponent
  valuation v_3(2^{3^{r-1}} + 1) = r and the margin identity;
  Lemma A by peeling uniqueness and the explicit start-value
  formula; Theorem K1 by combining the collapse, the anchor
  witnesses, the L213 shift with Lemma M's negation face, and
  fringe finiteness; Theorem K2 by direct word arithmetic with
  t-independence of tower levels 1-3; Lemma Q by CRT from the
  collapse pin and the completion congruences.
tags: []
sources: []
created: 2026-07-23T20:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/chains/L214_vr1_kill/_proof

[[theory/wall/chains/L214_vr1_kill/_index|..]]

***

Notation as on the claim page; the peel, the realization tower, and
the collapse are [[theory/wall/chains/L212_chain_structure_theorem/_index|L212]]
Theorems D, T, V; the shift isomorphism and Lemma L are
[[theory/wall/chains/L213_last_letter_shift/_index|L213]].

**Blind bar bound.** In rho's word formula
rho = sum_i 3^{r-1-i} 2^{E_{i-1}}, every letter is >= 1, so
E_{i-1} >= i termwise and rho >= sum_i 3^{r-1-i} 2^i = 3^r - 2^r
= bar_3(r), with equality iff the first r - 1 letters are all 1.
Word arithmetic; no sign enters.

**Lemma M.** *Integrality and exact 3-valuation.* By the
lifting-the-exponent lemma at p = 3 (applicable since 3 | 2 + 1 and
the exponent 3^{r-1} is odd),
v_3(2^{3^{r-1}} + 1) = v_3(2 + 1) + v_3(3^{r-1}) = 1 + (r - 1) = r.
So 3^r divides 2^{delta_3(r)} + 1 exactly: u_r is an integer and
3 nmid u_r.

*Transport.* The Phi-partner is realized at (r, E + delta_3(r), -c)
with the SAME rho ([[theory/wall/chains/L213_last_letter_shift/_index|L213]]
Theorem S), so its margin identity reads
2^{E + delta_3(r)} - 3^r v_0' = -c rho. Substituting
2^{delta_3(r)} = u_r 3^r - 1:
3^r v_0' = 2^E (u_r 3^r - 1) + c rho
= u_r 3^r 2^E - (2^E - c rho) = 3^r (u_r 2^E - v_0). Divide by 3^r.
QED.

**Corollary M2.** For k <= E, 2^k | 2^E kills the u_r 2^E term:
v_0' == -v_0 (mod 2^k). QED.

**Corollary M3.** Immediate from the identity read mod 3^j; the data
(u_r, 2^E) depend only on (r, E). QED.

**Lemma A.** *Uniqueness.* rho = bar_3(r) forces the all-ones prefix
(equality case of the blind bar bound), and by Theorem D words are
chains: the class's bar-attainer, when it exists, is the single word
(1, ..., 1, E - r + 1).

*Residue.* v_0 = (2^E - c bar_3(r))/3^r and 2^E == 0 (mod 2^k) for
k <= E give v_0 == -c 3^{-r} bar_3(r) (mod 2^k) -- independent of E.
For k <= r: bar_3(r) = 3^r - 2^r == 3^r (mod 2^k), so
3^{-r} bar_3(r) == 1 and x*_c == -c (mod 2^k). Exact negativity
x*_+ + x*_- == 0 (mod 2^k) is the c-flip in the formula.

*Attainment (both APs nonempty at every r).* c = -1: for
s == 0 (mod 2 delta_3(r)) = ord(2 mod 3^r) t, the candidate start
value v_0 = 2^r (2^s - 1)/3^r + 1 is an integer (3^r | 2^s - 1
because the order divides s), and the word (1, ..., 1, s + 1) at
E = r + s passes the realization tower at c = -1: relative to the
1-loop word (1, ..., 1) (realized: v = 1 maps to (3 - 1)/2 = 1),
adding s to the last letter adds s to every suffix sum S_i, and
s == 0 (mod ord(2 mod 3^{r-i})) at every level (each level's order
2 * 3^{r-i-1} divides 2 * 3^{r-1}), so every level's congruence is
unchanged. Its rho is bar_3(r) (all-ones prefix) and the margin
identity pins E = r + s == r (mod 2 delta_3(r)) -- the full -1
attainment AP. c = +1: the attainment AP
E == r + delta_3(r) (mod 2 delta_3(r)) is the terrain of L185, and
it also follows from the -1 side just proved: the -1 bar-attainer
at E = r + s (t >= 1) has last letter
s + 1 >= 2 delta_3(r) + 1 > delta_3(r), so it is UNBLOCKED as a
chain of its own class and descends under Phi^{-1} to a realized
+1 chain at E = r + s - delta_3(r) == r + delta_3(r)
(mod 2 delta_3(r)) with the same rho = bar_3(r) -- a +1
bar-attainer on the +1 AP, independently of L185. Each AP is infinite, so every
residue depth k is reached by some attainment class (E >= k). QED.

**Theorem K1.** (1) Theorem V's simplified form at k <= E: reducing
the margin identity mod 2^k (where 2^E vanishes) gives
3^r v_0 == -c rho, i.e. v_0 == -c 3^{-r} rho (mod 2^k): the floor's
input v_0 mod 2^k is a function of (r, rho mod 2^k, c) -- a family
of per-(rho mod 2^k)-coset floors.

(2) Pick an attainment class of (r, c) with E >= k (Lemma A gives
one). Its bar-attainer has rho = bar_3(r) < bar_3(r) + g(x*_c(r, k))
whenever g(x*_c(r, k)) > 0, so F(c; k, g) fails at that witness
unless g(x*_c(r, k)) <= 0. This holds at every r simultaneously,
and for k <= r the anchor residue is the fixed coset -c.

(3) By [[theory/wall/chains/L213_last_letter_shift/_index|L213]] Theorem S the
unblocked chains of (r, E + delta_3(r), -1) are exactly the
Phi-images of the (r, E, +1) chains, rho-preservingly; by
Corollary M2 the image of residue x is -x. So the unblocked
per-residue rho-sets coincide with the source's after negation, and
their minima agree. Separation: every blocked chain has rho >= 2^E
(Theorem S.3), while every +1 chain of the source class has
rho = 2^E - 3^r v_0 <= 2^E - 3^r < 2^E (v_0 >= 1). Hence on
residues -x with x realized at the source, the blocked mass never
attains the minimum: nu_-(r, E + delta_3(r), -x) = nu_+(r, E, x).
On residues not of that form only blocked mass remains. The
equivalence F(-1; k, g) <=> F(+1; k, g(-.)) away from the corner is
this equality read across all classes of the band.

(4) E < k forces r <= E <= k - 1, and each (r, E, c) class is
finite (words of r positive letters summing to E). So the fringe is
a finite set and any floor restricted to it is a finite conjunction
of closed integer inequalities. QED.

**Theorem K2.** *rho formulas.* In ORBIT order,
rho(W_t) = 3^3 2^0 + 3^2 2^{2t} + 3^1 2^{2t+1} + 3^0 2^{2t+9}
= 27 + (9 + 6 + 512) 2^{2t} = 27 + 527 2^{2t};
rho(S_t) = 27 + 9 2^{2t+5} + 3 2^{2t+6} + 2^{2t+7}
= 27 + (288 + 192 + 128) 2^{2t} = 27 + 608 2^{2t}. The gap is
(608 - 527) 2^{2t} = 81 2^{2t} = 3^4 2^{2t} -- one mod-3^4 step.

*Realization for every t (i).* Tower levels i = 1, 2, 3 involve
only the suffixes (1, 8, 26), (8, 26), (26) of W_t and
(1, 1, 1), (1, 1), (1) of S_t -- t-independent; they hold (finite
verification, instantiated by the machine leg). Level 0 carries the
t-dependence and cancels: for W_t at c = +1 the condition
2^{2t+35} == rho(W_t) (mod 81) reduces (2^{2t} invertible mod 81)
to 27 (4^t - 1) == 0 (mod 81), i.e. 4^t == 1 (mod 3) -- always
true; for S_t at c = -1, 2^{2t+8} == -rho(S_t) (mod 81) reduces to
54 * 4^t == -27 (mod 81), i.e. 2 == -1 (mod 3) -- always true.

*Blockedness (ii).* W_t's last letter is 26 <= delta_3(4) = 27, and
W_t's class (4, 2t + 35) is the Phi-partner of (4, 2t + 8).

*Start values and match depth (iii).* From the margin identity,
81 v_0(S_t) = 2^{2t+8} + rho(S_t) = (256 + 608) 2^{2t} + 27
= 27 (32 * 2^{2t} + 1), so v_0(S_t) = (2^{2t+5} + 1)/3 -- the r = 1
minus-family value, whose chain rides the 1-loop three times (word
(2t + 5, 1, 1, 1)). Mod 2^{2t+1}: 81 v_0(W_t) =
2^{2t+35} - 27 - 527 2^{2t} == -27 - 2^{2t}, and
81 v_0(S_t) = 27 (2^{2t+5} + 1) == 27, so
81 (v_0(W_t) + v_0(S_t)) == -2^{2t} == 2^{2t} (mod 2^{2t+1});
since 81 2^{2t} == 2^{2t} (mod 2^{2t+1}) (81 odd, 80 2^{2t} == 0),
v_0(W_t) + v_0(S_t) == 2^{2t} (mod 2^{2t+1}): the pair matches
under negation mod 2^{2t} and fails at 2^{2t+1} -- depth exactly 2t.

*(iv) and (v).* At t = 1, 2, 3 the source classes (4, 10), (4, 12),
(4, 14) lie inside the enumeration caps; fresh enumeration verifies
rho(S_t) is the per-residue minimum at its residue mod 2^{2t}
(CAP-FENCED: t <= 3 only), and rho*_t < rho(S_t) exhibits the
per-residue failure. The class minima mu_-(4, 10) = 1325,
mu_-(4, 12) = 197, mu_-(4, 14) = 221 all sit below rho*_t
(2135, 8459, 33755), so no witness touches the class-min form. QED.

**Lemma Q.** Fix a doubly-realized cell: (r, E, -1) source chains
with v_0 == x (mod 2^k), blocked +1 chains of (r, E + delta_3(r))
with v_0' == -x (mod 2^k), both nonempty, k <= E. Mod 2^k: the
source margin identity gives rho = 3^r v_0 - 2^E == 3^r x (E >= k);
the partner's gives rho* = 2^{E + delta_3(r)} - 3^r v_0'
== -3^r (-x) = 3^r x. Mod 3^r: the completion congruence (tower
level 0) gives rho == -2^E at the source, and
rho* == 2^{E + delta_3(r)} == -2^E by
[[theory/wall/chains/L213_last_letter_shift/_index|L213]] Lemma L(ii). By CRT
both populations lie in one residue class mod 3^r 2^k, so any
offset between their minima is an exact multiple of 3^r 2^k. K2's
gap 3^4 2^{2t} at depth k = 2t is exactly one step. The census of
offset signs (3 negative cells in caps, all K2 hits) is machine
enumeration, not part of the lemma. QED.
