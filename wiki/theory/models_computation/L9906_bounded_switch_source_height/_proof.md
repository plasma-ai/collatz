---
name: theory/models_computation/L9906_bounded_switch_source_height/_proof
title: "Proof of the fixed-switch source-height bound"
desc: "Endpoint dominance proves nondegeneracy; primitive normalization and Evertse finiteness give the stated slope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of the fixed-switch source-height bound

***

Put p=243, q=128 and lambda=p/q. For one positive-integer chain in the
statement, define

```text
a=115t_0-d_0, b=115t_j-d_(j-1),
Delta={i:1<=i<j and d_i!=d_(i-1)}, epsilon_i=d_i-d_(i-1).
```

Iterating the affine recurrence and multiplying by p-q=115 gives

```text
p^j a-q^j b=sum_(i in Delta) epsilon_i q^i p^(j-i).             (1)
```

This is a finite telescoping identity. Its right coefficients are +/-1
because the digits differ by one; no assumption about the prime factors
of the two digits themselves is needed for those terms to be S-units.

## Nondegeneracy and normalization

Write A=p^j a and B=q^j b. Positivity gives a>=106. Iterating
t_(i+1)>=lambda t_i-9/128 yields

```text
t_j>=lambda^j(t_0-9/115)+9/115,
b>=106lambda^j, A,B>=106p^j.
```

The sum of the absolute switch terms in (1) is less than
(128/115)p^j<2p^j. A subsum containing exactly one of A,-B cannot
therefore vanish. A nonempty subsum of switch terms has a unique least
2-adic valuation, at its smallest index i, and cannot vanish. A proper
subsum containing both A,-B would leave a nonempty vanishing complement
of switch terms. This proves that the entire zero-sum tuple has no
proper nonempty vanishing subsum.

If there is no switch, (1) gives q^j | a. Since a<115t_0 and
t_0<2^H for H=bitlen(t_0), it follows that H>=7j-6.

Otherwise let g be the gcd of all terms in (1). It divides a switch
monomial, so it has only the primes 2 and 3. Also v2(g)<=v2(a), because
g divides p^j a, and v3(g)<=v3(b), because g divides q^j b. Thus
g<=ab. Divide all coordinates by g. The resulting integer tuple is
primitive and nondegenerate. Its maximum coordinate magnitude M obeys
M>=p^j/b. The product P of the non-{2,3} parts of its coordinates is
the product of the non-{2,3} parts of a,b, so P<=ab.

## The exact external input

[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse's Corollary 1]]
in *Compositio Mathematica* 53 (1984), page 227, says that for a fixed
number of coordinates and fixed finite prime set S, primitive
nondegenerate integer zero-sum tuples with P<=c_0 M^d are finite when
c_0>0 and 0<=d<1. This is a finiteness theorem, not a printed explicit
height bound. Its statement and conditions (9)-(12) are checked against
the source page image; its proof is imported and not reconstructed here.

For any epsilon>0 choose c_0=1 and d=1/(1+epsilon). The exceptional
tuples with M>P^(1+epsilon) form a finite set. Enlarge a constant to
cover that set, using P>=1, to obtain

```text
M<=C_(R,epsilon) P^(1+epsilon).                              (2)
```

At most R switches permits only finitely many tuple dimensions. Taking
the maximum of their constants makes (2) uniform for this fixed R.
No effective dependence on R is supplied.

## Source height

Equation (1) and the geometric bound on its right side give
b<2lambda^j a. Therefore (2) implies

```text
p^j<=C a^(1+epsilon)b^(2+epsilon)
    <=C 2^(2+epsilon)lambda^((2+epsilon)j)a^(3+2epsilon).
```

Taking binary logarithms and using a<115*2^H gives

```text
H>=c_epsilon j-C'_(R,epsilon),
c_epsilon=(log_2 p-(2+epsilon)log_2 lambda)/(3+2epsilon).
```

As epsilon decreases to zero this slope tends to
(14-log_2(243))/3, approximately 2.02506. For any smaller c choose
epsilon with c_epsilon>c and enlarge the constant to be nonnegative.
The no-switch bound already covers that case. This proves the statement.

## Verification and scope

This is an author-recorded derivation from the stated published premise.
The finite `switch_words` evidence checks all 8190 words of lengths
1 through 12 at positive compatible sources and explicit nondegeneracy
through length seven; the universal nondegeneracy proof is above.
Neither the finite tests nor (2) provides a common constant when R grows.
The use of real bounds and primitive integer normalization requires
ordinary positive integers and does not apply to arbitrary 2-adic chains.
