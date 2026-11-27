---
name: theory/g2_divergence/L4051_rational_boundary_countermodels/_proof
title: Counting countermodels and certifying the finite witnesses
desc: Disjoint P5 cylinders survive deletion of excessively close rational approximants, and exact two-dimensional lattices certify two retained integers.
tags: []
sources: []
created: 2026-10-26T06:13:25Z
updated: 2026-10-26T06:13:25Z
---

# Counting countermodels and certifying the finite witnesses

***

Logs in this proof are base two. The entire history of each constructed
ordinary integer is fixed. The claim never identifies a constructed U with
3^K. Future time may be infinite in the counting statement; the two explicit
witnesses have the stated finite times.

## Cylinders with long futures

For a word w over {2,3}, compose the affine maps to obtain data (T,O,E)
with 2^T y=3^O Z+E. Prescribing terminal depth e gives exactly the cylinder

```text
Z = (2^(T+e)-E)*3^(-O) mod 2^(T+e+1).                  (6)
```

Every inverse step g_d(y)=2^d(2y-1)/3^d has exact 2-adic depth d. Thus
(6) specifies all departure depths, not just the endpoint. Any positive
integer in it follows the indicated integral blocks, with positive anchors.
For e=2 or 3 they all belong to D. These facts also give the cylinder proof
in the boundary-family construction, but no power-family realization is
required here.

Let theta>1 be the real root of theta^4=theta+1, and set

```text
t = ceil(4(K-2)/3),  gamma = 1-(4/3)*(1-log theta)/log 3.
```

The number of compositions into parts three and four of a prescribed large
time t is between constant multiples of theta^t. One elementary proof uses
the recurrence N_t=N_(t-3)+N_(t-4): after choosing positive lower and upper
constants on a finite initial interval, induction uses
1=theta^(-3)+theta^(-4). Every sufficiently large integer is such a sum.
The words whose total time first reaches t on their last block therefore
also number between constant multiples of theta^t; their times lie in
[t,t+3]. Prescribing the first depth only changes these constants.

Fix terminal depth two. These first-crossing cylinders are disjoint:
one actual itinerary cannot have two different first prefixes crossing t.
Their moduli in Z lie between 2^(t+3) and 2^(t+6). Impose 7|Z, and set
U=1+22Z/7. The odd modulus seven only changes absolute factors. In the
interval [3^K,3^(K+1)), each cylinder contributes between constant multiples
of 3^K*2^(-t) integers U for all large K, because log 3>4/3.
Consequently their union G satisfies

```text
|G| >= c0*3^K*(theta/2)^t.                             (7)
```

Here gamma>0.40. For an exact certificate set r=12207/10000. The
integer inequalities

```text
12207^4 < 12207*10000^3 + 10000^4,
12207^10000 > 2^2877*10000^10000,
3^10000 > 2^15849
```

give theta>r, log theta>2877/10000, and log 3>15849/10000.
The function x^4-x-1 is strictly increasing for x>=1. Finally
20*(10000-2877)<9*15849 implies gamma>2/5. This finite arithmetic
justifies the slack exponent in the statement without a floating decision.

## Removing exceptional rational approximants

It suffices to take an integer B large enough; larger real B only weakens the
constraint. A reduced rational with even denominator cannot have positive
valuation against the odd integer U. For odd q, a violation at a rational
in the height shell 2^l<=H<2^(l+1), l>=1, implies

```text
U = p*q^(-1) mod 2^m,  m=floor(B*l)+1.                 (8)
```

There are at most C*2^(2l) reduced rationals in this shell, even when counted
without reduction. Let L=ceil(log(3^(K+1)+1)). For alpha!=U the integer
Uq-p is nonzero, and

```text
v_2(U-alpha) <= log|Uq-p| < L+log H.
```

Thus rationals with log H>=L/(B-1) cannot violate the bound. Only shells
l<L/(B-1) need to be removed.

If m<=t, (8) fixes Z modulo 2^(m-1). Reading a departure depth costs at
most four bits; applying a block reduces available precision by its time.
Thus this residue determines the itinerary to time at least m-C1, or is
incompatible with a P5 word. It meets at most C2*theta^(t-m) first-crossing
cylinders. Using their uniform upper occupancy bound and (7), the fraction
removed in this regime is at most

```text
C3 * sum_(l>=1) 2^(2l)*theta^(-B*l).                   (9)
```

The constants are absolute, also after fixing either initial depth. Choose
B large enough that (9) is less than 1/4.

If m>t, discard the future condition and count all integers in (8). Their
number is at most C*2^(2l)*(3^K*2^(-B*l)+1). Summing the geometric series
up to L/(B-1) gives

```text
C_B*3^K*2^(-(1-2/B)*t) + C_B*3^(2K/(B-1)).             (10)
```

Both terms are o(|G|) for large B. For the first this is 2/B<log theta;
for the second it is 2/(B-1)<gamma. Height one contributes only -1,0,1.
Their valuations against U are 1,0, and either 3 or 4, because Z has depth
two or three. They are harmless for B>=4.

At least half of G survives for all sufficiently large K. Fixing B0 large
enough once and using monotonicity in B proves the claimed quantifiers and
count. No numerical value of B0 is asserted.

## Exact all-rational certificate for a fixed integer

For m>=1 consider the integer lattice

```text
Lambda_m = {(p,q) in Z^2: p=Uq mod 2^m}.
```

An exact Gauss reduction produces a basis u,v satisfying

```text
||u||^2 <= ||v||^2,  2*|u.v| <= ||u||^2,
|det(u,v)|=2^m,  and both defining congruences.
```

These conditions certify that u is a shortest nonzero vector. If
v=mu*u+v_perp, then |mu|<=1/2 and
||v_perp||^2>=3||u||^2/4. A combination with coefficient of v of absolute
value at least two is longer than u. If that coefficient is one, the
nearest multiple of u is zero (with a possible tied neighbor), so reduction
and ||v||>=||u|| suffice. Coefficient zero is immediate.

Put s=||u||^2. Any reduced rational with valuation at least m against U has
(p,q) in Lambda_m, so H>=sqrt(s/2). For a whole interval of integer
precisions m through n-1, the exact inequality

```text
s >= 2^(1+ceil(2*(n-1)/12))                            (11)
```

implies precision<=12 log H. Lattice nesting makes this one check cover the
whole interval. Precisions at most twelve automatically satisfy
12*max(log H,1). With L=bit_length(U+1), the checker closes all higher
precisions once

```text
s >= 2^(1+ceil(2*L/11)).                               (12)
```

Then log H>=L/11, and the nonzero-integer bound gives
v_2(U-alpha)<L+log H<=12 log H. The exception alpha=U is explicit.
All these tests use integers only. The input U=2^64+1 is rejected, as it
must be: the height-one rational 1 is too close.

## Two finite countermodels and their limits

The exact integers U and Z are retained in hexadecimal under the linked
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/_index|evidence home]].
The checker recomputes their histories and verifies all inequalities:

| scale a | k | seed bits | fut(Z) | v_3(U) | certificate closure m | lattices |
| --- | --- | --- | --- | --- | --- | --- |
| 40806 | 122420 | 194030 | 163224 | 1 | 35655 | 106 |
| 1006 | 3020 | 4786 | 4786 | 0 | 929 | 75 |

Both initial depths are three, and both pass (11)--(12) with constant twelve.
The genuine power 3^122420 passes the same bound, at the same closure m and
number of lattices. Thus the uniform bound does not distinguish it from the
first countermodel. The latter has fut=4a. The smaller countermodel has
fut=bit_length(Z), so it also violates the displayed threshold after the
power equality is omitted. Both have v_3(U)<k, and the checker explicitly
rejects power equality.

The asymptotic proof does not establish countermodels at the displayed
threshold for all large scales: its cylinder-occupancy lower bound uses
log 3>4/3. At time near log U, a cylinder can be wider than the real size
window. The finite second example does not remove that obstruction.

No result here refutes either bound on U=3^(3a+2). In particular the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/exact_power_gap|exact-power congruence]]
is absent from these premises and remains a possible source of a stronger
estimate. The comparison controls how this argument may be used; it does not
prohibit a different nonlinear, multivariable, or growing-degree construction.
