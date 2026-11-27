---
name: theory/g0_cycles/L2494_balanced_closure_stabilization/_proof
desc: >-
  Argument and scope for L2494.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-31T21:28:12Z
---

# theory/g0_cycles/L2494_balanced_closure_stabilization/_proof

***

Write Bx=(p_i*x_(i+1))_i. Since B^K=2^E I,

```text
M^(-1)=(B^(K-1)+3B^(K-2)+...+3^(K-1)I)/D.
```

Every entry of this inverse is positive. A firing at column j subtracts
p_(j-1) from f_(j-1), adds three to f_j, and subtracts one from x_j.
It is legal when f_(j-1)>=p_(j-1). Thus f'=f-Mu and x'=x-u with
an integral nonnegative odometer u.

Put gamma=2^(E/K)>3 and w_i=2^T_i/gamma^i. The positive functional
sum_i w_i*f_i decreases by (gamma-3)*w_j at each firing. The indices
are cyclic, and p_(j-1)*w_(j-1)=gamma*w_j also at j=0. The decrease
has a fixed positive minimum, so every legal sequence terminates.
A terminal state is exactly 0<=f_i<p_i.

For stable f, positivity of the inverse bounds its quotient by
0<=x<=b=M^(-1)(p-1). There are only finitely many such quotients in
any fixed coset of Z^K. The componentwise maximum of two stable
quotients in that coset is stable: for the lower row bound take the
one attaining the maximum at i, and for the upper row bound take
the one attaining it at i+1. Hence any nonempty stable coset has a
unique greatest member.

Stabilization starting at z cannot cross below a stable v<=z in the
same coset. At a first crossing in coordinate j the current coordinate
must equal v_j, because their difference is integral. A legal firing
would require p_(j-1)*v_j-3*z_(j-1)>=p_(j-1), contrary to
z_(j-1)>=v_(j-1) and stability of v. The terminal quotient is itself
stable, so it is the greatest stable member below z. This proves
uniqueness and independence of legal firing order.

This first-crossing comparison is the least-action principle of abelian
networks (Bond and Levine, Abelian Networks I, Lemma 4.3), specialized in
[[research/models_computation/outside_lookout/abelian_stabilization|the
cyclic stabilization construction, where that source reading is
recorded]] and re-derived here for the exact scope.

Doubling an entire legal firing sequence is legal in batches. Uniqueness
then gives sigma(2*sigma(f))=sigma(2*f). Because M^(-1)f>0, for large
t the quotient 2^t*M^(-1)f exceeds b componentwise. Its stabilization
therefore reaches the greatest member of its whole stable coset.
Every quotient coordinate has denominator dividing D, which is odd.
The vector of fractional parts of 2^t*M^(-1)f has exact period
ord_q(2): 2^a*x-x is integral exactly when q divides 2^a-1. The greatest
stable representatives are unique and retain these fractional parts,
so their eventual period is precisely the same.

Finally, D*b is integral and at least b. Stabilizing its forcing
D*(p-1) gives the greatest stable integer quotient, and its forcing
R_0 is fixed by stabilized doubling. When d=gcd(K,E)>1, rotation
through K/d positions preserves M and the integer coset. Uniqueness
forces R_0 to repeat that block. Its polynomial
sum_i R_(0,i)*2^T_i*X^(K-1-i) has the factor

```text
(X^K-2^E)/(X^(K/d)-2^(E/d)).
```

This shares a nonconstant factor with X^K-2^E, proving neutral norm
zero. The integer class exists independently of a hypothetical unit
integer cycle; reaching it does not refute such a cycle.
