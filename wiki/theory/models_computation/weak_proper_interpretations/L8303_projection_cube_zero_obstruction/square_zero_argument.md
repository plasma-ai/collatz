---
name: theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/square_zero_argument
desc: "A separate 173- and 151-edge derivation for N squared zero retains the literal-kernel distinction needed for PSD readouts."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/square_zero_argument

Standing: author-derived exact finite-certificate proof. The retained
coefficients replay over the integers without a solver. This excludes a
format; it is not a proof of boundedness and has not been independently
examined.

## Statement

Let P,N be real matrices of any finite dimension, with

    P^2=P,  N^2=0.

Let z(1)=s, z(2m)=P z(m)+c0, z(2m+1)=(I+N)z(m)+c1, and let Q be a
positive semidefinite quadratic form. Then W(n)=floor(log2 n)+Q(z(n)) cannot
be weak on every shortcut 3x+1 edge n>=3.

There is no hypothesis on the rank of P, on PNP, on its spectral radius or
nilpotency, or on the seed and affine translations. In particular this
removes the entire idempotent-zero / square-zero-odd construction branch,
in every dimension, including singular quadratic readouts.

## 1. Formal affine states retain the actual leading digit

Use formal vector generators s,c0,c1 and finite words in the two linear
operators P,N. Reduce PP to P and set every word containing NN to zero.
There are no other operator relations. Every actual pair P,N as in the
statement evaluates these formal vectors consistently.

Let F(n) be the formal state obtained by

    F(1)=s,
    F(2m)=P F(m)+c0,
    F(2m+1)=F(m)+N F(m)+c1.

Write it in the reduced-word basis as F(n)=sum_a f_a(n) a. Each coefficient
is an integer. The actual vector is the evaluation of F(n); the leading
one is always s, and no independent prefix seed is substituted.

Only finitely many words occur in each of the identities below. The
solver-free replayer builds those words on demand with NO truncation of
PNPN... and NO nilpotency rule for PNP. Thus the proof is not a finite-index
approximation to a larger algebra.

## 2. The quadratic odd coefficient enters the readout kernel

The first positive rational list in `evidence/assets/square_zero_weights.json`
has 173 native starts. With its weights lambda_n, the exact identities are

    sum_n lambda_n [L(Tn)-L(n)] = 0,
    sum_n lambda_n [f(n)f(n)^T-f(Tn)f(Tn)^T] = -h2 h2^T,    (1)

where h2 denotes the formal vector N c1. Every weight is strictly positive
and every native start is at least three. These are polynomial identities
in formal vectors, checked with one common integer denominator.

Evaluate the vectors in the given state space and apply Q to (1). Summing
the actual weak inequalities would give

    -Q(N c1) >= 0.

Positive semidefiniteness forces N c1 into the readout kernel: its inner
product with every vector is zero. It does NOT force the vector Nc1 to
vanish. In particular one may delete the literal formal summand Nc1 when
evaluating Q, but not its P,N descendants. This distinction is retained in
the next certificate.

## 3. The remaining odd coefficient enters the readout kernel

Let f_hat(n) be f(n) with just the single coordinate for the literal vector
Nc1 removed. Every other word, including PNc1, NPNc1 and their longer
descendants, is retained. Because Nc1 is in the readout kernel, Q evaluated
on f_hat(n) equals Q(z(n)). The positive rational list in
`evidence/assets/square_zero_weights.json` (its second record), with 151 native starts, gives

    sum_n mu_n [L(Tn)-L(n)] = 0,
    sum_n mu_n [f_hat(n)f_hat(n)^T-f_hat(Tn)f_hat(Tn)^T]
        = -h1 h1^T,                                       (2)

where h1=N s+c1. Again the replayer uses only P^2=P, N^2=0 and the stated
single-coordinate readout restriction; it imposes no PNP relation and no
right-module relation Nc1=0.

Applying Q and summing weakness forces Q(N s+c1)=0. The exact odd powers are

    G1^k s=s+k(Ns+c1)+binom(k,2)Nc1.

Both nonconstant vectors lie in the readout kernel. All actual all-ones
numerals 2^(k+1)-1 consequently have readout Q(s), even when their states
are not fixed. With a positive definite Q the stronger vector conclusions
do follow, but the contradiction needs only constant readout.

## 4. Properness supplies the contradiction on finite positive segments

The first k shortcut iterates of 2^(k+1)-1 are odd and end at 2*3^k-1.
They stay above the 1,2 tail. Summing weak inequalities and using Q>=0 gives

    k+Q(s) = W(2^(k+1)-1)
           >= W(2*3^k-1)
           >= floor(log2(2*3^k-1)).

The last expression is k log2(3)+O(1), which contradicts the displayed
inequality for sufficiently large k. This uses a family of finite positive
integer segments to refute a proposed interpretation. It does not assert
that one of those starts has a divergent orbit.

## 5. Evidence and qualifications

The two lists are retained together in `evidence/assets/square_zero_weights.json`.
The owning `evidence/main.py` rebuilds all formal vectors using only PP=P
and NN=0, with no bound on alternating operator words. The common denominators
have 75 and 58 decimal digits. The first list has 173 starts and the second
151 starts, all between 3 and 1024. Exact positivity, length sums and every
Gram entry are checked. The second list deletes only the literal Nc1 coordinate.

This separate two-step derivation is retained to expose the PSD-kernel issue:
Q(Nc1)=0 does not allow deletion of PNc1 or of any other image. A proof that
instead sets the entire vector Nc1 to zero would require positive definiteness
or an additional invariant-kernel hypothesis.

The cube-zero theorem includes this result, while using different shorter
weights and three readout-kernel restrictions. The native targets are part
of each identity; neither control-map boundedness nor a divergent integer
orbit is asserted. No actual weak proper value has been constructed.
