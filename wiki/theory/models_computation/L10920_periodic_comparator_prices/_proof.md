---
name: theory/models_computation/L10920_periodic_comparator_prices/_proof
title: "Separated periodic comparator prices — proof"
desc: "Full native contents and common-past transport leave exact saturated determinants, despite separation of the run-cap-two real coding."
tags: []
sources: []
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:15:00Z
---

# Separated periodic comparator prices — proof

***

Put p=243,q=128,R=115 and mu=q/p. For any binary word define
its real shadow tau=(1-mu)sum_(j>=0)epsilon_j mu^j. If no L+1
consecutive digits are equal, a tail beginning with0 satisfies

    tau <= c_L=(mu+...+mu^L)/(1+mu+...+mu^L).

Partition the digits after its initial0 into blocks of length L+1.
Each contains a zero. In each weighted block the maximum is achieved
by placing that zero last; (0 1^L)^infinity attains all these maxima.
Summing the geometric series gives c_L. Complementation gives
 tau>=1-c_L for a tail beginning with1. At L=2,

    c_2=47488/106537,
    (1-mu)-c_2=712171/25888491>0.

Thus every cap-two tail avoids the closed overlap interval[1-mu,mu].
Two such tails with distinct initial digits differ by at least
1-2c_2=11561/106537. At cap three the periodic tail(0111)^infinity
has value13636736/27985643 inside that overlap, so the extension fails.
This is a formal-word statement, with no integrality conclusion.

## Primitive comparisons and their determinant

Try to avoid paying the ordinary source twice by cancelling it between two
periodic rational comparisons. This is a specific repair of the periodic
comparison price, rather than an assertion that all height methods fail.
For a mixed periodic word w of length L, write its shadow in lowest terms:

    tau(w)=R sum_(j=0)^(L-1) epsilon_j q^j p^(L-1-j)/(p^L-q^L)=E/D.

Here p=243,q=128,R=115; 0<tau<1, gcd(E,D)=1 and gcd(D,6)=1.
The reference 2-adic original is -tau, not a positive ordinary source.
At the unchanged native original s>=1, y=Rs-9, retain the entire content

    c=gcd(RD,E-9D), A=RD/c, b=(E-9D)/c,
    F(s)=As+b=(D/c)(y+tau)>0.                         (PC)

The pair (A,b) is primitive. Its content c divides115 and is odd and
prime to3. This explicitly pays for conversion from y to the original
t-coordinate. Neither x=36s-5 nor zeta=x+1 is silently substituted for s.

If the actual source matches the reference for K native letters, then
q^K divides F(s). If its next valid letter differs, v2(F(s))=7K.
Indeed, the same prefix identity for the actual and periodic reference
gives q^K(y_K+tau_K)=p^K(y+tau); at a first differing letter the bracket
y_K+tau_K is odd. The odd factors D,c,p cost no dyadic precision.
This argument uses every actual endpoint of the one original s.

For two distinct references let B be the length of their common future,
S the length of their common past (both maximal, with a mismatch at each
boundary). Put g=gcd(A_1,A_2). Their primitive integer source annihilator
and its full real price are

    J=(A_2 b_1-A_1 b_2)/g,
    W=R D_1 D_2/(c_1 c_2 g),
    J=W(tau_1-tau_2).                                (PD)

Thus the coefficients used to cancel the source are A_2/g and -A_1/g,
not freely chosen unit coefficients. W need not be an integer. Direct
prime-by-prime cancellation, using gcd(c_i,D_i)=1 and squarefree115,
also gives W=lcm(D_1,D_2)/gcd(c_1,c_2). No primitive factor is omitted.

The exact local valuations are

    v2(J)=7B, v3(J)=5S.                              (PD-local)

For2, expand tau forward: its first differing digit has coefficient
R/p, an odd unit, after B factors q/p. For3, use the backward expansion

    tau_j=-(R/q) sum_(h>=0) (p/q)^h epsilon_(j-1-h)

in Q_3. Its first differing past digit has unit coefficient after S
factors p/q. Periodic rational denominators and the entire factor W are
units at both primes. This re-derives the valuation statements and uses
no external p-adic theorem.

Real prefix agreement gives |tau_1-tau_2|<=mu^B, mu=q/p. If both words
have run cap2, the run-cap-two bound sharpens this to

    (11561/106537) mu^B <= |tau_1-tau_2| <= mu^B.

Consequently the fully paid determinant obeys

    q^B p^S <= |J| <= W(q/p)^B,
    W >= p^(B+S).                                   (PD-price)

The extra ternary valuation from a common past is real, but it costs the
whole common word length B+S. It is not supplied merely by the fact that
the periodic denominators are3-units. Real separation improves the lower real bound;
it does not improve the upper bound needed for a nonvanishing gain.

This condition is already a restriction on the two reference words. To
see its scale without importing a combinatorial theorem, put
U_L=(p^L-q^L)/R. Each reduced D_i divides U_(L_i). For h=gcd(L_1,L_2),
the Euclidean algorithm gives gcd(p^(L_1)-q^(L_1),p^(L_2)-q^(L_2))
=p^h-q^h. Hence

    W <= lcm(U_(L_1),U_(L_2))
      =p^(L_1+L_2-h)(1-mu^(L_1))(1-mu^(L_2))/(R(1-mu^h))
      <p^(L_1+L_2-h),

because R(1-mu^h)>=R^2/p=13225/243>1. Thus
B+S<L_1+L_2-h. This recovers the usual common-period overlap threshold
within this arithmetic normalization. No fact about the size or existence
of an ordinary infinite source entered this restriction.

There is a further primitive-form price if J itself is proposed as the
C consumer. Its resulting coefficient pair is (0,J), whose entire
content is |J|. Primitive normalization yields (0,+/-1) and removes all
7B of its dyadic precision. The determinant can still be used as a rank
test; it is not thereby an affordable nonconstant source form.

## A tight positive ordinary-source example

Take the reference words (01)^infinity and (010)^infinity. They share
B=3 future letters, have S=0, and have shadows128/371 and31104/106537.
Their primitive native forms are

    F_1(s)=42665s-3211,
    F_2(s)=12251755s-927729.

At the complete positive root s=184090131 the native word0100 has all
endpoints

    184090131,349483608,663472787,1259561619,2391199011.

Every native guard passes and s has no predecessor. The two values are
7854205435904 and2255427182002176, with exact2-valuations21 and28.
Their primitive annihilator is

    106537 F_1(s)-371 F_2(s)=2097152=q^3.

The full price is W=39525227. The source cancels exactly, but the
residual spends exactly the shared precision and has no3-factor. Thus
neither a strict dyadic saving nor extra ternary divisibility follows
generically from source cancellation and separated future coding. Both
forms are nonzero at this positive source. Their constant resultant
becomes1 after its full primitive content is removed.

This is not a counterexample to CSU-root, to a theorem restricted by the
original height, or to a hypothesis requiring a nonempty common past.
The latter repair is tested next.

## Common-past transport at every cut

The preceding example is an all-order exact family. For every k>=1 put
L=2k+1 and compare (01)^infinity with ((01)^k0)^infinity. Both have run
cap2. Their first mismatch occurs after L future letters, and

    tau_1-tau_2=q^L/((p+q)U_L).

The reduced denominators are p+q and U_L. The first native content is1;
the second may be1,5,23 or115 and is retained. Formula(PD) still gives

    W=(p+q)U_L, J=q^L.

For completeness, the second shadow has the representation
pq sum_(j=0)^(k-1) p^(2(k-1-j)) q^(2j)/U_L.
The displayed difference has numerator q^L coprime to its denominator,
and gcd(p+q,U_L)=1 for odd L; these facts force the claimed full reduced
denominators. No factor of the source is cancelled.

Shift both references h positions along their common block, 0<=h<=L.
They now share B=L-h future letters and S=h past letters. Their reduced
denominators and native contents are unchanged: cyclic shift multiplies
the shadow by p/q and adds an integer multiple of R/q; this preserves
each reduced denominator and its congruence class modulo primes of R
when that denominator is invertible there. Their exact primitive
determinant is

    J_h=q^(L-h)p^h.                                  (TIGHT)

Thus the two-sided local lower bound is attained at every split of the
common word. There is no additional local saving from real separation or from
retaining the complete common past.

The transport to the unchanged ordinary original is decisive. Choose
one complete positive source s realizing the whole finite word (01)^k00,
and retain its actual endpoints t_h. Let F_(i,h) be the primitive form
for the shifted reference at t_h. Then, as identities of forms in s,

    q^h F_(i,h)(t_h)=p^h F_(i,0)(s).                 (PT)

To verify it, subtract the actual and reference prefix identities. Both
have the same first h letters. Their difference satisfies q^h times
the difference at the cut equals p^h times the difference at the root.
The reduced denominator and native content have just been shown
invariant. Since F_(i,0) is primitive, the ENTIRE coefficient gcd of
the transported form is exactly p^h. Removing it removes5h of ternary
valuation. At the determinant level, q^h J_h=p^h q^L, and paying this
content returns q^L, exactly the original one-sided residual. Its final
constant-form normalization then loses7L of dyadic precision as above.

The two-sided gain therefore does not survive this exact original-source
transport. This statement is confined to these periodic comparisons
and their primitive annihilators, not arbitrary combinations of endpoint
identities. The finite sources for different L are different. They
cannot be assembled into a single infinite source; at one fixed positive
s even the alternating reference can be matched only up to the finite
valuation of42665s-3211. No source-conditioned infinite theorem is
refuted by this family.


## Scope and controls

These identities do not exclude a native control cycle. The positive
comparison uses the centered native original y=115s-9>0; the full
3x-1 cycles through5 and17 have zero centered leading defect in their
own return normalizations. A comparison equal to a cyclic reference
has value zero. The5x+1 cycles through13 and17 have complete return
multiplier125/128, while quinary GE uses3125/128, its own offsets and
guards, and primes2,5. No ternary constants or3-adic gain is transferred.
The research owner's evidence retains all four complete native cycles.
No recognized published open-problem consequence is known from these
scoped identities alone. A useful original-source form supplier remains
open; source cancellation does not bound its coefficient lifts.
