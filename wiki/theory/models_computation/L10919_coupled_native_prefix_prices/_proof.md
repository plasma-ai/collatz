---
name: theory/models_computation/L10919_coupled_native_prefix_prices/_proof
title: "Coupled native prefix prices — proof"
desc: "Exact source-series identities and two-sided endpoint prices give a conditional consumer, not the missing uniform upper estimate."
tags: []
sources: []
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:15:00Z
---

# Coupled native prefix prices — proof

***

Put p=243,q=128,R=115,lambda=p/q,ell=log2(lambda),LP=log2(p).
Let t_0=s,...,t_B be one positive integral history
q t_(j+1)=p t_j-d_j, d_j in {8,9}, whose original s has no positive
native predecessor. The signed source identity is

```text
p^B(Rs-d_0)-q^B(Rt_B-d_(B-1))
  =sum_(switch i<B)(d_i-d_(i-1))q^i p^(B-i).
```

For a switched prefix let f,l be its first and last run lengths. Define

```text
U=(Rs-d_0)/q^f, V=(Rt_B-d_(B-1))/p^l,
A=p^(B-l)U, D=q^(B-f)V, M=max(A,D), P=U_*V_*.
```

The star removes the entire powers of2 and3. The boundary-content
argument in [[theory/models_computation/L10906_boundary_run_content/_index|L10906 supplies the exact q^f p^l content]]:
U is odd and V is prime to3. Also alpha=v3(U)<=4. Indeed, if p divided U,
it would divide a=Rs-d_0; the identity R(qs+d_0)=qa+pd_0 would give
the positive native predecessor(qs+d_0)/p<s, contrary to completeness.
Put beta=v2(V), which is not uniformly bounded at an unfinished last run.
Thus P=UV/(3^alpha 2^beta), retaining both complete nonunit endpoints.

For k=bitlen(B), group switches by floor(i/k). A nonempty bin whose
first and last switches are alpha_j,beta_j has

```text
C_j=sum_bin -(d_i-d_(i-1))q^(i-alpha_j)p^(beta_j-i),
X_j=q^(alpha_j-f)p^(B-l-beta_j).
```

Then D=A+sum_j C_jX_j. The logarithmic compression in
[[theory/models_computation/L10907_logarithmic_switch_compression/_index|L10907 supplies H<=p^(k-1) and n<=ceil(B/k)+1]],
where H=max(1,max_j abs(C_j)) and n=1+number of bins. Its variable
vector is primitive. Any extra content in the weighted grouped tuple is
retained without dividing it out. No zero subsum or endpoint is removed.

## The common prefix series

At every switched prefix of the same original, U and f are unchanged.
Divide the signed identity by q^f p^l and then by p^(B-l) to obtain

```text
T_B=U+sum_(switch i<B) -(d_i-d_(i-1))q^(i-f)p^(-i)
   =D/p^(B-l),
v2(T_B)=7(B-f)+beta.
```

Every binning is exactly a finite regrouping of these same terms. If an
infinite positive ordinary history existed, T_B would tend to zero in
Z_2. On the other hand,

```text
lambda^(-B)t_B=s-sum_(j<B)d_j q^j/p^(j+1)
```

gives a real limit for T_B in[(Rs-9)/q^f,(Rs-8)/q^f], strictly positive.
Different limits in these two completions are consistent. This identity
does not preclude a new inequality using correlated prefixes.

## The full price bounds

The endpoint recursion gives

```text
t_B<lambda^B s,
Rt_B-9>=lambda^B(Rs-9),
p^(B-l)U<=M<=p^(B-l)Rs,
U< Rs, V<lambda^B Rs/p^l,
U>=(Rs-9)/q^f, V>=lambda^B(Rs-9)/p^l.
```

In particular, writing Z=log2 M-1.5log2 P, the lower bound follows from

```text
Z>=(B-l)LP-0.5log2 U-1.5log2 V
 >=(LP-1.5ell)B+0.5l LP-2log2(Rs).
```

For the upper bound use U_*>=U/81 and V_*=V/2^beta. This yields

```text
Z<=(B-l)LP+log2(Rs)
    -1.5[2log2(Rs-9)-7f-log2(81)+ell B-l LP-beta]
 =sigma B+0.5l LP-2log2(Rs)
    +10.5f+1.5beta+1.5log2(81)+3log2(Rs/(Rs-9)),
sigma=LP-1.5ell=(21-5log2(3))/2.
```

Since s>=1, the last two logarithms sum to less than9.87. Subtract
2log2 H+4n from both bounds to obtain the claimed inequality for Q.
An exact integer comparison for that decimal constant is
81^150(115^3)^100<2^987 106^300. Equivalently, the two unrounded bounds
can be checked without logarithms as

```text
M^2(Rs)^4 p^(B-l)>=P^3 q^(3B),
M^2 p^(B-l)(Rs-9)^6<=P^3 q^(3(B+f))(Rs)^2 2^(3beta)81^3.
```

## Conditional consumers and limitations

The bin bounds imply

```text
Q>=sigma B-2log2(Rs)-2(k-1)LP-4(ceil(B/k)+1).
```

For fixed s this tends to infinity along an infinite switched history.
An infinite unswitched history is impossible because q^B divides the
fixed nonzero Rs-d_0. Consequently the open CSU-root estimate implies
native GE exclusion. Conversely, exclusion permits a finite maximum at
each root. Its least admissible constant satisfies

```text
log2 C_s(min)=max(0,max_valid_switched_B Q_B),
```

with value0 when there are no switched prefixes. No monotonicity of Q
or maximization at the final prefix is proved. Last-run length, endpoint
valuation and bin prices all vary. This equivalence supplies no bound
while native GE exclusion remains open and is not a strictly weaker K.

If the stronger absolute CSU-log bound held with constant C, it would give

```text
log2(Rs)>=(sigma/2)B-(k-1)LP-2(ceil(B/k)+1)-0.5log2 C.
```

Together with t_B>(106/115)s lambda^B, this gives a common lower bound
for R_*(t_B)=bitlen(t_B^100)-200B+105r. The leading coefficient is
100(ell+sigma/2-2)>219, and the bin losses are sublinear. For an
unswitched prefix q^B divides Rs-d, so the same growth estimate gives
R_*>-700. A per-root C_s supplies a per-root floor, not a common floor.
No absolute C is proved here, and no reverse implication from CSU-root
to CSU-log or strict separation between them is established.

All positivity and root bounds use one fixed ordinary integer with
every integral endpoint. Finite sources chosen separately for each
length do not give the required infinite history. The native3x-1 cycles
through5 and17 have zero centered leading defect; the complete quinary
cycles through13 and17 have multiplier125/128. They do not satisfy this
expanding native tuple. Quinary GE instead uses3125/128 and primes2,5
with different offsets and guards. No ternary price is transplanted.
Neither the identities nor their lower bounds exclude those controls.
