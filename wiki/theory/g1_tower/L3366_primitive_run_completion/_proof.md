---
name: theory/g1_tower/L3366_primitive_run_completion/_proof
desc: "Complete primitive content of odd-run rows and exact completion of two aligned run rows to the independent source congruence lattice."
tags: []
sources: []
created: 2026-10-27T18:11:24Z
updated: 2026-10-27T18:11:24Z
---

# theory/g1_tower/L3366_primitive_run_completion/_proof

***

## Complete run rows and content

In the chart R=(a-2)x+eta, let w_t=(u_t,v_t) be the full row
defined by 2^t R_t=u_tY+v_t, initially (1,0). Its updates are

    odd:  (u,v)->(a*u,a*v),
    even: (u,v)->(u,v+eta*2^t).

Thus u_t=a^O_t. Since a is prime, the complete endpoint gcd is
exactly a^min(O_t,v_a(v_t)); there is no common factor two and
no other odd prime. This is endpoint content, not coefficient content.

At the word's compatible dyadic chart bank beta, a finite remaining
odd run of length d_t is equivalent to v2(R_t)=d_t. Indeed the chart
is even exactly at an odd seed, each odd step lowers its valuation
by one, and the first following even seed has odd chart. Therefore
v2(u_t beta+v_t)=E_t=t+d_t. Odd gcd division retains E_t and gives,
whenever R_t>0 at the real test bank,

    2^E_t/|Y*u_t/g_t+v_t/g_t|=2^d_t*g_t/R_t.       (1)

At a maximal start s of depth D, after j odd letters
w_(s+j)=a^j w_s, g_(s+j)=a^j g_s and
R_(s+j)=(a/2)^jR_s. Both E and (1) are constant. The corresponding
raw ratio decreases by a factor a for each odd step.

For an actual positive integer orbit, g_t divides the integer R_t:
it divides 2^tR_t and is odd. Hence R_t/g_t is a positive integer
of exact valuation d_t and is at least 2^d_t. Only this integrality
proves the primitive ceiling. A real envelope R_t>=2^d_t bounds
the raw row but does not imply the divisibility by g_t.

## All-order multiplicity recurrence

Summing the e even updates after a run of d odds gives

    u'=a^d u,
    v'=a^d v+eta*2^(t+d)*(2^e-1).                 (2)

Put kappa=v_a(v), lambda=v_a(2^e-1). If d+kappa!=lambda, the
exact new intercept valuation is min(d+kappa,lambda). In the
finite equality case it is

    lambda+v_a(v/a^kappa+eta*2^(t+d)*(2^e-1)/a^lambda).       (3)

A zero resulting intercept has infinite valuation; v=0 in (2)
directly gives lambda. The complete content exponent is the
resulting intercept valuation capped at O_t+d.

For a=3, lambda=0 for odd e and lambda=1+v3(e) for even e.
For a=5, lambda=0 unless 4 divides e, and then lambda=1+v5(e).
Here is an elementary proof of the required lifting rule. If p is
odd and A=1+p^c z with c>=1 and p not dividing z, the binomial
expansion of A^p has first nonconstant term of valuation c+1 and
every other term of strictly higher valuation. Raising to an exponent
prime to p leaves valuation c unchanged. Separate the p-part of the
exponent and use 2^2-1=3 or 2^4-1=15, respectively. The residue
orders of two are two and four, proving the zero cases as well.

Outside resonance, g'<=a^lambda. It is one unless ord_a(2)|e,
and otherwise at most a*e/ord_a(2). A resonance d+kappa=lambda
requires ord_a(2)*a^(d+kappa-1)|e. Formula (3) retains the additional
unit cancellation; no bound on that cancellation is inferred.
In particular e=1 always resets the next run's complete content
to one, regardless of earlier content. Changing eta changes the
resonant unit, not these prime-specific orders.

## Full-envelope counterexample and the single-row limit

Let P9 denote (11 0)^8 (111 0)^8 (1111 0)^8 ... . At Y=8,
the prefix 1100 has chart states 8,12,18,19/2,21/4 and satisfies
every depth inequality. Since the final state is at least four,
[[theory/g1_tower/L3362_formal_word_continuations/_index|L3362]]
supplies a full-envelope tending-H1 continuation by P9.
At time four the next depth is two, w=(9,12), g=3 and E=6.
The primitive image (3,4) has value 28 at Y=8, while rho_6=20.

The full source through degree two is (f_0,f_1,f_2)=(0,0,3).
Take P=1/3 and C=q^2. Its image is (3,4), coefficient cost is
three and full positive source price is 8+4/3=28/3. Clearing by
three gives image (9,12) with complete gcd three. Thus the fully
paid ratio is 64/28=16/7. This refutes the primitive-envelope
ceiling, not the actual-integer ceiling: rho_6 differs from Y.
The reset chart Y=8, M=1 and Delta(s)=9(s-7)/4096 at s=7
are not changed by this example.

Conversely, unprefixed P9 at Y=8 has every even gap equal to one.
The first run row has gcd one and (2) resets every later start to
gcd one. Interior primitive rows equal their start row. Its full
real envelope therefore prevents a positive ratio for every
individual run row, at all orders. Individual rows are insufficient
for a supplier on the formal H1 class. Mixed rows are not excluded.

## Exact completion by two runs

Choose any two maximal run starts i<j and denote their full rows by
w_i,w_j and their exact run-end precisions by E_i<E_j. Both first
coordinates are odd. At the compatible dyadic bank,

    det(w_i,w_j)=u_i L_beta(w_j)-u_j L_beta(w_i).

The summands have distinct valuations E_j and E_i. Thus the
determinant has exact valuation E_i. The aligned lattice

    B_ij=<2^(E_j-E_i)w_i,w_j>

lies in Gamma_(E_j) and its determinant has valuation E_j.
Saturating all odd factors gives an integral lattice of index
2^E_j inside Gamma_(E_j), whose index is also 2^E_j. They are equal.
Equivalently every direct-family vector is a combination of these
aligned rows with odd denominators. Merely lower divisibility of
the two values would not suffice for this determinant argument.
For consecutive runs with intervening even gap e, (2) also gives
det(w_i,w_j)=eta*u_i*2^E_i*(2^e-1).

## Full source lift and all payments

Let e_0 be the initial even gap, e_m the even gap after odd ordinal m,
J_m=sum_(i<=m)e_i and J_-1=0. Retain
f_m=eta*2^J_(m-1)*(2^e_m-1) and S_m=sum_(k<=m)f_k(2/a)^k.
The row recursion above gives v_t/u_t=S_m at its run start of ordinal m;
this is the full original source, including f_0.

At a run start of odd ordinal m, w=a^m(1,S_m), including the
original initial gap. Write m_i<m_j=n. In degree n the exact
source lifts of these two rows are

    P_i=q^(n-m_i)/2^(n-m_i), P_j=1,

each with C=[Pf]_(<=n). For
w=c_i*2^(E_j-E_i)w_i+c_j*w_j the lift is

    P=c_i*2^(E_j-E_i-(n-m_i))*q^(n-m_i)+c_j.       (4)

The c's have odd denominators; (4) can still have an even
denominator. If b clears the entire polynomial, its integer image
is b*w. For h=gcd(w), the full endpoint gcd is b*h. Its raw
precision is E_j+v2(b), its final precision E_j-v2(h), and its
normalized coefficient cost D(P)/h. No factor of two is lost or
gained without payment.

Solving the two image coordinates with s_i=S_(m_i),s_j=S_(m_j)
shows that the coefficient cost before division is exactly

    D_ij(u,v)=|(s_j*u-v)/(s_j-s_i)|
                 +|(v-s_i*u)/(s_j-s_i)|.          (5)

The endpoints are distinct: between run starts there is a nonempty
even gap, and all nonzero source increments have sign eta. The
support price is max(|Y+s_i|,|Y+s_j|). In the positive source,
choosing the initial run and the last cutoff uses the global source
extrema, and (5) is precisely
[[theory/g1_tower/L3360_direct_source_congruence/_index|L3360's exact endpoint minimum over all unconstrained lifts]].
Signed controls may retain the larger full absolute source price.
The lift is independently certified at Gamma_(E_j); no unproved
high-contact property is assigned to it.

## Standing and scope

All row algebra and the pair completion retain signed-three and
five, with the explicit prime weights above. The executable author
checks replay content recurrences, 54 aligned-pair completions and
their full rational lifts, including the bank-eight witness and
both controls. The all-order statements follow from the written
identities. Pair completion supplies an implementation of the direct
family; selecting a cofinal sufficiently small nonroot vector remains
open. No independent verification or proof of L527 is asserted.
