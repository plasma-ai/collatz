---
name: theory/models_computation/pair_trace/L9195_integrable_adjoint_certificate/_proof
desc: "Complete argument and scope for L9195."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9195_integrable_adjoint_certificate/_proof

***

For the positive odd map S(x)=(3x+1)/2^a, a=v_2(3x+1), write
x_i=S^i(y), A_i=sum_(j<i)a_j, c_i=3^i/2^A_i, L_i=x_i/c_i,
w_i=L_i^(-2), and tau for the first hit of 1. The inverse operator is
(P_a f)(x)=(3/2^a)^2 f((2^a x-1)/3) when its predecessor is a
positive odd integer, and zero otherwise; P=sum_(a>=1)P_a.
All sums over sources or endpoints below are over positive odd integers.
Every inverse term retains its whole affine carry and terminal oddness.
The identity L_(i+1)=L_i(1+1/(3x_i)) gives L_i>=y and the limit
L(y)=lim_i L_i(y) in [y,infinity].

Define lambda(y)=L(y)^(-2), with 1/infinity=0. For an actual edge
S(z)=y with valuation a, the tail clocks give

    L(z)=(2^a/3)L(y),
    lambda(z)=(9/4^a)lambda(Sz), 0<=lambda(z)<=z^(-2).  (A11)

This equation and bound are **proved**. The harmonic characterization is
valid, including unknown positive cycles: around any such cycle the
product of 9/4^a is c_cycle^2<1, so every finite harmonic f vanishes on
the cycle and its ancestors. If L529 holds, that covers every source.
If a divergent source exists, lambda is a nonzero function of this class.

A sharper description locates the maximum-principle gap. Every
nonnegative f<=C/y^2 satisfying (A11) is zero on bounded basins and, on
each divergent eventual-merger class D, has the form

    f(y)=b_D/L(y)^2,    0<=b_D<=C.                 (A12)

Indeed f/lambda is constant along edges and hence within such a class.
On a divergent orbit f(x_i)x_i^2=f(y)L_i(y)^2 tends to b_D, proving
b_D<=C. Conversely any bounded family b_D gives a function with the
stated properties. This uses finite completion at L6000 scope.

The basic maximum-principle proposal is therefore **open at infinity**:
f(y)y^2 need not attain its supremum. Along a putative divergent class
it approaches a positive limit. A new arithmetic regularity or coercive
comparison estimate would be required to rule this out. Neither
summability of f nor the one-edge recurrence supplies it.

A finite-profile attempt fails cheaply. For
u(z)=z^(-2)phi(z mod M), 0<phi<infinity, choose large positive odd z
with z=-1 modulo 2M and a=1 (enlarge the congruence to include modulo 4
if needed). Then Sz=z modulo M, and

    z^2[u(z)-(9/4)u(Sz)]
       =phi(-1)[1-(3z/(3z+1))^2] -> 0.

Thus it cannot pay a fixed epsilon*z^(-2) per edge. Nonlocal profiles are not included in this failure.

### Mass conservation: the Haar test is exact at every depth

Let g_0=1 and

    g_(k+1)(y)=sum_(a>=1,2^a y=1 mod3)
                  (9/4^a)g_k((2^a y-1)/3).

It depends only on y modulo 3^(k+1). For each fixed a, the allowed y
map bijectively to z modulo 3^k. Therefore

    HaarMean(g_(k+1))=(1/3)sum_(a>=1)(9/4^a)
                       HaarMean(g_k)=HaarMean(g_k)=1.  (A13)

The finite exact recomputation covers k=1,...,5, but the proof covers
all k. A summable harmonic f would satisfy E_f[g_k]=1. These scalar
identities alone do not distinguish it from Haar. Haar is not a
positive-integer atomic f and is not a counterexample to the complete
harmonic statement. Localized tests that keep physical source placement
remain outside this obstruction.

## Integrable strict surplus

On positive odd integers define

    (P_a f)(x)=(3/2^a)^2 f((2^a x-1)/3)

when the predecessor is a positive odd integer, and zero otherwise.
Put P=sum_(a>=1)P_a. Each term is an actual finite integer path with
its complete guard and squared clock. In P_a P_b, the forward word is
(b,a); this order matters below.

Let lambda(y)=L(y)^(-2), taking zero when L(y)=infinity. At retained
L6000/L7552 scope it is nonzero precisely on divergent sources, and

    lambda(y)=c_1(y)^2 lambda(Sy),   0<=lambda(y)<=y^(-2).

Thus a nonnegative account V and a strictly positive reward r with

    V>=PV+r,             sum_(x odd)V(x)/x^2<infinity           (P1)

would prove L529. Tonelli and the harmonic equation give
sum_x lambda(x)(PV)(x)=sum_y lambda(y)V(y). Both sides are finite by
(P1), so the inequality forces sum_x lambda(x)r(x)=0. Every positive
even source reaches an odd source, so the odd restriction loses no
divergent case.

Existence of some such (V,r) is rate-free and target-equivalent at the
retained scope. Conversely under L529, C_y=sum_n L_n(y)^(-2) is finite:
each orbit is eventually periodic, and positive carry makes its cycle
clock less than one. Set r(y)=2^(-y)/(1+C_y) and V=sum_n P^n r.
Then V-PV=r and sum_x V(x)/x^2=sum_y r(y)C_y<infinity. This uses the
unknown future and constructs no explicit supplier. Equivalence is not
an impossibility theorem or a requirement of polynomial excursion rates.

The auxiliary reward does not replace mu_0; (P1) still uses the original
inverse-square cost. This is a sufficient supplier to the source trace,
not a contraction claim about the full pair operator. No moving interval,
overlap or off-diagonal term is dropped to infer an estimate.
