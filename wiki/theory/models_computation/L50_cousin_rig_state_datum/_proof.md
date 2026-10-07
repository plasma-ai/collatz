---
name: theory/models_computation/L50_cousin_rig_state_datum/_proof
desc: |
  Proof of L50 clause (3), the saturation caps, for every j >= 1:
  the 2-adic lifting-the-exponent facts v2(3^N - 1) and
  v2(5^N - 1) by induction on v2(N), the orders ord_{2^j}(3) and
  ord_{2^j}(5) they give, and the caps. Clauses (1)-(2) are the
  statement's open part and are not proved here.
tags: []
sources: []
created: 2026-10-07T21:51:49Z
updated: 2026-10-07T21:51:49Z
---

# theory/models_computation/L50_cousin_rig_state_datum/_proof

[[theory/models_computation/L50_cousin_rig_state_datum/_index|..]]

***

Setting as on the claim page. This page proves clause (3) only: for
m in {3, 5} and every j >= 1 it computes ord_{2^j}(m), the least
N >= 1 with m^N == 1 (mod 2^j), and the cap ord_{2^j}(m) 2^j. The
cap depends on m alone, so the rigs (3, +1) and (3, -1) share one
cap at every j, and clause (3) is the comparison of m = 3 with
m = 5. Clauses (1) and (2) are the statement's open part,
author-recorded machine data of a state harness not held in this
repository, and nothing below bears on them. Write v2(n) for the
exponent of 2 in a nonzero integer n.

## 1. Two lifting-the-exponent facts

Two identities carry both inductions. For every odd a and every
M >= 1,

  a^{2M} - 1 = (a^M - 1)(a^M + 1),

and for every a and every N >= 1,

  a^N - 1 = (a - 1)(a^{N-1} + a^{N-2} + ... + a + 1).

**Lemma 1.1.** For every N >= 1, v2(5^N - 1) = 2 + v2(N).

*Proof.* Induction on k = v2(N). Base k = 0 (N odd): the sum
5^{N-1} + ... + 5 + 1 has N terms, each odd, so it is odd, and
5 - 1 = 4; hence v2(5^N - 1) = 2. Step k >= 1: write N = 2M with
v2(M) = k - 1. By the induction hypothesis v2(5^M - 1) =
2 + (k - 1) = k + 1. Since 5 == 1 (mod 4), 5^M + 1 == 2 (mod 4),
so v2(5^M + 1) = 1. The factorization gives
v2(5^N - 1) = (k + 1) + 1 = 2 + k. QED.

**Lemma 1.2.** For every N >= 1, v2(3^N - 1) = 1 when N is odd and
v2(3^N - 1) = 2 + v2(N) when N is even.

*Proof.* N odd: the sum 3^{N-1} + ... + 3 + 1 has N terms, each
odd, so it is odd, and 3 - 1 = 2; hence v2(3^N - 1) = 1. N even:
induction on k = v2(N) >= 1, writing N = 2M with v2(M) = k - 1.
Base k = 1 (M odd): v2(3^M - 1) = 1 by the odd case; since
3^2 = 9 == 1 (mod 8), 3^M == 3 (mod 8), so 3^M + 1 == 4 (mod 8) and
v2(3^M + 1) = 2; the factorization gives v2(3^N - 1) = 1 + 2 = 3 =
2 + v2(N). Step k >= 2 (M even): v2(3^M - 1) = 2 + (k - 1) = k + 1
by the induction hypothesis; since M is even, 3^M = 9^{M/2} == 1
(mod 4), so 3^M + 1 == 2 (mod 4) and v2(3^M + 1) = 1; the
factorization gives v2(3^N - 1) = k + 2 = 2 + v2(N). QED.

## 2. The orders

For odd m and N >= 1, m^N == 1 (mod 2^j) holds iff
v2(m^N - 1) >= j, so ord_{2^j}(m) is the least N >= 1 with
v2(m^N - 1) >= j.

**Corollary 2.1.** ord_{2^j}(5) = 2^{j-2} for every j >= 2, and
ord_2(5) = 1.

*Proof.* By Lemma 1.1 the condition reads 2 + v2(N) >= j. For j = 1
and j = 2 it holds at N = 1. For j >= 3 it reads v2(N) >= j - 2,
whose least solution N >= 1 is 2^{j-2}. Both cases agree with
2^{j-2} at j = 2. QED.

**Corollary 2.2.** ord_2(3) = 1, ord_4(3) = 2, and
ord_{2^j}(3) = 2^{j-2} for every j >= 3.

*Proof.* By Lemma 1.2, v2(3^N - 1) is 1 at odd N and 2 + v2(N) >= 3
at even N. For j = 1 the condition holds at N = 1. For j = 2 it
fails at every odd N (1 < 2) and holds at every even N, so the least
solution is N = 2. For j >= 3 it fails at every odd N and, at even
N, reads v2(N) >= j - 2 >= 1, whose least solution is 2^{j-2}. QED.

## 3. The caps

The cap at level j is ord_{2^j}(m) 2^j. By Corollaries 2.1 and 2.2:

- j = 1: both orders are 1, so both caps are 2;
- j = 2: ord_4(3) = 2 and ord_4(5) = 1, so the caps are 8 for m = 3
  and 4 for m = 5;
- j >= 3: ord_{2^j}(3) = ord_{2^j}(5) = 2^{j-2}, so both caps are
  2^{j-2} 2^j = 2^{2j-2}.

So the caps of the three rigs agree at every j >= 1 except j = 2,
where (5, +1) separates with cap 4 against 8. This is clause (3).
QED.

`evidence/main.py` checks the orders and caps by direct exact
iteration for j = 1..24; the argument above covers every j.
