---
name: theory/g2_divergence/zeta/L440_truncated_explicit_formula/_proof
title: Proof of L440 (truncated explicit formula)
desc: |
  Proof of L440: (a) the per-y identity by partitioning branch
  words at their first difference from W(y); (b) the blind-range
  window count via the halo law's single residue class per word;
  (c) the deep-range collapse to cycle atoms via an integer size
  bound, with the census pins supplying the atom lists.
tags: []
sources: []
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T19:26:40Z
---

# Proof of L440 (truncated explicit formula)

***

**Frame.** As in the statement: T_d on Z_2, itineraries W(y),
branch constants C(V), Delta(V) = 2^A - 3^k (odd), branch fixed
points x_d(V) = d C(V)/Delta(V) in Z_2, agreement length ell,
self-agreement ell*_A(y) = ell(W(y), (W(y)|_A)^infinity) >= A (the
first A letters always agree), and the word side
Z_A(t; y) = SUM_V t^{min(ell(W(y), V^infinity), cap)}, cap >= A.

Consumed from the _proof.md of
[[theory/g2_divergence/zeta/L438_blind_main_term/_index|L438]]
(self-contained there): the fixed-point itinerary
W(x_d(V)) = V^infinity and the halo law (Lemma P2')
v2(Delta(V) y - d C(V)) = ell(W(y), V^infinity).

## (a) The per-y identity

**Claim.** For every d, y in Z_2, A >= 1, cap >= A:

    Z_A(t; y) = SUM_{m=0}^{A-1} 2^{A-1-m} t^m + t^{min(ell*_A(y), cap)}.

*Proof.* Partition {0,1}^A by the first index m at which V differs
from W(y). For m < A: the first m letters of V are forced to match
W(y), letter m is forced to the complement, and the remaining
A - 1 - m letters are free -- 2^{A-1-m} words; for each,
V^infinity agrees with W(y) through the first m letters and differs
at index m (< A, so the periodization's letter is V's own), giving
ell(W(y), V^infinity) = m exactly, and min(m, cap) = m since
m <= A - 1 < cap. The single remaining word is V = W(y)|_A, whose
term is t^{min(ell*_A(y), cap)} by definition. QED

The main term is blind: it does not mention y or d. The whole
defect is ONE monomial of normalized mass 2^{-A} and degree >= A.

## (b) The blind-range window count

**Claim.** For L >= A and A <= j <= L:
#{ y in [1, 2^L] : ell*_A(y) >= j } = 2^{A+L-j}, identically in d.

*Proof.* For j >= A, ell*_A(y) >= j holds iff
ell(W(y), V^infinity) >= j for V = the A-prefix of W(y); and for
ANY word V, ell(W(y), V^infinity) >= j >= A already forces the
first A letters of W(y) to equal V -- so the y-sets indexed by
distinct V are disjoint, and their union over all 2^A words is the
count in question. By the halo law, the V-set is
{ y : Delta(V) y == d C(V) (mod 2^j) }; Delta(V) is odd, so this is
exactly one residue class mod 2^j. The window [1, 2^L] is a
disjoint union of 2^{L-j} full blocks of length 2^j (j <= L), hence
meets each class in exactly 2^{L-j} points. Total:
2^A * 2^{L-j} = 2^{A+L-j}. QED

The sign d moves WHICH residue class each word selects -- invisible
to the count.

## (c) The deep range collapses to atoms

**Claim.** Let j*(A, L) = min{ j : 2^j > 2^{L+1} 3^A } and assume
A <= L. For every j >= j*(A, L):

    { y in [1, 2^L] : ell*_A(y) >= j }
      = { elements of realized positive T_d-cycles of period
          dividing A lying in [1, 2^L] }.

*Proof.* Take y in [1, 2^L] with ell*_A(y) >= j and V = the
A-prefix of W(y), with k ones. Size bound:
|Delta(V)| = |2^A - 3^k| < max(2^A, 3^A) = 3^A, and
C(V) = SUM v_i 3^{sigma_i} 2^i <= 3^{A-1} (2^A - 1) < 3^A 2^A, so

    | Delta(V) y - d C(V) |  <  3^A 2^L + 3^A 2^A  <=  3^A 2^{L+1},

using A <= L in the last step. By the halo law
v2(Delta(V) y - d C(V)) >= j, i.e. 2^j divides an integer of
absolute value below 2^j: it must vanish. So y = x_d(V) -- an
integer fixed point of the depth-A composite along V, hence a
T_d-periodic point whose period divides A, with
W(y) = V^infinity. Conversely, a cycle element y in [1, 2^L] of
period p | A has W(y) periodic with period A, so
ell*_A(y) = infinity >= j. QED

No rigidity theorem and no linear-forms input: the halo law plus a
size bound.

**Atom counts.** The realized positive shortcut cycles (evens
included) are: at d = -1 the fixed point {1} (period 1), the orbit
{5, 7, 10} (period 3), and the 11-element orbit of 17 (period 11,
largest element 136); at d = +1 the orbit {1, 2} (period 2). These
lists are certified by the census of
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]]
to Syracuse depth r <= 26, which covers every shortcut period
A <= 26: a shortcut cycle of period A has E = A halvings and
r <= E odd steps. With 2^L >= 136 every listed element lies in the
window, so for A <= min(L, 26):

    N_{-1}(A) = 1[1|A] + 3[3|A] + 11[11|A],    N_{+1}(A) = 2[2|A].

The window hypothesis 2^L >= 136 is needed for the counts and not
for the set equality; A <= L is consumed by the size bound above,
so the set equality and the counts are proved only under it. At
(A, L) = (11, 7), outside both hypotheses, 2^7 = 128 >= 91 but 136
exits the window and the d = -1 count is 11, not N_{-1}(11) = 12
(the set equality held there as a machine-checked fact, not a
consequence of the proof). For A > 26
the set equality above still pins survivors = periodic elements of
period dividing A; the atom lists are then conjectural (census
depth).

**Twin balance.** Terms (a) and (b) are identical at d = +1 and
d = -1. The only sign-consuming step in (c) is "x_d(V) lies in
[1, 2^L]" -- positivity (and window membership) of the realized
fixed point. Consequently "for every A, the d = +1 deep-range
survivor set is {1, 2} for 2|A and empty otherwise" holds iff the
d = +1 system has no positive cycle other than {1, 2} -- the cycle
half of Collatz, equivalently (via
[[theory/g2_divergence/zeta/L269_realized_zeta_atomicity/_index|L269]]
part (c)) the atomic form of the realization zeta. This is a
reformulation; nothing on this page decides it.
