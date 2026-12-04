---
name: theory/g0_cycles/L2703_literal_target_full_phase_displacement/_proof
desc: "Exact valuations make coincidence with either source track propagate through the incompatible half seam."
tags: []
sources: []
created: 2026-10-27T23:50:10Z
updated: 2026-10-27T23:50:10Z
---

# theory/g0_cycles/L2703_literal_target_full_phase_displacement/_proof

***

All physical indices are modulo 2t. The closed rational unit source is
the unique fixed point of its affine word. Each rotated numerator and
the denominator 2^(2a)-3^(2t) are odd, so v_2(x_i)=0 and every prescribed
exponent is exact. Direct subtraction of half sums gives

```text
h_(i+t)=-h_i, alpha_(i+t)=alpha_i,
2^alpha_i P_(i+1)=3P_i+2^ell_i,
2^alpha_i Q_(i+1)=3Q_i+2^r_i,
P_(i+t)=Q_i, Q_(i+t)=P_i.
```

Here alpha_i>=1: the change of ell between adjacent phases lies between
zero and e_i-e_(i+t), in whichever order these endpoints occur. Thus
alpha_i is between the two positive physical exponents. Its sum over
a half is a.

The source tracks never coincide. If P_i=Q_i, their valuations force
ell_i=r_i=0, so h_i=0 and x_i=x_(i+t). The deterministic map on positive
rationals of odd denominator and valuation zero,

```text
x -> (3x+1)/2^v_2(3x+1),
```

would then repeat the physical phases and their exact exponents after t
steps, contradicting primitivity of the word.

For a legal periodic q, put v_i=alpha_i+q_(i+1)-q_i>=1 and
y_i=R_i/2^q_i. The target recurrence becomes

```text
2^v_i y_(i+1)=3y_i+1,   sum v_i=a.
```

Its rational periodic solution has positive odd numerator and odd
denominator D at every phase. Hence v_2(y_i)=0 and v_2(R_i)=q_i.
The three paths P,Q,R all obey the same deterministic normalized update

```text
F_i(z)=(3z+2^v_2(z))/2^alpha_i.
```

Suppose R_i=P_i at any phase. The common updates imply
R_(i+t)=P_(i+t)=Q_i. Periodicity of R also gives R_(i+t)=R_i=P_i,
contradicting P_i!=Q_i. Interchanging P and Q proves the other exclusion.
Since {P_i,Q_i}={B_i,B_i+abs(U_i)}, the carry formulation follows.

## The two-position forcing edit

For a scalar k, let delta_0=k and delta_i=0 for 1<=i<t, extended
periodically. Its forcing difference is

```text
2^alpha_i delta_(i+1)-3delta_i
  = -3k                    at i=0,
  = 2^alpha_(t-1)k         at i=t-1,
  = 0                      otherwise.
```

The endpoint positions are distinct when t>=2. The homogeneous periodic
recurrence has only the zero solution, because its half multiplier is
3^t/2^a!=1. Thus B+delta is the unique periodic solution for these edited
forcings. It agrees with B at every other phase, so the preceding result
precludes a legal periodic q giving those forcings.

For completeness, with c_j=3^(t-1-j)*2^(sum_(i<j)alpha_i), the exact
telescoping identities are

```text
3c_j=2^alpha_(j-1)c_(j-1)       (1<=j<t),
3c_0-2^alpha_(t-1)c_(t-1)=-D.
```

The edit therefore changes the numerator by D*k, not zero. It moves
B_0 to B_0+k but leaves the other phases fixed, which is the obstruction.
This is not a prohibition on a carry with nonzero displacement everywhere,
nor on a correction measured from another periodic path. The same
deterministic argument works after multiplying both source and target by
an odd positive forcing; it supplies no sign or multiplier separation.
