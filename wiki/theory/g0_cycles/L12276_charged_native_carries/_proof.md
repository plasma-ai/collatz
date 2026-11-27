---
name: theory/g0_cycles/L12276_charged_native_carries/_proof
desc: "Native-divided carries preserve an exact source identity, with two-prime norm floors and all determinant charges."
tags: []
sources: []
created: 2026-10-29T09:30:00Z
updated: 2026-10-29T09:30:00Z
---

# theory/g0_cycles/L12276_charged_native_carries/_proof

***

Use the complete depth chart of the statement: e_j=K B_j-Aj>=0,
 e_0=e_K=0 and f(z)=sum z^e_j. With beta^K=2,

    Theta=sum_j x_j beta^e_j,   gamma Theta=c f(beta).     (1)

The row identity e_(j+1)+A=e_j+K a_j makes the terms telescope.
Because gcd(A,K)=1, the residues e_j modulo K are distinct; the
power-basis coordinates of Theta are 2^nu_i times actual labels.
An ordinary source therefore gives Theta in O=Z[beta]. The forcing,
native multiplier, and both seams belong to the same source.

The polynomial T^K-2 is Eisenstein, so nonzero elements of O have
nonzero norm. Further |Norm gamma|=|D| and |Norm(beta-1)|=1.
Gamma is invertible modulo every power of beta: its constant term
is the odd unit -mu. It is also invertible modulo every power of mu,
since it reduces to beta^A and beta^K=2 is a mu-unit.

Suppose the exact identity is

    beta^E mu^h F=u c f-gamma Q=gamma(u Theta-Q).          (2)

If the source is ordinary, the divisibility on the left and the two
invertibilities imply uTheta-Q is divisible in O by beta^E mu^h.
Thus F/gamma belongs to O. For F nonzero its norm quotient is a
nonzero integer. Removing all factors of 2 and mu still gives

    N_{2,mu}(F)/|D| in Z_(>0),                            (3)

where N_{2,mu}(F) denotes the native-prime-free part of |Norm F|.
Here gcd(D,2mu)=1. Strict inequality between zero and one excludes
ordinary closure. It is not furnished by the identity itself.

## Exact digit and division recurrence

For K>1 write gamma=g beta^s-mu, g=2^floor(A/K), 0<s<K.
For a beta-normalized remainder F=sum F_i beta^i, F_0 is odd.
Subtract gamma q with q=1 or -1 and divide once by beta:

    F'_i=F_(i+1)-gq [i=s-1],                 0<=i<K-1,
    F'_(K-1)=(F_0+mu q)/2.                               (4)

The last numerator is even. Every further exact division follows
from

    v_2(Norm F)=min_(F_i!=0)(K v_2(F_i)+i).               (5)

The weights have distinct residues modulo K. Dividing by their
minimum leaves a unit constant term; modulo 2 its multiplication
matrix is triangular with odd diagonal. Its norm is odd, proving
(5). The same argument holds for any Eisenstein binomial rho^n=p.
At K=1 use the reduced scalar identity directly.

In (2), a digit subtraction updates Q by beta^E mu^h q, followed
by the exact additional beta valuation. A scalar mu^r division raises
h by r. Thus the accumulated identity charges every move, including
wraps. In particular the norm charge is 2^E mu^(hK), not 2^E mu^h.
Multiplying by beta-1 pays no norm factor but changes all coefficients.
For an arbitrary digit vector the same exact identity applies; the
norm decision must still reject F=0.

## Degree, height and clearing

The norm is a multiplication determinant of degree K. For the unit
3x+1 target the actual minimum seam gives

    1=-x_-1-x_0+2x_1.

It homogenizes the constant coefficients in Q using labels of this
same source. If Omega=max_i 2^nu_i and M=max_i |Q_i|, each matrix
entry before any additional unit multiplication has coefficient l1
bound 2(Omega+4M). If u=beta-1 is used, its actual-label part has
coefficient l1 bound at most 3Omega before the matrix wrap, so
2(3Omega+4M) is a valid replacement. Native divisions retain their
explicit determinant factors in (2); this coefficient charge is not
an independently proved bound on the source's labels.

If q clears the rational source, literal clearing also changes the
forcing from c to qc and Q to qQ. It scales this degree-K determinant
by q^K. Since q is prime to the native primes, (3) implies the exact
cleared floor q^K N_{2,mu}(F)/|D|>=1. Unit forcing cannot be silently
restored after this operation.

For an ordinary source choose Q=Theta-1. Then F=gamma and the norm
ratio in (3) is exactly one. The signed digit +1 reaches zero; the
digit -1 reaches 2gamma, whose beta^K division returns gamma.
This nonzero self-loop disproves strict decrease for every normalized
carry. It does not disprove a rule using extra target-source data.

An independent small-coefficient assertion is also false: with
beta^306=2, y=(1-beta^102+beta^204)/2 has each coefficient of absolute
value at most 1/2, but Norm(y)=(9/8)^102>1. Put t=beta^102;
t^3=2 and Norm_(Q(t)/Q)(1-t+t^2)=9, then use the relative degree 102.
Selected source remainders require a joint estimate, not independent
coefficient bounds.

## Verification scope

This is an author-recorded argument, with no independent grade.
[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/evidence/_index|The executable evidence reconstructs the declared finite controls and counterexamples]].
