---
name: theory/wall/chains/L245_direction_b_closure_r5/_proof
desc: |
  Proof of L245: Lemma Q (one odd lattice) from oddness and the
  level-0 congruence; Lemma R (last-letter reading) by the backward
  walk's 3-adic depth induction; Theorem V (exact V-table) from
  Lemma R plus a prefix-cap exactness argument; Theorem W by
  parity of the last letter plus all-ones prefix mass; Theorem B
  by V-thresholding plus the strip census; Theorem X by exact
  window arithmetic and two complete peel certificates; assembly
  with the r <= 2, bar, and non-very-high closures.
tags: []
sources: []
created: 2026-07-23T20:30:00Z
updated: 2026-10-07T21:09:23Z
---

# theory/wall/chains/L245_direction_b_closure_r5/_proof

[[theory/wall/chains/L245_direction_b_closure_r5/_index|..]]

***

Conventions as on the claim page: q = 3, INTO-1 odd chains, ORBIT
words, full extraction, margin identity 2^E - 3^r v_0 = c rho,
delta_3(r) = 3^{r-1}, bar_3(r) = 3^r - 2^r. Direction B of C2'b (the
frame is L213's shift theorem) is the assertion that no blocked chain
of (r, E + delta_3(r), +1) has rho* < mu_-(r, E); by the confinement
theorems (L216) it is open exactly on very-high (mu_- > 2^{E+1})
non-bar realized -1 classes at r >= 3 other than (4, 6) and (4, 8),
which L216 closes by window lattice. The proof closes that residual
for r <= 5 by making the candidate set per class finite and then
empty.

## Lemma Q (one odd lattice, spacing 2 3^r)

On any realized (r, E, -1) class, every realized rho and every
blocked-undercut candidate rho* (a blocked chain value at
(r, E + delta_3(r), +1)) is odd and congruent to -2^E mod 3^r; hence
all of them lie in one residue class mod 2 3^r, and every candidate
below mu_-(r, E) has the form mu_-(r, E) - 2 3^r t with t >= 1.

*Proof.* Oddness of rho on both classes is L216's oddness lemma. The
level-0 congruence (C2'a, L186) on the -1 class gives
rho == -2^E (mod 3^r); on the +1 partner class it gives
rho* == 2^{E + delta_3(r)} (mod 3^r), and 2^{delta_3(r)} == -1
(mod 3^r) (the half-order fact, L213), so rho* == -2^E (mod 3^r) as
well. Two odd integers in a common class modulo the odd modulus 3^r
differ by a multiple of 2 3^r. QED.

The lemma sharpens the naive candidate spacing twice: from 3^r to
2 3^r by oddness, and (below, Theorem W) the window anchor rises from
2^E to the sharpened floor.

## Lemma R (the last letter is read only mod 2 3^{r-1})

Fix a prefix P = (e_0, ..., e_{r-2}) and a sign c. Whether the word
(P, e_last) is realized — i.e. the backward walk from v_r = 1 has
every step integral — depends on e_last only through 2^{e_last} mod
3^r; equivalently the verdict is invariant under
e_last -> e_last + 2 3^{r-1}, since ord(2 mod 3^r) = 2 3^{r-1} (the
attainment order fact, L185). Moreover rho(P, e_last) = rho(P): rho
never reads the last letter.

*Proof.* The backward walk computes v_{r-1} = (2^{e_last} - c)/3 and
then v_j = (2^{e_j} v_{j+1} - c)/3 for j = r-2, ..., 0. Positivity
and oddness of every v_j are automatic: mod 2,
3 v_j = 2^{e_j} v_{j+1} - c == -c == 1 (the letters are >= 1, so the
power of 2 is even), and v_j >= 1 by downward induction. So the
verdict is exactly the conjunction of the r - 1 integrality conditions
2^{e_j} v_{j+1} == c (mod 3) for j = r-2, ..., 0, together with
3 | 2^{e_last} - c. The condition at step j reads v_{j+1} mod 3 only;
and for fixed e_j, v_j mod 3^k is a function of v_{j+1} mod 3^{k+1}
(from 3 v_j = 2^{e_j} v_{j+1} - c, reading both sides mod 3^{k+1}).
Walking j from r-2 down to 0, the deepest datum consumed is v_{r-1}
mod 3^{r-1}, which is determined by 2^{e_last} mod 3^r via
3 v_{r-1} = 2^{e_last} - c. So the whole verdict is a function of
2^{e_last} mod 3^r. The rho clause is immediate from the definition:
rho = sum_i 3^{r-1-i} 2^{E_{i-1}} involves only E_{-1}, ..., E_{r-2},
partial sums of the prefix. QED.

## Theorem V (the exact V-table: mu is eventually periodic)

For r >= 2 and m in Z/(2 3^{r-1}), say a prefix P COMPLETES at m if
(P, e_last) is realized at c = -1 for one — hence, by Lemma R, every —
e_last >= 1 with e_last == m - E_{r-2}(P) (mod 2 3^{r-1}). Put
V(r, m) = min{rho(P) : P completes at m} (+infinity if none). Then for
every E with E == m (mod 2 3^{r-1}):

1. every realized (r, E, -1) chain has rho >= V(r, m); in particular
   mu_-(r, E) >= V(r, m);
2. if 2^E > V(r, m), the class IS realized and mu_-(r, E) = V(r, m)
   exactly.

The table is finitely computable and exact: enumerating prefixes with
E_{r-2}(P) <= 24 suffices at r <= 5, because any other prefix has
rho(P) >= 2^{E_{r-2}} > 2^24 > V_max(r) (executed maxima
V_max(3) = 329, V_max(4) = 2011, V_max(5) = 8807, all < 2^14), so it
can improve no entry. At r = 3, 4, 5 every residue is witnessed
(18/18, 54/54, 162/162).

*Proof.* (1) A realized chain of the class is (P, e_last) with
e_last = E - E_{r-2}(P) >= 1; its realization says P completes at m,
so rho = rho(P) >= V(r, m). (2) Let P* attain V(r, m). Since
rho(P*) >= 2^{E_{r-2}(P*)} (the top term of rho alone), the
hypothesis 2^E > V(r, m) = rho(P*) forces
e_last := E - E_{r-2}(P*) >= 1, and e_last == m - E_{r-2}(P*)
(mod 2 3^{r-1}); by Lemma R the word (P*, e_last) is realized, giving
mu_-(r, E) <= V(r, m); with (1), equality. Exactness of the
enumeration: every prefix term of rho is positive, so
rho(P) >= 2^{E_{r-2}(P)}; a prefix beyond the cap has
rho(P) > 2^24 > V_max(r) >= every tabled value and improves nothing.
QED.

*Remark (the mu table in closed form).* At r <= 5 the -1-side class
minima are the explicit eventually periodic function
mu_-(r, E) = V(r, E mod 2 3^{r-1}) for all 2^E > V; by Direction A
(L213), mu_+(r, E) = mu_-(r, E + delta_3(r)) is likewise closed-form.
The r = 6 column of the same table is
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]]'s.

## Theorem W (sharpened blocked floor)

Every blocked chain of (r, E + delta_3(r), +1) has
rho* >= 2^{E+1} + 3^r - 3 2^{r-1}.

*Proof.* Blocked means e_{r-1} <= delta_3(r) (L213's blocked
characterization); the last letter of a +1 chain is even (L216's
parity lemma) and delta_3(r) is odd, so e_{r-1} <= delta_3(r) - 1,
whence E_{r-2} >= (E + delta_3(r)) - (delta_3(r) - 1) = E + 1. In
rho* = sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}}, every prefix partial sum
satisfies E_{i-1} >= i (letters are >= 1), so

rho* >= sum_{i=0}^{r-2} 3^{r-1-i} 2^i + 2^{E_{r-2}} >=
(bar_3(r) - 2^{r-1}) + 2^{E+1} = 2^{E+1} + 3^r - 3 2^{r-1}.

QED.

The gain over the bare parity floor 2^{E+1} (L216) is the all-ones
prefix mass 3^r - 3 2^{r-1}; it is what empties three of the six
windows below.

## Theorem B (very-highness is E-bounded; the complete census, r in {3, 4, 5})

If a realized (r, E, -1) class with r in {3, 4, 5} is very-high
(mu_- > 2^{E+1}), then 2^E <= V(r, E mod 2 3^{r-1}), hence
E <= log2 V_max(r) — explicitly E <= 8 (r = 3), E <= 10 (r = 4),
E <= 13 (r = 5). Consequently the direct census of the strip E <= 48
is complete for ALL E, and the very-high classes at r <= 5 are
exactly:

- bar-attaining: (3, 3), (4, 4), (5, 5) (mu_- = bar_3(r), the
  all-ones classes);
- non-bar: (4, 6) mu = 179, (4, 8) mu = 635, (5, 7) mu = 601, (5, 9)
  mu = 2161, (5, 10) mu = 2621, (5, 11) mu = 4999 (minimal INTO-1
  ORBIT words (3,1,1,1), (5,1,1,1), (3,1,1,1,1), (5,1,1,1,1),
  (2,5,1,1,1), (1,7,1,1,1); all six forward-replay to 1 in the
  evidence).

*Proof.* If 2^E > V(r, m) then mu_- = V(r, m) < 2^E < 2^{E+1}
(Theorem V(2)): not very-high. So very-high forces
2^E <= V(r, m) <= V_max(r), and V_max(3) = 329 < 2^9,
V_max(4) = 2011 < 2^11, V_max(5) = 8807 < 2^14. The strip census
(E <= 48, far beyond 13) lists exactly the nine classes above. QED.

The restriction to r in {3, 4, 5} is essential as stated: the bound
runs through the executed table maxima, which exist per r. Nothing
here bounds very-highness at general r; that is exactly what makes
C2'b at each further r a fresh finite procedure (run at r = 6 by
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]]) rather than a corollary.

## Theorem X (closure of the six)

On each of the six very-high non-bar classes, no blocked chain of
(r, E + delta_3(r), +1) has rho* < mu_-(r, E).

*Proof.* Undercut candidates are confined by Lemma Q (odd, == -2^E
mod 3^r), Theorem W (rho* >= 2^{E+1} + 3^r - 3 2^{r-1}), and
rho* < mu_-. Exact arithmetic per class:

- (4, 6): floor = 128 + 81 - 24 = 185 > 179 = mu_-. Window EMPTY.
- (4, 8): candidates == 149 (mod 162); the points 149, 311, 473, 635
  meet [569, 635) nowhere. EMPTY.
- (5, 7): candidates == 115 (mod 486); the points 115, 601 meet
  [451, 601) nowhere. EMPTY.
- (5, 10): candidates == 191 (mod 486); 2135 falls below the floor
  2243, and the next lattice point is 2621 = mu_-. EMPTY.
- (5, 9): the single candidate in [1219, 2161) is 1675 (its lattice
  predecessor 1189 falls below the Theorem W floor). 1675 is not a
  word value: 1675 - 81 = 1594; the greedy 2-adic peel reads
  E_0 = v_2(1594) = 1 (subtract 2 * 27 = 54), E_1 = v_2(1540) = 2
  (subtract 4 * 9 = 36), E_2 = v_2(1504) = 5 (subtract 32 * 3 = 96),
  E_3 = v_2(1408) = 7 (subtract 128), leaving remainder 1280 != 0.
  Dead.
- (5, 11): the single candidate in [4291, 4999) is 4513. The peel
  reads E_0 = 4 (subtract 16 * 27 = 432), E_1 = 5 (subtract
  32 * 9 = 288), E_2 = 7 (subtract 128 * 3 = 384), E_3 = 8 (subtract
  256), leaving 3072 != 0. Dead.

PEEL COMPLETENESS (why "peel fails" means "not a word value for any
E, any sign"): in rho - 3^{r-1} = sum_{i=1}^{r-1} 3^{r-1-i}
2^{E_{i-1}} the exponents E_0 < E_1 < ... strictly increase and the
3-power coefficients are odd, so the term of minimal 2-adic valuation
is unique and E_0 = v_2(rho - 3^{r-1}) is forced; subtracting it and
iterating forces every E_i in turn (L212's peeling). If any step
fails — non-increasing valuation, exponent below 1, negative
remainder, nonzero final remainder — then NO word of length r has
value rho. The verdict is independent of E (rho never reads e_{r-1},
Lemma R) and of sign (rho is sign-free data). QED.

## Assembly (uncapped closure at r <= 5)

**Direction B of C2'b holds on every realized (r, E, -1) class with
r <= 5 — all E, no cap. Combined with Direction A (L213's equality
theorem on every realized +1 class), the mu-shift identity C2'b holds
at q = 3 on every realized class with r <= 5, in both directions,
uncapped.**

*Proof.* Take a realized (r, E, -1) class with r <= 5. If r <= 2, the
r <= 2 closure of L216 applies. Else if mu_- = bar_3(r), the
bar-attaining closure of L216 applies. Else if mu_- <= 2^{E+1}, the
non-very-high closure of L216 applies. Otherwise the class is
very-high non-bar; by Theorem B it is one of the six, and Theorem X
closes it. Every case is uncapped in E. QED.

## The residual and its shape

C2'b as posed remains open exactly at r >= 6 relative to this page:
nothing at r >= 6 is checked in this claim's evidence (fence). But the
residual changed shape here: by Lemma R and Theorem V the question at
each fixed r is a FINITE procedure — build the exact V-table (period
2 3^{r-1}, prefix cap justified against V_max), census the strip
E <= log2 V_max(r), close the finitely many very-high non-bar classes
by floor, spacing, and peel; a candidate surviving all three would be
tested by exact cascade at the +1 partner, and a realized survivor
would be a certified C2'b counterexample. That procedure is run at
r = 6 — with all five windows closed and the cascade branch never
reached — by [[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]], which also
holds the live r >= 7 frontier.
