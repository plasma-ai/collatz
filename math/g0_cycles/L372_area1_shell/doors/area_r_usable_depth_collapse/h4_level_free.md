---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/h4_level_free
title: The finite tie datum is level-free; (H4) can be deleted
desc: |
  Candidate proof (tier 0): the selector's valuation obligation is
  level-free — if m >= 3, or m = 2 with a_j >= 2, TieOK(r,j,A) holds
  for every threshold A >= 2 with the two block valuations exactly p_r
  and 2p_r and the last-term floor strictly larger; in the one
  uncovered pattern (m = 2, a_j = 1) the printed (H4) is proved FALSE
  whenever the size leg gives 3A <= q_j − 2, and the selector's
  conclusion survives anyway (E_tau < b makes the u_1 = b branch
  vacuous; the u_1 = u_2 tie is letter-invalid), so the selector
  theorem is valid with (H4) deleted, its hypotheses reduced to
  (W)/(G)/coprimality. Never asserts H4 holds. Checker:
  evidence/depth_free/h4_level_free_check.py.
tags: []
sources: []
created: 2026-07-30T17:33:52Z
updated: 2026-07-30T17:33:52Z
---

# The finite tie datum is level-free; (H4) can be deleted

**Standing: author-recorded, tier 0, audit open.** Candidate proof awaiting
adversarial audit. Consumes L618's continuant recurrence and the (S1)/(S2)
package at their live tier-0 candidate standing; mints nothing.

## Statement

Use the notation of `selector_theorem.md`. Let r >= 3, j >= r+2, m = j−r, and
assume W1: N_r = p_{r+1} − 3p_r − 21 >= 0 (equivalently a_{r+1} >= 3 with the
displayed slack).

(i) If m >= 3, or m = 2 with a_j >= 2, then TieOK(r,j,A) — hypothesis (H4) —
holds for **every** threshold A >= 2. Whenever the tie slice is active the two
block valuations are exactly

    v_2(X_{s,d}) = p_r,     v_2(X_{s,d} + eps D_r 2^{p_r} 3^{q_j-1-t}) = 2 p_r,

and the last-term floor E_tau − 1 − b is strictly larger than 2 p_r.

(ii) The only pattern not covered is m = 2, a_j = 1; there (H4) **fails**
(not merely escapes the proof) whenever the size leg gives 3A <= q_j − 2,
because E_tau − 1 − b = 1 − l_{r+1} − p_r < 0 while A + 2 <= tau.

(iii) **Selector-repair corollary.** The selector's required nonvanishing holds
in case (ii) anyway: E_tau < b forces u_1 <= u_3 < b, so the u_1 = b branch that
(H4) exists to handle is *vacuous*, and u_1 = u_2 is letter-invalid (it forces
adjacent seams, signs (+1,−1), and a middle letter 1 that the two moves reduce
by 2). Hence the first defect is the unique term of least 2-valuation. **The
selector theorem is valid with (H4) deleted**, provided its F_0 proof uses this
low-slice branch in case (ii) and (i)'s valuation argument otherwise.

## Proof skeleton (full argument in the staged dossier)

1. W1 gives p_{r+1} >= 3p_r + 21, hence a_{r+1} >= 3 and p_{r+1} > 2 p_r.
2. Standard words satisfy s_n = s_{n-1}^{a_n} s_{n-2}, so s_n ends with s_{n-2}
   and the last two letters alternate: (2,1) for even n >= 2, (1,2) for odd
   n >= 3.
3. Every s_j with j >= r+2 begins with s_{r+1} s_r (when a_{r+2} >= 2 this uses
   that s_{r+1} = s_r^{a_{r+1}} s_{r-1} itself begins with s_r). At the seam
   s_* = q_{r+1} + q_r − 1 the prefix is s_{r+1}s_r minus its final letter, so
   E_{s_*} = b+1 for r even and b for r odd; the neighbouring jump is 2, so
   exactly one of {b, b+1} is a height and u(s,d) = b has the **unique global**
   solution (s_*, sigma) with sigma = (−1)^{r+1}.
4. Under (i), s_j also begins with s_{r+1}s_r s_r, and the same argument at
   t_* = q_{r+1} + 2q_r − 1 makes u(t,d) − b = p_r uniquely solvable.
5. Modulo 2^{p_{r+1}} every B_n = 2^{a_n p_{n-1}} vanishes and only the t = 0
   term of H_n survives, so A_n = 3^{q_{n-2}} H_n ≡ 3^{q_n − q_{n-1}}; the
   telescope from K_{r,r+1} = 1 gives **K_{r,j} ≡ 3^{q_j − q_{r+1}}
   (mod 2^{p_{r+1}})**.
6. Hence X = sigma(K − 3^{q_j−q_{r+1}} + 2^{p_r} 3^{Q_1}) has v_2 exactly p_r,
   and in Y the two 2^{p_r}3^{Q_1} terms cancel exactly (because q_r + Q_2 = Q_1),
   leaving v_2(Y) = 2 p_r since p_{r+1} > 2 p_r. Neither block vanishes.
7. The three floor cases give E_tau − 1 − b >= p_{r+1} − p_r − 1, p_{r+1} − 1,
   and 2p_{r+1} + p_r − 2q_r − 1 respectively, each > 2 p_r by W1.
8. Case (ii) and the repair as stated above.

## Exact check (re-runnable)

    python3 evidence/depth_free/h4_level_free_check.py --output /tmp/h4.json

Independently confirmed on the live ladder: the congruence and both valuations
hold exactly at (6,8), (6,9), (8,10), (8,11), (8,12), (8,13) (v_2(X) = 84,
v_2(Y) = 168 at r = 6; 1054 and 2108 at r = 8); the two shape inventories are
the unique global solutions by exhaustive enumeration over all seams; and the
exception is real on log_2 3 at **(r,j) = (13,15)** with **A = 190555** exactly,
tie active, 3A <= q_j − 2, floor = **−p_13 = −301994**, and (W), (G) both
holding. The low-slice claim was tested level-free: of 498 formal u_1 = u_2 rows
in a 1200-seam window of the level-9 word, all 498 are the adjacent (+1,−1)
pattern and all 498 are letter-invalid.

Controls that must exit nonzero: wrong sign, exception-as-uniform, and
admitting the letter-invalid low-tie rows.

## Fences

Valuation witness only: infers no sign, uses no Archimedean heuristic, makes no
descent, census, or universal-gcd claim; does not address (W)-depth existence,
(G), or conductor coprimality. It does **not** claim the printed (H4) predicate
is true in the low slice — it proves it false there and repairs the consequence.

**Provenance.** ATTACK 2.9; independently re-derived step by step and
re-checked against `s1_size_lemma.md`'s A_n/B_n and `selector_theorem.md`'s
A-rule by CONVERGE 2.9. Tier 0.
