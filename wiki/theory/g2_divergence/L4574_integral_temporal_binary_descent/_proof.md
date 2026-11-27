---
name: theory/g2_divergence/L4574_integral_temporal_binary_descent/_proof
title: "Proof: Automatic source integrality with a conditional legal future"
desc: "The real shadow controls a fixed integer linear combination of the same actual future; four explicit graph paths provide aperiodic formal inputs for a degree-eight contraction."
tags: []
sources: []
created: 2026-10-27T23:45:00Z
updated: 2026-10-27T23:45:00Z
---

# Proof: Automatic source integrality with a conditional legal future

***

The original recurrence is Qy_(n+1)=Py_n-Ds_n. Summing it with
the fixed integer coefficients h_i gives
QY_(n+1)=PY_n-Dt_n, and every Y_n is an ordinary integer. Since
P=Q modulo D and Q is a unit there, every y_n is107 modulo D.
If sum h_i=1 then so is every Y_n. This is the exact use of one
ordinary source, rather than independent 2-adic lifts.

Let rho=Q/P. Iterating backward at the real place gives

```text
y_n=xi lambda^n+e_n,
xi=y-(1-rho) sum_(j>=0) s_j rho^j > 0,
e_n=(1-rho) sum_(j>=0) s_(n+j) rho^j in [0,1].
```

The positivity follows from y>=107. The filtered remainder
f_n=sum h_i e_(n+i) is bounded and obeys
Qf_(n+1)=Pf_n-Dt_n. If all t_n are binary, the bounded solution
to that recurrence is
(1-rho) sum_(j>=0) t_(n+j) rho^j in [0,1]. Indeed the difference
between any two bounded solutions grows by lambda>1 and must vanish.
Therefore

```text
Y_n=alpha xi lambda^n+(1-rho) sum_(j>=0) t_(n+j) rho^j.
```

For 0<alpha<1/2, this is positive and
Y_0<=alpha y+1<y. The class condition then gives Y_0>=107.
The recurrence with binary t_n implies Y_n=t_n modulo Q, because
P is a unit modulo Q and D=P modulo Q. Thus it is the actual
integer F-future, not just an integral affine recurrence.

## A branching contraction

Take

```text
h=(-1,0,-1,0,1,1,1,1,-1),
H(1)=1,
H(243/128)=804341908383071/72057594037927936 in (0,1/2).
```

Use the graph whose states are eight-bit words. An edge shifts in
one input bit and is allowed exactly when its nine-bit window w has
h dot w in {0,1}; label it by that output digit. The following
first-return paths are checked by direct substitution in this rule:

| Start state | End state | Appended input | Output |
| --- | --- | --- | --- |
| 00101010 | 00101010 | 0101010 | 1000011 |
| 00101010 | 11010101 | 11010101 | 01111100 |
| 11010101 | 00101010 | 00101010 | 10000011 |
| 11010101 | 11010101 | 1010101 | 0111100 |

At either branch state the two paths have different first appended
bits. Every infinite sequence of branch choices therefore gives a
different infinite input, and every sliding output is binary. There
are uncountably many choices and only countably many eventually
periodic tapes, so the language includes aperiodic tapes.
This constructs formal tapes; it does not assert an ordinary
integer realization of any infinite one.

## Full native identity and controls

For the original macros1101110 and1110110, write z=x+1 and
y=(115z+172)/36. Then Qz_(n+1)=Pz_n+172-36s_n. When H(1)=1,
the transformed native source is z'=sum h_i z_i. For a fixed
degree-d input prefix, put

```text
E_0=0,       E_(i+1)=P E_i+(172-36s_i)Q^i,
A=sum h_i P^i Q^(d-i),       B=sum h_i E_i Q^(d-i).
```

The complete identity is Az+B=Q^d z'. For the degree-eight
example beginning00101010,

```text
A=804341908383071,
B=-95150229624052772,
gcd(A,B)=1.
```

No denominator or content is suppressed. A known output residue r'
modulo Q^k gives the pair (A,B-Q^d r'), whose evaluation is
Q^d(z'-r'); its entire gcd must again be charged. Once r'=z',
this is the zero line and supplies no nonzero certificate.

The polynomial has H(3125/128)<0 and H(3/2)=3137/256>1, so its
positive contracting hypothesis fails in those multiplier controls.
The full binary Q=2 source y=2 produces the nonbinary filtered
digit3 immediately. Signed positive-cycle and fixed-seed zero
controls are retained in the owning evidence. Neither a formal
filter nor a bounded periodic shadow is used as a nonzero surplus.
