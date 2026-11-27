---
name: theory/g0_cycles/L2783_terminal_three_block_descent/_proof
desc: "Exact unbounded return formulas and a strict block decrease forced by positive closure."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2783_terminal_three_block_descent/_proof

For r=1 put V_1=V'_1=(1,1,1,1,4). For r>=2 put

\[
 V_r=(1,1,1,3,(2,1)^{r-2},1,2,2),\qquad
 V'_r=(1,1,1,1,2,(2,1)^{r-2},2,3).
\]

Each source and target has counts (2r+3,3r+5). Their carries are

\[
 c_U=135\,9^r-116\,8^r,\quad D_U=32\,8^r-27\,9^r,
\]

\[
 c_V=171\,9^r-166\,8^r,\qquad
 c_{V'}=659\,9^{r-1}-56\,8^r.
\]

These follow by the finite geometric sum for (1,2)^r, and give

\[
 6c_V=5c_U-13D_U,\qquad 243c_{V'}=170c_U+191D_U.
\]

Equivalently F_V H_a=H_a F_U and F_(V') H_b=H_b F_U.
They are identities for every r>=1. Any cyclic concatenation closes;
L2781 proves every target phase integral with exact literal edges.

The source cannot be the fixed point 1 because it has exponent 1.
Thus every ordinary source value is at least 3. H_a(x)>0 and H_a(x)<x
for x>=3. Also H_b(x)>0 and H_b(x)<x for x>191/73, in particular x>=3.
Within a source U block every P boundary and both terminal odd-one
phases rise; only a block's exit can supply a new minimum. Hence a source
minimum occurs at a block boundary, and its image strictly lowers the
global target minimum. Positivity is preserved throughout each target block.

For the block rank, U_r has r+1 exponents above one. Both targets have
one such exponent when r=1, and r+1 when r>=2. A positive closed source
cannot use only r>=2: each such return has positive translation and slope

\[
 \frac{27}{32}(9/8)^r\ge\frac{2187}{2048}>1,
\]

so it sends every positive boundary to a larger one. At least one r=1
must occur. The presented target therefore has strictly fewer blocks.
Taking its primitive root can only decrease that count. Because the
source partition was one primitive traversal, this is a strict decrease
of its original primitive block rank.

The full counts are unchanged and A<2K, so the target is nontrivial.
No iteration inside the same grammar is claimed. A globally least-block
ordinary countercycle cannot belong to the stated language.

Maximum decrease would be false. At forcing 13, U_1 gives the literal
source (287,437,331,503,761), while V_1 gives
(211,323,491,743,1121). Its minimum decreases and its maximum increases.
The maps for forcing d use -13d and 191d in their constant terms.
