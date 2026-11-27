---
name: research/models_computation/source_arithmetic_tools/logarithms/source_repairs
title: "Source-sensitive repairs and their exact gaps"
desc: "Full tuple selection, local cofactors, source windows and affine jets retain the original price and the useful-value gap."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:59:25Z
---

# Source-sensitive repairs and their exact gaps

***

## Full tuple selection

[[theory/models_computation/L11228_exact_switch_content_source_price/_index|The ordinary switch identity has exact content q^m0 p^ml and retains both nonunit endpoints]].
For p=243,q=128 the primitive tuple satisfies
M0<=M<=(244/243)M0 and P<=UV. A conditional bound
M<=C(H)2^(kappa*r)P^(1+epsilon) yields source-price denominator
1+2epsilon. With epsilon=1/100, kappa=69/10, the required root
credit follows; the limiting sufficient threshold is kappa<121/20+ell,
ell=log2(p/q). The uniform bound remains a premise.

[[theory/models_computation/L11229_complementary_clock_source_price/_index|The complementary coordinate pays coefficient 115 at each equal-label correction]].
For B labels let L=B-1, y_i=115t_i-9 and
Z_i=371y_i+128+115e_i. Its d=L-r corrections satisfy

```text
qZ_i=pZ_(i-1)+q*115*sigma_i,
sigma_i=e_i+e_(i-1)-1.
```

The full primitive gcd is again q^m0 p^ml, now with m0 the first
correction index and ml the length after the last. The exact outside
product is 115^d out(U)out(V); M0<=M<2M0. Selecting the ordinary
tuple for 8r<=5B and the complementary tuple otherwise gives the
conditional root credit from

```text
M<=C(H)2^(10m)P^(101/100).
```

Here m is the selected correction count and C depends only on the
unchanged inverse root's bit length. The factor 115^d is fully charged:
115^101<2^700 makes its effective additional cost seven bits per term.
The count threshold has positive exact margins 2307/8000 and
1307/8000 before division by 102/100. This is a selected two-family
premise, not a proved estimate or a logically weaker version of the
different single-family premise.

The ordinary positive-slack alternative M<=C*64^r*P^(3/2), C>=1,
also gives a conditional source floor. Substituting epsilon=1/2 and
kappa=6 in L11228, with a=115s-d_0 and c=244/243, gives

    log2 a >= (7/2-ell/4)B-3r-(1/2)log2 C-(3/4)log2 c.

Before the constant terms, its excess over
(2-ell)B-(21/20)r is

    (3/2+3ell/4)B-(39/20)r >= (3ell/4-9/20)B>0.

Here r<=B, and3^25>2^38 proves ell>3/5. Since a<=115s, the same
source-growth calculation therefore gives

    R_*>-[100log2(115)+75log2(c)+12]-50log2 C
       >-700-50log2 C.

The second inequality is certified by115^100*244^75<243^75*2^688.
Constant histories instead use q^B dividing a. Absolute C gives an
absolute floor; C(H) gives only fixed-root credit. The exact arithmetic
is rechecked by the evidence part `source_constants`; no bound premise
is supplied by this parameter substitution.

## Why local estimates do not telescope

At an internal transition write p^m W+e=q^n V, e=+-1, with W,V
coprime to six. If W>=q^n+1, then V>p^m and
WV>max(p^m W,q^n V). Thus even the local bound M<=P is automatic
in that regime. Along a hypothetical infinite positive bounded-run
history the cofactors eventually satisfy the condition. Multiplying
these local inequalities leaves the internal cofactor product, which
is absent from the intended two-endpoint price. It does not prove it.

The two complete coordinate identities also are not independent. Set
A_i=y_i+e_i and h_i=1-2e_i, and write

```text
q^N A_N=p^N A_0+C_N,
q^N Z_N=p^N Z_0+D_N.
```

Then

```text
D_N-371C_N=q^(N+1)h_N-q*p^N*h_0,
|D_N|+371|C_N|>=q(p^N-q^N).
```

At a fixed source, full gcd cancellation cannot remove unbounded
height from both deposits. The finite selected-family test gives 64180
independent ordinary and 5688 independent complementary bundles;
none meets its demanded valuation under the displayed two-log bound.
This is a failure of the particular paid bundles, not a theorem against
all logarithmic constructions.

The correction tapes retain exact binary compatibility:
delta_i=e_i-e_(i-1), sigma_i=e_i+e_(i-1)-1 obey
delta_i*sigma_i=0, delta_i^2+sigma_i^2=1 and
delta_(i+1)-sigma_(i+1)=-(delta_i+sigma_i). A successful global
estimate must use additional structure, rather than forgetting these
constraints or cancelling internal prices without justification.

## A source-window construction

Let beta=q/p and Phi have actual switch coefficients in {0,+1,-1}.
A hypothetical infinite ordinary source gives Phi(beta)=-z0 in Q2.
For degree L choose a nonzero integer A whose product with Phi has
zero coefficients L+1,...,L+K, K=floor(L/2). A direct box argument
gives H_A<=4(L+1): with n=L+1, compare (4n+1)^n candidate vectors
with at most (8n^2+1)^K images and subtract equal images. Let B be
the degree-L truncation of A*Phi. Then

```text
Gamma=p^L(z0*A(beta)+B(beta)),
v2(Gamma)>=7(L+K+1),
|Gamma|<=p^L H_A(z0+L+1)/(1-beta).
```

The same identities hold for a sufficiently long actual finite prefix.
The factor 1/(1-beta)=243/115 is retained. Whenever this size ceiling
is below q^(L+K+1), every vector satisfying it evaluates to zero.
Consequently the missing construction is an affordable direction
outside the source-value kernel, not just a short nonzero vector.
Vanishing means pX-q divides z0*A+B over Q[X], with the full
integral content still due after division.

Exact integer LLL candidates on all 8190 finite histories produced
53990 windows and 176200 nonzero coefficient rows. All met the stated
coefficient ceiling; none was affordable. Additional long fixtures
have the same outcome. No saturation, shortest-vector or useful-value
theorem is inferred. The source-paid scale on one hypothetical
infinite history remains open.

## Source jets

For q w_next=pw-(p-q)s with binary s, a two-group quadratic filter
with constant shifted sums of s and ws has scalar values N_j with
q^2 N_(j+1)=p^2 N_j. Adding sum gamma_i*(p/q)^(2i)=0 cancels the
quadratic coefficient and gives an affine polynomial at the original
w0. A bounded real shadow r_i, satisfying
r_i=(q/p)r_(i+1)+(p-q)s_i/p, gives 0<=r_i<=1 and
w_i=(p/q)^i(w0-r_0)+r_i. The resulting scalar ceiling is

```text
|N_0|<=(p+q)(2w0+1) sum |gamma_i|(p/q)^i.
```

Further derivative cancellation gives |N_0|<=(p+q)||gamma||_1.
These operations reduce a size bound but do not leave the actual
source-value kernel. The shadow is an algebraic decomposition,
not a new integral source.

At the positive ordinary 3/2 source w0=2, L=3,T=12, the exact row

```text
gamma=(27,24,-25,4,45,-74,15,-14,8,0,0,0,0)
```

has the cancelled polynomial -(45/8)X+45/4. Across shifts 0,1,2
the constants are c=-200,t=10. N_3 uses these same constants; a
fourth constant-shift constraint is unnecessary. The full denominator
is 8 and content 45, leaving primitive -X+2, with guaranteed formal
precision 2L+v2(8)-v2(45)=9 and value zero. The multiplicative ratio
is exactly one. Thus the nonzero-logarithmic-form hypothesis fails
despite formal nonvanishing, positivity and bounded log dimension.

This control is not a native GE original and does not refute a repair
using its specific ratio and physical chart. It blocks the general
inference from the jet conditions alone. Likewise, rank two of a
coefficient image or a superexponential cofactor ceiling does not
provide a useful lift with a fixed exponential cost. A smaller lift is
not ruled out by such an upper bound.
