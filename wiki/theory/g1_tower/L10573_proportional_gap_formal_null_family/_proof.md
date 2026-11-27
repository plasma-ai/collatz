---
name: theory/g1_tower/L10573_proportional_gap_formal_null_family/_proof
desc: "The exact four-window recurrence lifts to nonzero integral polynomial inputs of linear degree and coefficient height, with both formal scalar outputs zero."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10573_proportional_gap_formal_null_family/_proof

***

Let h>=6, m=floor(18h/5), D=floor(h/6), a in {3,5}, and choose
four consecutive windows delta=d,d+1,d+2,d+3 with -D<=d<=D-2.
Use P_delta,C_delta and the direct variable u from L10563. For these windows, put beta=a/2 and z1=t^275/a^10.
Rescale the local node variable by z1 q^m. Its nodes become

    u_j=beta q^(d+j), v_j=q^(-d-j-1), j=0,1,2,
    w_0=beta q^(-h-1), w_1=q^(-h-1).

Let U_j(x) be the product of the first j u-roots and the last3-j v-roots.
The scaled local null polynomial is

    R(x)=z1 q^m (x-u_0)(x-v_2)
                 -q^(2h)x(x-w_0)(x-w_1).

Expand R=sum gamma_j U_j by its values at u_0,u_1,v_2 and its leading
coefficient, as in L3693. Each gamma_j is linear in z1 and rational in q
over Q(beta). Since the source normalization has

    F_d/F_(d+j)=beta^j q^(2dj+j^2),

the normalized source relation has coefficients
V_j(q)=beta^j q^(2dj+j^2) gamma_j(q). Clear the common rational-function
denominator and negative q powers, without requiring any primitive division for the uniform bound.
Substitute q=t^26 u/a, expand in the fixed twenty-element field basis,
and clear ALL rational coordinate denominators. The resulting nonzero
integral tuple W_j(u) in Z[t][u] satisfies full field identities

    sum W_j(u) P_(d+j)(u)=0,
    sum W_j(u) C_(d+j)(u)=0.                           (NULL)

The full B0,B1 identities follow from the same recurrence proof; the
retained computation checks the displayed A,C identities directly.

Only a fixed number of rational operations on Laurent monomials of O(h)
exponent occurs when m=O(h), |d|<=h. Clearing denominators gives degree
O(h) and coefficient log-height O(h). Substitution and field reduction
retain these bounds, since the needed powers of2 and a have exponents
O(h). This is a uniform argument, not an extrapolation of small orders.

The local endpoint coefficients are nonzero by L3693, and the actual q
does not annihilate their denominators. The evaluated input is nonzero.
Complete original normalization, 2a^(Emax-E_delta)t^(-e_delta), costs
at most s h^2+O(h) in the original input norm, with
s=(37/120)log2(a). BOTH formal scalar outputs nevertheless vanish, and
the exact odd-bank character is zero wherever it is applicable.

The retained finite witnesses, with optional common polynomial factors
removed and every coordinate denominator then cleared again, have:

| h | a | left window | degree | max coefficient bits | coefficient sum bits |
|---|---|---|---|---|---|
|6|3|-1|27|59|62|
|6|5|-1|27|86|88|
|12|3|-2|49|100|102|
|12|3|0|57|100|104|

Every coefficient of both field outputs is checked as zero, before
specialization. The complete polynomial coefficients and paid original
inputs are retained. The latter are nonzero; the h12 right-endpoint
relation is checked in the even original-bank class. These are actual
source counterexamples to inferring nonzero formal output from a cheap
nonzero input. They do not say that every cheap input is formal-null.

Consequence for selection: the radial argument pays the Taylor order once a nonzero
formal output has been selected. Homogeneous counting has not selected
one. The next selection theorem must remove these exact cheap formal
relations and still certify original-bank value separation for a first
Taylor pair. These relations provide valid null corrections but preserve
the scalar outputs; they cannot by themselves shrink an expensive
output. The full-even-kernel route still permits and needs changes to
the outputs. The first-pair selection supplier and the original affine supplier remain open.

The endpoint coefficients are nonzero rational functions of q, and the
actual q=t^26/a is not a pole or zero of their denominators by L3693's
node separation. Thus clearing the common denominator before specialization
does not erase the evaluated input. The uniform construction can retain
all common factors: only a fixed number of sums and products of Laurent
monomials with O(h) exponents is needed, so no coefficient-growth estimate
for polynomial gcd division is required by the all-order proof.

Negating eta only negates C. The same null identities hold for the signed
offset and the multiplier control; no statement about their other tapes
or cycles follows. The obstruction concerns a proposed implication from
cheap nonzero input to formal scalar escape, not the existence of a
different useful input. The exact remaining conjunction is recorded in
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/taylor_quotient|the first-pair sketch]].
