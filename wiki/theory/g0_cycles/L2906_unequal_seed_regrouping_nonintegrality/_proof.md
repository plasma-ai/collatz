---
name: theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_proof
desc: "Two integer centerings, the unequal-run commutator core, uniform far and near estimates, and the complete finite remainder."
tags: []
sources: []
created: 2026-10-26T11:21:50Z
updated: 2026-10-26T13:30:42Z
---

# theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_proof

***

This is an author proof with the published-source L328 qualification retained.
Juxtaposition of maps denotes chronological concatenation: FG means apply F
and then G. No independent verification or whole-cycle exclusion is claimed.

Write A(Y)=(531441Y+607537)/131072 and
B(Y)=(59049Y+70025)/65536. Put K0=111031013 and e0=6487.
For every integer r>=0 let F_r=B^r composed with A, chronological word AB^r.
For any 0<=r<s, start with the ordered pair (F_r,F_s) and apply any finite
sequence of the four operations

    (F,G) -> (F,F followed by G), (F,G followed by F),
             (F followed by G,G), (G followed by F,G).

Let (F,G) be the resulting pair. For all k,l>=1, the positive fixed point of
G^l composed with F^k, if it exists, is nonintegral. This includes arbitrary
unequal seed lengths, not just lengths differing by one. Powers may be taken
in the final word; arbitrary power insertions during pair generation are not
part of the assertion.

## Exact arithmetic consumer

For F=(pY+c)/q and G=(sY+b)/r0 define

    kappa(F,G)=c(r0-s)-b(q-p).

Here p,s are powers of three and q,r0 powers of two. Write
E_k(F)=(p^k-q^k)/(p-q), and similarly E_l(G). These are positive integers.
At an integer fixed point of G^l F^k the two integer centerings
Z_G=(r0-s)Y-b and Z_F=(q-p)Y-c give, with D=q^k r0^l-p^k s^l>0,

    D Z_G=s^l kappa E_k(F),
    D Z_F=-q^k kappa E_l(G).

Since D is prime to six, if K is the 2/3-free part of |kappa| then

    D | K E_k(F),  D | K E_l(G),
    D^2 <= K^2 E_k(F) E_l(G).                         (1)

For the base pair (A,B), kappa=31976931744=2^5*3^2*K0.
If d=s-r and H_d=(65536^d-59049^d)/6487, direct composition gives

    kappa(F_r,F_s)=2^(17+16r) * 3^(10r) * 31976931744 * H_d.

The integer H_d is prime to six. Each of the four pair operations multiplies
kappa by the numerator or denominator of one of the two current maps. Thus
the core for every descendant remains K=K0 H_d. In particular

    K < (K0/e0) 2^(16d),   K0^2/e0^2 < 2^30.          (2)

This factor is essential: a nonunit gap d introduces H_d. Ignoring it is
not an admissible extension of the unit-core argument.

## A bound retaining the two seed blocks

Let m and n be the counts of A and B in the final word; let v=12m+10n and
a=17m+16n. Every word in this grammar retains both seed blocks, so there
are positive integers mu,nu with

    m=mu+nu>=2,  n=r*mu+s*nu,  n>=s.

If b_F,b_G are the physical odd-step counts of the current pair, then
b_F+b_G>=24+10(r+s). Each current block has at least one A, so k*l<=m^2/4.
For any block of physical odd count b, both its numerator and denominator
are at most 2^(8b/5): 3^5<2^8, and a_block=(8/5)b-(11/5)m_block.
Consequently

    E_k(F) E_l(G)
      <= k*l * 2^((8/5)(v-b_F-b_G))
      <= (m^2/4) * 2^((8/5)(v-24-10(r+s))).          (3)

The last exponent is nonnegative because both seed blocks occur.
Unlike a bound by 2^(8v/5), (3) retains the length of both initial blocks.

## Far cells, uniformly

If D>=2^(a-1), (2) and (3) make the binary exponent in the lower bound for
D^2/[K^2 E_k E_l], before the coefficient K0^2*k*l/e0^2, at least

    2a-2-32(s-r)-(8/5)(v-24-10(r+s))
      = (74m+182)/5 +16(n-s)+48r
      >= (74m+182)/5.

For m>=2, m^2/4<=2^(2m-4); this follows from m<=2^(m-1), by induction.
Hence K0^2*k*l/e0^2<2^(2m+26). The exponent margin is
(64m+52)/5>0. Therefore D^2>K^2 E_k E_l, contradicting (1).
This half of the argument uses no external logarithm estimate.

## Near cells, uniform tail

Suppose 0<D<2^(a-1). The exact bounds

    3^12>2^19,  3^200<2^317

give 12m<n<21m, and v<222m. For the upper bound, near-criticality implies
a-v*log_2(3)<1; since log_2(3)<317/200,
(3/20)n-(101/50)m<1, hence n<(202m+100)/15<21m.

Apply [[theory/g1_tower/L328_rhin87_effective_measure/_index|the qualified L328 measure]]
with numerator a and denominator v. For Lambda=a*ln(2)-v*ln(3)>0,
it gives Lambda>ln(2)/(360*v^(133/10))>1/(720*v^14), since ln(2)>1/2.
Thus D=3^v*(exp(Lambda)-1) satisfies

    D > 3^v/(720 v^14).

This consumes Rhin's published Proposition through L328. Its source standing
remains claims checked, proof unverified; this proof does not rederive it.

Using log_2(3)>19/12, the exponent left after (2)-(3) is at least

    (47/30)v +192/5 +48r-16s
      >= (94/5)m+192/5-s/3+48r
      > (59m+192)/5.

The middle inequality uses n>=s and the final one s<=n<21m. Thus

    D^2/(K^2 E_k E_l)
      > 2^((59m+192)/5) /
        [720^2 * 2^30 * (222m)^28 * m^2].           (4)

For every m>=40, (4) exceeds one. The base is the exact integer inequality

    2^(59*40+192) > [720^2*2^30*222^28*40^30]^5.

The left-to-right ratio in (4) increases from m to m+1, since
2^(59/5)>2^11>3>(41/40)^30>=(1+1/m)^30.
The comparison 41^30<3*40^30 is exact. This closes the infinite tail.

## Complete finite remainder

Only 2<=m<40 and 12m<n<21m with 0<D<2^(a-1) remain. For each such cell,
enumerate nu=1,...,m-1 and r>=0 using

    d=(n-r*m)/nu,  d a positive integer,  s=r+d.

It suffices to use 0<=r<=floor((n-nu)/m). These are all positive seed-count
representations, independently of the depth or order of pair operations.
For every one, the integer comparison

    4^5 D^10 > (K0 H_d)^10 * m^10 *
                2^[8(v-24-10(r+s))]               (5)

holds. This is the fifth power of D^2 greater than the upper bound from (3),
so it covers every descendant pair, not just F_r^mu F_s^nu.

The [retained exact program](evidence/main.py) checks 250 near cells and 11766
seed-count representations. There are zero failures of (5); the smallest
binary-length margin in (5) is 139 bits.
These figures report the finite computation, not the infinite argument.
The program recomputes (5) from the displayed integer inputs; a cached
success file is not a replacement for that finite premise.

Together the far case, near tail and complete finite remainder contradict
(1), proving the asserted conditional family exclusion at author standing.

## Certified arbitrary initial pairs

Let P,Q be any nonempty A/B words with nonzero cross difference, and let v0
be their combined physical odd count. Write K for the 2/3-free part of that
cross difference. Suppose v0>=60 and

    2^(95*v0) > [720^2*K^2*v0^30]^30.                 (C)

Every pair obtained from P,Q by the four concatenations retains core K and
both seed blocks. In any final positive two-run word of physical count v,
the current block counts sum to at least v0, v>=v0, and k*l<=v^2. The same
geometric-sum estimate gives

    E_k E_l <= v^2*2^[(8/5)(v-v0)].

The qualified L328 consequence and 3^12>2^19 imply

    D^2/(K^2*E_k*E_l)
      > 2^[(47/30)v+(8/5)v0]/[720^2*K^2*v^30].

At v=v0 this exceeds one by (C). It increases for every integer v>=v0,
since 2^(47/30)>2>(61/60)^30, with the latter comparison checked exactly.
This contradicts (1). Thus the certificate excludes the entire asserted
recursive family, independently of its depth and final powers.

The evidence certifies P=F_12 F_14,Q=F_16 (v0=456, a 287-bit core), and
P=F_13^2 F_14,Q=F_13 F_14^2 (v0=882, a 495-bit core). The
[[research/g0_cycles/small_seed_return_composition/unequal_regrouping|research continuation]]
explains why these pairs repair two grammar defects without supplying a
uniform selection theorem.

Retaining the exact power of three gives a stronger sufficient certificate:

    3^(2*v0) > 720^2*K^2*v0^30.                     (C3)

Before replacing 3^v by 2^(19v/12), the same estimate reads

    D^2/(K^2*E_k*E_l)
      > 3^(2v)/[720^2*K^2*v^30*2^((8/5)(v-v0))].

At v=v0 this exceeds one by (C3). Its successive ratio is
9*2^(-8/5)*(v/(v+1))^30>1 for v>=60, because
9^5>2^13 and 61^30<2*60^30. This proves the same entire-family
conclusion. Condition (C) implies (C3), by 3^12>2^19.
The distinction is real: P=F_4,Q=F_44 have v0=504 and a 655-bit
core. Their exact (C3) comparison passes and (C) fails. This is a
fixed-pair test, not a universal split-selection theorem.

There is a second sufficient certificate that checks the initial word
separately. Put V=v0+min(b_P,b_Q), where b_P,b_Q are the physical odd
counts of P,Q, and write PQ(Y)=(p0*Y+c0)/q0, D0=q0-p0. Suppose this
initial map has no positive integer fixed point, equivalently D0<0 or
D0 does not divide c0, and

    2^(47*V+48*v0) > [720^2*K^2*V^30]^30.           (C2)

Every output word retains positive counts of both original seeds. The only
output of total odd count v0 is PQ itself. Every other output increases at
least one seed count, hence has v>=V. The same conductor ratio is greater
than one at V by (C2) and increases thereafter. The initial word is excluded
by its exact hypothesis, so this proves the entire recursive family.

For example P=B^7 and Q=B^7 A have v0=152, V=222, a 126-bit core and a
positive 237-bit D0. The exact evidence verifies D0>K and (C2), whereas
(C) fails for these seeds. This witnesses a stronger fixed-pair certificate,
not failure of the existential split supplier: other cuts of the same cyclic
word satisfy (C). The initial test concerns only one fixed word; arbitrary
word selection remains unproved.

## An unconditional special case

First, an integer fixed point of any macro word makes every intermediate
macro value an integer. Indeed, write a prefix as (pY+c)/q and its suffix
as (sY+b)/r0. Closure gives s(pY+c)+bq=qr0Y; since q is a power of two
and s is odd, q divides pY+c. Positivity of every intermediate value follows
from the positive coefficients. Thus integrality is preserved at cyclic cuts.

Any cyclic word with exactly two A letters is AB^r AB^s for r,s>=0.
For r<s, n=r+s and ordinary integrality forces D|K0 H_(s-r).
Positivity forces n>=27 (the n=26 comparison is exact), and

    6487*(2^(34+16*27)-3^(24+10*27)) > K0*2^(16*27).

After dividing by 2^(16n), the left coefficient increases with n, because
59049/65536<1. Since s-r<=n and H_(s-r)<2^[16(s-r)]/6487, D>K0 H_(s-r).
When r=s the word is a power of AB^r. Its fixed point is nonintegral:
positive closure starts at r=14, the two centerings give D_r|K0, and the
exact D_14>K0 comparison propagates by D_(r+1)>65536 D_r. This also
excludes every one-A cyclic word. Pure B fixes 70025/6487, nonintegral;
pure A has a negative fixed point. No logarithm measure is needed here.

## Exact failure of whole-target coverage

All words in the asserted grammar are concatenations of F_r and F_s. At
every cyclic cut at an A, the following B-run length belongs to {r,s}.
The primitive cyclic word AB^12 AB^14 AB^16 has three different run lengths
and therefore lies outside every pair in this theorem. Its rational source
has integral half differences, but not ordinary sum integrality. It does
not refute a supplier using full ordinary closure. A
[[research/g0_cycles/small_seed_return_composition/unequal_regrouping|separate fixed-pair certificate]]
excludes its integer closure by taking seeds F_12 F_14 and F_16, so the
displayed word is a grammar counterexample with an arithmetic repair.
A uniform supplier has not been constructed, and excluding all A/B words would still require a bridge
from arbitrary original cycle intervals to this specific macro alphabet.

Thus this result supplies a larger uniform arithmetic class in GAP 4(i).
It does not close the hardest full-conductor supplier, supply a smaller
original-rank target, or prove a K or P win. The next attack must retain
three or more run lengths and their coupled numerators, or supply an actual
integer-only reduction to a covered grammar; merely permitting powers in
the grammar changes its commutator core and is not a proof.
