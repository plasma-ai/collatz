---
name: theory/g0_cycles/L2648_complete_maximum_cone/_proof
desc: "Proof of the exact maximum cone, positive eigenvector and full discrete integrality criterion."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2648_complete_maximum_cone/_proof

***

Let Y denote its multiplication matrix in the stated basis. It has entries
Y_(i,i+1)=1 for i<K-1 and Y_(K-1,0)=2^A. Therefore

```text
H=(Y-a)^(-1)=(sum_(j=0)^(K-1) a^(K-1-j)*Y^j)/D.
```

Each entry of the numerator is positive: its K powers cover every matrix
position once, with positive weights. Since b/D>0, B is strictly positive.
This inverse exists for D nonzero, even in a reducible algebra.

The cofactor identity for the unique rational periodic values is

```text
b*rho_e(Y)=(Y-a)*G_e(Y)+(2^A-Y^K)*x_0,
G_e(Y)=sum_i x_i*2^S_i*Y^(K-1-i).
```

It follows either by collecting every coefficient in the source rows or by
solving the periodic affine recurrence. In the quotient algebra G_e=bHf,
so B*1=x. Replacing f by a positive g gives y_i=b(Hg)_i/g_i.
For g=diag(f)u this is (Bu)_i/u_i. Positivity of u makes max(y)<M
exactly the stated componentwise strict inequality.

Put lambda=2^(A/K). The vector v_i=lambda^i satisfies Yv=lambda*v.
Consequently u=v/f is a positive right eigenvector of B with eigenvalue
beta=b/(lambda-a)>0. The explicit positive left eigenvector is
l_i=f_i/lambda^i. Multiplying B*1=x by l gives

```text
sum_i l_i*x_i=beta*sum_i l_i.
```

For nonconstant x this positive weighted mean lies strictly between its
minimum and maximum, and Bu=beta*u<M*u. This is continuous feasibility,
with real prefixes h_i=iA/K. It uses no integer-source premise.

For integer prefixes satisfying the stated inequalities, set
v_i=h_(i+1)-h_i and v_(K-1)=A-h_(K-1). All letters are positive and
sum to A. Its first rational state is b*rho_v(a)/D, integral iff
E divides rho_v(a). The rotation identity

```text
2^v_0*rho_(rotation v)(a)=a*rho_v(a)+D
```

propagates the full divisibility to all phases because D is odd. Each
carry and b are odd, so every integer value is odd. The affine identities
then give exact valuations and every literal row. The sign b/D>0 gives
positivity. No prime power or prime dividing the period is dropped.

At coprime counts every positive word is primitive, so strict maximum
reduction is the complete within-cell original-rank test. At other counts
an imprimitive image can lower primitive period even with a larger maximum;
that additional possibility is outside the strict cone and remains allowed.

The same proof applies to 3x-1 positive cycles and 5x+1 positive cycles.
The negative 3x+1 controls are obtained from 3x-1 by sign reversal.
Thus continuous feasibility alone cannot imply integer descent. The
[[research/g0_cycles/trace_integrality/selection_geometry/finite_tests|finite rounding controls]] isolate the missing discrete condition.
