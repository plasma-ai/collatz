---
name: theory/spine_potential/L8955_half_descent_power_rows/_proof
desc: "Actual coasting orbit segments give unbounded incoming row ratios for every smooth power profile. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L8955_half_descent_power_rows/_proof

***

One might instead seek Qh<=C h for a smooth summable profile h(n)=n^(-p).
This also fails: **for every p>0, sup_y (Qh)(y)/h(y)=infinity**.
This is compatible with ||Q||_1<1; it concerns concentrated incoming
rows, not column sums.

Fix any number J of repeated blocks. Choose positive integers A<B
with

```text
q=3^A/2^B<1,          q^J>1/2.
```

Such pairs exist for arbitrarily large J. An elementary pigeonhole
argument approximates the irrational log_2(3) by integers with error
arbitrarily close to zero. If the error is negative, it gives the
desired q directly. If A log_2(3)-B=epsilon>0 is small, multiply by
k=floor(1/epsilon) and subtract one more integer: the new error lies
strictly between -epsilon and zero. This gives q as close to one from
below as needed. Irrationality follows from 3^A!=2^B.

Prescribe the finite native parity word

```text
(O^A E^(B-A))^J E.
```

The parity-word bijection gives a residue modulo 2^(JB+1).
For completeness, after l prescribed inputs the integer-valued affine
formula is (3^o m+B_l)/2^l on one residue modulo 2^l. Its two lifts
modulo 2^(l+1) differ in the next state by the odd number 3^o;
exactly one has the next prescribed parity. Induction therefore gives
a unique residue for every finite word. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Choose a
positive representative m in that residue sufficiently large. A full
block has the affine form

```text
x -> qx+c,       c=(3^A-2^A)/2^B>0.
```

Choose m>c/(1-q). The block endpoints x_0=m,x_1,...,x_J are then
strictly decreasing, with x_J>q^J m>m/2. All inputs x_i for i<J
are odd and the final x_J is even by the prescribed word. Within a
block the odd run increases and the even run decreases to the next
endpoint; no intermediate value is below x_J.

Put y=x_J/2. Every x_i, 0<=i<=J, is a distinct source in [2y,4y).
Its first half descent is precisely the shared final even step to y:
before that step every state exceeds x_i/2. Its complete coefficient is

```text
lambda_(sigma(x_i))(x_i)=q^(J-i)/2 in (1/4,1/2].
```

Consequently

```text
(Qh)(y)/h(y) > (J+1)4^(-p-s).
```

Since J is arbitrary, the row ratio is unbounded. No rational or 2-adic
orbit substitutes for the positive integer representatives: each finite
word is realized by one actual positive integer, and all sources used
are points on that actual orbit segment.

The exact first tests use (A,B,J)=(5,8,13) and (41,65,60). They certify
14 and 61 distinct incoming sources. At p=5/4 and s=1/4 the row lower
bounds are 7/4 and 61/8. The smaller witness has

```text
m=107652789434766558404027718364255,
y=27337405800021157089391336980053,
total ordinary time=105.
```

The larger word has length 3901. Its source and every transition are
reconstructed from the fixed word and the specified positive modulus
lift in the checker. No long future computation is needed.

Scope and post-mortem: the result rules out invariant smooth power
cones for this completed transfer. It does not refute a bound for the
one fixed v or the derived b. The coasting fibers occupy a sparse set
of endpoints and the l1 and source-moment estimates survive unchanged.
The proof must retain that sparsity or the actual incoming prices;
uniform row contraction discards precisely this distinction.
