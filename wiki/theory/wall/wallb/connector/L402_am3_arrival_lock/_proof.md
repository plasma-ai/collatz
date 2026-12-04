---
name: theory/wall/wallb/connector/L402_am3_arrival_lock/_proof
desc: |
  Proof of L402 clauses (i) and (ii). The word-determination lock:
  the plus lane's affine transport 2^s y_s = 3^o(s) y_0 + K_W with
  K_W fixed by the parity word, read mod 3^o(s). Canonicalization:
  an even step multiplies y = x + 1 by at most 2/3, so the mantissa
  is below 3^o(s) from the index log2(y_0)/(log2 3 - 1) on. Clauses
  (iii) and (iv) are the statement's open part and are not proved
  here.
tags: []
sources: []
created: 2026-10-07T21:49:36Z
updated: 2026-12-04T02:15:00Z
---

# theory/wall/wallb/connector/L402_am3_arrival_lock/_proof

[[theory/wall/wallb/connector/L402_am3_arrival_lock/_index|..]]

***

Setting as on the claim page: T(x) = (3x+1)/2 at odd x and x/2 at
even x; y_k := x_k + 1; for an orbit stretch x_0, ..., x_s with
parity word W = (w_0, ..., w_{s-1}) (w_k = 1 iff x_k is odd), o(s)
is the number of odd steps, y_s = 2^{v_s} m_s with m_s odd, and
v_s = v_2(x_s + 1). This page proves clauses (i) and (ii). Clause
(iii) GRQ-3, clause (iv) TYPING and the sentence on riders of
supercritical words are the statement's open part, author-recorded,
and nothing below bears on them.

## 1. One step in the plus coordinate

At an odd step, y_{k+1} = (3x_k + 1)/2 + 1 = (3x_k + 3)/2, so

  2 y_{k+1} = 3 y_k.                                        (1)

At an even step, y_{k+1} = x_k/2 + 1 = (x_k + 2)/2, so

  2 y_{k+1} = y_k + 1.                                      (2)

Both identities are exact in the integers.

## 2. The affine transport

Write o(k) for the number of odd steps among w_0, ..., w_{k-1}.
Define integers K_k by K_0 = 0 and

  K_{k+1} = 3 K_k          if w_k = 1,
  K_{k+1} = K_k + 2^k      if w_k = 0.                      (3)

Each K_k depends on W alone, not on x_0. Claim: for 0 <= k <= s,

  2^k y_k = 3^{o(k)} y_0 + K_k.                             (4)

Proof by induction on k. At k = 0 both sides equal y_0. Assume (4)
at k. If w_k = 1, then by (1),
2^{k+1} y_{k+1} = 3 (2^k y_k) = 3^{o(k)+1} y_0 + 3 K_k, which is (4)
at k + 1, since o(k+1) = o(k) + 1. If w_k = 0, then by (2),
2^{k+1} y_{k+1} = 2^k y_k + 2^k = 3^{o(k)} y_0 + K_k + 2^k, which is
(4) at k + 1, since o(k+1) = o(k). QED.

Unrolling (3) gives the closed form

  K_W := K_s = sum over j with w_j = 0 of 2^j 3^{e_j},

where e_j is the number of odd steps after index j. At k = s, (4)
reads

  2^s y_s = 3^{o(s)} y_0 + K_W.                             (5)

## 3. Clause (i)

Substitute y_s = 2^{v_s} m_s into (5) and reduce mod 3^{o(s)}:

  2^{s + v_s} m_s = 2^s y_s == K_W  (mod 3^{o(s)}).         (6)

The right side depends on W alone. Hence 2^{s + v_s} m_s mod
3^{o(s)} is constant on the class of starts realizing W, which is
the second form of clause (i). Since 2 is a unit mod 3^{o(s)}, (6)
is equivalent to

  m_s == 2^{-(s + v_s)} C_W(s)  (mod 3^{o(s)}),
  with C_W(s) := K_W mod 3^{o(s)},

the first form. The argument uses neither the oddness of x_0 nor
the parity of x_s, so it holds for every start realizing W, odd
starts included. When o(s) = 0 the modulus is 1 and the statement
is empty. QED.

## 4. Clause (ii)

At an even step x_k is even and positive, so y_k = x_k + 1 >= 3,
and by (2)

  y_{k+1} = (y_k + 1)/2 <= (2/3) y_k.                       (7)

By (1) an odd step gives y_{k+1} = (3/2) y_k. So after s steps,
o = o(s) of them odd,

  y_s <= (3/2)^o (2/3)^{s-o} y_0.                           (8)

Since m_s = y_s / 2^{v_s}, it follows that m_s < 3^o whenever

  2^{s-o} y_0 < 2^{o+v_s} 3^{s-o},                          (9)

that is, with L3 = log2 3, whenever

  (L3 - 1) s + (2 - L3) o + v_s > log2 y_0.                 (10)

Both (2 - L3) o and v_s are nonnegative, so (10) holds for every
s > log2(y_0) / (L3 - 1): the coefficient 1/(L3 - 1) is exact, not
rounded. By clause (i), m_s lies in the class of
2^{-(s+v_s)} C_W(s) modulo 3^o; since 1 <= m_s < 3^o, it is the
canonical representative of that class in [1, 3^o). A larger v_s
makes (10) hold earlier: deep arrivals canonicalize first. The
argument uses only that the orbit is positive, so it holds for
every positive start and every index s. Where (10) holds, o >= 1,
because m_s >= 1. QED.

Along an orbit, (10) holds from some index on, so every mantissa in
the tail of every positive orbit is canonical.

## 5. Scope of the evidence

Sections 1-3 prove clause (i) for every word length s and every
start, and section 4 proves clause (ii) for every positive start
and every index. `evidence/main.py` checks the congruence (6)
exhaustively for odd starts 3 <= x_0 < 400000 at s = 12 and 16
(`--quick`: 3 <= x_0 < 60000, s = 12), and checks (8) and the
implication from (9) at every index up to 64 for the odd starts
3 <= x_0 < 100000 (`--quick`: 3 <= x_0 < 10000). That computation
tests the proofs; it does not replace any step of them.
