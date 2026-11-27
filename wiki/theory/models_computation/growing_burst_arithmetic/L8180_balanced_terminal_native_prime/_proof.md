---
name: theory/models_computation/growing_burst_arithmetic/L8180_balanced_terminal_native_prime/_proof
title: "Proof of L8180"
desc: "Complete author argument with native source and height qualifications."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Proof of L8180

***

## Exact balanced source identity

Use the native normalization of
[[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_index|L8176]].
Let h=k_0-2 and c=2^{-h}. Summing two successive native increments gives

\[
q_{2m}=\frac{c}{243}\sum_{j<m}\lambda^j(34+9\epsilon_j),
\qquad \lambda=128/243. \tag{1}
\]

Since W_{2m}=V+q_{2m} tends to zero two-adically, (1) implies

\[
E(\lambda)=-27\,2^hV-918/115\quad\hbox{in }\mathbb Q_2. \tag{2}
\]

For the stated P,Q, PE-Q has zero coefficients through degree n+t.
At lambda it has valuation at least 7(n+t+1). By (2),

\[
115(PE-Q)(\lambda)=AV+B,\quad
A=-3105\,2^hP(\lambda),\quad B=-918P(\lambda)-115Q(\lambda).
\tag{3}
\]

All denominators in (3) are powers of three. If g is the full content
after their exact least common denominator is cleared, the primitive
row has certificate 7(n+t+1)-v_2(g). This certificate includes every
initial source coefficient.

## The terminal coefficient forces nonvanishing

Write q_n=[z^n]Q. If q_n is a unit modulo three, the top term in
Q(128/243) has valuation -5n. Every lower term has valuation at least
-5n+5. Consequently v_3(Q(lambda))=-5n. Also
v_3(P(lambda))>=-5n. Since 3105=27*115 and 918=27*34,

\[
v_3(A)\ge-5n+3,\qquad v_3(B)=-5n.
\]

Clear the exact common denominator and then divide the full integer gcd.
The resulting primitive pair has 27|a and 3 not dividing c. Thus aV+c
is nonzero for every ordinary integer V, irrespective of its sign. This
last statement concerns integer evaluation, not arbitrary two-adic V.

## Cofinal availability of the prescribed residue

The binary word cannot be eventually periodic. Otherwise its generating
series would be a rational function with denominator dividing 1-z^m
after a polynomial part. Evaluation at lambda would be the same rational
number in R and Q_2, because |lambda| is less than one at both places
and 1-lambda^m is nonzero. But its real value is nonnegative, whereas
the rational value in (2) is negative for V>0. This contradiction uses
the native multiplier and positive-one carry.

If E were rational over F_3, its coefficients would satisfy an eventual
linear recurrence over that finite field. The finite state vector of a
recurrence is eventually periodic. Because the two digits 0 and 1 are
distinct modulo three, this would make the literal binary word eventually
periodic. Thus E is nonrational over F_3.

For completeness, over any field, eventual vanishing of the leading
Hankel minors of a sequence implies an eventual linear recurrence.
Choose its largest nonsingular leading order r and solve the first r
recurrence equations. If e_l is the first later nonzero residual, column
subtraction in the leading matrix of order l+1 leaves the nonsingular
r block and an antitriangular block with diagonal e_l. Its determinant
is plus or minus H_r e_l^{l-r+1}, a contradiction. If all minors vanish,
the first nonzero sequence entry gives a nonsingular antitriangular
leading minor. The zero sequence is already recurrent. Therefore E has
cofinally nonsingular matrices (epsilon_{i+j}) of order n+1 over F_3.

At each such n the rows (epsilon_{h+j})_{0<=j<=n}, h=0,...,t,
are independent over F_3 for every t<n. Reverse coefficients via
w_j=p_{n-j}. Rows h=1,...,t are the constraints, and row h=0 evaluates
q_n. Choose a t-column pivot minor with determinant prime to three.
Independence of row zero gives a free column whose bordered minor is
nonzero modulo three. Set that free coordinate to the pivot determinant,
all other free coordinates to zero, and solve pivot coordinates by the
adjugate formula over Z. This yields an exact integer kernel vector with
q_n nonzero modulo three. The same good n works for every aspect.

## Height and conductor limits

The adjugate construction is existence with its full determinant price,
generically O(t log t) in the logarithm of the coefficients. It is not
a short prescribed-residue theorem. The retained one-defect example
forces a coefficient of at least 2^{52343} in every row satisfying this
terminal-unit test at n=20014,t=10007, yet a cheap signed row and an
affine-image reduction remain available. The finite example does not
refute an eventual estimate or an estimate on the primitive image.

For arbitrary conductors the normalized increments divided by lambda^j
need not form a bounded binary series and may have unbounded negative
three-adic valuation. The finite-field argument above supplies no
availability theorem there. The pointwise test v_3(A)>v_3(B) can still
be used, with its own height and occurrence obligations. The actual
3x-1 and 5x+1 carries do not satisfy (1)-(3) with these constants.
