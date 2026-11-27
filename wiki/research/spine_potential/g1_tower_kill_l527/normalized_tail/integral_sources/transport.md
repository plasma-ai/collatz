---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/transport
desc: |
  Exact minimum criteria, fixed-seed loss and the distinct weighted integer source behind two-point approximation.
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/transport

***

All proofs here are author-recorded. Use the notation of
[[theory/g1_tower/L3294_phase_kink_pade/_index|L3294]] and
[[theory/g1_tower/L3295_adjacent_pade_image/_index|L3295]]:
$q=3/2$, $\phi_h(hb+s)=hb(b+1)/2+s(b+1)$,
$H(w)=\sum_{j\ge0}q^{-\phi_h(j)}w^j$,
$R(w)=\sum_{0\le s<h}(w/q)^s$, and $w_k=2q^{-(k+1)}$.
The old polynomial source $\Gamma(n,r)$ has integral $Q$, rational $P$,
degrees at most $n$ and contact $n+r+1$. Its entire evaluated image is
cleared and divided by its joint coefficient content; call that factor
$s(n,r,k)$ and the resulting lattice $J(n,r,k)$. These are different
sources from the reciprocal-parameter source $\Gamma(D,L)$ of the
[interface](interfaces.md).

The full original-bank affine form is
$E_k(P,Q)=-A_kP(w_k)-B_kQ(w_k)-3Q(w_k)M$, where
$H(w_0)=B_k+A_kH(w_k)$,
$A_k=2^{hk(k+5)/2}/3^{hk(k+3)/2}$, and $B_k$ is the full prefix.
Finite two-dimensional basis norms are upper bounds, not claims that
reduction found exact successive minima.

## What the image's arithmetic minimum must actually control

Every tested single-point image has HNF

    [[1,b],[0,c]],       g=gcd(b,c) odd,
    c=g*2^V*e,          e odd.

Writing b=g*t, this is exactly

    J={(a,g*s): s=t*a mod (2^V*e)}.                    (J)

Indeed a row combination is (a,ba+cu); dividing its second coordinate
by g proves both inclusions. In particular the image retains a
congruence modulo the odd e in addition to its bank congruence modulo
2^V. It is not always just a dyadic value lattice with a scaled slope.

The odd factors e for n=20,30,40 are respectively 1,19,247 in both
the projection and smaller images at the tested k. These equalities follow from the actual HNFs; no
all-order formula for e or g is asserted.

This gives a useful way to state the next arithmetic obligation without
dropping the extra congruence. In dimension two, in coefficient 1-norm,

    lambda_2(J)<=4 det(J)/lambda_1(J).                   (MIN)

For completeness, choose a Euclidean shortest vector v, of length s.
It is primitive in J and extends to a basis v,w. Subtract an integer
multiple of v from w to put its parallel component in [-s/2,s/2].
Its perpendicular component has length det(J)/s. Since v is shortest,
s^2<=2 det(J)/sqrt(3). Consequently both basis vectors have Euclidean
norm at most 2 det(J)/s. Comparing Euclidean and 1-norms, and using
s>=lambda_1(J)/sqrt(2), proves (MIN).

Write J0=J(n,r,k) and Js=J(n-1,r+1,k+1). Two precise sufficient
arithmetic conditions for L3295, with no special HNF shape assumed, are

    det(J0)/2^(2V_k) -> 0,
    lambda_1(Js)/(abs(gamma)*det(Js)/2^V) -> infinity.   (AR)

If the displayed HNF shape holds, let V_s be the smaller image's value
order, and let g_s,e_s be its factors in (J). These conditions read

    e_0*g_0/2^V_k -> 0,
    lambda_1(J(n-1,r+1,k+1)) /
      (abs(gamma)*2^(V_s-V)*e_s*g_s) -> infinity.

The first is sufficient for a small projection by the elementary
two-dimensional first-minimum bound. The second, by (MIN), gives
lambda_2(K0)/2^V -> 0. Neither condition is proved cofinally here.
This is a sufficient criterion, not a claimed reduction in the
difficulty of bank nonintegrality.

Finite lower bounds can be certified as well as upper ones. For any
integer basis B of J, z B^(-1) is a nonzero integer row for nonzero
z in J, so

    lambda_1(J)>=1/max_abs_entry(B^(-1)).

In dimension two this is det(J)/max_abs_entry(B). The image driver
computes this bound from each returned basis and records its bit
length and the fully normalized ratio in (AR). This avoids treating a
returned short row, which is an upper bound, as a lower bound on the
first minimum. The evidence constructs such finite lower bounds; they supply no cofinal
checks of (AR).

There is an explicit reason neither (J) nor the size of g,e alone
proves that bound. If the bank were an integer M, its root line meets
(J) in a vector whose norm is at most e*g*(1+abs(M)): substituting
(a,g*s)=(-M*g*s,g*s) makes the congruence

    (1+M*g*t)*s=0 mod (2^V*e).

The dyadic factor already divides 1+M*g*t, since the whole image has
value order V at M. Taking s=e works. This is a root vector, not a
contradiction or an actual integer realization of the ramp.

**Standing.** The HNF classification and this root-vector implication
are proved elementary statements. Their finite application is exact.
The needed lower first-minimum estimate (or the original upper
second-minimum estimate) is open for this actual arithmetic sequence.
The tests give no cofinal law for its residues, and no new theorem
bounding their Diophantine approximation has been established here.
This is the exact failure point of the direct image attack.

### Copying a source through the functional equation has no free gain

For (P,Q) in Gamma(n,r), set D=3^n and

    Q+(w)=D Q(w/q),
    P+(w)=D[R(w)Q(w/q)+(w/q)^h P(w/q)].

Then Q+ is integral, both degrees are at most n+h, and

    Q+ H-P+=D(w/q)^h (QH-P)(w/q).

Thus this is an integral map Gamma(n,r) -> Gamma(n+h,r), and the
original-bank coefficient pairs satisfy exactly

    E_k(P+,Q+)=D E_(k+1)(P,Q).

Writing s for the joint normalizations, put

    theta=D s(n+h,r,k)/s(n,r,k+1).

One has theta J(n,r,k+1) contained in J(n+h,r,k). Moreover theta is
an integer: every coordinate of theta J is integral and the gcd of all
coordinates of the primitive joint image J is one. Bezout then clears
the denominator of theta. Consequently

    V_new <= V_old+v2(theta),
    V_new-log2(theta B) <= V_old-log2 B-log2(oddpart(theta)).

The same non-improvement holds if the higher precision of the copied
subimage itself is used. This proves only that copying fixed rows gives
no free paid improvement. It does not bound the larger image's new
combinations, or primitive normalization of a different source.

[functional_transport](evidence/util/functional_transport.py) verifies the entire polynomial identity,
all source cancellation equations, image inclusion indices and actual
bank precisions. Its finite results are:

| h,n,r,k | theta | V_old,V_new | old copied-basis margin | transported margin | fresh target basis margin |
|---|---|---|---|---|---|
| 5,10,5,0 | 3^9 | 80,59 | 19 | -16 | 6 |
| 5,20,10,0 | 3^9 | 157,121 | 56 | 6 | 35 |
| 5,20,10,2 | 3^9 | 264,228 | 82 | 32 | 69 |

Here a basis margin uses the largest returned two-dimensional basis
norm. No assertion of exact successive minima is made.

**Standing:** the transport identity and inequality are proved. The
proposed free contraction is false. The larger image's new arithmetic
directions remain unbounded by this argument.

### Fixed seeds have a provably negative long-shift asymptotic

There is a sharper reason that merely iterating a fixed seed cannot
repair this loss. Fix rational P,Q with Q nonzero. Form the full
original-bank pair E_k, divide its full scalar content, and let V_k,H_k
be the actual dyadic value order and logarithmic coefficient norm.
For all sufficiently large k, with h fixed,

    V_k=(h/2)k^2+O_(P,Q,h)(k),
    H_k=(h/2)log2(3) k^2+O_(P,Q,h)(k).                 (FS)

Here replacing H by bit length changes only O(1). Therefore its paid
margin tends to minus infinity quadratically. A fixed finite list of
seeds has the same obstruction. This is not a theorem about combinations
whose coefficients vary with k, nor about degree growing with k.

Proof, including the content issue. Cancel gcd(P,Q), clear their fixed
denominators and use coprime integer P,Q. The finitely many evaluation
points where the canceled factor vanishes are irrelevant to (FS).
Let m=max(deg P,deg Q), x_k=2^(k+2), y_k=3^(k+1), and

    p_k=y_k^m P(x_k/y_k), q_k=y_k^m Q(x_k/y_k),
    a_k=h k(k+5)/2, b_k=h k(k+3)/2.

The functional prefix has A_k=2^a_k/3^b_k. With
beta_k=3^b_k B_k integral, an integer representative of E_k is

    C_k=-beta_k q_k-2^a_k p_k,
    S_k=-3^(b_k+1)q_k.

The coprime homogeneous P,Q have a fixed nonzero resultant. Bezout
identities and gcd(x_k,y_k)=1 show gcd(p_k,q_k) divides a fixed
integer. Hence the content of (C_k,S_k) at primes other than 2,3 is
bounded. Its 2-order is at most v2(q_k)=O(k).

To bound its 3-order without assuming a favorable absence of
cancellation, use the formal Laurent series

    G(w)=sum_(j>=1) sum_(0<=s<h)
      q^(-h j(j-1)/2+(j-1)s) w^(s-hj).

Its k-block truncation is exactly G_k(w_k)=B_k/A_k. The formal
series -G satisfies the same functional equation as H. It is not
rational: a nonzero finite pole would propagate along an infinite
q-orbit; a pole at zero is incompatible with the factor w^h; and
a polynomial solution is ruled out by the highest degree. Therefore
P+QG has a largest nonzero Laurent power, say c w^e.

At w_k the corresponding term has 3-order -e(k+1)+v3(c). It is
uniquely least for large k even when G is replaced by G_k. To check
the last assertion rather than claim convergence of G, fix a sufficiently
large J. Each remaining term, indexed by J<=j<=k and a monomial
w^i of Q, has 3-order

    (hj-s-i)(k+1)-h j(j-1)/2+(j-1)s+v3(Q_i).

Its lower bound is a concave quadratic in j; the two endpoints have
orders [hJ-(h-1+deg Q)]k+O_J(1) and (h/2)k^2+O(k).
Choose J to put the first above -e k+O(1). The finitely many earlier
terms have their unique leading Laurent term for large k. Thus
v3(P(w_k)+Q(w_k)G_k(w_k))=O(k), and consequently v3(C_k)=O(k).
This proves the entire primitive content has logarithm O(k).

At the real place, B_k is bounded, A_k decays quadratically in its
logarithm, and Q(w_k) has size exp(O(k)) with a matching lower bound
because Q is fixed and nonzero. Thus the integer representative's norm
has logarithm b_k log2(3)+O(k), proving the height in (FS).
At the dyadic place, QH-P is a nonzero analytic power series, with
some fixed first degree sigma. Its first term uniquely determines its
value at w_k for large k. Since v2(A_k)=a_k,
v2(A_k(QH-P)(w_k))=a_k+sigma(k+2)+O(1). Primitive division loses
only O(k) dyadic order, proving the other half of (FS).

For Q=0 the primitive pair is a constant unit and gives no saving.
The same proof works with multiplier five, replacing the 3-place
and log2(3) by the 5-place and log2(5). Sign reversal preserves the
norm and the corresponding-bank valuation.

The first test uses P=3,Q=3-2w at h=4 and h=5, and a reduced source
row from Gamma(10,5) at h=5. At k=0,5,10,20,40 their paid margins
are respectively

    h=4 geometric seed: 12,8,-52,-348,-1642;
    h=5 geometric seed: 15,10,-67,-440,-2062;
    h=5 actual fixed source row: 19,0,-91,-493,-2174.

The deterministic construction and fixed inputs are in [functional_transport](evidence/util/functional_transport.py) and
the generated evidence output. These scalar primitive tests are separate from joint image
normalization; no resulting row is falsely asserted to remain in J.

**Standing:** (FS) is author-proved above. It rules out this precise
fixed-seed repair, not the actual-image minimum problem.

### Two-point cancellation: monic covariance, not a new monic supplier

The content calculation suggests canceling terms at infinity as well
as at zero, using P,Q that depend on the order. This was tested before
ending the attempt. Extend phi_h to all integers by its block formula.
Then G(w)=sum_(ell>=1)q^(-phi_h(-ell)) w^(-ell).

Require deg Q<=n, deg P<=n-1 and

    QH-P=O(w^A) at zero,
    P+QG=O(w^(-B)) at infinity.                        (TP)

The Q equations are precisely

    sum_(i=0)^n Q_i q^(-phi_h(j-i))=0,
                   1-B <= j <= A-1.                  (TPQ)

P is then minus the nonnegative-power part of QG. For the monic
case A+B=n+1 and h|A,n, put t=(2n-A)/h. Let (P*,Q*) be the
monic phase-kink pair with K=n from L3294. Define C_t,U_t by

    H(q^t w)=C_t(w)+U_t(w)H(w),
    U_t=w^(ht)q^(h t(t-1)/2).

The exact monic solution of (TP) is

    Q(w)=q^(-tn)Q*(q^t w),
    P(w)=q^(-tn)[P*(q^t w)-C_t(w)Q*(q^t w)]/U_t(w).

The quotient is polynomial because the old remainder has order 2n.
The identity phi(j-ht)=phi(j)-tj+h t(t-1)/2 transforms (TPQ)
to the old monic equations; the strict-kink minor gives uniqueness.
At k>=t its whole original-bank affine form is q^(-tn) times the
old form at k-t. Thus primitive forms and paid margins coincide.

[two_point_pade](evidence/util/two_point_pade.py) verifies the polynomial identities, not just
matching norms. The balanced first tests give these best scanned
margins, with all original-bank costs paid:

| h | n | A,B | best k | V,H | V-H |
|---|---|---|---|---|---|
| 4 | 8 | 4,5 | 5 | 118,108 | 10 |
| 4 | 16 | 8,9 | 10 | 368,509 | -141 |
| 4 | 24 | 12,13 | 14 | 660,1249 | -589 |
| 4 | 32 | 16,17 | 18 | 1041,2525 | -1484 |
| 5 | 10 | 5,6 | 5 | 147,149 | -2 |
| 5 | 20 | 10,11 | 10 | 459,703 | -244 |
| 5 | 30 | 15,16 | 14 | 830,1793 | -963 |
| 5 | 40 | 20,21 | 18 | 1303,3745 | -2442 |

Unbalanced A at (h,n)=(4,16),(5,20) gives the same old families
with the predicted changed shift. The formal covariance also passes
multiplier-five checks at h=1,3,4,5. This is not an all-degree upper
bound on the scalar margin: it is an exact family identification.

**Standing:** the hoped-for new monic supplier is ruled out by
covariance. It does not rule out the freed integral source below.

### The freed integral source survives that obstruction

Let r=A+B-1<n, h|(n+B), t=(n+B)/h, and define GammaTP(n,A,B)
by (TP), with Q integral and P rational. Over Q, the exact map

    Q_new(w)=Q_old(q^t w),
    P_new=[P_old(q^t w)-C_t(w)Q_old(q^t w)]/U_t(w)       (TW)

is an isomorphism from the rational source Gamma(n,r) to (TP).
The old remainder's order n+r+1 equals ht+A, so the quotient has
no pole at zero and the new remainder has order A. It has degree
at most n-1. Since C_t/U_t is the first t blocks of G, its infinity
error has order at least B. The coefficient identity in (TPQ)
gives the inverse. For k>=t,

    E_k(P_new,Q_new)=E_(k-t)(P_old,Q_old).

However, on integer Q-coordinates (TW) is the diagonal map
diag(q^(ti)); it is not unimodular. Precisely, the old-coordinate
source of GammaTP is

    (Gamma(n,r) tensor Q) intersect
          diag(q^(-ti)) Z^(n+1).                      (W)

Therefore identifying the rational spaces or monic rays does not
identify the actual images. The difference is at the primes 2 and 3.
This is the repair left live by the monic test.

Define JTP by the same entire-image denominator clearing and joint
content division as J, at the actual point k. The common-factor proof
extends without changing its arithmetic premise. If the first pair is
zero, both P,Q have the primitive factor
f_k=3^(k+1)w-2^(k+2). Dividing it preserves order A at zero and
increases the infinity order to B+1. Gauss's lemma preserves integral
Q. Thus the smaller source is exactly GammaTP(n-1,A,B+1), with
the same t, and the vertical kernel of the aligned adjacent image is

    gamma JTP(n-1,A,B+1,k+1),
    gamma=-alpha_1 sTP(n,A,B,k+1)2^(k+2)
                   /[3 sTP(n-1,A,B+1,k+1)].

The rational rank arguments transfer through (TW). Under
n-r>=h+2, both source and twice-divided source have the kink minors
used in L3295, so the coupled image has rank four. Its determinant
and escaping-row bound have the same proof as L3295.

[two_point_image](evidence/util/two_point_image.py) constructs the saturated integral kernel of
(TPQ) with checked HNF transforms. It checks (TW) on the source
rows, retains joint normalization, and reconstructs the vertical
kernel and an explicit nonzero-determinant four-coordinate witness.
Exact triangular division checks membership; both same-bank values
are checked. It obtains:

| h,n | A,B | actual k | V | sufficient H | V-H | actual witness H | witness value orders |
|---|---|---|---|---|---|---|---|
| 5,20 | 6,5 | 5 | 213 | 144 | 69 | 142 | 213,213 |
| 5,20 | 6,5 | 7 | 320 | 228 | 92 | 226 | 322,322 |
| 5,30 | 11,5 | 7 | 370 | 231 | 139 | 230 | 370,370 |
| 5,30 | 11,5 | 9 | 507 | 332 | 175 | 328 | 507,507 |
| 5,20 | 1,10 | 6 | 214 | 152 | 62 | 150 | 214,214 |
| 5,30 | 1,15 | 9 | 372 | 251 | 121 | 248 | 372,372 |
| 5,40 | 1,20 | 12 | 571 | 359 | 212 | 353 | 574,574 |
| 4,24 | 5,8 | 8 | 300 | 194 | 106 | 191 | 301,301 |

The first and third rows improve the unweighted sufficient
margins 41 and 67 at n=20 and 30 with old k=0. They do not prove
an asymptotic improvement. The extra parameter test shows that moving
all but one forward condition to infinity is not automatically better.

The single-point images themselves already give independent affine
pairs: for (h,n,A,B,k)=(5,20,6,5,5) and (5,30,11,5,7), their
returned two-row bases have (V,H)=(167,92) and (309,163).
Independence alone supplies non-simultaneous vanishing at any M. Thus
one can also attack lambda_2(JTP)/2^V -> 0 directly, without the
adjacent gamma payment. By (MIN), a sufficient arithmetic input is

    lambda_1(JTP)/(det(JTP)/2^V) -> infinity.            (WMIN)

The rank and source change prove neither (WMIN) nor its adjacent-image
analogue. The integer-root-plane counterexample still refutes an
inference from index and local orders alone. The surviving new object
is the actual weighted module (W), including its off-diagonal residue
data; it is not just its determinant.

**Standing:** (TW), (W), the common-factor kernel and closing
implications are author-proved. All displayed witnesses are exact
finite constructions. The cofinal arithmetic estimate is open, not
false and not established by fitting these margins.
