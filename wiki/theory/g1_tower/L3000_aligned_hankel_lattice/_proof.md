---
name: theory/g1_tower/L3000_aligned_hankel_lattice/_proof
desc: |
  Exact alignment preserves family nonvanishing; real translation and a
  Monge coefficient bound give a positive mean-volume saving.
tags: []
sources: []
created: 2026-10-26T07:30:00Z
updated: 2026-10-26T07:30:00Z
---

# theory/g1_tower/L3000_aligned_hankel_lattice/_proof

***

## Conventions and the one-bank implication

Put q=3/2, z=4/3, and

```
phi(j)=j^2/6+j/2+c_j,
c_j=0 if 3 divides j, and 1/3 otherwise,
F(z)=sum_(l>=0) z^l q^(-phi(l)),
rho=-F(z)/3 in Q_2.
```

Use the polynomials v_j, D_(n,a), and primitive integer P_(n,a) of
[[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|L1464's exact packet construction]].
For this tape the original odd seed is x=2M-1. Its reset recurrence is
`2^(d_(j+1)+1) M_(j+1)=3^d_j M_j+1`. If one positive integer M realizes
every reset, L1464 gives M=rho in Q_2. This never identifies rho with
the real value rho_R=-F_R(z)/3.

Each S_a has valuation V* at rho, so every integer combination evaluates
in 2^V* Z_2. If a rationally spanning family Q_i all vanished there,
every S_a would vanish, contrary to L1464. Thus some Q_i(M) is a nonzero
ordinary integer under the one-bank hypothesis, and

    2^V* <= |Q_i(M)| <= ||Q_i||_1 M^degree(Q_i) < 2^H M^n.

This proves the ensemble implication. It applies at the actual lattice
rank; no full-rank hypothesis is needed here.

## Uniform coefficient estimates

Take J={0,...,n}. Translate the polynomial coordinate by M=Y+rho_R.
The coefficient translation matrix is triangular with determinant one.
At the real place,

```
v_j=-3q^phi(j)Y+R_j,
R_j=q^phi(j) sum_(l>j) z^l q^(-phi(l)),
0<R_j<=9z^(j+1) for j>=0.
```

The first term is at most z^(j+1), and subsequent term ratios are at
most z/q=8/9, proving the tail bound. This use of the real series is
only a coefficient estimate.

In the coefficient of Y^k of D_(n,a), choose the k homogeneous entries
of a permutation product. Their q-exponents are maximized by the largest
k row and column indices, paired in the same order. This follows from
monotonicity and discrete convexity of phi. The remaining tail factors,
the 3^k factors, and the at most n! times 2^n terms contribute O(n^2)
to the logarithm, uniformly for 0<=a,k<=n. Consequently, writing
L=log2(3),

    log2 |[Y^k]D_(n,a)|
       <= (L-1) sum_(i=n-k)^(n-1) phi(2i+a) + O(n^2).

A zero coefficient satisfies this inequality with logarithm minus infinity.
With sigma=a/n and r=k/n the leading sum is n^3 f(sigma,r), where

    f(sigma,r)=((2+sigma)^3-(2+sigma-2r)^3)/36.

## Lower content, without a surplus upper bound

Let E_a=sum_(i<n)phi(2i+a) and t=n(n-1+a). The polynomial
`A_(n,a)=2^E_a 3^t D_(n,a)` has integer coefficients. Convex rearrangement
clears the powers of two; the sum of entry indices in every determinant
term is t, which clears the powers of three.

Write w_j=q^j v_j. The sparse operators proved in
[[theory/g1_tower/L1465_three_phase_hankel_content/_index|L1465's q-power divisor argument]]
give, on row i, q-order at least

    l_i(i+j+a)-5l_i^2+4l_i-3,
    l_i=min(floor(i/7),floor((n+a)/10)).

Their degrees are at most i, so these are determinant-preserving lower
triangular row operations. Reverse rearrangement bounds
`sum_i l_i(i+pi(i)+a)` below by `(n-1+a)sum_i l_i`. Summing gives a
q-power divisor with exponent

    beta(sigma)n^3+O(n^2),
    beta(sigma)=u^2/20-7u^3/600 for 1<=u<=10/7,
                u/14-5/147 for 10/7<=u<=2,
    u=1+sigma.

These are the integrals of `u min(t/7,u/10)-5min(t/7,u/10)^2` on
0<=t<=1. Specialization q=3/2 supplies at least this 3-power in the odd
coefficient content of A_(n,a); denominators in the operator proof are
powers of two. No cyclotomic factor or arithmetic-surplus upper estimate
is needed.

Let c_a be the full integer content of A_(n,a), with
`c_a=2^e_a c_(a,odd)`. If R_(n,a)=v2(D_(n,a)(rho)), then

    V_a=R_(n,a)+E_a-e_a.

In the aligned polynomial S_a, the factors involving e_a cancel:

    S_a=2^(V*-R_(n,a)) 3^t D_(n,a)/c_(a,odd).

The extra factor 3^t is only quadratic in the logarithm. L1464 gives,
uniformly on this shift interval,

    R_(n,a)=(17/294+sigma/14)n^3+O(n^2).

Combining these facts yields the coefficient bound

    log2 |[Y^k]S_a|
      <= V*+n^3[-17/294-sigma/14-L beta(sigma)
               +(L-1)f(sigma,r)]+O(n^2).

## The coefficient determinant

The mixed derivative of f is `(2+sigma-2r)/3>=0` on [0,1]^2. Swapping
an inverted pair in a permutation therefore does not decrease its sum
of f-values. The largest determinant-permutation bound pairs the shifts
and coefficient indices in the same order. The three required integrals are

```
integral_0^1 (17/294+t/14)dt =55/588,
integral_0^1 beta(t)dt =60281/823200,
integral_0^1 f(t,t)dt =25/72.
```

Uniform Riemann-sum errors contribute O(n^3), as do the summed row
errors; the logarithm of (n+1)! is smaller. Translation did not change
the coefficient determinant, so

    log2 |det B_n| <= (n+1)V*-delta n^4+O(n^3),
    delta=55/588+25/72-(25/72-60281/823200)L.

The coefficient of L being subtracted is positive. The exact inequality
3^5<2^8 gives L<8/5, hence delta>2437/1029000>0. Singular B_n satisfy
the asserted nonlogarithmic determinant bound as well.

If B_n has full rank, Minkowski's convex-body theorem for the coefficient
cube supplies a nonzero Q in the lattice with

    log2 ||Q||_1 <= V*-delta n^3+O(n^2).

It supplies one vector. Neither its nonvanishing at rho nor a bound on
the largest successive minimum follows. For example, at rho=1 the lattice
generated by `X-1,...,X^(n-1)(X-1),2^V` has determinant 2^V, but every
nonzero value at 1 needs coefficient norm at least 2^V. This precisely
prevents the volume consequence from completing the ensemble argument.

## Controls and standing

For odd multiplier A=3 or 5 and offset eta=1 or -1 use
`y=(A-2)x+eta=2^d M`, so at d_0=1, `x=(2M-eta)/(A-2)`. For A=5
keep `2M=eta mod3` and the odd-bank requirement. Replacing q,z by
A/2,4/A preserves the dyadic packet valuations; eta changes polynomial
column signs. The real estimate replaces L by log2(A), and its delta is
negative for A=5. Thus a control exclusion does not follow from the shared
dyadic algebra. Bounded-depth control cycles are outside this tape.
L1451's determinant zero at original seed x=7 has d_0=3 and is untouched.

This is an author-recorded proof. Full rank at all orders, a small
spanning family, and the all-H1 selection needed for L527 remain open.
