---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/evaluated_denominator_selection/finite_test
title: Qualified finite denominator and higher-contact tests
desc: |
  Literal original G2 rows distinguish a valid simple-root certificate,
  a false higher-derivative shortcut, corrected jets and paid changes of
  direction. The complete bounded family already has evaluated rank two.
tags: []
sources: []
created: 2026-10-21T20:34:53Z
updated: 2026-10-21T20:34:53Z
---

# Qualified finite denominator and higher-contact tests

The [evaluated-denominator route](_index.md) is tested on the literal
sign window in the public
[evaluation-factor removal witness](../c_local_removal/evidence/_index.md).
All findings here are author checks by Plasma AI. The
[entry point](evidence/_index.md) reconstructs every qualification it
uses and checks the displayed original row prices. This is a finite
test of hypotheses and algebra, not an infinite positive realizer.

## Literal source and complete-family qualification

The retained JSON asset contains seven literal sign words with lengths
17,19,23,29,31,37,41. If their entries are w_(i,j), the source is

```text
a_0=1,
a_(7j+i)=w_(i,j mod p_i),       1<=i<=7, j>=0.
r=891, L=1782, M=2674, alpha=128/243, C=243X-128.
```

Let B_i(X)=sum_j w_(i,j)X^(7j) and define integral polynomials

```text
G=(1-X^7) product_i (1+X^7+...+X^(7(p_i-1))),
H=G+sum_i X^i B_i(X) G/(1-X^(7p_i)).
```

Each displayed quotient is integral. Thus H/G is exactly the periodic
formal sign series. The asset also supplies integral P,R satisfying
the following identities, which the checker recomputes:

```text
A=(H,G), B=(P,R),                 rows in (numerator,denominator) order,
deg(H),deg(G),deg(P),deg(R)=1336,1337,1337,1336,
det(A,B)=-kappa X^2674,          kappa!=0,
G F-H=0, R F-P=0 modulo X^2674.
```

The source asset calls kappa `cross_scalar`; its convention orders
the two components oppositely. Its literal value and all coefficients
are read from the public asset, not from an assumed success record.
Both denominator heights are below 2^891.

For completeness these identities also prove rational fullness at
the stated degree cap. Any contact row W has det(W,B) and det(A,W)
divisible by X^M. Cramer's rule therefore writes W=fA+gB with
f,g in Q[X]. The two leading row vectors at degree 1337 are
independent, so no cancellation lowers the maximum row degree.
Consequently deg W<=1782 exactly when deg f,deg g<=445.
The full rational contact space has dimension 892. This calculation
asserts neither integer saturation nor a bounded integral basis.

The difference sequence is b_j=a_(j+1)-a_j for j>=1. Its
F_5 complexity jumps from 890 after 1781 terms to 892 after 1782
terms. The checker establishes recurrence consistency at each claimed
order and inconsistency one order below, separately from its profile
calculation. Thus r=ceil((1781+1)/2)=891 is the actual jump level.
The full and untrapped ranks at this SAME prime are 891 and 892.

The complete signed-run scan at that level has 1786943 maximal runs.
Using the exact inequality 243^250>2^1981, its maximum of
1750R-231(i+k) is 11690. Hence the complete signed score satisfies

```text
E_891 < 11690/250 < 891/10.
```

This qualification is replayed, not inferred from a finite periodic
prefix in isolation. Also, det(A(alpha),B(alpha))!=0 and both A,B
are in the original box H(Q)<2^891. Therefore the COMPLETE bounded
family at this level has evaluated rank two. This fact is witnessed
by membership of two separating rows and needs no box enumeration.
It prevents treating a common model selected below as the model of
that whole family.

## Simple and repeated roots at the original price

Put f=2^864+1+X^445. For m in {1,2,3}, take

```text
U=fA+C^m B, V=(f+1)A+2C^m B.
det(U,V)=C^m(f-1)det(A,B).
```

Both are original contact rows of actual degree 1782. Each denominator
height has 887 bits and is below 2^891. Since f(alpha) and f(alpha)+1
are nonzero, their common rational model is eta=H(alpha)/G(alpha).
Its reduced denominator b has 10588 bits. The root at alpha has
exact multiplicity m, since f(alpha)-1 is positive.

Using the actual homogeneous degrees in the
[same-row formulas](algebra.md) gives:

| Multiplicity | First-derivative certificate B1 | Corrected endpoint certificate at order m |
| --- | --- | --- |
| 1 | 10574 bits; divides b; does not divide 230. | The same divisor. |
| 2 | 1. | Exactly b. |
| 3 | 1. | Exactly b. |

These pairs have a fully paid change of direction as well. Set

```text
T=V-U=A+C^m B,
J=(U-fT)/C^m=(1-f)B.
```

All divisions are exact in Z[X]. Both new rows have contact M,
degree at most 1782, and denominator height below 2^(3r/2).
The height of J's denominator has 1321 bits. Their evaluations are
independent because det(T,J)=(1-f)det(A,B) does not vanish at
alpha. The complete cost is larger than that of the inputs, even
though it remains below the allowed asymptotic threshold 5 at this
finite level. No claim about unbounded occurrences follows.

An unequal-degree test uses U=A,V=A+CB. Their actual degrees are
1337 and 1338, but V's denominator degree is 1337. Its numerator
therefore determines the second homogenization degree. The resulting
simple-root certificate divides b and does not divide 230. Dropping
that numerator degree would change the integer normalization.

## A false raw higher derivative inside the qualified class

Use the different pair

```text
U=A+CB, V=(1+C)A+CB,
det(U,V)=-C^2 det(A,B).
```

Both rows have actual degree 1338 and denominator height 465 bits,
below 2^891. Both have the SAME nonzero evaluated model eta.
Let g be the evaluated denominator gcd, J_2 the Y Hasse derivative
of the homogeneous determinant and E_2 its endpoint correction.
Exact integer arithmetic gives

```text
v_3(g)=5, v_3(J_2)=2, v_3(E_2)=5,
3 does not divide b,
B_naive=g/gcd(g,J_2),
B_naive/gcd(B_naive,b)=27,
g/gcd(g,E_2)=b/23.
```

Thus the first nonzero determinant derivative does NOT supply a
denominator divisor. The missing middle products carry precisely the
obligation that the first-derivative argument did not have. This is
an actual qualified G2 contact example, not an arbitrary polynomial
pair outside the source class. It refutes the uncorrected higher-jet
formula; it does not refute a full-family selector.

The higher-contact variant multiplies both U,V by X^444. Their
actual degrees become 1782, their heights stay 465 bits, and their
contact increases to at least 3118. Their common model is unchanged.
The same valuation triple and excess factor 27 persist. Thus additional
contact at zero, even when paid within both original degree caps,
does not repair the raw higher-derivative inference at alpha.

There is a paid repair at either shift t in {0,444}:

```text
(X^t V-X^t U)/C=X^t A,
(X^t U-X^t A)/C=X^t B.
```

The recovered rows are integral, have contact at least M, remain
under degree 1782, and have denominator heights below 2^891.
They give independent evaluated directions at the same level.

## A paid complete-jet replacement

Take U=A and V=(187-355X)A. Their actual degrees are 1337,1338;
both denominator heights are below 2^891, with H(V_Q)<=542H(G).
Their determinant is identically zero. The integer substitution
(X,Y)=(128Z-59T,243Z-112T) is unimodular, and G is primitive.
The checker reconstructs all tangent jets and takes the gcd of the
endpoint coefficients, obtaining exactly b. This verifies the
complete-jet construction, including its degree and coefficient cost,
without assuming polynomial independence or a simple root.

## Scope of the decision

The finite qualified family supports the algebra and its repaired
forms. It kills the raw higher-derivative shortcut and the inference
that more contact at zero repairs that shortcut. It supplies no
counterfamily to unbounded arithmetic selection: the whole family
already has the independent evaluated rows A,B. Nor is its periodic
model the actual F_2 of a positive infinite realizer.

The source-level gap is whether one fixed residual source has an
unbounded eligible subset with an original priced evaluation outside
the forbidden line, a common denominator not dividing 230, or a paid
change of direction. Full rational rank, this finite denominator,
and the exact jet identity do not answer that question.
