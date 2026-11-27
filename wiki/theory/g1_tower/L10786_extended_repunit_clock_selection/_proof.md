---
name: theory/g1_tower/L10786_extended_repunit_clock_selection/_proof
desc: |
  Either repunit factor and either excess parity admit at most one coefficient across a large-depth three-map clock interval.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10786_extended_repunit_clock_selection/_proof

***

Use [[theory/g1_tower/L10785_parity_repunit_interface/_index|L10785 for the seed interface]] with q=3, s in {-1,1}, Q=3^d>A=2^h,
x=2^e, eta in {0,1}, H=2^eta x^2, T=x+epsilon,
k=v3(T), M_u=3^(du-k), and F_c=c x^2-s x+s epsilon.
Write X=A^u H and Y=Q^u.
Allow either epsilon, including k=0. The signed clock is Q^u<A^u H<=(Q+1)^u for s=1, and
(Q-1)^u<=A^u H<Q^u for s=-1. The necessary size condition is c<=W(u). The exact coefficient endpoint is

    W(u) = (H-1)(1+AH/Q)/(T x^2 |R_u^2-1|) + (s x-s epsilon)/x^2,
    R_u=A^u H/Q^u.

For d>=max(256,2h), every nonempty clock interval has

    e>=256,  u>d^2,  du<5e,
    W(u)<9721 x (5e)^14.                                  (A1)

The clock estimates are consumed through
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773's signed clock deductions]].
Their published input is Rhin's threshold-free bound with exponent 13.3,
normalized in L328, not the asymptotic bound with exponent 7.616. The
[[../library/rhin_1987_pade_effective_measures/proposition|published proposition]]
is the source behind that import. This argument remains author-recorded.

Here is the extension argument. The L10773 deductions of u>d^2 and

    delta_u=|R_u-1| > 1/[1080(du)^14]

use the integer clock N=hu+E, not the parity of E. They therefore apply to
E=2e+eta. The clock gives E>du/2 and E<2du, so
du<4e+2<=5e and e>=256. Also H<Q^u for both signs: natively
H<=((Q+1)/A)^u<Q^u; negatively this is immediate from X<Y.
Since T>=x/2, H<=2x^2, 1+AH/Q<1+H<=(9/4)x^2, and
|R_u^2-1|>delta_u, the first term of W is <9x/delta_u and the second
is <1. This proves (A1).

At fixed e,eta,epsilon,Q,A,s, let I=[a,b] be the complete nonempty clock
interval, intersected with du>k and u>=1. Since either k=0 or
k=1+v3(e), one has 3^k<=3e and

    M_a>H/(3e)>=x^2/(3e)>max_I W.                         (A2)

The last inequality follows from

    3*9721*5^14 < 2^48,
    2^256 > 2^48*256^15,
    2*256^15 > 257^15,

and the decreasing successive ratio (1+1/e)^15. The same bounds give
M_a>x+1, so the prescribed residue is not zero modulo M_a. It need not
be a 3-unit: k=0 permits a residue divisible by three.

The nested residues

    c_u = s(x-epsilon) x^(-2) mod M_u,  0<c_u<M_u

are nondecreasing as u increases. By (A2), at most the single positive
coefficient c_0=c_a can be admitted anywhere in I. It survives the divisibility
filter precisely up to

    b_0=min(b, floor((v3(F_c0)+k)/d)).

The bank congruence c_0 T=s mod B and the bit condition
v2(c_0 T-s)=eta are independent of u. W increases natively and decreases
negatively, so the size-admitted clocks form a suffix or prefix, respectively,
of [a,b_0]. All partners start at the same

    n=(c_0 T-s)/(2^eta B).

This gives the one-coefficient reduction for both factors and parities. It does not allow checking
only one endpoint for the full partner. Every admitted terminal length still
needs all letters, total excess, and final endpoint. No analogous numerical
logarithm cap is asserted for q=5.
