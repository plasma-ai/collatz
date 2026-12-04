---
name: theory/models_computation/pair_trace/L6061_constrained_carry_image/_proof
desc: "Proof and exact scope of L6061."
tags: []
sources: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T03:50:00Z
---

# theory/models_computation/pair_trace/L6061_constrained_carry_image/_proof

***

## Original source and the unrestricted quotient

Use T(x)=(3x+1)/2 at odd x and x/2 at even x. Let a_j,y_j,c_j,F,G
have the conventions of
[[theory/models_computation/pair_trace/L6058_original_source_positive_forms/_index|the original-source carry identity]].
Thus c_j=2^(a_j-j), g_(-1)=n, g_j=c_(j+1)y_(j+1),
2g_j-3g_(j-1)=c_j=lowbit(g_(j-1)), and F+3n=(2-3X)G.
Set z=2/3. For integers d>=r>=1 and Q=sum_(i=0)^r q_i X^i,
put P=[QF]_(<=d), j=d+1-r and

    E(q)=3^d(P(z)+3nQ(z))
        =sum_i q_i 2^(i+a_(d+1-i))y_(d+1-i),
    k(q)=3^r Q(z)=sum_i q_i 2^i3^(r-i),
    D(q)=sum_i q_i 2^i sum_(k=j)^(d-i) 2^a_k 3^(d-i-k).

The exact identity is E(q)=k(q)2^a_j y_j+D(q). Indeed, if
Y_k=2^a_k y_k/3^k, then Y_(k+1)-Y_k=2^a_k/3^(k+1), and summing
this equality from j to d-i gives each coefficient of the displayed identity.

The integer kernel of k is (3X-2)Z[X]_(<r), by division by the primitive
polynomial 3X-2. For Q=(3X-2)R, with R=sum_(i<r) r_i X^i,

    E(q)=-sum_(i<r)r_i 2^(i+1+a_(d-i)).

The least exponent is v=r+a_j, attained at i=r-1; hence this kernel
image is exactly 2^v Z. All coefficients of E are divisible by 2^v,
and its final coefficient divided by 2^v is the odd integer y_j.
Consequently the lattice {q:2^s|E(q)} has index 2^(s-v) for s>=v.
The same index occurs on ker k. Since k is onto Z, comparing these
indices shows that k maps this *unrestricted* lattice onto Z.

Choose a representative yhat of y_j modulo 2^r. The same kernel image
gives an exact parametrization of the unrestricted evaluated pairs:

    E=2^a_j [k(y_j-yhat)+2^r b], k,b in Z arbitrary.       (U)

For k=1 this follows by taking any integral preimage of 1: its D is
congruent to -2^a_j y_j modulo 2^(r+a_j), and the kernel fills that
entire residue class. Scaling this preimage and adding kernel vectors
gives every k,b in (U).

If the actual source has finite completion L, put A=3^j/2^a_j,
R=LA-y_j, and T=(Q(z)F_R(z)-P(z))/3. Since F_R(z)=3(L-n),

    E=3^(d+1)(LQ(z)-T),
    3^(d+1)T=k 2^a_j R-D(q).

These are exact one-point identities. With the true shadow they are
consistent with the ordinary integer fact that a nonzero multiple of
2^s has absolute value at least 2^s. They do not prove that deriving an
impossible sign/precision condition from the divergent-source premises
is impossible. In particular, a generic covering-radius heuristic
supplies no lower bound for every exceptional small preimage.

This says nothing about the extra exact coefficient cancellations

    Cq=0, C_(ell,i)=c_(d+ell-i), 1<=ell<=m, H=d+m+1.    (1)

Nor are k=1, q_0=1 and coefficient dominance equivalent constraints.

For actual n=27 at d=r=m=1, the three equations are

    Cq=2q_0+q_1=0, k=3q_0+2q_1, E=248q_0+164q_1.

On Cq=0, k=-q_0 and E=-80q_0. Requiring 32|E forces k even.
The unrestricted vector (-9,14) has k=1,E=64 but Cq=-4.
This refutes replacing (1) by the unrestricted divisibility lattice.

At r=m=1, e=a_(d+1)-a_d-1 gives

    q=(b,-2^e b), k=(3-2^(e+1))b,
    E=2^a_d[(3-2^(e+1))y_d+1]b.

Actual 27 has d=17,a_d=23,y_d=445,e=2, with its next odd position
26 before descent. Here k is in 5Z, and b=1 has primitive evaluation
(-1222342187,-215233605), with content one. This narrow obstruction
does not say that a wider support has the same image.

## The quotient retaining all cancellations

Choose an integral q* with k(q*)=1. Let D have columns the coefficients of
(3X-2)X^i, 0<=i<r. Every integral q has the unique form

    q=k q*+Dp,  k in Z, p in Z^r.                         (C)

One choice takes q*_0 to be the inverse of 3^r modulo 2^r and
q*_r=(1-3^r q*_0)/2^r. The matrix [q* D] is unimodular. To require
both (1) and 2^s|E(q), form

    B = [ C D     0   ],       b = [ C q* ],
        [ E D   -2^s ]            [ E q* ].

The possible k are exactly those for which -k b belongs to the integral
column lattice of B. If B has full row rank and H_B is a column-lattice
basis, their positive generator is the least common multiple of the
denominators of H_B^(-1)b. Without full rank the same lattice membership
statement remains exact; a vector outside its rational span has no nonzero
multiple in it. This is an algebraic test, with no real-shadow assumption.

The tested generators are:

| n | d | r | m | required s | generator of k |
| --- | ---: | ---: | ---: | ---: | ---: |
| 27 | 1 | 1 | 1 | 0 | 1 |
| 27 | 1 | 1 | 1 | 5 | 2 |
| 27 | 17 | 1 | 1 | 0 | 5 |
| 27 | 12 | 12 | 6 | 24 | 1 |
| 27 | 20 | 20 | 10 | 41 | 1 |

The last two rows are essential scope controls: widening repairs the
small-support ideal in these examples. None of these generators bounds
the weighted norm of a preimage, preserves q_0, or supplies dominance.
Those are metric or cone constraints on (C), still to be paid.

**Unbounded narrow ideals and a concrete repair.** Let K=2^h>=16 and
n=2^K-1. Its first K inputs are odd. Afterward 3^K-1 has valuation
nu=h+2 and the next odd endpoint is (3^K-1)/(4K)>n. The whole prefix
is before descent. At d=K-1, r=m=1, the degree-one formula has the odd ideal (8K-3)Z.
The error is congruent to 2^(K-1) modulo 8K-3, so this factor survives
primitive content removal. There is no uniform bound for this narrow ideal.

Allowing all columns gives the exact minimum weighted tail at q_0=1:

    rho=4K(2/3)^(K-1)<1,  Q=1-4K X^(K-1).

Indeed the one row is 4K q_0+sum_(i=1)^(K-1)q_i=0; every weight is at
least (2/3)^(K-1), and putting the entire correction in the last column
attains the bound. This is a real repair of dominance, not an exclusion
of wider forms. Its evaluations are

    U0=3^K-2^(K-1)(4K+2),
    V0=3^(K-1)-4K2^(K-1),
    v2(U0+3nV0)=K+nu+1,
    gcd(U0,V0) divides 4K-1.

For the valuation, (3^K-1)/(4K) is 5 modulo 8 for h>=2, by squaring
and induction. Substitution in the error gives precisely the stated
extra bit. Both evaluations are positive and U0>=3^K/2. Thus even with
the entire odd content and the extra error valuation retained, its
primitive precision/height ratio is at most

    16K(4K-1)(2/3)^K -> 0.                              (D)

This repairs the algebra and positivity but not the price. It is a
specific actual family and one-cancellation construction, not an
impossibility theorem for growing width. Exact checks use K=16,32,64,128; the preceding
argument supplies the unbounded family.

## Fixed-width projective freedom

Assume the actual source has finite real completion. Set
rho=3/2 and g_j=c_(j+1)y_(j+1), so

    2g_j-3g_(j-1)=c_j,  F+3n=(2-3X)G.

The formal series F and G are nonrational: a rational F converging at
z=2/3 in both completions would have the same rational value, whereas
F_R(z)>0 and F_2(z)=-3n<0. For a rational series, convergence here rules
out an uncanceled pole at z in either field.

Fix m. The m+2 sequences, indexed by j>=0,

    c_(j+1),...,c_(j+m), g_j, rho^j                     (E)

are linearly independent over Q. To prove it, write a putative relation
as H(S)g_j+beta rho^j=0, where S is the forward shift and

    H(S)=alpha+(2S-3)sum_(ell=1)^m lambda_ell S^(ell-1).

If H is nonzero, applying S-rho gives a nontrivial constant-coefficient
recurrence for g, making G rational. If H=0, evaluating at rho gives
alpha=0, then all lambda vanish, then beta=0. This proves independence.

Consequently their first d+1 columns have full row rank once d is large
enough (for this fixed m). Reverse the columns in the degree-d Padé
problem. Its cancellation rows are the first m rows in (E), its error
row divided by 2^(d+1) is g_j, and its evaluation V0 row divided by
2^d is rho^j. Therefore the map

    ker_Q C -> Q^2,  q -> (U0,V0)

is onto. Every prescribed primitive integer pair (U,V) has a rational
preimage. Clearing its coefficient denominators yields an integral
form whose primitive evaluation is exactly (U,V), with all m
cancellations still present.

This proves **eventual projective freedom at each fixed cancellation
width**. It does not assert integral k=1, q_0=1, or a cheap preimage.
In particular an odd lattice index by itself can disappear in common
projective scaling, while the weighted norm cost need not disappear.

There is a sharp diagnostic for optimizing the output alone. On a system
of full rank as above, the supremum over primitive U,V>0 of

    2^v2(U+3nV) / max(U,V)

is exactly 3n+1. The upper bound is the nonzero-integer inequality.
For the lower bound take V to be the largest odd integer below
2^s/(3n+1), and U=2^s-3nV. Then U>=V>0, gcd(U,V)=1, and the ratio
tends to 3n+1. This works at a *fixed* full-rank cancellation system;
there is no horizon improvement in the unpriced projective objective.

For actual 27 at d=12,H=19 the full rank is checked. Three exact
preimages at s=20,40,80 retain all six cancellations and give ratios
approaching 82. Coefficient denominators and full primitive content
are kept. These are finite calibration forms, not finite-completion
claims about the convergent source 27.

**Scope.** Growing width must give a quantitative bound on
weighted preimages (or a different valid height bound) *together with*
the nonzero evaluation and precision. A saturated image, a vanishing
odd index, projective freedom, or a fixed-width dominance witness does
not give that joint bound. Conversely none of the arguments above
refutes its existence under the hypothetical divergent-source premises.

## Controls and source scope

The carry and unrestricted quotient identities have signed-three and
five-map analogues. They are not convergence criteria. On 3x-1 the
cycle at 5 has a same-sign zero-error pair (15,1); the plus intercept
is needed when positivity is used to exclude zero error. On 5x+1 the
clearing base is 5, and the positive cycle at 13 has infinite real
completion. The formal lowbit coefficients must come from one fixed
positive integer; an arbitrary word or positive integral-carry recurrence
without the maximal-lowbit condition does not meet the hypotheses.
The growing-width selection remains open.
