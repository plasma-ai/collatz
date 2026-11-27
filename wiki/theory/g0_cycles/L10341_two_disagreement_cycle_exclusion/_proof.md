---
name: theory/g0_cycles/L10341_two_disagreement_cycle_exclusion/_proof
desc: Two differing prefix cuts cannot occur between rotations of a nontrivial positive integer unit cycle.
tags: []
sources: []
created: '2026-10-29T22:30:00Z'
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L10341_two_disagreement_cycle_exclusion/_proof

***

## 1 The shared-value identity

For rotation i write P_i(l)=sum_(h<l)e_(i+h), with P_i(0)=0,
P_i(K)=E, and

    N_i=sum_(l=0..K-1) 3^(K-1-l)*2^P_i(l).

The literal closed rows give D*y_i=N_i, so

    D*(y_i-y_j)=sum_(l=1..K-1)
                    3^(K-1-l)*(2^P_i(l)-2^P_j(l)).             (PD)

Let mu be the minimum number of nonzero interior differences between
distinct rotations of a primitive word. Mu=0 is impossible. If exactly
one position differs, the two exponent words differ by one adjacent
swap: equal preceding/following sums and equal multisets force it.
This verifies M1 and its divisibility D|(2^delta-1).

The elementary source-input lemma M2 is also correct. If e_i=1 then
P_(i+1)(l)-P_i(l)=e_(i+l)-1, so this pair has exactly as many
disagreements as there are descent letters e>=2. Thus mu<=m for an
ordinary nontrivial cycle. The converse is not asserted.

## 2 Exact one-site gap lemma

**Proved from L328, with finite integer remainder.** For all K>=2 and
positive D=2^E-3^K,

    D>2^(E-K).                                                  (G1)

If D<2^(E-K), then rho>1-2^(-K), giving
0<E-K*log2(3)<2^(2-K), using ln2>1/2. L328 gives the lower bound
1/(360*K^(133/10)). For K>=128 the two contradict one another because
360*K^14<2^(K-2). The integer base at 128 is checked and the ratio
increases: (1+1/K)^14<=1/(1-14/K)<2. For 2<=K<128 the least possible
E is (3^K).bit_length(); direct integer comparison gives D>=2^(E-K).
The ratio D/2^E increases with E, so larger E need no enumeration.
Equality is impossible because D is odd and 2^(E-K) is even.

The exact evidence performs the finite leg using integer comparisons only.

## 3 Shorter-arc repair for two sites

**Proved reduction.** Suppose there are exactly two differing sites.
View their positions on the circle of K prefix cuts. Rotate *both*
paths to an agreeing cut preceding the shorter arc. Their new differing
positions r<s then obey g=s-r<=floor(K/2). This reanchoring is valid
because at the new origin the prefix difference is zero; the complete
sum E is the same for both paths.

Put u=min(P_i(r),P_j(r)), and divide the right side of (PD) by
3^(K-1-s)*2^u. The result is a nonzero integer Z. Integrality of the
same two cycle vertices and gcd(D,6)=1 imply D|Z. Every exponent is
at least one, so

    u>=r,
    max(P_i(r),P_j(r))<=E-(K-r),
    max(P_i(s),P_j(s))<=E-(K-s).

Consequently

    0<|Z|<2^(E-K)*(3^g+2^g)
          <=2^(E-K)*(3^floor(K/2)+2^floor(K/2)).                 (G2)

There is no sign assumption on the two terms; the triangle inequality
suffices. Since D divides nonzero Z, a necessary condition is

    1-rho < (3^floor(K/2)+2^floor(K/2))/2^K
           < 2*(7/8)^K.                                       (G3)

The final strict comparison uses sqrt(3)/2<7/8 and 1/sqrt(2)<7/8.

## 4 Complete tail and finite remainder

For K>=2048, eta=2*(7/8)^K<1/2. From (G3),

    0<E-K*log2(3)<4*eta=8*(7/8)^K.

L328 contradicts this, since

    2880*K^14*(7/8)^K<1.

The base K=2048 is an exact integer comparison. Monotonicity follows
from (7/8)*(1+1/K)^14<1, using the same geometric bound as above.

For 3<=K<2048 test all K<E<2K. At fixed K the left side of (G3)
increases with E, so stop at its first failure. The only surviving
cells (K,E) are

    (3,5), (4,7), (5,8), (6,10), (8,13), (10,16), (17,27).

The exact composition counts are respectively

    6, 20, 35, 126, 792, 5005, 5311735.

For each cell, enumerate all strictly increasing proper sums
0<S_1<...<S_(K-1)<E, namely choose(E-1,K-1) possibilities, and
calculate N=sum 3^(K-1-l)*2^S_l. None is 0 modulo D. The enumeration
does not assume mu<=2, primitive words or favorable rotations. It
excludes the whole finite cells. K=2 admits no integer E strictly
between 2*log2(3) and 4. K=1 is the trivial exception with no pair.

**Conclusion, author standing.** Every primitive nontrivial positive
ordinary integer cycle would have mu>=3. This includes all mu=1 words
and excludes the two-disagreement class. It consumes L328 with its
published-source qualification and the explicit finite remainder, not
an unqualified appeal to a two-cycle theorem.

The class is not restricted to boundedly many descent letters. The construction below is primitive: among cyclic gaps between letters 1, its unique gap of length four prevents a proper power. For
example, swap the first adjacent 1,2 in the word (122)^(2h). Comparison
with its rotation by 3h has two disagreements, while the number of
descent letters is 4h. Exact tests h=1,2,5,24 give mu=2, positive D,
and 4,8,20,96 descent letters. No claim of priority over the literature
is made.

## 5 Controls and strict unit site

- At 3x-1 through 5, D=-1 and the one-site congruence is satisfied.
  At 17, word 1112114 has D=-139 and mu=2. One pair gives
  -216-896=-1112=-8*139. The required positive gap D>0 fails.
- At 5x+1 through 13 and 17 the words are 115 and 133, with D=3.
  Their one-site terms are divisible by 3. Both E=7,K=3 violate the
  multiplier-three ordinary restriction E<2K. The powers-of-three
  gap comparison is not a multiplier-five theorem.
- Offset 59 through 217 has word 121213 and mu=2. Offset 5 through
  187 has mu=6, so the class exclusion is silent there. At offset q
  the condition is D|qZ, not D|Z. Normalizing to literal unit makes
  the shared vertices rational; the integer difference premise is lost.
- Trivial +1 has K=1, no nonclosing pair.


The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence/_index|finite reduction and controls]] run from retained inputs. The irrationality measure is consumed with the scope stated on the claim card.
