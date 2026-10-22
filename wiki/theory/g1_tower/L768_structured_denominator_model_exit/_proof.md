---
name: theory/g1_tower/L768_structured_denominator_model_exit/_proof
desc: |
  Structured denominator evaluation makes the model smaller
  than the signed rational shifted seed, while the original
  forward window retains a strict cleared-form margin.
tags: []
sources: []
created: 2026-10-20T21:17:59Z
updated: 2026-10-20T21:17:59Z
---

# theory/g1_tower/L768_structured_denominator_model_exit/_proof

This proves [[theory/g1_tower/L768_structured_denominator_model_exit/_index|L768]].
Assume for contradiction that nu is rational. All asymptotic
statements below are along the infinite set of supplied rows.

## 1. The actual seed and window

Set

```text
E_j=(sum_(i<j)d_i)log_2 3-r_j,
S_t=sum_(i<t)w_i 2^i/3^O_(i+1).
```

The literal shifted seed is
y_j=2^E_j(nu+S_(r_j)), where 2^E_j in this formula is
the exact rational multiplier
3^(sum_(i<j)d_i)/2^r_j.

[[theory/g1_tower/L766_height_adapted_rational_model_exit/_proof|L766,
Section 1]] proves the following facts, which are the only
part of that claim used here. The denominators of all y_j
divide a fixed odd integer. There are positive constants
c,C_nu such that, eventually,

```text
c 2^E_j <= |y_j| <= C_nu 2^E_j,
H(y_j) <= C_nu 2^E_j.
```

In addition 1<E_(j+1)-E_j<3, so j<E_j<3j.
These are real bounds under the rationality hypothesis.
They do not identify a real infinite sum with a 2-adic one.

For k=k_n in the specified range, all runs from k through
k+M-1 have depth d=n+6 for large n. Indeed the plateau
ends at index 2^(n+1)-2, leaves at least 2^(n-1)
runs starting at the largest allowed k, and M/k tends
to zero. Define

```text
D=3^d,  e=2^d,  G=floor((alpha-1)d)-2,
a=d+G=floor(alpha d)-2,  x=2^a,
q=x/D in (1/8,1/4),  u=e/D.
```

The actual finite run identity is

```text
y_k=-(1-u)H_M(q)+q^M c_M y_(k+M),
c_M=2^(sum_(j=0)^(M-1)b_(k+j)).
```

It follows by iterating the one-run relation
y_(k+i)=-(1-u)+q 2^b_(k+i) y_(k+i+1).
Every quantity is rational and 2-integral. Finally,

```text
k=Md/8+O(d),       E_k>=Md/8+o(Md),
E_k<=3Md/8+o(Md).
```

## 2. The common cleared-form price

Write y_k=A/B in lowest terms with B>0 odd.
For any integer contact row (P,Q) of degree at most ell<M,
put

```text
P^h=D^ell P(q),       Q^h=D^ell Q(q),
I=B(D-e)P^h+A DQ^h.
```

The finite identity and QH_M-P divisible by z^M imply

```text
v_2(I)>=aM,
```

with zero allowed. The denominators introduced by q and u
are odd, and the displayed integer multiplier clears them.

If C=max(1,||P||_infinity,||Q||_infinity), then q<1/4 gives
|P(q)|,|Q(q)|<=4C/3. Consequently

```text
|I| <= (8/3) H(y_k) C D^(ell+1).
```

For every supplied row, and every row obtained from it by
dividing a common factor Dz-x, the same contact M remains,
the degree decreases and the coefficient height does not
increase. For all these rows the precision exceeds the
base-two logarithm of the displayed height bound by at least

```text
aM-E_k-(ell+1)d alpha-log_2 C-O(1)
 >= [(3/8)(alpha-1)+o(1)]Md.
```

The right side tends to infinity. Thus I=0 for every such
row once n is sufficiently large. This deduction has not
assumed that either evaluation is nonzero.

## 3. Common roots and the model value

The degree bound and contact M imply Q is nonzero:
otherwise the nonzero polynomial -P would have degree
less than M and be divisible by z^M.

If Q(q)=0, the equality I=0 forces P(q)=0.
The primitive polynomial R=Dz-x then divides both
polynomials in Z[z]. Divide it out. Formal contact M
is preserved because R(0) is nonzero; more explicitly,
R(Q' H_M-P') is divisible by z^M and R is relatively
prime to z in Q[z]. Section 2 applies again.

Repeat to the full multiplicity mu of q in the original
Q. This yields integer polynomials Pbar,Qbar with
Qbar(q) nonzero, contact M, no larger degree or height,
and

```text
y_k=-(1-u)Pbar(q)/Qbar(q).
```

[[theory/g1_tower/L767_structured_denominator_evaluation/_proof|L767,
Section 5]] applies directly to the original denominator
and its maximal root removal. Under either (B) or (F),

```text
log max(1,1/|Qbar(q)|)=o(Md).
```

Meanwhile |Pbar(q)|<=4C/3 and log C=o(Md).
The right side of the model equality therefore has
logarithmic absolute size at most o(Md); a zero numerator
only makes the contradiction immediate.

But Section 1 gives

```text
log |y_k| >= (log 2/8+o(1))Md.
```

This contradicts the equality. The argument treats either
sign of y_k and of the rational model.

## 4. Scope of the composition

The external approximation theorem is used through L767
on denominators satisfying its actual structural conditions.
No positivity of the rational model, formal independence
of two rows, modular lift, or bound on a top functional
is a substitute for those conditions.

The window M=ceil(8k/d) is part of the proof. L766's
one-direction conclusion uses a different window and is
not used here. Its real-growth conclusion is the shared
input. The result supplies the stated non-equality
classes; it does not supply them for every binary word.
