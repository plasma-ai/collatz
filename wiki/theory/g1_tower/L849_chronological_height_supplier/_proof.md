---
name: theory/g1_tower/L849_chronological_height_supplier/_proof
desc: |
  A limsup contact profile has a positive rectangular volume surplus.
  A correlated deficit integral pays both the image count and the
  global orbit height, giving integral chronological rows for every
  DIV* word without an evaluated nonvanishing claim.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# theory/g1_tower/L849_chronological_height_supplier/_proof

This proves [[theory/g1_tower/L849_chronological_height_supplier/_index|L849]]
at author standing. All logarithms below have base two.

## 1. The ordered integer matrix and its box count

Fix a prefix of length N and integers u,r with u+r=N.
Index columns by b=1,...,u. Set

```text
Q(z)=sum_(b=1)^u 3^(O_b) W_b z^(u-b),
P(z)=trunc_(degree<u)[Q(z)F_N(z)].                 (1)
```

If a contribution to P has series index i, then i<b, so
O_(i+1)<=O_b. Thus integer W gives integer P,Q and

```text
max(||P||_infinity,||Q||_infinity)
 <=u 3^(O_u) max_b |W_b|.                        (2)
```

For h=0,...,r-1 define J_h={b:epsilon_(b+h)=1}. Discard an
empty J_h. For any other row set

```text
a_(h,b)=O_(b+h+1)-O_b,
L_h=max_(b in J_h) a_(h,b),
V_(h,b)=epsilon_(b+h) 3^[L_h-a_(h,b)].            (3)
```

Each entry is an integer and each retained row has gcd one.
Multiplying the coefficient equation at degree u+h by 3^(L_h)
shows that VW=0 is exactly QF_N-P=0 modulo z^N.

For positive integers H_b, the map V on the integer box
product_b {0,...,H_b} takes at most
product_h(1+sum_b V_(h,b)H_b) values. Therefore

```text
product_b(H_b+1)>product_h(1+sum_b V_(h,b)H_b)    (4)
```

gives a nonzero integer kernel vector with |W_b|<=H_b, by
subtracting two points with the same image. All retained equations
are counted, whether or not they are linearly independent.

## 2. The correlated deficit integral

Let u>r>0, u+r=1. Suppose V is continuous and nonnegative on
[0,1], V(1)=0, and

```text
V(t)-V(s)>=-a(t-s)  for s<=t,  a>=0.
```

Write H=max V. Then

```text
integral_0^u V(t)dt-rH >=-a r^2.                  (5)
```

For a=0 the assumptions force V=0. If a>0 and H<=ar,
nonnegativity gives (5). Otherwise choose p with V(p)=H.
The endpoint and the slope bound give p<=1-H/a<u, and
V(t)>=(H-a(t-p))_+ for t>=p. The integral of this lower
triangle over [p,u] is smallest when p is as late as allowed,
at 1-H/a. Its value there is (H^2-a^2 r^2)/(2a). Hence

```text
integral_0^u V-rH
 >=(H-ar)^2/(2a)-a r^2 >=-a r^2.
```

The same deficit appears in both terms of (5). Bounding its
integral and its maximum independently would lose this estimate.

## 3. Every upper-contact profile has a positive rectangle

Put K=3/5. Consider a continuous U on [0,1] with U(0)=0,
U>=0 and increments bounded between slopes -1 and K. Suppose
also that, for some d in [0,K],

```text
U(t)<=dt for 0<=t<=1,             U(1)=d.         (6)
```

The deficit V(t)=dt-U(t) satisfies Section 2 with a=K-d.
Define

```text
D=29/5-3d,                 p(d)=4d^2-(19/5)d+1,
r=(1+d)/D,                u=1-r,
eta=1/200,                L=r-eta,
B=L-dr,                   q(b)=min(B,L-db),
f(b)=V(b)+q(b)=min(B+db,L)-U(b),  0<=b<=u.        (7)
```

Here

```text
5/29<=r<=2/5,      3/5<=u<=24/29,      u>r,
4<=D<=29/5,
p(d)=4(d-19/40)^2+39/400 >=39/400,
L-du=p(d)/D-eta >=137/11600>0.                    (8)
```

Consequently f is strictly positive: q(b)>=L-du>0 and V>=0.
Since u>r, the capped ramp min(B+db,L) attains L, including
when d=0. Thus

```text
max_(0<=b<=u)[U(b)+f(b)]=L=r-eta.                (9)
```

For 0<=h<=r set

```text
A(h)=max_(0<=b<=u)[U(b+h)-U(b)],
C(h,b)=A(h)-U(b+h)+U(b),
E=int_0^u f(b)db-int_0^r max_(0<=b<=u)[C(h,b)+f(b)]dh.
```

The slope bound gives A(h)<=Kh. With H=max V, the identity

```text
C(h,b)+f(b)=A(h)-dh+V(b+h)+q(b) <=a h+H+B
```

and (5) imply

```text
E >= int_0^u q-rB + int_0^u V-rH-a r^2/2
  >= (u-r)L-d(u^2-r^2)/2-(3a/2)r^2
   = p(d)/(2D)-(u-r)eta
  >= 39/4640-1/200 =79/23200>0.                   (10)
```

For the integral of q, use q=B on [0,r] and q=L-db on
[r,u]; at d=0 both descriptions coincide. The equality in
(10) follows by substituting u=1-r and r=(1+d)/(4+3a)
into -d/2+(1+d)r-(2+3a/2)r^2. Equations (9) and (10)
are simultaneous strict margins for the same widths.

## 4. A DIV* word supplies an upper-contact profile

Write alpha=log 3 and kappa=alpha-1. The exact orbit identity is

```text
log X_n=alpha O_n-n+E_n,
E_n=sum_(i<n,epsilon_i=1) log(1+1/(3X_i)).        (11)
```

The assumption X_n->infinity implies E_n=o(n), since the
summands tend to zero. They are nonnegative, so the error is
uniform for prefixes of any bounded multiple of n. Also
X_n<=2(3/2)^n-1, by comparison with the all-one prescribed orbit.
It follows that

```text
d=limsup_(n->infinity) (log X_n)/n
```

belongs to [0,kappa]. The exact inequality 3^5<2^8 gives
kappa<K. Choose integers T tending to infinity on which
(log X_T)/T tends to d. The linear interpolations of O_n/T
on the mesh n/T are 1-Lipschitz. A subsequence converges
uniformly on [0,1]: one may select convergent values on all
successively finer rational grids and use that common Lipschitz
bound between grid points.

Let G be that odd-count limit. By (11), the interpolated
(log X_n)/T converge uniformly to U(t)=alpha G(t)-t.
Its increments have slopes between -1 and kappa. Eventual X_n>=1 gives U>=0,
and U(0)=0, U(1)=d. For each fixed t>0 the definition of
limsup gives U(t)<=dt; continuity includes t=0. Thus (6)
holds. No limiting parity density has been assumed: only the
selected scales attain the limsup, and the limit can be nonlinear.

## 5. Transfer to the exact integer box

Apply (7) to this U and d. Along the selected scales T put

```text
u_T=floor(uT),    r_T=floor(rT),    N_T=u_T+r_T,
H_b=floor(2^[T f(b/T)]),           1<=b<=u_T.    (12)
```

Here N_T=T+O(1)<=T, so every index used below lies within the
profile's interval. For large T all H_b are positive. Uniform
convergence, (11) and the actual active set J_h give, uniformly
over nonzero entries of (3), with t_h=(h+1)/T,

```text
log V_(h,b) <=T C(t_h,b/T)+o(T).                 (13)
```

Indeed alpha a_(h,b) is
log X_(b+h+1)-log X_b+(h+1)-(E_(b+h+1)-E_b).
Taking the maximum only over active columns is bounded above
by the maximum over all columns in A(t_h). The linear h+1
terms cancel when the differences L_h-a_(h,b) are formed.
This establishes (13) without replacing the ordered matrix
by a count-only surrogate.

The logarithm of the left side of (4) is

```text
T^2 int_0^u f(b)db+o(T^2).
```

The logarithm of the right side is at most

```text
T^2 int_0^r max_b[C(h,b)+f(b)]dh+o(T^2).
```

For the second estimate use (13), the largest summand in each
row, and a factor u_T+1. Summing their logarithms costs only
O(T log T). The omitted zero rows contribute one; including
their nonnegative upper bounds is harmless. Continuity makes
the sums Riemann sums. The positive surplus (10) proves (4)
for all sufficiently large selected T.

Take its nonzero W. The same widths and (9) give

```text
log sum_(b=1)^(u_T) |W_b|X_b
 <=log sum_b H_b X_b <=TL+o(T).
```

Since r_T=rT+O(1), the difference between r_T and this price
is at least T/200-o(T), and hence at least N_T/400 eventually.
This is the weighted inequality in the statement. Formula (1)
supplies the nonzero Q, integral P and formal contact of order N_T.
The rounding in (12) gives the stated range for u_T.

Finally f<=L<=2/5 because U>=0. In (2), O_(u_T)<=u_T and
alpha<8/5, while u_T/T<=24/29. The logarithm of its right
side is therefore at most

```text
[(8/5)(24/29)+2/5]T+o(T) < 2N_T
```

for all sufficiently large selected T. This proves the coefficient
bound and completes L849.

## 6. What the literal seed application still needs

For completeness, suppose the word's literal 2-adic seed is
nu=a/c in lowest terms with c>0 odd. Put
S_b=sum_(i<b)epsilon_i 2^i/3^(O_(i+1)) and let y_b be the
prescribed affine orbit starting at nu. The finite identities are

```text
y_b=(3^(O_b)/2^b)(nu+S_b),
nu=-F_N(2)+(2^N/3^(O_N))y_N,
I=cP(2)+aQ(2)=c 2^u sum_b W_b y_b.              (14)
```

Every y_b is a 2-adic integer with reduced denominator dividing c.
Moreover |y_b|<=max(|nu|,1)X_b, since S_b>=0. Formal contact
and (14) give v_2(I)>=N and

```text
|I|<=max(|a|,c)2^u sum_b |W_b|X_b
    <=max(|a|,c)2^(N-N/400).                     (15)
```

For large supplied N these bounds force I=0. To obtain an
exclusion one must additionally select a row with I!=0. For a
positive integer seed, P(2)Q(2)>0 is one sufficient certificate;
two independently evaluated pairs are another sufficient interface.
Neither is supplied by this proof. A common factor z-2 in P,Q
and a nonzero evaluated pair satisfying P(2)+nu Q(2)=0 are
distinct possible failures. No primitive cancellation or free
division at the evaluation point has been used.
