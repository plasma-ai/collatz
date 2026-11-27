---
name: theory/g2_divergence/L4775_paid_switch_matching/_proof
title: "Matching, coefficient payment and the conditional slope"
desc: "The path matching bounds group count by each block count; exact local cores and a fixed-place product give the conditional consumer."
tags: []
sources: []
created: 2026-10-28T01:20:00Z
updated: 2026-10-28T01:20:00Z
---

# Matching, coefficient payment and the conditional slope

***

The elementary identity at depth d is
Y_next+c(d)=(3^d/2^(d+1))(Y+c(d)). Telescoping over maximal runs gives

```text
2^T(Y_end+c(d_R))=7*3^(N+O)+c(d_1)*3^O+sum_(r<R) B_r.   (1)
```

The B_r have increasing two-valuations T_r+3 and decreasing
three-valuations O-O_r+2. Two adjacent switches enclose the run
(d,m). Dividing their sum by the two-power of the first term and
the three-power of the last leaves, up to sign,

```text
D_(d,m)=3^(dm)-2^((d+1)m).                              (2)
```

It is nonzero and prime to six. For m=1 its signed values are +1
for d=2 and -11 for d=3. All singletons have normalized core +/-1.

## Matching bound

Greedy left-to-right matching is maximum in each component of the
path of eligible edges. Equivalently use the usual two-state path
recursion. For one type d let R_d be its number of runs, L_d the
number with length at least two, and b_d the number of singleton
boundary runs. The R_d-L_d-b_d internal singleton d-runs supply
disjoint eligible edges. Thus a maximum matching leaves at most

```text
g <= R_other-1+L_d+b_d <= R_d+L_d <= n_d.                (3)
```

For the middle inequality, if both boundary runs have type d then
R_other=R_d-1 and b_d<=2; if one does then R_other=R_d and b_d<=1;
if neither does then R_other=R_d+1 and b_d=0. A constant word has
no switches and satisfies the bound directly. Apply (3) for each
type to obtain g<=min(n_2,n_3). The singleton matching is feasible
for the paid minimum and has all K=1, so Phi_6<=6g.

Replacing two singletons by a pair lowers its exact multiplicative
fee if and only if K<64. For lengths one and two, the cores D are
1,11,17,473, whose outside-S parts are 1,1,17,43. Longer runs
cannot improve the fee. Indeed

```text
v_11(27^m-16^m)=1+v_11(m),
v_11(9^m-8^m)=0                  if 10 does not divide m,
                 1+v_11(m/10)  otherwise.
```

These follow by the binomial lifting identity and the order ten of
9/8 modulo eleven, with v_11(9^10-8^10)=1. Hence for m>=3 the
outside-S cores are at least (27^m-16^m)/(11m) and
10(9^m-8^m)/(11m), respectively. Both exceed 64 at m=3 and increase
thereafter. Thus a minimizing partition never uses a longer pair.

## Norms and product

Every group preserves its first two-valuation and last three-valuation.
The initial term has two-valuation zero and three-valuation O+4 or
O+2; every switch group lies strictly below it at three. The source
lies strictly above it at three. Consequently every nonempty subsum
is nonzero by the unique minimum three-valuation. As in the direct
geometric estimate for (1), the total bank absolute value is at most
657*3^O, strictly less than the source for N>=20. Pairing cannot
increase that bound.

Divide all coordinates by their common three-power. There is no
common two-power because of the initial coordinate, no common
eleven-power because of the source, and no other common prime:
the source's only other prime is seven and the initial coefficient
is a power of three. The vector is primitive. The norms at two,
three and eleven equal one; the archimedean norm is its source
coordinate H<=7*3^(N+O).

For coordinate forms at every selected place, the product over
S of each coordinate's absolute values is its outside-S core.
The source contributes 7, the initial term contributes 1 and each
group contributes K. Replacing the source form at two by the full
sum multiplies the product by 2^(-q), since the source is odd.
Every form system has determinant one. Division by the D=h+2
norm factors at each place therefore gives

```text
(7*product(K))*2^(-q)/H^D,
q=v_2(2^T(Y_end+c(d_R)))=T+v_2(Y_end+c(d_R))>=T.         (4)
```

The eleven in a paired coordinate has already been used as an
S-unit factor. No additional eleven-adic gain for that eliminated
pair remains in (4).

## Conditional consumer

Assume the stated uniform inequality. Put L=log_2(3),
u=min(n_2,n_3), n_2=u+a and n_3=u+b, with a,b>=0. Then

```text
T=7u+3a+4b,                 O=5u+2a+3b,
Phi_6+LO/20 <= (6+L/4)u+(L/10)a+(3L/20)b <= rho*T,
rho=(6+L/4)/7 <1.
```

The two surplus coefficients are less than 3rho and 4rho,
respectively; L<8/5 suffices for all these strict inequalities.
Absorb log_2(7)/20 into the constant. The assumed bound gives

```text
T <= [L/(20*(1-rho))]*N+C'
  = [7L/(5*(4-L))]*N+C'.                              (5)
```

The exact integer inequality 3^29<2^46 gives L<46/29 and hence
lambda<23/25. Thus the premise would exclude an infinite P5 future
at each fixed ordinary Z_N, and would give fut(Z_N)<=floor(log_2 Z_N)
for all sufficiently large admissible N, because 23/25<L. It does
not settle all small boundary parameters, growing periodic pasts,
or unrestricted H2.

The premise in (5) is open. A small coefficient alphabet does not
fix the dimension, its pattern count, or exceptional-space constants.
The same real expansion holds for the literal quinary control; its
singleton pair cores are 17 and 109, so it does not have this ternary
fixed-place product. The signed depth-two cycle has a zero centre
form and does not satisfy the source-gap/nonvanishing hypotheses.
