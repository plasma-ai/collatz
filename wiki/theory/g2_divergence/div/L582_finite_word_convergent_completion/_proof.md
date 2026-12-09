---
name: theory/g2_divergence/div/L582_finite_word_convergent_completion/_proof
desc: |
  Proof of L582: the carry-unit congruence, the primitive-root
  order induction (with the evenness step displayed), the
  bijection step through L260(T1), and the tail-score preservation
  of displayed pd certificates.
tags: []
sources: []
created: 2026-07-29T21:15:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/div/L582_finite_word_convergent_completion/_proof

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|..]]

***

Notation as in the statement: u a binary word of length N with O >= 1
ones, c_u its affine carry, T_u(x) = (3^O x + c_u)/2^N the composed
affine step.

**(i) The carry is a unit mod 3.** Write the one-positions of u in
order. The LAST one-position j* has O(j*) = O - 1, so it contributes
3^0 · 2^{j*} = 2^{j*}; every earlier one-position j has O(j) < O - 1
and contributes a positive power of 3. Hence
c_u ≡ 2^{j*} ≢ 0 (mod 3).

**(ii) 2 is a primitive root mod 3^O.** The order of 2 mod 3 is 2.
Claim: v_3(4^{3^{k-1}} − 1) = k exactly, for k >= 1. Base k = 1:
4 = 1 + 3. Induction: if 4^{3^{k-1}} = 1 + a·3^k with 3 ∤ a, then
cubing gives

    4^{3^k} = 1 + a·3^{k+1} + a^2·3^{2k+1} + a^3·3^{3k},

and for k >= 1 both 2k+1 >= k+2 and 3k >= k+2, so
4^{3^k} ≡ 1 + a·3^{k+1} (mod 3^{k+2}) with 3 ∤ a. Hence
ord_{3^O}(4) = 3^{O-1}. Now ord_{3^O}(2) divides
phi(3^O) = 2·3^{O-1} and is a multiple of ord_{3^O}(4) =
ord_{3^O}(2)/gcd(2, ord_{3^O}(2)). If ord_{3^O}(2) were odd it would
equal ord_{3^O}(4) = 3^{O-1}, but reducing 2^{3^{O-1}} ≡ 1 mod 3 gives
2^{odd} ≡ 2 ≢ 1 (mod 3) — contradiction. So ord_{3^O}(2) is even,
ord_{3^O}(4) = ord_{3^O}(2)/2, and ord_{3^O}(2) = 2·3^{O-1} = phi(3^O).
(The evenness step is displayed because it is easy to elide.)

**(iii) The completion.** By (i)–(ii) the congruence
2^E ≡ c_u (mod 3^O) is solvable, with solution set an arithmetic
progression of modulus 2·3^{O-1}; adding multiples of the order, take
E >= N + 2 with 2^E > c_u. Then n_E = (2^E − c_u)/3^O is a positive
integer and T_u(n_E) = (3^O n_E + c_u)/2^N = 2^{E−N}. It remains to
check that the T-orbit of n_E actually follows the branch word u — not
only the endpoint. From the definition, 3^O n_E + c_u = 2^E ≡ 0
(mod 2^N) since E >= N. Any x realizing u satisfies
3^O x + c_u ≡ 0 (mod 2^N), whose solution set is a single residue
class mod 2^N (3^O is odd); by
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1) (tier 0,
author-recorded, its kernel declaration retained — its WHAT IS NOT CLAIMED
clause (4) records the parity-vector bijection as folklore) the set of length-N-word-u realizers
is ALSO a single residue class mod 2^N.
(This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)
The realizer class satisfies the congruence, so the two classes
coincide; n_E lies in the congruence class, hence realizes u. Its
endpoint 2^{E−N} (with E − N >= 2) halves to 1, so the orbit converges.

**(iv) Displayed certificates survive.** The completed orbit's parity
word is u followed by E − N >= 2 zeros and then the word (10)^inf of
the terminal 2 → 1 → 2 cycle. For any position j inside u, a tail
one-position at distance k from j contributes 3·1 − 2k to the D3 score
at j, and the first tail one sits at distance >= 2 from the cutoff, so
every tail contribution is 3 − 2k <= −1 < 0. Hence no D3 maximum
displayed inside u moves, and every pd certificate (D3(x_s) =
3 v2(x_s + 1)) recorded inside u remains valid on the completion. ∎

**Consumption note.** Applied to prefixes of the fence schedule
recorded in obstruction (iv) of the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/reset_chain_transience/_index|reset_chain_transience]]
route (cut just after the m-th reset anchor, appending two zeros before
the cutoff tail), this yields for every m a CONVERGENT positive-integer
orbit carrying m genuine depth-0 pd anchors with post-anchor reset
seed 0 and a prior width-1 tame endpoint with S > m/3 — the
transport-depletion verdict recorded there. The author reports
materializing the m = 3 case as an explicit 1281-bit integer with all
three anchors verified pd of depth 0 under the corpus's own D3
classifier, and 1080 consecutive-pd gaps on that orbit satisfying the
reset law exactly; that computation is not retained in the evidence
(whose index lists it as uncommitted authoring corroboration).
