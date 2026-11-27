---
name: theory/g0_cycles/L2598_bounded_balanced_cut_coefficients/_proof
desc: A four-vertex Bezout cut and exponent-class rounding in the balanced row kernel give a coefficient bound independent of length and denominator.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:30:00Z
---

# theory/g0_cycles/L2598_bounded_balanced_cut_coefficients/_proof

***

Rotate an exponent-one row to index zero and choose j with e_j=2.
Positive closure gives D=2^E-3^K>0 by composition. Use
[[theory/g0_cycles/L2596_balanced_cut_value_module/_index|L2596's
primitive reduction]] y_i=n_i/D=z_i/q, with g=D/q and each z_i
odd and prime to q. Put U(X)=X_1-X_0 and P=n_1-n_0.
The exponent-one row gives

    P=(n_0+D)/2,
    P/g=z_1-z_0=(z_0+q)/2>0.

This integer is even because both z_1 and z_0 are odd, and it is
prime to q. Therefore gcd(P,2*D)=2*g. With

    R_k(X)=2^e_k*X_(k+1)-3*X_k,
    J=R_0+R_j,

the coefficients of J sum to (-1)+1=0 and J(y)=2. Bezout gives
a,b with a*P+2*b*D=2*g. The balanced integer form
c_0=a*U+b*J has value 2/q and support in {0,1,j,j+1}.
The coefficients in this particular representation can be large.

For the bounded representation, put

    w_k=3*delta_k-2^e_k*delta_(k+1),       w_k.y=-1,
    A_k=2-2^(e_k-1),       B_k=2^(e_k-1)-1,
    u_k=w_k-A_k*w_0-B_k*w_j       (k outside {0,j}).

Here delta_k is the kth coordinate vector, with cyclic subscripts.
Since A_k+B_k=1 and A_k-B_k=3-2^e_k, each u_k has both zero
coefficient sum and zero value at y. The rows w_k are independent:
the homogeneous cyclic recurrence has a nonzero solution only if
2^E=3^K, which is impossible. Each u_k has coefficient one on its
own w_k and otherwise only uses the two base rows, so the K-2
vectors u_k are independent. Since y is nonconstant, they form a
real basis of the intersection of the kernels of y and the all-ones
row.

The real vector

    v=(2*g/P)*(delta_1-delta_0)

has the same balance and value as c_0 and has every coordinate at
most one in absolute value, since P/g is a positive even integer.
Write c_0-v=sum beta_k*u_k. For each exponent class, round the
beta_k to floors or ceilings r_k so that

    abs(beta_k-r_k)<=1,
    abs(sum_(k:e_k=e)(beta_k-r_k))<=1/2.

To do this, start with floors and round up enough nonintegral entries
that the sum is nearest the sum of the beta_k. The required count is
between zero and the number of nonintegral entries. This also covers
empty classes. Define c=c_0-sum r_k*u_k. It is integral, balanced,
and still has value 2/q.

Write epsilon_k=beta_k-r_k. Then

    c=v+sum epsilon_k*w_k
        -(sum A_k*epsilon_k)*w_0
        -(sum B_k*epsilon_k)*w_j.

Let h=max e_i and H=2^h. Each coordinate of the local-row sum
meets only its own row and its predecessor, giving absolute bound
3+H. The class-sum error bounds give

    abs(sum A_k*epsilon_k)
      <=(1/2)*sum_(e=1)^h abs(2-2^(e-1))
      =(H-2*h+1)/2 <= H/2,
    abs(sum B_k*epsilon_k)
      <=(1/2)*sum_(e=1)^h (2^(e-1)-1)
      =(H-1-h)/2 <= H/2.

The largest coordinates of w_0 and w_j have absolute values three
and four. Therefore

    max_i abs(c_i) <= 1+(3+H)+3*H/2+4*H/2
                   =4+9*H/2 <=6*H,

since h>=2. This proves the bound without changing the cut value.

For an exact implementation, S_k=sum_(r<k)e_r gives

    beta_k=b*2^S_k*3^(K-k-1)/P       (k outside {0,j}).

Indeed, the row coordinates of U at k>=1 are
-2^(S_k-1)*3^(K-k-1)/D. Since
c_0-v=b*J-(2*b*D/P)*U, the formula follows. Integer divisions with
common denominator P suffice; no approximation to y is needed.

All row identities use the same value at each vertex in both incident
equations. Nevertheless they hold on rational unit sources too. At
q=1 the output is exactly two, with core one. Every reduction above
adds a zero-valued form, so none can change this boundary equality.
At forcing d rather than one, J has value 2*d; the integer clearing
of a denominator-q source scales 2/q to two. The negative-unit and
multiplier-five controls do not satisfy the theorem's literal rows,
and their integer cuts retain the integer core floor. The trivial
cycle and words without exponent two are outside the hypotheses.
