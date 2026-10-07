---
name: theory/g0_cycles/L349_ccet_order_leverage
desc: |
  L349 (CCET order-leverage theorems at r = 2 and joint moduli):
  Theorem S2 (antipode law) — at r = 2 the discrete log of -3 is
  FORCED, not distributed, killing carry-class fibers by
  multiplicative order alone (S2', S2''); the complete r = 2
  twist-prime XOR classification; and Lemma J1 + Theorem J +
  Corollary J2, the subset-lattice Gauss-sum bound at r >= 3 with
  exact rational sharpness at r = 3. Proved; map: exact
  (3x+1)/2^e steps.
tags: []
sources: []
id: L349
statement: |
  Words, rho(w), and D(w) = 2^{E(w)} - 3^{|w|} as on L375 (letters =
  2-adic exponents of the exact dynamics x -> (3x+1)/2^e). At shape
  r, a divisor m | D sees the cycle equation through the fiber
  counts: boxed, N_rho(r,E,m) = #{words w, |w| = r, E(w) = E, all
  letters >= 1: rho(w) == rho (mod m)}; E-free with n = ord_m(2),
  V_rho(r,m) = #{(x_1..x_{r-1}) in (Z/n)^{r-1}: 3^{r-1} +
  sum_i 3^{r-1-i} 2^{x_i} == rho (mod m)}. A cycle at its cell forces
  rho(w) == 0 (mod m), so zero-fiber emptiness is a kill.
  (S2, antipode law) for odd E >= 5 and any odd m >= 5 dividing
  2^E - 9, with n = ord_m(2): (a) n even forces -3 outside <2>
  (E-free total kill, V_0(2,m) = 0); (b/c) n odd forces
  dlog_2(-3) == E(n+1)/2 (mod n) whenever -3 in <2> — the exact box
  antipode — with closed-form fiber count N_0(2,E,m) = #{a in
  [1, E-1]: a == E(n+1)/2 (mod n)}, the box count of that single
  class. Hence (S2') ord_m(2) >= E-1 implies N_0(2,E,m) = 0, and
  (S2'') the full modulus d = 2^E - 9 is killed with the size
  argument relocated into ord_d(2) >= E (2^{E-1} - 1 < d). The (SB)
  core at r = 2 is closed: the dlog is FORCED, not distributed.
  (XOR, complete r = 2 twist-prime classification) a prime p >= 5
  with 9 in <2> is a total kill (-3 not in <2>) IFF
  (3 in <2>) XOR (ord_p(2) even); the hypothesis 9 in <2> is
  load-bearing (p = 31 violates without it).
  (J1 + J + J2, subset-lattice Gauss-sum bound) for odd SQUAREFREE
  m = p_1...p_k coprime to 3 and r >= 3 (both hypotheses
  load-bearing; the bound FAILS at r = 2), with m_S, n_S = ord_{m_S}(2)
  over subsets S of the prime set and
  G_S = n_S SUM_{T subseteq S} (-1)^{|S-T|} m_T/n_T >= 0:
  |V_rho(r,m) - n^{r-1}/m| <= (1/m) SUM_{S nonempty}
  (n/n_S)^{r-1} n_S G_S^{(r-1)/2} (k = 1 is the single-prime
  special case); (J2) SUM_{S nonempty} G_S^{(r-1)/2}/n_S^{r-2} < 1
  implies every residue class mod m is a complete-count value; the
  bound is sharp with exact rational equality at r = 3
  (m = 35, 77, 385). [map: exact (3x+1)/2^e steps]
status: proved
tier: 0
depends_on: [L375]
created: 2026-07-24T12:20:00Z
updated: 2026-10-07T20:43:16Z
---

# theory/g0_cycles/L349_ccet_order_leverage

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L349_ccet_order_leverage/_proof|_proof]]: Proofs of L349: the antipode law S2 with S2' and S2''
(parity of the forced discrete log), the complete r = 2 twist-prime
XOR classification (the order-2 element of a cyclic group), and the
subset-lattice Gauss-sum bound J1/J/J2 (exact-support second
moments plus the multiply-by-2 orbit argument), with the r >= 3 and
squarefree hypotheses shown load-bearing.

[[theory/g0_cycles/L349_ccet_order_leverage/evidence/_index|evidence/]]: Machine evidence for L349, exact integers and rationals: every S2
clause against direct box counts over the odd divisors of 2^E - 9,
the XOR classification over every prime with 9 in <2> in range
(full mode reproduces the 30,611-prime census below 500,000), the
exact-integer Ramanujan-sum J1(ii) second moment, the Theorem J
bound at r = 3 and r = 5, the three exact r = 3 sharpness
equalities, and the r = 2 failure of the bound.

***

**Significance.** In the word notation of
[[theory/g0_cycles/L375_c1_kernel/_index|L375's C1 kernel]] — letters, the
carry sum rho(w), and D(w) = 2^{E(w)} - 3^{|w|} — at shape r the cycle
equation D(w) x = rho(w) reads,
at any divisor m | D, as rho(w) == 0 (mod m): a cell dies at m as
soon as its zero fiber is empty. This claim is the arithmetic of that
kill at r = 2 and the analytic form of it at r >= 3. S2 closes the
r = 2 story: for divisors of 2^E - 9 the candidate discrete log of
-3 is not a random target that equidistribution must find — it is
FORCED to the single box antipode E(n+1)/2 mod n, so order leverage
alone (S2', and S2'' at the full modulus with the archimedean input
relocated into ord_d(2) >= E, transparently) empties the fiber. The
XOR classification turns the r = 2 twist-prime kill into a complete
two-bit criterion. At r >= 3 pointwise forcing provably cannot
extend, and Theorem J supplies the correct replacement: a
subset-lattice Gauss-sum bound on the deviation of every fiber count
from its density, with J2 the populated-fiber criterion that
[[theory/g0_cycles/L367_rc0_statement/_index|RC-0]]'s (U7) clause
consumes, as its (U5) clause consumes S2 — S2 kills the r = 2
conductor family, J certifies which complete fibers at r >= 3 are
provably populated (no false kills).

**Riders, all binding.** S2''s "no size argument" reading is
oversold as a slogan: the archimedean input is relocated into
ord_d(2) >= E via 2^{E-1} - 1 < d, transparently, not eliminated.
The XOR hypothesis 9 in <2> is load-bearing (p = 31 violates the
criterion without it). In J1/J/J2 both r >= 3 and squarefreeness are
load-bearing and must travel with any restatement — the bound FAILS
at r = 2 (S2 is exactly the regime where the pointwise law replaces
it), and the exponent split in the proof needs (r-3)/2 >= 0.

**How to verify.** [_proof.md](_proof.md) is elementary and
self-contained: S2 is two lines of parity on 2t == E (mod n); the
XOR classification is the location of the order-2 element -1 in the
subgroup lattice of a cyclic group; Theorem J is additive characters
plus CRT support decomposition plus an exact second moment (J1(ii):
sum over exact-support c of |A_c|^2 = n_S G_S, which also proves
G_S >= 0) plus the multiply-by-2 unit-orbit bound |A_c|^2 <= G_S.
`evidence/main.py` re-verifies in exact arithmetic (integers and
rationals; no floats): every S2 clause against direct box counts,
the XOR criterion over every prime with 9 in <2> in range (full
mode reproduces the 30,611-prime census below 500,000 with zero
failures), the J identities and bound for a battery of squarefree
moduli, and the three exact sharpness equalities. ~0.2 s quick,
~0.5 s full.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this claim as
the conductor-sieve arithmetic of the area: which cells a divisor of D
can kill outright, and which fibers are provably populated]].

**Standing.** Recorded by its author (tier 0): proofs
self-contained in [_proof.md](_proof.md), evidence green in both
modes, awaiting an independent adversarial pass. On 2026-10-07 the
statement's Theorem J gloss was corrected from "the single-prime
Lemma-B special case" to "the single-prime special case": no page
this card or its proof cites locates a Lemma B, and the k = 1 reading
is Theorem J itself with the one nonempty subset S = {p_1}.

## Roadmap

The proved theorems, their binding riders, and the green evidence are
recorded in the prose above. The one open item is the standing itself:

- [ ] Tier 0, author-recorded: awaiting an independent adversarial
  pass.

**Next:**

1. Independent fresh-context adversarial verification — S2 and J2
   are consumed by
   [[theory/g0_cycles/L367_rc0_statement/_index|RC-0]]'s (U5) and (U7)
   clauses respectively, so the tier-1 pass is due before that chain
   leans on them.
