---
name: theory/g1_tower/L3596_positive_gram_interval_image/_proof
desc: Five rational Gram coordinates realize the full nonnegative output interval, on the published Meyer isotropy premise.
tags: []
sources: []
created: 2026-10-27T08:16:24Z
updated: 2026-12-05T07:07:01Z
---

# theory/g1_tower/L3596_positive_gram_interval_image/_proof

## The entire rational image in five coordinates

Let A be any rational symmetric positive definite d by d matrix, d>=5, put
F=A_00>0, and let e_0 denote the first coordinate vector. For any
nonzero beta in Q^d define

    D(beta)=beta^t A^(-1) beta,
    r(beta)=F-beta_0^2/D(beta).

Weighted Cauchy--Schwarz gives 0<=r<=F. Conversely, for every rational
0<r<F consider the rational quadratic form

    Q_r(beta)=(F-r) beta^t A^(-1) beta-beta_0^2.

On the hyperplane beta_0=0 it is positive definite. On the vector
beta=A e_0 its value is -rF<0. Hence its signature is (d-1,1), and
the determinant lemma gives

    det((F-r) A^(-1)-e_0 e_0^t)
      =-r(F-r)^(d-1)/det A != 0.

The [[../library/davenport_1956_indefinite_quadratic_forms_many_variables/meyer_theorem|published Meyer isotropy premise]]
supplies a nonzero rational zero for every indefinite rational form in at
least five variables. Its statement is claims-checked against the print of
Davenport's opening paragraph (p. 81), which reports it as proved by Meyer
and gives no proof; the print's conclusion is a zero in integers not all 0,
which for a form is the same as a nonzero rational zero. Its proof is
external and not reconstructed here.
The application uses precisely the rationality, nondegeneracy, dimension
and signature just verified.

Apply that theorem to Q_r. A nonzero isotropic beta cannot have beta_0=0,
since then D>0 and F-r>0. Its Gram quotient is therefore exactly the
prescribed r. For r=0 take beta=A e_0. For r=F take any nonzero vector
with beta_0=0, if that endpoint is admitted. Consequently

    {r(beta): beta!=0, beta_0!=0}=[0,F) intersect Q,

and the endpoint-extended image is [0,F] intersect Q.

In the moment construction d=n+1, so n=4 already suffices, for every
complete cut L>=5. This does not bound the rational coordinates of an
isotropic vector. No such coordinate bound is needed to identify the
fully primitive image: if the desired r=a/b is reduced, its output is
exactly bY+a, whatever denominators occurred in beta and A^(-1).
It would be incorrect to transfer this observation to a different
coefficient-norm budget that prices beta itself.

This removes the representation question from the unrestricted family.
It neither supplies a short image nor chooses beta using future source
digits available only at a later cutoff. A fixed five-coordinate matrix
does not by itself provide any later congruence order.
