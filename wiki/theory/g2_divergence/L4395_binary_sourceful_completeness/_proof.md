---
name: theory/g2_divergence/L4395_binary_sourceful_completeness/_proof
title: "Proof: Sourceful binary window completeness"
desc: "Exact affine height, corrected defect valuation and a binomial bound for repeated source division give completeness without a lattice-height import."
tags: []
sources: []
created: 2026-10-27T14:10:00Z
updated: 2026-10-27T14:10:00Z
---

# Proof: Sourceful binary window completeness

***

## Complete height and defect transport

Put D=P-Q=115 and e_i=172-36s_i. The two-adically convergent
series in the statement gives integral states with
Q zeta_(i+1)=P zeta_i+e_i. For a length-L window relation of degree
T put

```text
kappa=172 sum gamma-36t,
X_r=sum_i gamma_i s_(i+r)-t,
S_r=115 sum_i gamma_i zeta_(i+r)+kappa,
H_gamma=sum_i |gamma_i| lambda^i.
```

Let E_0=0 and E_(i+1)=P E_i+e_i Q^i, so
Q^i zeta_i=P^i zeta+E_i. The complete coefficients are

```text
A=115 sum_i gamma_i P^i Q^(T-i),
B=115 sum_i gamma_i E_i Q^(T-i)+kappa Q^T.
```

The window equation at r=0 gives
kappa=sum gamma_i e_i, hence |kappa|<=172||gamma||_1.
Also 115E_i<=172(P^i-Q^i). In particular the convenient bound

```text
|A|+|B| <= 459 Q^T H_gamma
```

holds, with every prefix deposit included. Direct subtraction gives

```text
Q S_(r+1)=P S_r-4140X_r.
```

The first L defects vanish, so Q^L divides S_0. For nonzero
evaluation, division by the entire gcd g changes the lower surplus
bound by log_2(g)-v_2(g)>=0. Even without nonvanishing, the finite
guaranteed precision M=7(T+L)-v_2(g) satisfies

```text
M-log_2(|A/g|+|B/g|)
  >= 7L-log_2 H_gamma-log_2 459.
```

For reference, iterating the defect identity two-adically gives the
exact series

```text
S_0=(4140 Q^L/P^(L+1)) sum_(l>=0) X_(L+l)(Q/P)^l.
```

For a nonzero series its valuation is 7L+2 plus the valuation of
the sum. The extra two bits are v_2(4140). For L=3, gamma=(1),
t=0 and tape 0001000..., the sum is one and
S_0=964689920/387420489 has valuation 23. A first nonzero summand
alone cannot certify a nonzero series: for gamma=(-243,128) and
tape 00001000..., the full pair is (0,0) but the first nonzero
defect is X_3=128.

## Integral source-factor descent

Suppose A=0 and H_gamma<(115/2)Q^(L-1), with L>=2. Since
gamma(P/Q)=0 and QX-P is primitive, Gauss's lemma gives
gamma=(QX-P)beta with integral coefficients. If
u_r=sum beta_i s_(i+r), then Q u_(r+1)-P u_r=t for 0<=r<L.
Writing d_r=u_(r+1)-u_r gives Q d_(r+1)=P d_r, so
Q^(L-1) divides d_0. The exact coefficient formula

```text
beta_j=-(1/P) sum_(i<=j) gamma_i(Q/P)^(j-i)
```

implies ||beta||_1<=||gamma||_1/115. Thus
|d_0|<=2||beta||_1<Q^(L-1), forcing d_r=0 throughout.
The quotient is a length-(L+1) constant-window relation. Its degree
falls by one and its lowest nonzero index is unchanged. Moreover
sum gamma_i zeta_i=sum beta_i e_i and kappa_gamma=-115 kappa_beta,
so the original complete pair has B=0 as well as A=0.

Repeated division has a uniform bound. If d is the initial degree
minus its lowest nonzero index, the j-fold weighted quotient obeys

```text
H_(beta^(j)) <= binom(d,j)P^(-j)H_gamma.
```

Indeed, multiplying the coefficient formula by lambda^j makes one
division a cumulative sum divided by -P. Repeating and summing absolute
values gives the hockey-stick binomial identity, with each original
coefficient counted at most binom(d,j) times. When d<=2m this implies

```text
H_(beta^(j)) <= Q^j C_m H_gamma,
C_m=(1+1/(PQ))^(2m),
```

because binom(d,j)(PQ)^(-j) is one term of (1+1/(PQ))^d.

## A short sourceful relation on every tape

Set n=2m+1. The m-1 difference rows s_(i+r)-s_i, 1<=r<m,
have entries in {-1,0,1}. Map the (n+1)^n vectors of {0,...,n}^n
to their row values. Each row has at most n^2+1 possible values.
Since (n+1)^n>(n^2+1)^(m-1), two vectors agree, giving a nonzero
integral relation with |gamma_i|<=n and degree at most 2m. It has

```text
H_gamma < (nP/115)lambda^(2m).
```

Whenever its source vanishes, apply the preceding descent. At the
j-th stage the window length is m+j and degree is at most 2m-j.
The same original first 3m letters suffice at every stage. The uniform
norm bound gives the lower guaranteed margin

```text
7m-log_2(C_m H_gamma)-log_2 459
  > 5.1499m-log_2(2m+1)-10.
```

The rounding is rigorous: 3^200<2^317 gives log_2(P/Q)<0.925;
log(1+x)<x and log 2>2/3 give log_2 C_m<m/10000; and
459*243/115<2^10. The elementary inequality log 2>2/3 follows,
for example, by integrating 1/t on [1,2] and using its strict
convexity against its midpoint value. The displayed margin is
positive for m>=3. It ensures
C_m H_gamma<Q^m/459<(115/2)Q^(m-1), and hence the needed descent
threshold at every stage after multiplying by Q^j.

Descent cannot continue past degree zero in a nonzero polynomial.
It therefore terminates at A!=0, with the claimed degree, window,
precision and margin. An irrational two-adic zeta cannot be a root
of this integral affine form, proving the nonzero surplus conclusion.
At a rational zeta that last implication is unavailable.

## Zero lines and finite-prefix completeness

A useful auxiliary restriction does not remove the rational case.
Put y_i=(115zeta_i+172)/36. The series expression shows y_i in Z_2,
and Q y_(i+1)=P y_i-115s_i. Thus
N_r=sum gamma_i y_(i+r)-t satisfies
Q N_(r+1)=P N_r-115X_r. If S_0=36N_0=0 and r is the first
nonzero defect, then Q divides X_r. In particular ||gamma||_1>=128,
since X_r=sum gamma_i(s_(i+r)-s_i).

If all defects vanish, a nonzero final coefficient gives a finite
deterministic recurrence for the binary tape, so it is eventually
periodic. A periodic expanding macro tail with positive deposits has
a negative rational fixed seed. Uniqueness of the two-adic seed for
that tail excludes its occurrence on a positive integer orbit. This
does not exclude a zero line whose later defect breaks by 128 or more.

For an integer K>=2 consider the expanded certificate family consisting
of every constant-window relation, its entire primitive pair and the
ordinary prefix congruences. A prefix is killed if these data exclude
all integral roots z_0 in [4,2^K]: a form of guaranteed margin greater
than K excludes every nonroot by the integer size inequality, and
prefix congruences can exclude its possible single allowed root.

Choose m making the proved margin greater than K. Every infinite
binary path obtains a sourceful form from its first 3m letters. If
its seed differs from the form's allowed integer root, a sufficiently
long extension separates the two by a prefix congruence. If the root
is not an allowed integer, the form already excludes all allowed
seeds. Consequently the finitely branching tree of unkilled prefixes
is finite if and only if no allowed integer has an infinite binary
tape. This is a compactness equivalence, not a dominant-last theorem
or a method-impossibility statement.

## Controls and scope

The exact positive legal finite zero-line fixture has
z_0=14038596381612258492094717403681372 and primitive pair
(1,-z_0), with nonzero source. It rules out source-nonzero implying
evaluation-nonzero even on legal integer windows. Every finite binary
rank or index fixture also has irrational extensions, so the theorem
does not classify those fixtures as rational-only obstructions.

Signed positive cycles give zero forms in their own grammars, not
counterexamples to the particular positive 23/32 macro grammar.
For its quinary analogue P=3125, Q=128, and
7-2log_2(P/Q)<0 because 3125^2>128^3. The positive linear margin
at this support ratio is therefore specific to the ternary constants.
The full-digit seed-four filter still loses all precision to content.
No actual H2 extraction or ordinary-integer nonvanishing follows
from an arbitrary two-adic tape.
