---
name: theory/g2_divergence/gf/L174_hankel_first_order_cap/_proof
desc: |
  Proof of L174 (Hankel first-order cap): the archimedean gate by
  the permutation expansion; the Smith certificate over Z_2; the
  unimodular sparsification and the mod-2 identification of the
  transformed window with the parity-word Hankel window; the order
  gap corollary with the missing theorem named; the climb-window
  rank collapse from the exact T-norm climb recurrence.
tags: []
sources: []
created: 2026-07-24T07:00:00Z
updated: 2026-10-07T20:43:16Z
---

# theory/g2_divergence/gf/L174_hankel_first_order_cap/_proof

[[theory/g2_divergence/gf/L174_hankel_first_order_cap/_index|..]]

***

Notation as on the claim card: D_m^(N) = det(a_{N+i+j})_{0<=i,j<m}
over an orbit value sequence (a_j) of one of the three maps in
either norm; parity word w_j = a_j mod 2.

## (i) The gate

Expand D_m^(N) over permutations: each term is a product of m
entries a_{N+i+sigma(i)}, and the index total is
sum_i (N + i + sigma(i)) = Nm + 2 (0 + 1 + ... + (m-1))
= Nm + m(m-1). With |a_j| <= C lambda^j each term is at most
C^m lambda^{Nm + m(m-1)} in absolute value, and there are m! terms:
|D_m^(N)| <= m! C^m lambda^{m(m-1) + Nm}. Taking log_2, the
m^2-coefficient is log_2 lambda (log_2 m! = O(m log m)). This
corrects the lax column-wise Hadamard bound, whose m^2-coefficient
is 2 log_2 lambda. A nonzero integer D has v_2(D) <= log_2|D|, so
the H1 inequality v_2(D_m^(N)) > log_2|D_m^(N)| for all large m
forces v_2(D_m^(N)) >= c m^2 with c > log_2 lambda on any
subsequence where D_m^(N) != 0. On the 3x+1 C-norm divergent
growth cap lambda <= sqrt(3/2) this means c > 0.2925; the K1
control orbit is falsely killed already at c > 0.20. QED (i).

## (ii) The Smith certificate

Classical: over the local ring Z_2, an integer matrix M has Smith
normal form with elementary divisors 2^{e_1} | ... | 2^{e_m}, and
v_2(det M) = sum e_i >= #{i : e_i >= 1} = m - rank_{F_2}(M mod 2).
QED (ii).

## (iii) The parity reduction

Apply the column operation d_j = 2 c_{j+1} - c_j for
j = 0..m-2, keeping c_{m-1}. The transform matrix is lower
bidiagonal with unit-magnitude diagonal in the appropriate basis;
its determinant factor is (-1)^{m-1}, so |det| is unchanged
(unimodular — correcting an earlier note that claimed a 2^{m-1}
multiplier). Entrywise on a Hankel window of orbit values, the
combination 2 a_{r+1} - a_r at an even step (a_{r+1} = a_r / 2)
gives 0; at an odd step it gives the listed odd forms (C-norm:
5a + 2, 5a - 2, 9a + 2 for 3x+1, 3x-1, 5x+1; T-norm: 2a + 1,
2a - 1, 4a + 1) — odd in every case. So the transformed columns
d_0..d_{m-2} are odd-or-zero with support exactly the odd steps,
and mod 2 they equal the parity entries; the kept column c_{m-1}
reduces mod 2 to parities directly. Hence the transformed matrix
mod 2 EQUALS the Hankel window of the parity word (using
2 c_{j+1} - c_j = c_j mod 2), and

  rank_{F_2}(orbit window mod 2) = rank_{F_2}(parity-word window).

By (ii) the first-order certificate v_2 >= m - rank is therefore a
functional of the parity word alone — its F_2 linear-complexity
rank — and is at most m. Determinant 2-divisibility can only arise
from permutation-sum cancellation (all surviving entries of
d_0..d_{m-2} are odd), pure parity-word combinatorics with no growth
mechanism, or from the kept column c_{m-1}, whose entries are raw
orbit values and may be even (one factor per permutation term); and
the operation cannot be iterated with constant coefficients, because
the second-difference relation among orbit values depends on the
values themselves, not only on parities. QED (iii).

## Corollary: the order gap

(ii) + (iii) give v_2(D_m^(N)) >= m - LC_m(w) with LC_m(w) the
F_2 rank of the parity window — at most linear in m. (i) requires
c m^2. To fuel H1 at first order one would need
LC(window of length 2m - 1) <= (1 - c) m for divergent parity
words, for some c > 0: an F_2 linear-complexity DEFICIT theorem.
That target is (a) conjecturally FALSE — bounded linear complexity
over F_2 already means the word is eventually periodic, divergent
parity words are expected maximally complex, and every probed
transient window has corank <= 3 — and (b) insufficient even if
true, certifying only linear v_2 growth, still an order short.
A genuinely new mechanism would have to certify valuations through
mod-2^j structure with j growing in m, beyond Smith first order;
by (iii) the orbit recurrences supply no such structure. QED.

## (iv) Climb windows

Inside one T-norm climb the odd step x -> (a x + k)/2 fixes
x* = -1, 1, -1/3 for 3x+1, 3x-1, 5x+1, so the exact recurrence is
a_{s+1} - x* = rho (a_s - x*) with rho = 3/2, 3/2, 5/2: for 3x+1
a_{s+1} + 1 = (3/2)(a_s + 1), so a_s + 1 = c (3/2)^s; for 3x-1
a_s - 1 = c (3/2)^s; for 5x+1 3 a_s + 1 = c (5/2)^s. The window
values are a rank-<= 2 combination of the two geometric streams
rho^s and 1, hence every Hankel window inside a climb has rank
<= 2 and every minor of size m >= 3 vanishes (verified on 27's
3x+1 climb 31..161). This is rationality-direction structure at high
density, but unusable alone: Kronecker needs vanishing on ALL
large windows, and infinite climbs are impossible off the 3x-1
fixed point 1 — writing the shifted integer a + 1, a - 1 or 3a + 1
as 2^e u with u odd, each odd step multiplies it by the odd
numerator 3 or 5 and halves it, and the value stays odd exactly
while the shifted integer is even, so a climb starting at odd a
lasts exactly v_2(a + 1), v_2(a - 1), v_2(3a + 1) odd steps for
3x+1, 3x-1, 5x+1. QED (iv).

## Imports and evidence

Classical imports: Kronecker's rationality criterion, Smith normal
form over Z_2, and the elementary theory of linear recurrences over
F_2 (bounded linear complexity = eventual periodicity). The engine
the shape would have fed is
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172]].
The machine evidence re-verifies the rank collapse on periodic
controls, the bounded valuations and coranks on the K1 control and
the 27-transient (the refutation data for H1's conclusion), the
climb vanishing, and the sparsification mechanics, in exact
arithmetic.
