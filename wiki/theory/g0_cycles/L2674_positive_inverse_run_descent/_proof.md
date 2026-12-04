---
name: theory/g0_cycles/L2674_positive_inverse_run_descent/_proof
desc: "The complete positive cyclic inverse gives literal run shifts, exact rank inequalities and the full scalar admission modulus."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2674_positive_inverse_run_descent/_proof

***

## Literal forcing from one source

Use the notation of the statement and put C_i=W_i*x_i. The source rows
give (Y-3)C=bW, where Y shifts a vector forward and multiplies the
wrapped entry by 2^A. Since D>0,

```text
B=(Y-3)^(-1)=(sum_(ell=0)^(K-1) 3^(K-1-ell) Y^ell)/D.
```

Multiplication by Y-3 verifies this identity directly. Every matrix
entry of B is positive. This calculation neither divides by the period
nor assumes that Y^K-2^A is irreducible.

The anchor e_0>=2 means that each maximal run occupies p,...,p+r-1
with 1<=p and p+r<=K. Set h_0=h_K=0. Lowering h by one on a selected
run decreases its preceding letter by one and increases its last
letter from one to two. The preceding letter is at least two, so
v_i>=1 throughout. Its length and sum are unchanged, and its prefix
sums are S_i+h_i. Thus its forcing is exactly

```text
V_i=2^(S_i+h_i)=(1-s_i/2)W_i.
```

The target's complete cofactor is H=bBV. Therefore

```text
H=C-(b/2)B(Ws),
a_i=b[B(Ws)]_i/(2W_i),
y_i=H_i/V_i=2^s_i*(x_i-a_i).
```

Because b,V and every entry of B are positive, H and y are positive.
Since the selection is nonempty, every a_i is strictly positive.
The identity (Y-3)H=bV is precisely
3y_i+b=2^v_i*y_(i+1). This establishes all rational target rows and
their wrap before integrality is considered.

## Exact rank region and the peak bound

At an unselected position, y_i=x_i-a_i<M. At a selected position,
y_i<M is equivalent to a_i>x_i-M/2. These are therefore necessary
and sufficient for strict maximum decrease. Each a_i is a positive
linear combination of the selected run indicators.

In a run of ones the positive source states strictly increase, since
(3x+b)/2>x. If P=x_((p+r) mod K), the last source row gives
x_(p+r-1)=(2P-b)/3. Every selected coordinate in that run consequently
satisfies

```text
y_i < 2x_i <= (4P-2b)/3.
```

If P<(3M+2b)/4 for every selected run, the right side is below M.
Equality in the peak threshold would also suffice, owing to a_i>0;
the stated strict version is enough for the applications.

Any primitive period of the target word divides K. A target of period
one would have a constant positive exponent and hence an integral
average A/K, contrary to K<A<2K. The primitive period of a literal odd
cycle equals that of its exponent word: repetition of the word fixes
the same unique affine periodic solution, and a shorter cycle repeats
its exact exponents. Thus an integral target is nonfixed and has
strictly smaller original primitive rank whenever its maximum is
below M.

## All prime powers in actual admission

For a positive word w let

```text
R_w(Y)=sum_(i=0)^(K-1) 2^S_i Y^(K-1-i).
```

Iterating the literal rows gives D*y_0=bR_v(3). The difference produced
by one selected run is

```text
R_v(Y)-R_e(Y)=-2^(S_p-1) Y^(K-p-r) H_r(Y),
H_r(Y)=Y^(r-1)+2Y^(r-2)+...+2^(r-1).
```

The differences add for disjoint runs. Evaluating at three gives the
charges q_(p,r) in the statement, because H_r(3)=3^r-2^r. One source
integer row and its wrap already imply D|bR_e(3). Hence

```text
D | bR_v(3)
  iff D | b sum q_(p,r)
  iff D/gcd(D,b) | sum q_(p,r).
```

This uses the full modulus, not its radical. To see that it admits every
coordinate, the rotated numerator recurrence is

```text
2^v_i R_rot_(i+1)(3)=3R_rot_i(3)+D.
```

Since D is odd, two is invertible modulo D, so divisibility of bR at
one phase propagates to every phase. All numerators are odd: only the
first term in R_rot(3) is odd. Since b and D are odd, the resulting
integer states are odd as well. Their already established positive
literal rows therefore have exactly the stated powers of two.

If all selected runs have the same length r, the scalar modulus can be
reduced by gcd(D/gcd(D,b),3^r-2^r). For an ordinary source b=1 this
leaves D/gcd(D,3^r-2^r). The common factor alone supplies no nonempty
zero. This actual-cofactor criterion does not assert that a polynomial
filter with coefficients integral in a prescribed localization exists.

## Verification scope

The proof is author-recorded and self-contained. The
[[research/g0_cycles/trace_integrality/joint_run_shifts/evidence/_index|finite replay]]
checks the two formulas for y independently and retains controls on
which rank improves without integrality and integrality holds without
rank improvement. No finite check supplies the missing ordinary
existence quantifier.
