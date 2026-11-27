---
name: theory/g2_divergence/L4101_finite_history_boundary_lifting/_proof
title: Proof of simultaneous finite boundary realization
desc: |
  Explicit integer roots and independent congruence and real-phase choices realize every admissible class.
tags: []
sources: []
created: 2026-10-26T05:59:18Z
updated: 2026-10-26T05:59:18Z
---

# Proof of simultaneous finite boundary realization

***

Fix the data in
[[theory/g2_divergence/L4101_finite_history_boundary_lifting/_index|L4101]].
The greedy comparisons and boundary inequalities are those proved in
[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100]].
For any forward word w, its affine data (J,K,E) mean
`2^J z_end=3^K z_start+E`; appending depth d sends these data to
`(J+d+1,K+d,3^d E+2^(J+d))`.

The only unit-group facts used below are elementary. Since
`v_3(16-1)=1`, powers of 16 exhaust `1+3Z` modulo `3^(q+1)`.
Also `27=3 mod 8` and `v_2(27^2-1)=3`, so powers of 27 exhaust
exactly the residues one or three modulo eight in each modulus
`2^N`, N>=3, with order `2^(N-2)`. Both order statements follow
by induction from the binomial expansion, increasing precision one
prime-power level at a time. Finally 16 has order five modulo eleven.
No external Diophantine approximation result is used.

## Root congruence and a freely adjustable coefficient

For the prefix u let `(J,K,E)` be its affine data,
`2^J X=3^K rho+E`, and put `H=3^K`, `B=11E+8*2^J`.
If u contains a two, write `u=v_0 2 3^n`, where v_0 is possibly empty,
and set `q=sum(v_0)`, `t=K-q`. If u is all threes, set `q=0`, `t=K`.
The symbol q in this proof is an integer count, not the control multiplier.

Under appending a three, B is multiplied by 27. Under appending a two,

```text
B(v_0 2) = 9(11E(v_0)+12*2^J(v_0)).
```

It follows that `3^t|B`. If q>0, `B/3^t` is a unit and
`(B/3^t)/2^J=2 mod 3`; if q=0, the additional requirement below instead
asks for `h=1 mod 3`.

Choose `c=3^t h`, where

```text
h=2 mod 3 if q>0, and h=1 mod 3 if q=0;
h=20 or 28 mod 32;
h mod 11 is in {2,6,7,8,10} = 8<5>.
```

These sets have period 1056. Their residue lists are

```text
q=0: 28,52,244,316,340,436,508,604,700,820;
q>0: 116,380,404,596,668,692,788,860,956,1052.
```

Both have largest cyclic gap 264. Hence h can be put in any open interval
of length greater than 264. Multiplication by powers of three preserves the
displayed two-residue condition modulo 32 and the coset modulo 11.

Let

```text
X = (c16^a-8)/11,
rho = (2^J c16^a-B)/(11H).
```

Since 16 generates `1+3Z` modulo `3^(q+1)`, there is a unique exponent
class modulo `3^q` satisfying

```text
2^J h16^a = B/3^t+11*3^q  (mod 3^(q+1)).
```

For q=0 this congruence is automatic from the choices above. The condition
`c16^a=8 mod 11` determines an independent exponent class modulo five.
Together these make rho an integer with `rho=1 mod 3`. For sufficiently
large a it is positive and at least four. It is a good root with no inverse.

Moreover X has depth three. Inverting u from the integral X gives integral
predecessors of exactly the prescribed depths: the complete divisibility
modulo `3^K` forces each intermediate inverse divisibility in turn.
Their positivity follows from rho and strict forward growth. This is a
literal integer history, not a formal word assigned to an unrelated root.

## A fixed tail and the full future congruence

Use the six-block tail `w=22222d`. Write its data as `(L,O,G)` and set
`C=11G-8*3^O`. After u, then a threes, then w, the endpoint is

```text
z = (3^O c27^a+C)/(11*2^L),
P = total past odd count = K+3a+O,
Q = 3^P.
```

For the prescribed future v, let its data be `(T,V,F)` and terminal depth f.
It is necessary and sufficient to have

```text
M=T+f+1,
r=(2^(T+f)-F)3^(-V) mod 2^M,
z=r mod 2^M.
```

Here r is divisible by four and has the required initial depth e.
Because w starts with two, `v_2(C)=2` and
`(-C/4)3^(-O)=7 mod 8`. Also `v_2(c)=2` and `c/4=5 or 7 mod 8`.
Thus the equation for z is equivalent to

```text
27^a = (11*2^(L-2)r-C/4) / (3^O c/4)
       (mod 2^(M+L-2)).
```

The right side is 1 or 3 modulo eight. The powers of 27 are exactly that
subgroup, so this gives one exponent class modulo `2^(M+L-4)`.
It is independent of the modulus `5*3^q` above. CRT supplies an arithmetic
progression of a realizing the entire prescribed future cylinder.

The endpoint congruence also forces the full tail w to be an actual history.
Integrality of its composed affine expression forces the first block's
numerator to be divisible by its complete dyadic denominator, then the next,
and so on. Each departure has its exact stated depth. The a-threes segment
ends at `(c27^a-8)/11`, of depth two, so its join with w is correct.
The root is 1 modulo three and every later anchor is 2 modulo three. No
depth-two edge can therefore be a losing branch at a collision. The entire
history `u 3^a w` is the unique maximizing one, with past exactly P.

## Prescribing the actual boundary class

Let `m_d=3^d/2^(d+1)` and choose the rational centers

```text
tau_0 = 2/3^(s+1)                 if delta=0;
tau_0 = 5/(2*3^(s+1))             if delta=1, kappa=0;
tau_0 = 3/(2*3^(s+1))             if delta=1, kappa=1;

v_0 = (m_d+2)/4                  if delta=0;
v_0 = (m_d+1)/4                  if delta=1;
lambda_0 = tau_0 v_0.
```

Choose h so that

```text
lambda = c/(11*2^L H)
is between (199/200)lambda_0 and (201/200)lambda_0.
```

The h-interval has length
`(1/100)*11*2^L*3^q*lambda_0`. For the displayed fixed tails and all
admissible classes this exceeds 264, so the coefficient selection in the root-congruence step
always works. This is why the fixed six-block tail is used.

As a ranges along the CRT progression, the fractional parts of
`(K+O+3a)log_2 3` are dense: the increment is an irrational multiple of
`log_2 3`. Irrationality follows from unique factorization, and density of
an irrational rotation follows by the elementary pigeonhole argument.
There are consequently arbitrarily large a and integers B_0 with

```text
tau = 2^B_0/Q
between (199/200)tau_0 and (201/200)tau_0.
```

This real phase is chosen **after** the finite congruences; no density claim
about unrelated roots is substituted for their simultaneous satisfaction.

The exact endpoint satisfies

```text
|z/Q-lambda| < 5/27^a,
p/Q = (z/Q)/m_d - 2^d/(3^d Q),  p=g_d(z).
```

For a>=10 the error is smaller than the margins in the following strict
inequalities, which the rational centers satisfy for every admissible class:

```text
2^(B_0-1) < z < 2^B_0,
2^(B_0-delta-1) < p < 2^(B_0-delta),

3^(-(s+1)) < tau < 3^(-s),
3^(-(s+kappa+1)) < tau/2^delta < 3^(-(s+kappa)).
```

For an explicit finite margin check, allow the full 199/200–201/200
intervals and errors `5/27^10`, `1/27^10` in the two endpoints. The
smallest of all the normalized gaps is greater than 1/1000 (the minimum is
6763904969140669/2223624226622209200). These are thirteen rational cases, with e irrelevant to the
inequalities. Therefore

```text
b(z)=B_0-1, b(p)=B_0-1-delta,
K_b(z)=P-s, K_b(p)=P-s-kappa.
```

Since `s<d-kappa`, the predecessor's past `P-d` fails its threshold.
The endpoint passes its own past threshold. This proves the claimed full
class, exact root and arbitrary finite future simultaneously. ∎



For completeness the strict finite margins in the band step can be
checked without logarithm approximations. Put eps=5/27^10 and
xi=1/27^10, and let t_-,t_+ and l_-,l_+ be the two phase and
coefficient interval endpoints, with eps subtracted and added to
the latter. Put p_-=l_-/m_d-xi and p_+=l_+/m_d. Substitute the
thirteen choices (s,d,kappa,delta) in the eight rational expressions

```text
l_- - t_+/2,                 t_- - l_+,
p_- - t_+/2^(delta+1),       t_-/2^delta - p_+,
t_- - 3^(-s-1),             3^(-s) - t_+,
t_-/2^delta-3^(-s-kappa-1),  3^(-s-kappa)-t_+/2^delta.
```

Every expression exceeds 1/1000, with the minimum given above.
The coefficient interval lengths at q=0 all exceed 264; increasing
q only enlarges them. These finite rational inequalities and the
listed residue sets are independently recomputed from their formulas
by the evidence entry point.

The integer roots tend to infinity along the selected progression.
At a sufficiently large parameter they exceed four; the earlier
partial sums satisfy E/3^K<4, as in L4100, so this is also immediate
from the displayed root formula. Every intermediate inverse is
integral and has its prescribed valuation. For the long depth-three
segment the anchors are
`(c*27^i*16^(a-i)-8)/11`, 0<=i<=a. Their depths are three for i<a
and two for i=a, exactly matching both joins. Positive forward growth
keeps every anchor positive. Thus the simultaneous local and real
conditions apply to one literal positive integer history.

Choosing a prefix with arbitrarily many alternating depths proves
that the numbers of runs of boundary histories are unbounded. This
rules out a finite union of families with uniformly bounded run
counts. The same construction realizes every fixed future cylinder
in every class, but gives no relation making its future time as large
as b(z)+1. Neither independence nor an asymptotic counting estimate
follows.

For 3x-1 the greedy-root premise fails at g_2(4)=4. For 5x+1,
the shifted lattice is z=3x+1, z=1 modulo three, and the forward
multipliers are 25/8 and 125/16. The thirteen band-increment types
and the specific unit-group construction here do not transfer.
These controls do not supply a future exclusion for the original map.
