---
name: theory/g0_cycles/L2488_foreign_factor_cover_restrictions/_proof
desc: >-
  Argument for L2488, with its hypotheses and limitations explicit.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2488_foreign_factor_cover_restrictions/_proof

***

At a root alpha of a foreign factor put b=A-alpha^K. If b=0,
then F1(alpha)=0 gives alpha*A=3A, so alpha=3. Thus b is nonzero.
The cyclic recurrence becomes

```text
2^e_j P_(j+1)(alpha) = alpha P_j(alpha)+b.
```

Starting from a zero, iteration through ell edges gives a nonzero
unit multiple of b times a monic return polynomial of degree ell-1.
Its first terms are 1, X+2^e_j, and
X^2+2^e_j X+2^(e_j+e_(j+1)). If it vanishes at alpha, its degree is
at least deg(f). Hence a return to zero requires ell>=d+1. This also
applies to the cyclic return from a sole zero to itself, and summing
cyclic gaps proves the cardinality bound.

A resultant vanishes modulo p exactly when the reductions have a common
irreducible factor. The root three belongs to F1 only if p divides D.
If p divides D, the recurrence at three and invertibility of two and
three show that either all P_j(3) vanish or none do. Under the hypothesis
p not dividing gcd(D,P_0(3)), the latter holds. Thus a prime in C_cyc
outside that gcd requires foreign factors to cover all phases. In
particular their capacities must sum to at least K.

For two factors, neither can cover adjacent phases. Full coverage forces
disjoint alternation, K=2r, with a zero every two edges for each factor.
The two-step return polynomial forces both factors to be linear. Let
alpha,beta be their roots. Even-phase exponents have 2^e_j=-alpha;
odd-phase exponents have 2^e_j=-beta, so A=(alpha*beta)^r. Since both
roots satisfy F1=0,

```text
alpha^(r+1)=3 beta^r,  beta^(r+1)=3 alpha^r,
alpha*beta=9.
```

Choose the least actual exponent a,b in each class. Then
2^(a+b)=9 modulo p and a+b<=E/r<4. If a+b=3 this says 8=9,
impossible in a field. If a+b=2, a=b=1 and p=5, so the two roots
coincide with -2=3, contrary to their distinct foreign factors. A
single factor was already excluded by spacing.

For three quadratic factors, each has capacity floor(K/3). Full coverage
forces K=3r, disjoint phase classes modulo three and every return gap
exactly three. Each factor equals its monic three-step return polynomial.
Its coefficients imply that 2^e_j is constant in each phase class.
The three least actual exponents sum to at most E/r<6. Two are equal,
since three distinct positive integers sum to at least six. In a cycle
of three classes those two occur consecutively in one direction. The
corresponding quadratic is X^2+2^a X+2^(2a). Any root alpha has
alpha^3=2^(3a). But K=3r and F1(alpha)=0 imply
alpha*2^(3ar)=3A, placing alpha in the ground field. This contradicts
irreducibility of the quadratic. Repeated factors of F1 do not affect
any argument, since the proof uses each distinct irreducible factor.
