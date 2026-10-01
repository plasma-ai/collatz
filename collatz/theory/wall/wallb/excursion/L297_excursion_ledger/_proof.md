---
name: theory/wall/wallb/excursion/L297_excursion_ledger/_proof
title: Proof of L297 (the excursion ledger)
desc: |
  Proof of L297: EX0 by three one-line facts (anchor fixed point,
  forward absorption, no backward landing on 1) plus the suffix
  argument; EX1 by entry-letter parity mod 3; VF1 by the port
  identity with product > 1; VF2 by the factor cap 10/9 and the
  integer certificate 36^l < 40^l; the census assembly, the m_obs
  exactness flags, and the consumed-premise legs close the page.
tags: []
sources: []
created: 2026-07-24T00:21:26Z
updated: 2026-07-24T00:21:26Z
---

# Proof of L297 (the excursion ledger)

***

Conventions as in the statement: U_c(u) = (3u + c)/2^{v_2(3u + c)}
on odd u, INTO-1 chains w_r -> ... -> w_0 = 1, letters
e_i = v_2(3 w_i + c), loop letter s = v_2(3 + c).

## EX0: the excursion decomposition

Three facts, each one line.

1. **The anchor is a fixed point at both signs.** 3 + c is 4 = 2^2
   at c = +1 and 2 = 2^1 at c = -1, so U_c(1) = 1 with letter
   s = v_2(3 + c): 2 at +1, 1 at -1.
2. **Forward orbits absorb at 1.** If w_i = 1 then
   w_{i-1} = U_c(w_i) = 1: every state shallower than a 1 is 1.
3. **No backward step from x != 1 lands on 1.** A predecessor
   w = 1 of x forces x = U_c(1) = 1.

By (2) the index set { i : w_i = 1 } of any INTO-1 chain is
downward closed — an initial segment {0, ..., r - l} in orbit
order — so the chain is exactly (states u_l, ..., u_1 all != 1
entering 1 at the last step) followed by (r - l) loop steps at
letter s: the factorization exists and is unique, with the
excursion empty (l = 0) exactly on the pure ride. By (3) the
excursion's states never revisit 1 in the middle, so an excursion
of length l is determined by its deep end u = u_l: u is odd, != 1,
with U_c-forward-depth exactly l (U_c^l(u) = 1 and U_c^j(u) != 1
for j < l), and conversely every such u generates one excursion by
forward iteration. That is the bijection.

**Corollary.** Minimizing letter sums over the factorization,
B_1^c(r) = min over realized l <= r of [X_c(l) + s (r - l)], the
l = 0 term being the pure ride at cost s r. The excursion
reduction is an iff:

- If X_+(l) >= 2l at every realized l, every term of the min at
  c = +1 is >= 2l + 2(r - l) = 2r, and the pure ride realizes 2r,
  so B_1^+(r) = 2r for every r.
- If X_+(l) < 2l at some realized l, then at depth r = l the
  decomposition offers X_+(l) < 2l, so B_1^+(l) < 2l.

## EX1: the minus entry bank

A proper entry into 1 at c = -1 is an odd u_1 != 1 with
U_-(u_1) = 1, i.e. 3 u_1 - 1 = 2^e. Mod 3: 2^e + 1 == 0 (mod 3)
iff e is odd. And e = 1 gives u_1 = 1, excluded; so e is odd and
>= 3 (e = 3 is realized by u_1 = 3). Interior letters are >= 1 = s,
so a length-l excursion prices at least (l - 1) + 3 = l + 2:
X_-(l) >= l + 2 for every l >= 1.

At c = +1 the same computation gives 3 u_1 + 1 = 2^e with e even
(2^e == 1 mod 3 iff e even) and e = 2 giving u_1 = 1 excluded, so
the entry letter is even and >= 4 = s + 2 — the identical bank
shape. It does not close the plus floor, because interior letters
can be 1 < s = 2: the entry surplus can be spent by interior
deficit. Deficit capacity against the ride budget exists only at
c = +1, which is exactly why the plus side is the hard side.

## VF1: the value-floor reduction (sufficient direction)

Apply the port identity of
[[theory/wall/wallb/excursion/L288_m1g_reduction_legs/_index|L288]] (RX1)
to a length-l excursion: 2^E = 3^l u_l prod_{i=1}^{l}
(1 + c/(3 u_i)). At c = +1 every factor exceeds 1, so
2^E > 3^l u_l. An undercut E <= 2l - 1 therefore forces
u_l < 2^{2l-1} / 3^l = 4^l / (2 * 3^l) = t(l). Contrapositive: if
m(l) >= t(l) then no length-l excursion undercuts, i.e.
X_+(l) >= 2l; if that holds at every l, EX0's iff gives
B_1^+(r) = 2r for all r. The direction is genuinely one-way: a
deep end below t(l) only makes an undercut POSSIBLE — the port
product can be large enough to keep E >= 2l anyway — so
m(l) >= t(l) is not necessary for the letter floor.

**Trivial range.** Deep ends are odd and != 1, hence >= 3, and
t(l) < 3 iff 4^l < 6 * 3^l iff l <= 6 (4^6 = 4096 < 4374 = 6*3^6;
4^7 = 16384 > 13122 = 6*3^7). So m(l) >= t(l) is automatic for
l <= 6 and carries content exactly from l = 7.

## VF2: finite certifiability and the window dichotomy

Every excursion state is >= 3, so every port factor at c = +1 is
<= 1 + 1/9 = 10/9, and the identity gives
2^E <= 3^l u_l (10/9)^l = u_l (10/3)^l. If moreover u_l < t(l),
then 2^E < t(l) (10/3)^l = 40^l / (2 * 9^l), i.e.
2^{E+1} 9^l < 40^l, i.e. E <= B_cert(l) := max{ E : 2^{E+1} 9^l <
40^l }. Since 2^{2l} 9^l = 36^l < 40^l, always
B_cert(l) >= 2l - 1; and B_cert(l)/l -> log2(40/9) ~ 2.152.

Let W(l) be the (finite) set of length-l excursions with
E <= B_cert(l).

- **(i) W(l) empty.** Every length-l excursion has
  E > B_cert(l) >= 2l - 1, so X_+(l) >= 2l. And m(l) >= t(l)
  holds vacuously: a deep end below t(l) would force
  E <= B_cert(l) (the budget bound just proved), putting the
  excursion in W(l).
- **(ii) W(l) populated, all deep ends >= t(l).** Then NO
  length-l excursion has deep end below t(l) — an out-of-window
  one is impossible by the budget bound — so m(l) >= t(l); and an
  undercut E <= 2l - 1 <= B_cert(l) would lie in W(l) with deep
  end below t(l) by VF1's port step — there is none — so
  X_+(l) >= 2l.

Either branch certifies BOTH floors unconditionally, and the
window at length l consults nothing about smaller lengths: the
route is modular, one finite check per l.

## The census assembly

The committed census enumerates every excursion of length l <= 12
and letter sum E <= 26 at both signs (backward depth-first search
from 1 with proper first edge; the budget prunes the minus side's
cycle-riding words). B_cert(1..12) = 1, 3, 5, 7, 9, 11, 14, 16,
18, 20, 22, 24 — all <= 26 — so each window W(l) is a subset of
the census and is read off it exactly. All twelve windows are
EMPTY (branch (i)): X_+(l) >= 2l and m(l) >= t(l) hold for
l <= 12, and EX0 assembles B_1^+(r) = 2r for r <= 12. The direct
route (budget-capped breadth-first search) certifies r <= 10 and
agrees cell-by-cell where both run; the cells r = 11, 12 are new
to the window route.

**The m_obs exactness flags.** For l <= 11 the census also pins m(l) exactly: a
hypothetical smaller deep end u <= m_obs(l) - 2 would satisfy 2^E <= u (10/3)^l
with maximal admissible E at most 26, so it would appear in the census — it does
not. At l = 12 the same computation exceeds the budget (a deep end below 105
could in principle ride a letter sum above 26), so m_obs(12) = 105 is filed as
an upper bound; the flag is deliberate (see the
[[research/wall/wallb/excursion/excursion_ledger_l297/doors/m12_exactness/_index|m12_exactness]]
door).

## The consumed premise

The two baseline cells of the ledger are the diagonal (r, E = r):
at c = -1 it is exactly the pure ride — the all-ones word, unique,
realized only by the constant chain, with margin numerator
mu_-(r, r) = 3^r - 2^r — for ALL r by the cited premise (bare cite
L284; this row's own enumerator verifies the recursion
rho = 3 rho + 2^{e-acc} against 3^r - 2^r for r <= 12 and full
uniqueness for r <= 8). At c = +1 the diagonal cell is EMPTY:
entry letters are even (EX1's plus computation), so no depth-r
chain has letter sum r. The consumption is real in the swap sense:
run the same census code at the other sign and the conclusion
flips — exactly one diagonal word at -1, none at +1.
