---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/scalar_controls
desc: |
  Confluent-divisor counterexample, conditional cost obstruction, decimated determinant and explicit scalar repairs.
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/scalar_controls

***

These are author-recorded identities, exact counterexamples and finite
constructions. A failed displayed construction is not an upper bound over
all constructions. The whole-target gaps remain those on the
[argument page](_index.md).

### A proposed confluent repair is false

An attempted repair was to transfer the one-phase two-branch exponent

    e_m^one(n)=sum_(j>=1) max(n-m*(j+ceil(j/2)),0)

to all h. It is false even for formal scalar coefficient content.
At h=4,n=16,m=2 it predicts (q+1)^32 divides Z_(16,0)(q,X).
Take X=0, q=1008, p=1009. Direct integer modular determinant
calculation gives

    v_1009(Z_(16,0)(1008,0))=26,
    Z_(16,0)(1008,0)/1009^26 = 364 mod 1009.

Since q+1=1009, this is an exact counterexample to the proposed
divisor. It is a formal-polynomial counterexample, not a Collatz orbit.
The same order 26 is obtained independently by elimination in
formal power series over F_1009, q=-1+t, at X=0,1,7.

[cyclotomic helper](evidence/util/cyclotomic_jets.py) contains both computations. The series
algorithm factors the common least t-power from the remaining matrix,
updates the retained precision, and then uses a unit pivot. All terminal
pivots are nonzero within the retained precision. Thus its reported
orders are exact for those finite-field specializations. Such an order
is an upper bound on universal formal coefficient content, not a
universal lower divisor.

### The phase-dependent repair and its quantitative limit

A phase-sensitive proposed replacement is

    a_(h,j)=j+ceil(h*j/(h+1)),
    e_(h,m)^phase(n)=sum_(j>=1) max(n-m*a_(h,j),0).       (PH)

This is a candidate lower divisor, not a proved formula or a proved
generic equality. It models homogeneous confluence together with the
extra h phase directions of the tail. The distinction from the failed
formula is substantive: it does not merge those h directions for free.

| h,n,m | measured order at X=0,1,7 over F_1009 | (PH) |
|---|---|---|
| 4,16,2 | 26 | 24 |
| 4,24,3 | 36 | 36 |
| 4,24,4 | 24 | 24 |
| 4,24,6 | 12 | 12 |
| 4,24,7 | 10 | 10 |
| 4,32,3 | 73 | 73 |
| 4,32,4 | 48 | 48 |
| 4,48,7 | 60 | 60 |
| 3,24,3 | 39 | 39 |
| 3,30,2 | 108 | 108 |
| 5,35,7 | 28 | 28 |
| 1,16,2 | 32 | 32 |

The h=4,m=2 excess warns against asserting equality at every root of
unity. The finite tests neither prove (PH) in general nor rule out
extra arithmetic content after q=3/2.

There is nevertheless a decisive cost calculation for this particular
repair. If one supplied exactly the divisors (PH), their cubic
logarithmic contribution by the totient summation in L3292 would be

    L*C_h,  C_h=pi^(-2) sum_(j>=1) a_(h,j)^(-2),
    C_h <= (h+1)^2/[6(2h+1)^2],  L=log2(3).

The inequality follows from a_(h,j)>=(2h+1)j/(h+1) and
sum j^(-2)=pi^2/6. At h=4 the existing triangle/content estimate
would have cubic coefficient

    delta=31/24-(209/240-C_4)*L.

Here E_4=25/24, R_4=1/4, and beta_4(0)=41/240 come from the
mixed-grid proof. Using C_4<=25/486 and L>19/12 (since
3^12>2^19) gives, exactly,

    delta < 31/24-(209/240-25/486)*(19/12)
          = -1331/233280 < 0.                           (COST)

**Standing.** (COST) is proved for that proposed lower-estimate
coefficient. It does not bound the actual margin from above. Even a
proof of (PH) alone would leave this scalar h=4 estimate negative.
Fixed exceptional cyclotomic orders change only lower-order terms;
an additional cubic source of content or a different norm estimate
would be needed. No upper bound on all specialization surplus has
been proved. This is the repaired attempt's exact failure point.

**Post-mortem.** Do not claim the h=4 route is refuted, and do not
spend another pass merely verifying (PH) as if it closed GAP M.
The phase-sensitive confluence may be useful in the actual image's
normalization analysis, but its contribution to an escaping-minimum
bound is an additional unproved bridge. The direct image construction retains its missing arithmetic estimate;
(PH) does not replace that estimate.

## Targeted Rochev auxiliary: exact reduction and failed first test

The scalar auxiliary below is the specialization of the construction in
[[../library/rochev_2011_q_series_linear_independence/_index|Rochev's q-series construction]], formulas
(3.1)–(3.4), English print page 189. Its identity is re-derived here;
no theorem of linear independence from that paper is used as a premise.

Set q=3/2, w=2q^(-d), Q=q^h and
T_Q(z)=sum_(j>=0) z^j Q^(-j(j+1)/2). Put

    alpha_s=w^h q^(-s),  c_s=(w/q)^s,  0<=s<h.
    H_h(w)=sum_s c_s T_Q(alpha_s).

Restrict Rochev's variables to the bank direction x_0=3^d M and
x_s=c_s. His scalar sequence becomes

    v_k(M)=Q^(k(k+1)/2)
       [3^d M+sum_(j=0..k) sum_(s=0..h-1)
                       c_s alpha_s^j Q^(-j(j+1)/2)].

The inner sum is exactly the original h-ramp partial sum through
ell=h(k+1)-1. If

    y_ell(M)=-q^(d ell+phi_h(ell))
                [3^d M+sum_(j=0..ell)2^j q^(-d j-phi_h(j))],

then, using
phi_h(hk+h-1)=h k(k+1)/2+(h-1)(k+1),

    v_k(M)=-q^[-d(h(k+1)-1)-(h-1)(k+1)] y_(h(k+1)-1)(M).

The exponent is affine in k. Consequently det(v_(i+j)) is a nonzero
scalar multiple of

    det(y_(h(i+j)+h-1)).

After clearing denominators and dividing full coefficient content,
these are the same primitive polynomial, up to sign. The auxiliary
restricted in this way is the h-by-h decimated grid, not the unit-row,
h-column mixed grid that passed at h=3. Elementary row difference
operations used to expose a divisor do not change this determinant.
Full numerical content was already divided in the following test.

| h | n=4 margin | n=8 | n=12 | n=16 | n=20 |
| --- | --- | --- | --- | --- | --- |
| 3 | 16 | 41 | -11 | -200 | -612 |
| 4 | 1 | -124 | -599 | -1627 | -3464 |
| 5 | -29 | -302 | -1227 | -3161 | -6492 |

For h=4 the exact (V,H) pairs are (360,359), (2230,2354),
(6778,7377), (15172,16799), (28580,32044).

Standing: the scalar identity is proved here; the margins are finite
exact computations. The proposed targeted restriction fails its first
size test. This does not rule out a modified auxiliary outside this
determinant family, nor does it establish an all-order upper bound
on its specialization content.

Post-mortem: simply constraining Rochev's coefficient vector does not
create a new cancellation mechanism; it produces a coarser sampling
of the existing endpoint sequence. Further work would need a different
auxiliary or integral combinations in the literal source, not another
divisor estimate for these same computed polynomials.

## Other concrete repairs and their exact outcomes

### Explicit two-generator h=1 moment kernel

For the exact depth tape d_0=2,d_j=2+j,

    t_l=2^l q^(-(l^2+5l)/2),  q=3/2,
    F(w)=sum_l t_l w^l,  F(1)=-9M.

Take deg B<=n, deg A<=n-1 and contact 2n-1. For

    R(Z)=sum_j B_j 2^(-j) q^(j(5-j)/2) Z^j,

the contact equations are R(q^k)=0 for n<=k<=2n-2. The entire
rational two-dimensional source therefore has the explicit generators

    R_0(Z)=product_(k=n..2n-2)(Z-q^k),
    R_1(Z)=Z R_0(Z),

followed by the inverse coefficient rescaling and
A=[BF]_(<=n-1). The corresponding B polynomials satisfy

    B_1(w)=2 q^(-2) w B_0(qw)

before individual scalar normalization.

Evaluation at any nonzero w has rank two. If a source pair vanished
in both coordinates there, division by w-w_0 would give
deg B<=n-1, deg A<=n-2 and the same contact. Its moment polynomial
would have n distinct roots but degree at most n-1, hence be zero.
This proves injectivity of the two-dimensional evaluation.

For k>=2n-1, every q^k-q^r in the products has binary order -k.
The complete remainder coefficient has exact order

    v2(t_k)-degree(R_i) k + v2(the clearing scalar),

strictly increasing in k on that tail. This gives exact all-tail
precision, not a guessed first term. Clear the complete pair, divide
the evaluated full gcd, and charge ||A||_1+9||B||_1.

| n | smaller paid margin, bits |
| --- | --- |
| 8 | 21.043860 |
| 12 | 34.148102 |
| 16 | 37.518212 |
| 20 | 41.610139 |
| 24 | 49.825064 |
| 32 | 47.865366 |
| 48 | 26.534180 |
| 64 | -62.254303 |
| 96 | -336.488135 |
| 128 | -790.928014 |

The explicit basis gives positive small-order margins, but the tested
larger orders do not sustain that growth. No universal upper content estimate was proved, so the table
is not an asymptotic refutation. The known h=1 source theorem must
not be justified by the short finite trend of this Padé family.

### Explicit positive pole products

To test a root-escaping construction without using image reduction,
take

    B(z)=product_(k=2..r+1)(1-2z^k),

or its h-block version with factors 1-2^h z^(hk). Both have positive
value at z=2/3. For every numerator degree from deg B through
2 deg B, take A as the actual truncated product B Phi, retain its
true contact, and keep cases with A(2/3)B(2/3)>=0. Those have an
inadmissible nonpositive bank root. Full coefficient costs and gcds
are still charged.

At h=4, the best pole-product margins for r=2,4,8,12 are
8.711239,8.241743,-12.939544,-25.324849. The corresponding block
product margins are -0.572728,-11.602944,-58.330071,-152.682034.
At h=1 the same pole products are already negative in these tests.

Post-mortem: this explicit positivity repair supplies escape but not
enough source contact for its degree cost. It does not inherit the
near-diagonal contact of the saturated kernel. A different identity
could change that; merely choosing more factors has no support from
the first tests.
