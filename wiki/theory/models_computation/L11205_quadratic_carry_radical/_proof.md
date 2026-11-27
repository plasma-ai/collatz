---
name: theory/models_computation/L11205_quadratic_carry_radical/_proof
title: "Proof: The original direction is the carry invariant radical"
desc: "An actual-numerator Cassini identity has rank three but loses the original coordinate; positive fixed windows have unbounded height."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof: The original direction is the carry invariant radical

***

The exact head formula gives, for every rational M,

```text
T_k(M)=3^(B_(k-1)+7)(27M+35+cH_k)/2^(A_k+11),
a_k=10k+38+epsilon_(k+1), e_k=8k+22+epsilon_k.
```

Subtracting the two consecutive complete heads yields
2^a_k T_(k+1)-3^e_k T_k=N_k/5. This keeps all powers of 2 and 3.
Write u=7*2^28 and v=51*3^15, so Nhat_k=(u*32^k-v*27^k)/5.
Expansion proves the recurrence and the Cassini identity in the statement.

Each Nhat_k is odd and prime to 3. A common divisor of consecutive
terms divides both

```text
Nhat_(k+1)-32Nhat_k=v*27^k,
Nhat_(k+1)-27Nhat_k=u*32^k.
```

After coprimality with 6 it divides both 51 and 7, hence is one.
Under the same positive integer identity xi=M, the exact X_k valuations
of L11204 show that T_k is a positive integer prime to 6. Its factor 5
is integral because X_k is divisible by 5. The recurrence implies

```text
gcd(T_k,T_(k+1)) divides Nhat_k,
gcd(T_k,T_(k+1),T_(k+2))=1.
```

The linear map L from four to three coordinates has rank three. The
ternary form y_1^2-y_0*y_2 is nonsingular, so its pullback Q_k has
rank three and radical ker L. A positive generator h satisfies

```text
h_0=1, h_(i+1)/h_i=3^e_(k+i)/2^a_(k+i).
```

But dT_j/dM=27*3^(B_(j-1)+7)/2^(A_j+11) has exactly these ratios.
Substituting T(M) into Q_k therefore cancels both the M and M^2
coefficients and yields the constant Cassini identity. A bound on
height from Q_k alone is false: adding any integral multiple of an
integral radical vector leaves the invariant unchanged.

This failure survives the actual Thue coefficients and local coprimality
conditions. Let P=A_(k+3)+12 and M_0 be the least residue of xi modulo
2^P. It is odd and positive. For M=M_0+l*2^P, l>=0, each head error
has the same exact binary valuation as its true source tail throughout
the four-coordinate window. Its ternary valuation is the last-deposit
valuation regardless of M. Consequently all four T_j are positive
integers prime to 6. The recurrence fixes all three residuals to Nhat_j,
so both consecutive triple gcds are one and the same Cassini invariant
holds. As l grows the positive original height is unbounded.

These are deliberately changing finite originals. They do not realize
xi as a single infinite ordinary integer. They refute only a uniform
fixed-window height inference omitting the original or radical coordinate.
Retaining one coordinate with Q_k restores the recurrence and every
endpoint price, but gives no independent bound for that coordinate.
For a hypothetical fixed M the carry growth is
log2 T_k=(4log2(3)-5)k^2+O_M(k). The ratio error
Nhat_k/(2^a_k T_k) has size exp(O(k))/T_k, which by itself supplies
no rational approximation beyond the ordinary denominator scale.
