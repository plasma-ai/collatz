---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/source_equations
desc: "Full source eliminants, normalized positive tolls and an exact construction for arbitrary finite circuit polynomials."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/source_equations

***

Use the shortcut map T(x)=x/2 on even inputs and (3x+1)/2 on
odd inputs, starting from one positive ordinary integer n. Write v_t=x_t+1.
A head is time zero or the time immediately after an even input. At head
tau_b write v_(tau_b)=2^d_b m_b with m_b odd, and L_b=d_b+1. Put

    chi(q)=product_p z_p^v_p(q), w=s chi(3/2),
    Q_b=v_(tau_b)(2/3)^tau_b, c_b=w^tau_b chi(Q_b),
    R_(h_J)=sum_(b<J)c_b(1-w^L_b),
    M(P)=integral log(1+|P|^2), m(P)=integral log|P|,
    d(P)=integral log^-|P|.

All circles have normalized Haar measure. Every head, time power and
endpoint belongs to that unchanged source. The complete derivation and
integer-polynomial Jensen argument are in [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger|the analytic ledger]].

## Eliminating the original source

The finite-tape genericity theorem does not erase the special arithmetic of
the original. To test that special arithmetic directly, keep the original
as a variable X while fixing its actual finite parity word. For each t let

    f_t(X)=(3^o_t X+C_t+2^t)/2^t,
    C_0=0,
    C_(t+1)=3C_t+2^t on an odd input, C_(t+1)=C_t otherwise.

Then f_t(n)=v_t at the unchanged actual n. All denominators, original
coefficients and inserted tolls are retained. Substitute these forms into
the exact disconnected character relations, not just their prime supports.
The resulting source equations are:

    source 2386, heads at 0,3,24,27:
    f_0(X)f_27(X)-f_3(X)f_24(X)
      =220947*(X-2386)/134217728;

    source 1934, heads at 0,5,55,63:
    f_0(X)f_63(X)-(27/8)f_5(X)f_55(X)
      =463459709870119653*(X-1934)/9223372036854775808.          (15)

The second 27/8 is essential: 0+63-5-55=3, and it is the branch
character's time compensation. After clearing each full denominator and
dividing the entire integer content, the primitive equations are X-2386
and X-1934. Their only roots are the actual originals. The leading
quadratic terms cancel; neither equation is a generic relation of the
finite parity cylinder. This is an exact source-dependent elimination,
and is a concrete reason not to dismiss all native refinements by finite-word genericity.

The first test of this repair therefore succeeds in **source selection**.
Its second link fails at a precise missing implication: the height and
vanishing of (15) give no upper bound for the conditional log(D), or for
the signed accumulated nonlinear phase terms, on the character torus.
The relations recover an already fixed source; they do not force enough
new circuits to occur under H1, and they do not price the complete old
weight when those circuits occur. Additive evaluation at X=n is not a
smallness statement for independent prime characters. The unreduced
coefficients in (15) have not been converted into free analytic credit.

No replacement of the complete return by those four heads is made.
For 2386 the other eight blocks remain in R. For 1934 the full return
also contains the heads at 68 and 69; their removal would change the
problem. The exact one-prime core ledger in [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/core_tails|the complete core analysis]] retains them and
charges the new private block separately. This is why the selected root
and the low-degree determinant (11) are insufficient as a joint inequality.

Standing: (15) is proved by the displayed affine recurrence and exact
polynomial expansion. A source-paid implication from coupled circuit
coefficients to cofinal bounded Mahler cost is open, not refuted by the
positive finite costs. This is the remaining bridge in this
source-conditioned repair, rather than a generic-rank objection.
## Normalized toll equations

At head b put

    u_b=3^d_b m_b,
    Q_b=v_(tau_b)(2/3)^tau_b,
    delta_b=2^(tau_b+d_b)/3^(tau_b-b+d_b).

Thus u_b is the actual shifted label immediately before the even input
ending block b. It is an odd integer at least three on a positive 3x+1
orbit. Direct substitution of the complete head equation gives

    Q_b=3^(-b)(n+beta_b), beta_0=1,
    beta_(b+1)-beta_b=delta_b>0,
    delta_(b+1)/delta_b=2(2/3)^d_(b+1),
    Q_(b+1)/Q_b=(1+1/u_b)/3.                              (P1)

For example, the affine source expression in [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/source_equations|the source equations]] gives the first
identity because the number of even inputs before head b is exactly b.
Each odd input leaves beta unchanged, and the following even input adds
2^t/3^o_t. No connector is omitted in (P1).

Restarting the clock at any head i multiplies every Q by the same positive
constant. Consequently it preserves every equal-degree multiplicative
relation considered below. Normalize delta_i to one and write

    rho_0=1,
    rho_l=2^l(2/3)^S_l,
    S_l=d_(i+1)+...+d_(i+l).

The source variable in this normalization is **u_i**, not a freely
adjustable real parameter: v_(tau_i)/delta_i=3^d_i m_i=u_i after the clock
is restarted.

Consider a balanced rectangle

    Q_i Q_(i+j+k)=Q_(i+k) Q_(i+j),  1<=k<=j,
    a=sum_(l=0)^(k-1) rho_l,
    b=sum_(l=k)^(j-1) rho_l,
    c=sum_(l=j)^(j+k-1) rho_l.

Expanding the complete affine factors, rather than just their supports,
gives the exact original-state equation

    (c-a)u_i=a(a+b).                                       (P2)

In particular c>a is necessary. If every intermediate head depth is at
least two, the rho_l strictly decrease, so c<a and this balanced rectangle
cannot occur. This is a sign obstruction from the native positive tolls.
It is not an exclusion of an H1 source: H1 does not say that every late
head is deep, and a formal all-deep tape need not be one ordinary source.

For a one-head interval, (P1) gives a stronger exact conclusion:

    Q_i Q_(j+1)=Q_(i+1) Q_j  =>  u_i=u_j.

The same actual even state has repeated, so the ordinary orbit is
eventually periodic. This conclusion allows the control cycles; it does
not require their state period to equal their number of heads.

For a two-head interval the full toll is instead

    9 Q_(i+2)/Q_i = 1+T_a/u_i,
    T_a=1+2(2/3)^a,  a=d_(i+1).                            (P3)

Equality of two such ratios says T_a/u_i=T_b/u_j. Different a,b can
give different states. This is the first case the one-head repetition
argument does not settle. The specified examples give exactly:

| original | head starts i,j | internal depths a,b | u_i,u_j | T_a,T_b | common T/u |
| ---: | --- | --- | --- | --- | --- |
| 2386 | 0,9 | 1,0 | 2387,3069 | 7/3,3 | 1/1023 |
| 1934 | 0,22 | 3,0 | 1935,3645 | 43/27,3 | 1/1215 |

For 2386 the normalized a,b,c of (P2) are

    7/3, 13954048/4782969, 33554432/14348907;

for 1934 they are

    43/27, 763579531103462848/5559060566555523,
    2305843009213693952/1350851717672992089.

Their source bills a(a+b)/(c-a) are exactly 2387 and 1935. This recovers
the unchanged originals, as did (15), while retaining every intervening
depth and toll. Neither 1/1023 nor 1/1215 is an analytic discount: it is
an arithmetic ratio of actual positive labels. The next sections test
precisely that proposed discount.

Standing: (P1)-(P3) and their two source evaluations are proved. The
inference "the two starting even states of a source-selected circuit
are equal" is false beyond one-head intervals, with these two
counterexamples. They are finite convergent originals, not examples of
divergent H1 behavior. They do not refute a possible theorem that a
broader class of circuits eventually forces boundedness.
## General source-polynomial construction

The available source-polynomial construction takes a finite actual head
word d_0,...,d_K and a primitive exponent vector a_0,...,a_K with
sum a_i=0. Define

    rho_l=2^l(2/3)^(d_1+...+d_l),
    s_0=0, s_i=rho_0+...+rho_(i-1),
    e=sum i*a_i,
    F(U)=product_(a_i>0)(U+s_i)^a_i
          -3^e product_(a_i<0)(U+s_i)^(-a_i).              (P14)

Keep the full rational coefficients and denominator of F, not just its
primitive polynomial. A complete Q-character relation on the unchanged
native source implies F(u_0)=0. A root is admissible only if u_0 is a
positive odd integer, 3^d_0 divides it, n=2^d_0*u_0/3^d_0-1 is a
positive ordinary integer, and replay of that same n gives every
specified depth. These tests prevent rational roots, independently
chosen marks, and changing finite realizers from becoming premises.

To investigate unbounded depths, set the corresponding factors
2(2/3)^d to zero in F and identify the first nonzero coefficient on that
boundary. A drop in polynomial degree can produce a real root at
infinity; it must be retained, not dismissed by compactness. Clear the
original powers of three, impose the integer-root divisibilities and
the necessary equal-minimum valuation conditions, then replay every
remaining candidate. The executed first test is (P5)-(P6): the boundary
a=0,b tending to infinity has a genuine escaping real root, while its
full 3-adic equation has no positive ordinary realization. Equations
(P7)-(P8) and their exhaustive finite cases test the reflected and first
wider geometries, including the admissible 97/146 exception.

Equations (P5)-(P7) and the all-depth 3-adic proof are retained in
[[theory/g1_tower/L12485_four_head_circuit_grammar/_proof|the four-head grammar proof]].
Equations (P8)-(P10) and the full 97/146 core are retained in
[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/wider_circuits|the wider-circuit analysis]].

The analytic companion must be built from the entire original residual
sum at the same cut. It keeps all coefficients, all branch coordinates,
and every peeled-head charge, then applies the exact Jensen/root and
sublevel ledger to an admissible stratum. The executed first admissible
test is (P9): it has a bounded tail but a strictly positive root-escape
cost. The two specified returns have also been processed without
changing their old prefix; their source equations do not pay that cost.

This is a complete local construction and a tested interface to the
analytic ledger. It is **not** a complete new construction of the global
H1 supplier. To become one, it would need a proved rule acquiring and
pricing the admissible strata cofinally from one H1 original, with the
old-prefix weight and the pd-string debit included. No such rule follows
from the valuation tests here. Enumerating more local strata does not provide that global pricing premise.

The generic polynomial builder for (P14) was also executed directly on
both specified circuits and both 97/146 sources. It preserves the
full denominator, integer content, offsets, and coefficient list in
the source-circuit witness asset; each actual even-label root and original character
relation is checked. Formal cubic inputs at depths 0,1,2,10,100 reproduce
(P6)'s polynomial exactly and are explicitly labelled as calibrations,
with no ordinary source asserted. The evidence entry point reconstructs and checks these inputs.
