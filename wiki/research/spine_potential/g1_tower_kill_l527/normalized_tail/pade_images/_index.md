---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images
desc: |
  Actual adjacent Pade images have rank and an integral kernel sequence;
  finite defect escape passes, while cofinal height and H1 selection remain open.
tags: []
sources: []
created: 2026-10-27T02:30:00Z
updated: 2026-10-27T02:41:47Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/evidence/_index|evidence/]]: Reconstruct exact source and image modules, verify retained escape
witnesses, and reproduce the scalar height failures and transport controls.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/orbit_scope|orbit_scope]]: A positive integer ramp bank would give an H1 divergent orbit;
an elementary plateau inequality excludes only sufficiently long plateaus.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/repairs|repairs]]: Exact nonvanishing repairs, failed paid-height tests, and countermodels
delimit the remaining arithmetic gap without asserting a universal ceiling.

***

## Target and whole argument

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]:
exclude a divergent positive-integer shortcut orbit whose
present-dominated depths tend to infinity. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/_index|mixed-grid argument]]
supplies cofinal rank, local Smith data and two-vector volume savings
for regular ramps. It leaves actual arithmetic escape open. The
construction here changes to an exact partial-Pade source and its
four-coordinate evaluated image. It does not supply a cheap inverse
into that earlier coefficient lattice or the original L3000 family.

| Link | Standing and remaining input |
|---|---|
| S1, fixed-integer reduction | Held through L601/L577; retain the full prefix and all intervening bursts at one integer. |
| S2, pd exit/depth envelope | Held through L1453; neither regular-window selection nor coefficient height follows. |
| S3, concentrated schedules | The L1452 fixed-term specialization remains conditional at its recorded source scope. The elementary plateau calculation in orbit_scope gives a separate sufficient exclusion. |
| S4, three-phase calibration | L3335 and finite-window L3290 remain author-proved; the original L3002-family assertion is not settled. |
| S5, actual regular escape | L3294 supplies exact nonvanishing. L3295 supplies rank four and an integral exact sequence. [GAP M] is a cofinal ordinary-norm bound for an actual escaping image vector. |
| S6, defects and irregular words | L3296 transfers a supplied pair through one permanent unit defect, with its full prefix and quadratic charge. [GAP B] is cofinal height with general defects and shallow bursts. |
| S7, selection and slower depth growth | [GAP S] is an integer-specific matching-window theorem or a direct supplier for residual H1 words, including unbounded plateau lengths. |
| S8, integer closing | A nonzero ordinary integer value is at least its dyadic divisor and at most its fully paid coefficient norm times the appropriate power of the same fixed integer. |

These links are a proof plan, not an exhaustive decomposition theorem
for H1. In particular regular-ramp nonintegrality would not discharge
GAP B or GAP S. [orbit_scope](orbit_scope.md) proves why ramps are
necessary test cases, without asserting a converse or a certified
strict weakening of the target.

## Full bank and source image

Set q=3/2 and, for j=hb+s with 0<=s<h,

    phi(j)=hb(b+1)/2+s(b+1),
    H(w)=sum_(j>=0)q^(-phi(j))w^j,
    R(w)=sum_(s<h)(w/q)^s,        H(w)=R(w)+(w/q)^h H(w/q),
    w_k=2q^(-k-1),              rho=-H(w_0)/3.

For k>=0 define A_0=1,B_0=0 and

    A_(k+1)=A_k(w_k/q)^h,        B_(k+1)=B_k+A_k R(w_k).

Then H(w_0)=B_k+A_k H(w_k). If P,Q have degrees at most n and
F=QH-P has order at least sigma=n+r+1, the original-bank form is

    L_k(M)=-3Q(w_k)M-B_k Q(w_k)-A_k P(w_k).

Its value at rho is A_k F(w_k). Dropping A_k or B_k changes the
problem. Negative k, when used in the scalar tests, uses the inverse
functional equation with the complete same-bank pullback; it asserts
no positive backward orbit.

Take the saturated integral coefficient kernel Gamma(n,r) of these
cancellation equations. At each point separately, jointly clear all
denominators of its whole image and divide the gcd of all resulting
coordinates. Individual source rows are not separately made primitive.
Let J(n,r,k) be that integral image, s(n,r,k) its rational scaling,
and V_k its least actual value order. Put V=max(V_k,V_(k+1)) and
alpha_i=2^(V-V_(k+i)). The actual aligned image I in Z^4 has pairs
alpha_i J(n,r,k+i) coupled by the same source Q. It is neither padded
nor saturated after evaluation.

## Structural progress and exact height gap

[[theory/g1_tower/L3294_phase_kink_pade/_index|L3294]] proves monic
normality at each phase kink, including a nonvanishing radius for the
entire remainder. Thus delayed nonvanishing is not an obstruction for
that family. Its paid scalar heights still fail the tests in
[repairs](repairs.md).

[[theory/g1_tower/L3295_adjacent_pade_image/_index|L3295]] proves
rank I=4 when r>=1 and n-r>=h+2. The key integral factor is
f_k(w)=3^(k+1)w-2^(k+2). The kernel of the first pair consists
exactly of source pairs divisible by f_k, with the quotient source
Gamma(n-1,r+1). Thus

    pi(I)=alpha_0 J(n,r,k),
    ker pi={0}^2 x gamma J(n-1,r+1,k+1),
    gamma=-alpha_1 s(n,r,k+1)2^(k+2)/(3s(n-1,r+1,k+1)).

Let P0 be the projection and K0 the vertical lattice. In coefficient
1-norm the theorem supplies an escaping row of norm at most

    lambda_1(P0)+2 lambda_2(K0).

It also gives lambda_3(I)<=lambda_1(P0)+lambda_2(K0). This is a
bound in evaluated coefficients; it asserts no inexpensive inverse
into the polynomial source. For an escaping row (a,b,c,d), ad-bc!=0
means the two affine forms have no common root. An ordinary integer
realizer M must satisfy

    2^V <= max(1,abs(M)) (abs(a)+abs(b)+abs(c)+abs(d)).

**Open input.** A cofinal bound
V-log2(lambda_1(P0)+2lambda_2(K0)) tending to infinity would suffice
on this fixed bank. A cofinal saving for lambda_3(I) also suffices.
Neither is proved. Computing the index does not bound the required
second minimum: L3295's explicit J_M(2^v,g) has a short root vector
but every independent non-root vector has norm at least
2^v/max(1,M). It is a countermodel to an index-only inference, not
an actual-image counterexample.

There is also an exact index formula before joint scalar normalization.
If C is the primitive integer cancellation matrix and E the cleared
four-row evaluation matrix, both of full combined row rank, then

    [Z^4:E(ker_Z C)]
      =gcd(maximal minors of [C;E])/gcd(maximal minors of C).

Indeed the image of [C;E] projects onto im C with kernel E(ker C).
Taking the index in Z^r x Z^4 proves the ratio. It needs estimates
for actual arithmetic minors and minima; it is not a height estimate.

## Finite certificates and arithmetic

The [evidence](evidence/_index.md) rebuilds the kernels by HNF and
checks the unimodular transforms. It reconstructs the entire image
and verifies the retained four-integer witnesses by exact membership,
their nonzero pair determinant, and both same-bank congruences.
Here H is the bit length of the total four-coordinate 1-norm.

| h=5, (n,r,k) | V | H | V-H | 2-primary Smith orders | index bit length |
|---|---|---|---|---|---|
| (10,5,0) | 80 | 70 | 10 | 0,33,80,86 | 279 |
| (20,10,0) | 157 | 116 | 41 | 0,48,157,163 | 441 |
| (20,10,2) | 264 | 194 | 70 | 0,60,264,272 | 771 |
| (30,15,0) | 249 | 182 | 67 | 0,63,249,257 | 695 |
| (30,15,2) | 386 | 275 | 111 | 0,75,386,396 | 1084 |

The corresponding odd-index bit lengths are 80,73,175,126,227.
The index is too large to force the needed three short independent
vectors by generic counting. These witnesses certify finite arithmetic
placement, not shortestness or an asymptotic law. Rank four in the
first row is checked directly, outside the sufficient theorem range.

The integral vertical-kernel HNFs give gamma values -708588,-12,-432,
-12 at the first four corresponding (n,r,k) above; the additional
h=3,n=18,r=9,k=0 test gives -972. At h=5,n=30,r=15,k=0 the full
Smith factors are

    1,  2^63*3,  2^249*3^28*5^2*19,  2^257*3^39*5^2*19.

At n=40,r=20,k=0 each joint normalization has content 25, and the
last two odd non-3 Smith parts are 13*19. Common content cancels
observed factors, so an accumulating q-factorial guess is not a proved
index formula. No cofinal content or second-minimum estimate is known
from these observations.

## Permanent defect and the live repair

[[theory/g1_tower/L3296_permanent_defect_transfer/_index|L3296]]
gives rho_J=C rho+b for the bank with one permanent extra depth
after J=hm. Its explicit denominator transfers every escaping affine
pair with the same guaranteed precision and additional height
(log2 3)J^2/(2h)+O_h(J+1). This conditionally preserves a supplied
quadratic saving for fixed J and for suitably small J/n. It supplies
neither that base saving nor an actual integer realization.

To test the actual image, apply the rational substitution to its
entire basis, jointly clear denominators and content at each point,
align the actual values, and reduce the resulting integer image.
A separate direct sum for rho_J verifies the substitution. Moving
the evaluation points toward a late defect repairs the finite failure
at the early points:

| h=5, n,r,J | k | V | H | V-H |
|---|---|---|---|---|
| 20,10,20 | 0 | 122 | 203 | -81 |
| 20,10,20 | 2 | 229 | 243 | -14 |
| 20,10,20 | 4 | 356 | 276 | 80 |
| 20,10,20 | 5 | 427 | 324 | 103 |
| 30,15,30 | 0 | 204 | 351 | -147 |
| 30,15,30 | 2 | 341 | 404 | -63 |
| 30,15,30 | 6 | 675 | 495 | 180 |
| 30,15,30 | 7 | 771 | 574 | 197 |

These are fully paid affine images of this precise source kernel.
They are not certificates in an independently prescribed diagonal
coupling, carry kernel, original L3000 lattice, or mixed-grid module.
The finite successes leave the cofinal height gap open even for
k comparable to J/h.

## Controls, failure scope and next step

All algebraic normality and common-factor arguments transport to odd
multipliers, including c=5, and both signs. No cofinal height conclusion
for either control follows. For the constant-depth 3x-1 cyclic bank,
H(w)=1/(1-w), w=8/9 and H(w)/9=1. Exact Pade pairs
Q=(1-w)T,P=T produce multiples of M-1, with zero pair determinant.
The ramp's strict-kink theorem is not applicable to that rational
coefficient sequence. An affine substitution preserves double roots
as well as simple roots. No source polynomial's seed-seven root is
removed by content division or replaced by a different tape's root.

The failed monic and explicit-product height tests rule out the
displayed repairs at those parameters. They do not prove a universal
Pade ceiling. Containment in a generic value lattice does not erase
the arithmetic of the actual source, and the capacity criterion is
sufficient rather than equivalent to nonintegrality; the counterexample
is in [repairs](repairs.md).

The next arithmetic task is a cofinal second-minimum bound for the
specific smaller single-point image in L3295, retaining its exact gamma
and k proportional to a possible defect location, or an escaping
construction that bypasses that minimum. The source factorization and
passing paid defect tests make that task concrete. Index alone has
failed its counterexample test. After such a bound, the distinct GAP B
and GAP S obligations still require a supplier on actual H1 windows:
only min(A,V) is usable when a fixed integer matches a model bank to
precision A. Separate finite realizers cannot provide that integer.
