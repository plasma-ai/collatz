---
name: theory/spine_potential/L8933_exact_size_renewal_kernel/_proof
desc: "Proof of L8933: Exact renewal partition, guarded odd-jump kernel, even conjugation, and positive carry bound."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8933_exact_size_renewal_kernel/_proof

***

Put T(x)=x/2 on even positive integers and T(x)=(3x+1)/2 on odd
positive integers. Write o_t(x) for the number of odd inputs in the first t
steps and lambda_t(x)=3^o_t(x)/2^t. Throughout this argument,

```text
s=1/4, alpha=5/4, b=alpha+s=3/2,
a(x)=2^v_3(x+1), v(x)=a(x)/(x+1)^alpha,
tau(x)=max(1,floor(log_2 x)), R(x)=T^tau(x)(x),
Lambda(x)=lambda_tau(x)(x)^s.
```

Let x_n=R^n(m), T_0=0, T_(n+1)=T_n+tau(x_n), and
L_n(m)=lambda_(T_n)(m)^s. All coefficients continue through cycles.
Partitioning the integer times 0,...,J proves, at each finite horizon,

```text
sum_(t=0)^J lambda_t(m)^s
 = sum_(n:T_n<=J) L_n(m)
     sum_(0<=j<min(tau(x_n),J-T_n+1)) lambda_j(x_n)^s.       (1)
```

The truncated final segment is essential. Monotone convergence gives the
infinite identity as an equality of extended nonnegative sums. Define
(Ph)(y)=sum_(x:R(x)=y) Lambda(x)h(x). Finite induction gives
P^n h(y)=sum_(m:R^n(m)=y)h(m)L_n(m); no finiteness assumption is needed.

For x in [2^k,2^(k+1)), k>=1, let o=o_k(x). The affine remainder B in
R(x)=3^o x/2^k+B satisfies 0<=B<=(3/2)^o-1. Each odd addition contributes
1/2 times the subsequent multipliers; deleting the subsequent even
halvings bounds the sum by (3/2)^o-1. Thus

```text
3^o <= R(x) <= 2*3^o+(3/2)^o-1-3^o/2^k < 3^(o+1).       (2)
```

Consequently o=floor(log_3 R(x)). The intervals
[2*3^o+(3/2)^o-1,3^(o+1)) contain no such image. No image of x>=2 is
divisible by three: after an odd step its image is a nonmultiple of
three and subsequent halvings preserve that fact; an all-even path ends
at 1. Equation (2) describes size, not uniform target residues. For
example R([4,8))={1,4,5,17}.

For z>=2 and j>=0, the first j steps from 2^j z are even and
tau(2^j z)=j+tau(z). Therefore

```text
R(2^j z)=R(z), Lambda(2^j z)=2^(-sj)Lambda(z).             (3)
```

For y>=3 every preimage has a unique decomposition 2^j z, z>=3 odd.
Pure powers of two end at 1; their primitive seed is 2. Source 1 is a
separate preimage of 2 and is not a valid seed for (3).

Here is a complete description of the odd seeds. Put o=floor(log_3 y).
Choose e_1,...,e_o positive integers and successively set

```text
u_0=y, u_i=(2^e_i u_(i-1)-1)/3,
E_i=e_1+...+e_i, k=E_o, z=u_o.
```

Retain precisely the choices for which every division is integral and
positive, each u_i with i<o is nonzero modulo three, z>=3 is odd, and
floor(log_2 z)=k. These conditions are necessary and sufficient: in
reverse order each operation is one odd shortcut followed by e_i-1
even shortcuts. Intermediate u_i are odd, so the internal jump lengths
are exact; the last jump may end inside an even run. The bit-length
condition makes the resulting word exactly one R-step. Grouping a
forward word at its odd inputs proves uniqueness. Repeated substitution
also gives

```text
z/2^k = [y-sum_(i=1)^o 3^(i-1)2^(-E_i)]/3^o in [1,2).   (4)
```

Let E={3,4,...} and D be the restriction of P to E. The exact kernel is

```text
(Dh)(y)=sum_admissible_e 3^(so)2^(-sk)
                   sum_(j>=0) 2^(-sj)h(2^j z).           (5)
```

There are o odd stages but unbounded waiting exponents. In particular,
this is not a finite enumeration. If h(x)=(x+1)^(-alpha)g(x), the even
tower term relative to (z+1)^(-alpha) is exactly

```text
2^(-bj) [2^j(z+1)/(2^j z+1)]^alpha g(2^j z).             (6)
```

The bracket is greater than one for j>0 and cannot be dropped in an
upper bound. In binary inverse form the odd guard is w=2 modulo three,
with predecessor (2w-1)/3; the even predecessor is 2w.

Finally, lambda_k(x)x>=3^o and
B/[lambda_k(x)x]<=2^(-o)-3^(-o)<=1/6. The last expression is zero
at o=0, is 1/6 at o=1, and decreases thereafter: its successive
difference is 2^(-o-1)-2*3^(-o-1)>=0 for o>=1. Rearranging proves
lambda_k(x)>=(6/7)R(x)/x. Source 1 is excluded explicitly.

The argument uses actual positive integer predecessors and their guards,
not a 2-adic realization or a mean over residue classes.
