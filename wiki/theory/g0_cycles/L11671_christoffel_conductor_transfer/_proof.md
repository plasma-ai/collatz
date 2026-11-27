---
name: theory/g0_cycles/L11671_christoffel_conductor_transfer/_proof
desc: "Two-block Christoffel arrangements transfer every common conductor factor into a fixed commutator."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11671_christoffel_conductor_transfer/_proof

***

Let m>=3 be odd. For a positive exponent word W of length K,
total A and prefix sums P_i, put C_m(W)=sum_i m^(K-1-i)2^P_i and
D(W)=2^A-m^K. For nonempty blocks B_b of counts (k_b,a_b), set
C_b=C_m(B_b), D_b=2^a_b-m^k_b and Delta=C_1 D_0-C_0 D_1.

## Arbitrary arrangements

For an arrangement sigma, let (k^(j),a^(j)) be its prefix counts and put
T_b=sum_{sigma(j)=b} m^(K-k^(j+1))2^a^(j). Block decomposition and
telescoping give, as integer identities,

    C_m(W)=C_0 T_0+C_1 T_1,
    D=D_0 T_0+D_1 T_1,
    D_0 C_m(W)=C_0 D+Delta T_1.

Indeed each summand in the middle line is
m^(K-k^(j+1))2^a^(j+1)-m^(K-k^(j))2^a^(j).
This identity eliminates one block sum but provides no target orbit.

## Coprime Christoffel multiplicities

Let n_0,n_1>0 be coprime, n=n_0+n_1, and set sigma(j)=0 when
j*n_1 mod n<n_0 and 1 otherwise. For |D|>1 choose integers x,y
with n_1*x+n_0*y=1 and define the units

    mu_b=2^a_b m^(-k_b), Theta=mu_0^x mu_1^(-y) (mod |D|).

The total relation mu_0^n_0 mu_1^n_1=1 gives Theta^n_1=mu_0 and
Theta^(-n_0)=mu_1. The literal prefix multiplier is therefore
lambda_j=Theta^(j*n_1 mod n). Type zero occupies [0,n_0) and type
one [n_0,n). Multiplying their geometric sums by Theta-1 gives

    (Theta-1) sum_[0,n_0) Theta^v = -D_1 2^(-a_1),
    (Theta-1) sum_[n_0,n) Theta^v = m^k_1 2^(-a_1) D_0 m^(-k_0).

After restoring the block coefficients,

    (Theta-1) C_m(W) == m^(K-k_0)2^(-a_1) Delta (mod |D|).

The coefficient on Delta is a unit, so gcd(|D|,C_m(W)) divides
Delta, including every prime power. No inverse of Theta-1 is used.
When |D|=1 the divisor conclusion is immediate. Coprimality of the
total counts K,A is unnecessary.

Thus q(W)=|D|/gcd(|D|,C_m(W)) is at least
|D|/gcd(|D|,Delta). Equality holds if Theta-1 is a unit modulo |D|.
For the one-letter blocks (e),(e+1), Delta=-2^e is a unit modulo
the odd D; consequently q(W)=|D| for every such coprime mechanical
arrangement. This is an admission identity, not a blanket exclusion
of ordinary cycles: the cases |D|=1 remain.

The [[research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/_index|exact replay]]
retains arbitrary arrangements, coprime and noncoprime total counts,
mechanical words and the literal multiplier/sign controls. The argument
is author-recorded and does not supply a grammar for an arbitrary source.
