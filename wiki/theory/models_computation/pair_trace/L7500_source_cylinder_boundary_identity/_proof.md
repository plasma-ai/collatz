---
name: theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity/_proof
desc: "A finite alternating antiderivative exposes every selected-cylinder boundary and separates the homogeneous and additive defects."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity/_proof

***

## Definitions

Let T(x)=x/2 for even positive integers x and T(x)=(3x+1)/2 for odd x.
For N=2^k>=2, use the original interval I_N=(N,2N] of N integers. Put
x_u(m)=T^u(m), o_u(m)=#{i<u:x_i(m) odd}, P_u=3^{o_u}, and write

```text
2^u x_u(m)=P_u(m)m+B_u(m),        B_u(m)>=0.
tau_m=min{u>=1:x_u(m)<m},
sigma_m=min{u>=1:P_u(m)<2^u},
```

with infinity allowed. Nonnegative carry implies sigma_m<=tau_m.
Let p_l(y,m) be the probability that l fair choices of the rational
branches y/2 and (3y+1)/2, including their starting height, never fall
below m. Thus p_l=0 below m, p_0=1 at or above m, and p satisfies the
fair two-branch recurrence. It is nondecreasing in y.

Fix H>t>=0 and J=floor((H-t)/4). For tau_m>t let q_m=t+j_m, where
j_m is the first 1<=j<=J with x_(t+j)(m)<=x_t(m), or J if there is none;
j_m=0 when J=0. Set

```text
R_H={m in I_N:tau_m>t and tau_m>q_m},
mu_A=sum_(m in R_H) p_(H-q_m)(x_(q_m)(m),m),
S_N(H)=#{m in I_N:tau_m>H},
D_(u,H)(m)=p_(H-u-1)((3x_u(m)+1)/2,m)-p_(H-u-1)(x_u(m)/2,m),
epsilon_u(m)=1_(x_u(m) odd)-1/2,
F_u(m)=1_(tau_m>u)D_(u,H)(m).
```

Define the homogeneous reference by counting fair suffix words:

```text
P0_l(o,u)=2^(-l) #{(b_1,...,b_l) in {0,1}^l:
                   3^(o+b_1+...+b_i)>=2^(u+i) for every 0<=i<=l}.
```

It is zero when 3^o<2^u. Put

```text
D0_(u,H)(m)=P0_(H-u-1)(o_u(m)+1,u+1)-P0_(H-u-1)(o_u(m),u+1),
F0_u(m)=1_(sigma_m>u)D0_(u,H)(m),
mu0=sum_(m in R_H) 1_(sigma_m>q_m)P0_(H-q_m)(o_(q_m)(m),q_m),
C_N(H)=#{m in I_N:sigma_m>H}.
```

All sums are counts. Original physical weights are obtained by dividing
by N, never by the number of retained starts.

## Cylinder antiderivative

Fix u and a residue r modulo M=2^u. The positive starts n_j=r+jM share
their first u parity letters. Based at a positive member n_a, induction
through those letters gives, for 0<=i<=u,

```text
x_i(n_j)=x_i(n_a)+(j-a)*3^(o_i(n_a))*2^(u-i),
x_i(n_j)-n_j=x_i(n_a)-n_a+(j-a)*2^(u-i)*(3^(o_i(n_a))-2^i).
```

The added height is even before time u and an odd multiple of j-a at time
u. Consequently epsilon_u(n_j)=epsilon_u(n_a)(-1)^(j-a).

Let a<=j<=b index the members of I_N in this cylinder. Put
alpha_j=1_(q_(n_j)<=u), with alpha_j=0 for a start killed by t,
s_j=1_(tau_(n_j)>u), and D_j=D_(u,H)(n_j). Set E_(a-1)=0 and

```text
E_j=sum_(h=a)^j (-1)^(h-a) = 1 if j-a is even, and 0 otherwise.
```

For f_j=alpha_j*s_j*D_j, finite summation by parts gives

```text
sum_(j=a)^b (-1)^(j-a)f_j
 = E_b*f_b + sum_(j=a)^(b-1) E_j*(f_j-f_(j+1)).
```

Expand each difference in the following order:

```text
f_j-f_(j+1)
 = alpha_j*s_j*(D_j-D_(j+1))
   +alpha_j*(s_j-s_(j+1))*D_(j+1)
   +(alpha_j-alpha_(j+1))*s_(j+1)*D_(j+1).
```

Multiplying by epsilon_u(n_a) proves the stated identity, with its interval
endpoint, variation, killing boundary and cut boundary. No independence
assumption enters it.

For u<t+J the selected mask is determined by the existence of a return
x_(t+s)(n_j)<=x_t(n_j) for 1<=s<=u-t. Each comparison is an affine
inequality in j involving the same incoming prefix. For u>=t+J every
cut of a start surviving t has been reached. Killing by t is retained in
both cases.

If u>=k, every source class modulo 2^u has at most one member of I_N.
In particular all selected times when t=h_N=k+2 have this property.
The displayed identity then consists of its endpoint term. An outside
partner can still be introduced by subtraction, but it is not a second
original start with physical weight 1/N.

Time selection also has a boundary. Write
Y_u(m)=1_(tau_m>u)p_(H-u)(x_u(m),m) and
G_u=sum_(m:tau_m>t,q_m<=u)Y_u(m). The recurrence gives

```text
G_(u+1)-G_u
 = sum_(m:tau_m>t,q_m<=u) epsilon_u(m)F_u(m)
   +sum_(m:tau_m>t,q_m=u+1)Y_(u+1)(m).
```

The last term is the incoming cut mass; it is not absorbed by the spatial
antiderivative.

## Exact far-partner limit

For any binary word of length v, the formal rational endpoint from n is
(3^a*n+B)/2^v, where a is its odd count and 0<=B<=3^v-2^v. The upper
bound follows by induction, maximized by the all-odd word. Its threshold
margin is

```text
2^v(y_v(n)-n)=(3^a-2^v)n+B.
```

For v>0 the integer 3^a-2^v is nonzero. If n>3^H, its sign therefore
determines the sign of every such margin at every v<=H. This includes
both the actual incoming prefix and all rational reference suffixes.
In the cylinder n=m+j2^u the first u letters and o_u are fixed, so

```text
F_u(m+j2^u)=F0_u(m) whenever m+j2^u>3^H.
```

This is stabilization at each finite H; it is not an interchange of limits
in j and H. With offset -1 the same proof uses the negative of the carry.
For multiplier five a bound n>5^H suffices. The existence of stabilization
does not distinguish those control maps.

## Selected conductor split

[[theory/models_computation/pair_trace/L7001_adaptive_signed_supplier_equivalence/_index|L7001's killed pathwise recurrence]]
gives S_N(H)-mu_A=sum_(m in R_H)sum_(u=q_m)^(H-1)epsilon_u(m)F_u(m).
The homogeneous recurrence gives the separate exact identity

```text
sum_(u=q_m)^(H-1) epsilon_u(m)F0_u(m)
 = 1_(sigma_m>H)-1_(sigma_m>q_m)P0_(H-q_m)(o_(q_m),q_m).
```

Every sigma-survivor through H is a tau-survivor through H, hence belongs
to R_H. Summing the last identity yields C_N(H)-mu0. Subtracting it from
the actual identity proves

```text
S_N(H)-mu_A
 = (C_N(H)-mu0) + ((S_N(H)-C_N(H))-(mu_A-mu0)).
```

The first term is the far-partner contribution; the second is the
aggregate additive-conductor correction. Nonnegative carries imply
S_N(H)>=C_N(H). Coupling each homogeneous surviving suffix with the
same affine suffix gives mu_A>=mu0>=0. In the second term, S_N(H)-C_N(H)
counts sigma_m<=H<tau_m; it does not assert tau_m=infinity at finite H.

For offset -1 the same telescoping holds if C_N(H) is defined over R_H,
and the comparisons reverse. All times through H-1 must be retained in
the homogeneous telescope, including times after actual killing. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/finite_windows|finite windows and controls]]
show why neither an omitted boundary nor automatic cancellation is valid.
