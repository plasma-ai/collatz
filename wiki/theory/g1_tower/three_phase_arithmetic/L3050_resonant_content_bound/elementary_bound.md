---
name: theory/g1_tower/three_phase_arithmetic/L3050_resonant_content_bound/elementary_bound
desc: Integral polynomial differences yield the elementary resonant content divisor.
tags: []
sources: []
created: 2026-10-26T06:44:00Z
updated: 2026-10-26T06:44:00Z
---

# theory/g1_tower/three_phase_arithmetic/L3050_resonant_content_bound/elementary_bound

***

Let a be an odd positive integer, q=a/2, d>=1, eta in {1,-1}, and

    phi(j)=3b(b+1)/2+r(b+1), j=3b+r, 0<=r<3,
    p_j=phi(j)+dj,
    w_j(q,X)=q^p_j X-eta sum_(l=0)^j 2^l q^(p_j-p_l),
    W_n=det(w_(i+j))_(0<=i,j<n).

All w_j lie in Z[1/2][X] after specialization. Let p>=5 be a prime not
dividing a, m=ord_p(a/2), H=3m, and epsilon=(-1)^(m+1). Suppose

    2^H = epsilon (mod p).

Write

    s=min(v_p(a^m-2^m),v_p(2^H-epsilon)) >=1,
    O(n,H)=#{0<=i<n : floor(i/H) is odd},
    R(n,H)=2 sum_(i=0)^(n-1) floor(i/(2H)) + max(0,2 O(n,H)-n).

Then every coefficient of W_n(a/2,X) has p-adic valuation at least
s R(n,H). Equivalently, after clearing powers of 2,
p^(s R(n,H)) divides its integer coefficient gcd. The substitution
X=-a^d M leaves this p-part unchanged. This holds for every n, d and both
signs; a nonzero determinant is needed only to speak of a finite gcd valuation.
For fixed H,

    R(n,H)=n^2/(2H)-n+O(H).

This is a quadratic lower divisor at each fixed resonant prime. No upper
bound on the true p-content follows.

## Proof of the difference estimate

Take the Teichmuller lifts omega of a/2 and tau of 2 in Z_p. Their reductions
have order prime to p. We have omega^m=1 and tau^H=epsilon, the latter because
the two Teichmuller units agree modulo p. Since p does not divide H or m,

    q=omega (1+p^s u), 2=tau (1+p^s v), u,v in Z_p.

For all j>=0,

    p_(j+H)-p_j = m j + 3m(m+1)/2 + 3dm,
    omega^p_(j+H)=epsilon omega^p_j.

Fix a residue r modulo H and write j=r+Ht. Expand the finite binomial
expressions for q^p_j and 2^l q^(p_j-p_l). After dividing by epsilon^t,
the coefficient of p^(s h) is a polynomial f_(r,h)(t,X) of degree at most
2h+1 in t, affine in X, whose values at nonnegative integer t are in Z_p[X].
To check the degree bound, the homogeneous coefficient binom(p_j,h) has
degree at most 2h. In a summand of total order h, write l=r'+Hu. The factor

    binom(l,b) binom(p_j-p_l,c), b+c=h,

has total degree at most b+2c<=2h in (t,u). Its root-of-unity factor is
constant in u after the division by epsilon^t, since tau^H=epsilon and
omega^p_(r'+Hu)=epsilon^u omega^p_r'. Summing u over 0..t or 0..t-1
increases total degree by at most one. Empty ranges give the same polynomial
at t=0. Denominators in these polynomial descriptions cause no p-adic loss:
the values are the original finite sums of integral binomial coefficients
and p-adic units. No power-basis integrality is being assumed.

Let B be the backward shift and Delta=1-epsilon B^H. On the residue r,
Delta acts, up to the unit epsilon^t, as the ordinary backward difference
in t. Thus Delta^(2k) kills every coefficient of order h<k. On indices
j>=2kH all arguments stay nonnegative, so

    Delta^r w_j lies in p^(s floor(r/2)) Z_p[X], j>=rH.       (D)

The binomial expansion may equally be truncated modulo p^N for any fixed N;
the finite-difference operation preserves the integral remainder. This
justifies the divisibility without a formal interchange of infinite sums.

## Determinant row and column operations

On row i apply Delta^floor(i/H). This is a unit lower triangular row
operation: every shift uses a preceding row and its degree in B is at most i.
Apply the analogous operation to column j. The new (i,j) entry is

    Delta^(floor(i/H)+floor(j/H)) w_(i+j).

Its p-order is at least s floor((floor(i/H)+floor(j/H))/2), by (D). Write
floor(i/H)=2u_i+e_i, e_i in {0,1}. In a permutation term the total bound is

    s (2 sum_i u_i + #{i:e_i=e_(pi(i))=1}).

At least max(0,2O-n) odd row types must be paired with odd column types;
that minimum can be attained by a permutation. The coefficientwise
ultrametric inequality gives s R(n,H) for the determinant. The row and
column transformations have determinant one, so they leave W_n unchanged.

For n=2Ht+r, 0<=r<2H, the displayed expression also gives
R(n,H)=n^2/(2H)-n+O(H) directly. This completes the author proof.
