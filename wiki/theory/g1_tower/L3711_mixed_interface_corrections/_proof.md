---
name: theory/g1_tower/L3711_mixed_interface_corrections/_proof
title: Mixed depth boundaries and complete polynomial corrections
desc: Exact boundary decomposition, coupled Gram minimization and a constructive proof of convergence for each fixed prefix.
tags: []
sources: []
created: 2026-10-27T02:54:52Z
updated: 2026-10-27T02:54:52Z
---

# Mixed depth boundaries and complete polynomial corrections

The parameter u lies on its probability circle; s is the time variable.
Parameter exponents in a multiplier may be negative. The time-zero row
is identically one, a stronger condition than a single Laurent coefficient
being one. The proof is author-recorded and not independently reviewed.

## Four pieces of the boundary

Write b=a-2 and d_t=v2(b x_t+c). At an even state d_t=0; at an odd
state, positivity of the depth argument makes d_t>=1 and

    b x_(t+1)+c = a(b x_t+c)/2,

so d_(t+1)=d_t-1. Consequently

```text
(1-s/u)F = u^d_0
   + sum_(1<=t<N, x_(t-1) even) s^t(u^d_t-u^(-1))
   - s^N u^(d_(N-1)-1).                                   (1)
```

This includes the step from depth one to an even state of depth zero.
Let A_o=1-s/u and A_e=1-s. Multiplying (1) by A_e and telescoping
each consecutive even run gives `G=I+X+R+Z`, where

    I = A_e u^d_0 if x_0 is odd, and A_o otherwise;
    X = sum_(0<t<N, odd-to-even at t) s^(t+1)(1-u^(-1));
    R = sum_(0<t<N, even-to-odd at t) s^t(A_e u^d_t-A_o);
    Z = -s^N A_e u^(d_(N-1)-1) if x_(N-1) is odd,
        -s^N A_o otherwise.                               (2)

In particular an odd exit at t=N-1 contributes at time N and can
overlap Z. It remains present in (2). An alternative local verification
uses an odd run of depth D followed by E even steps. Its depth polynomial
B_(D,E) satisfies

    Q B_(D,E)=(1-s)u^D+s^(D+1)(1-u^(-1))
                         -s^(D+E)(1-s/u).

Initial even runs and terminal truncated runs have their own finite
geometric sums. Summing them proves (2) without discarding either end.
No tendency assumption on all odd-run depths is made.

## Finite coupled corrections

On the time-Hardy space with Laurent parameter coefficients, let M_f
denote multiplication by f, and let P remove every time-zero coefficient.
The operator A in the statement is positive and bounded, with

    ||A|| <= 16(1+N^2),                                   (3)

because |Q|<=4 and |F|<=N on the two circles. A product of two finite
Laurent-parameter polynomials and an adjoint multiplication followed by
Hardy projection both have finite support.

Define r_Q=P M_Q^*Q and r_ij=P M_i^*j for the four pieces of (2).
Then

    r_Q+sum_(i,j) r_ij = P A 1.                            (4)

There is no orthogonality assumption between interface types. For a
finite set of directions p_i obtained by repeated P A, put p_0=1 and

    H_ij=<Q p_i,Q p_j>+<G p_i,G p_j>.

Discard exactly dependent directions. The remaining Gram matrix is
positive definite: if its quadratic form vanishes, Q times the associated
polynomial vanishes, hence that polynomial is zero. Splitting H into its
zero index and positive-index block C gives the unique optimal coefficient
vector `alpha=-C^(-1)b`, where b=(H_i0)_(i>0), and energy

    H_00-b^* C^(-1)b.                                     (5)

The resulting h=Q(1+sum alpha_i p_i) has time-zero coefficient one.
The Gram construction charges ||h||^2 and ||hF||^2, including every
terminal row introduced by the correction. All entries and coefficients
are rational for the actual depth polynomials. Direct coefficient
multiplication supplies an exact independent calculation of this finite
objective, although it is not an independent review of the theorem.

At level m, (4) shows that the span contains `(P A)^j 1` for
1<=j<=m. Thus separate interface coefficients can only improve on the
ordinary Krylov trial of the same level. Their number and support may
grow with N and m; no fixed-support Gram estimate excludes this class.

## Exhausting the fixed-prefix variational problem

First keep the prefactor Q. Write k=1+v, P v=v, B=P A P, and b=P A 1.
The complete energy is

    E(v)=E(0)+2 Re<b,v>+<v,Bv>.

Take L=16(1+N^2), v_0=0, and

    g_j=b+B v_j,  v_(j+1)=v_j-g_j/L.

Every iterate is a finite polynomial in the ordinary Krylov span. Since
0<=B<=L, expansion gives

    E(v_(j+1)) <= E(v_j)-||g_j||^2/L.

For any comparison v, the same quadratic identity gives
`E(v_j)-E(v)<=2 Re<g_j,v_j-v>`. Expanding the squared distance to v,

    [E(v_j)-E(v)]/L
      <= ||v_j-v||^2-||v_(j+1)-v||^2+||g_j||^2/L^2.

The squared gradients have finite sum, since E is nonnegative and
decreases. Sum the last inequality and divide by the number of iterates.
The limit of the nonincreasing E(v_j) is at most E(v) for every v.
Thus the limit is the infimum. Exact minimization over the containing
interface spaces reaches that same infimum in the limit. This proves
convergence without assuming an attained inverse for B or a positive
spectral lower bound. It supplies no rate uniform in N.

Finally Q does not change the infimum at a fixed N. Set

    C_m(z)=sum_(j=0)^m (1-j/(m+1))z^j,
    D_m(z)=(1/(m+1))sum_(j=1)^(m+1)z^j.

Then `(1-z)C_m(z)=1-D_m(z)`, `||D_m||_2=1/sqrt(m+1)`, and
`||D_m||_infinity<=1`. For a target polynomial H with H_0=1, put
`k_m=H C_m(s) C_m(s/u)`. Its time-zero row is one and

    Q k_m=H(1-D_m(s))(1-D_m(s/u)) -> H

in L2, with error at most `3||H||_infinity/sqrt(m+1)`.
Multiplication by fixed F costs at most N, so both parts of the complete
energy converge. General time-Hardy targets are approximated by finite
time and parameter Fourier polynomials while preserving their zero row.
This proves equality with the unrestricted time-Hardy infimum in the
statement.

## Scope of the construction

The argument is finite-prefix variational analysis. The same formulas work
for signed and quinary controls. The small matrix fits in the evidence
do not establish a cofinal bound. The
[[theory/g1_tower/L3710_depth_multiplier_criterion/_index|depth rationality criterion]]
would consume such a bound, but cannot supply it. A hypothetical H1
application must additionally use the exact common-source arithmetic;
otherwise the formal-tape countermodel on that criterion's source-scope
page applies.
