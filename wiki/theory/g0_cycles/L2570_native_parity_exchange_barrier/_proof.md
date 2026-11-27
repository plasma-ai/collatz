---
name: theory/g0_cycles/L2570_native_parity_exchange_barrier/_proof
desc: "The full native modulus bounds single exchanges and burst edits; a qualified logarithmic bound excludes ordinary single exchanges."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2570_native_parity_exchange_barrier/_proof

***

For a binary word z, let C(empty)=0 and
C(ze)=m^e C(z)+e 2^length(z). The literal return is
(m^K x+b C(z))/2^A, so the closed phase is b C(z)/D.
Its conductor divides q0 iff D divides b q0 C(z), equivalently R divides
C(z). Here R is odd and coprime to m. This is the full native admission
modulus, including all prime powers.

Replace 1 U 0 by 0 U 1, with U of length L and weight k. Direct composition
gives the positive carry difference

    Delta_m(U)=2(m-1)C(U)+2^(L+1)-m^k.             (4)

Set P(U)=(m-1)C(U)+2^L-m^k. The coordinate u=(m-1)x+1 changes either
unit-forcing shortcut branch into u -> (m^bit u+1)/2. Its constant carry is
P(U), a sum of monomials 2^j m^(number of later ones), zero only for the
empty word. Thus Delta=2P+m^k>0. Increasing any bit of U cannot decrease P
and increases m^k, so the sharp maximum occurs at the all-one word:

    0 < Delta_m(U) <= (m^(L+1)-2^(L+1))/(m-2).      (5)

Embedding the edit in a larger word multiplies its carry difference by
powers of m and 2, both units modulo R. Admission of both words therefore
forces R|Delta. Either cyclic arc between the exchanged positions can be
used; rotating an admitted closed cycle preserves its native grid. On the
shorter arc L+1<=floor(A/2). Inequality (5) proves the single-exchange bound.

For a burst of length ell and weight k, moving an adjacent 10 to 01 strictly
increases C. Hence the least carry places the k ones first and the greatest
places them last, with difference

    (2^(ell-k)-1)(m^k-2^k)/(m-2).                  (6)

Distinct words at fixed weight have distinct carries: the first bit equals
C mod 2; remove its contribution m^(k-first_bit)*first_bit and divide by
two to recover the tail carry, then induct. Thus a changed burst has a
nonzero carry difference bounded by (6). Native admission makes that
difference a multiple of R after removing the exterior unit factors. This
proves the burst bound, including the vacuous all-zero/all-one cases.

## Ordinary unit-forcing consequence and its qualification

**Dependency role.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
supplies the effective gap d=A-K log2(3)>1/(360 K^(133/10)) in a positive
cell. Its derivation consumes Rhin's published proposition; the underlying
source proof is not independently verified by that card. The following
consequence retains that qualification and is author-recorded, tier 0.

Using ln 2>1/2 and e^t-1>t,

    2^A/D = 1+1/(2^d-1)
          < 1+720 K^(133/10) <= 721 K^14 < 1024 K^14.

Consequently log2 D>A-10-14 log2 K. For A>=1024 and K<A, put
2^j<=A<2^(j+1), j>=10. The inequality
2^j/5>10+14(j+1) holds at j=10 and remains true after doubling the left
side and increasing j by one. It follows that 10+14 log2 K<A/5. Since
3^5<2^8,

    D>2^(4A/5)>3^(A/2)>3^floor(A/2)-2^floor(A/2).

For 2<=A<1024, the exact finite check examines all 68833 cells with
ceil(A/2)<=K<A and D>0. The only failures of the last strict threshold are

    (K,A,D)=(1,2,1), (3,5,5), (5,8,13).

The first is the ordinary fixed odd cycle. The remaining two have no
admitted odd-cut word: all six respectively thirty-five positive exponent
compositions and their numerators are retained and checked. Every binary
word with K>0 rotates to such an odd cut, so this covers every word in
those cells.

A nontrivial positive ordinary cycle cannot contain 1. Its product identity
2^A=product_i(3+1/x_i) gives K<A<2K. The large-count comparison and the
finite remainder therefore cover its entire domain. For an ordinary unit
target R=D, so the single-exchange necessary condition is impossible.
No inference excludes atomic changes involving two or more exchanges.

The evidence checks (4)--(6) on all binary middle words of length at most
twelve for m=3 and m=5 (16382 cases), as well as the full finite remainder.
Native exchanges in the 5x+1 and offset-59 controls use R=3 and R=5 and
therefore do not contradict the statement. The 3x-1 positive cycles lie in
the other determinant sign region. Neither a coprime-count restriction nor
an even-even exception is used to dismiss a control.
