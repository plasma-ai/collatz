---
name: theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_proof
title: "Proof: Integral alignment for arbitrary shortcut profiles"
desc: "An odd-power clock aligns arbitrary starts of one shortcut orbit, with exact next-defect nonvanishing and complete primitive-height accounting."
tags: []
sources: []
created: 2026-10-26T13:11:02Z
updated: 2026-10-31T20:26:15Z
---

# Proof: Integral alignment for arbitrary shortcut profiles

***

## One orbit and one clock

Use the notation in the statement. The shortcut rule gives

```text
2z_(t+1)=3^epsilon_t z_t+(1-epsilon_t).
```

Each local odd count increases by zero or one, so the maximum does too.
Moreover
`3^epsilon_(t_i+s) lambda_(i,s+1)=P_s lambda_(i,s)`.
Multiplying the literal branch identity by each fixed gamma_i and summing
proves the transport formula, including its constant term.

For starts a<=b, the difference of the two length-s odd counts is the
odd count on [a+s,b+s) minus that on [a,b). It is bounded above by
the number of even steps in [a,b), and below by minus its odd count.
Its absolute value is at most b-a. Taking the maximum proves the
profile-spread bound. This uses overlapping intervals of one tape.

If the first m defects vanish, `2^m N_m=(product_(s<m)P_s)N_0`.
All N_s are integers, and the product is odd, so `2^m` divides N_0.
At the next step `2N_(m+1)=P_m N_m+delta_m` implies that N_m is odd
when delta_m is odd. Hence `v_2(N_0)=m`, in particular N_0 is nonzero.
Only one further column of the same actual orbit is used.

More generally, this proof works for `Q_s N_(s+1)=P_s N_s+delta_s`,
with P_s odd and Q_s a power of two. If the first m defects vanish and
`v_2(delta_m)<log_2 Q_m`, then
`v_2(N_0)=sum_(s<m)log_2 Q_s+v_2(delta_m)`.
Intermediate N_s may lie in the localization at odd integers; N_0 must
be an ordinary integer to apply the size consumer.

## Complete prefix and content

The prefix deposits satisfy E_0=0 and, at step t,
`E_(t+1)=3E_t` on an odd branch and `E_(t+1)=E_t+2^t` on an even
branch. In particular E_t>=0 and

```text
3^O(t)+E_t <= 3^t.
```

For an odd branch this follows by multiplication by three; for an even
branch use `3^t+2^t<=3^(t+1)`. Substitution at every start gives the
displayed A,B, with

```text
|A|+|B| <= 2^T W,
|A|+|A+B| <= 2^(T+1) W.
```

The coordinate change z_0=x_0+1 preserves the full content:
`gcd(A,A+B)=gcd(A,B)`. The raw evaluation has exact valuation m+T;
since it is nonzero, e<=m+T. Division by g removes exactly e dyadic
bits and divides the height by `2^e h`. Subtracting its logarithm
proves the surplus bound. No initial prefix, deposit term, or even
content factor is omitted.

If a family on this fixed seed has `W/2^m -> 0`, the bound gives
unbounded primitive surplus. For any nonzero integer evaluation of a
primitive pair (a,b), however,

```text
2^nu <= |a x_0+b| <= (x_0+1)(|a|+|b|).
```

Thus `nu-log_2(|a|+|b|)<=log_2(x_0+1)`. This is the integer consumer;
it says nothing about a sequence of refreshed finite-prefix seeds.

## Normal orders select a nonzero class

Modulo two, the constraint row at s is
`(1-epsilon_s,...,1-epsilon_(n+s),1)` for consecutive starts. Add its
last coordinate to every preceding coordinate. An odd leading Hankel
determinant of order m+1 now shows that the first m+1 rows are independent
over F_2, and the first m rows have rank m over both F_2 and Q.

Let C be those first m integer rows and K=ker_Z C. The reduction of K
onto ker_(F_2) C is surjective. One proof localizes at 2: an m-by-m minor
of odd determinant lets every free coordinate lift with an odd common
denominator; multiplying by that denominator produces an integral lift
with unchanged residue modulo two. Since the next row is outside the
first row space, it is nonzero on some vector in ker_(F_2) C. Its lift
has odd next defect. This proves existence, not a bound for its size.

For completeness, here is the leading-Hankel argument over any field.
It is the classical argument behind Kronecker's criterion: a power
series over a field is rational, equivalently its coefficients
eventually satisfy one constant-coefficient linear recurrence, exactly
when its leading Hankel determinants vanish from some order on. The
block determinant identity below is standard Hankel-determinant
theory, and no novelty is claimed for either.
Write D_h=det(a_(i+j))_(0<=i,j<h). A first nonzero a_J gives a nonzero
D_(J+1), by its anti-diagonal. At a normal order h, solve uniquely for
c_0,...,c_(h-1) so that

```text
e_j=a_(j+h)-sum_(k<h)c_k a_(j+k)=0, 0<=j<h.
```

If J>=h is the first later nonzero residual, subtract the recurrence
combination from columns j>=h in descending order. In the order-(J+1)
matrix the upper-right block is zero and the lower-right block is
anti-triangular with anti-diagonal e_J. Therefore

```text
D_(J+1)=(-1)^((J-h)(J-h+1)/2) D_h e_J^(J-h+1) != 0.
```

The same lower-right block has a zero first row at every order
`h<k<=J`, so J+1 is exactly the next normal order. If there is a last
normal order, no such defect occurs; one fixed recurrence determines
the entire tail. For a finite alphabet its finitely many states imply
eventual periodicity. Consequently an aperiodic binary tape has cofinal
normal orders over F_2 (and likewise over every field in which 0 and 1
remain distinct).

An eventually periodic parity tail cannot belong to a positive divergent
integer orbit. For a period of length L with O odd steps its affine map
is `(3^O x+C)/2^L`. Its fixed point r=C/(2^L-3^O) has odd denominator.
After k periods the difference from r is `(3^O/2^L)^k(x-r)`.
Integrality for every k forces x=r in Q_2. The resulting ordinary orbit
is periodic and bounded (and the fixed point is negative if 3^O>2^L).
The all-even case gives r=0. This proves the cofinality assertion.
The argument is the same elementary normal-order mechanism used in
[[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_index|L1011's seed-Hankel nonvanishing construction]];
it does not improve that claim's open height estimate.

## Long columns and the reference clock

For a common column length L, replace s by sL in the local counts and
replace the one-step even deposit by the actual length-L deposit E_(i,s).
Then Q=2^L, P_s is an odd power of three and
`delta_s=sum gamma_i lambda_(i,s+1)E_(i,s)+mu(Q-P_s)`.
The same argument gives full alignment for arbitrary start gaps.

One may instead choose Omega_s=O(s). The lambda weights can then have
odd denominators; the initial value is unchanged and ordinary integral.
For consecutive starts put a_t=3^(-O(t)) and
`Gamma_i=3^O(i)gamma_i`. The polynomial

```text
Pi(X)=(3X-1)Gamma(X)+2mu(2X-1)
```

satisfies `sum_i Pi_i a_(s+i)=2 delta_s/3^O(s+1)`.
This follows from `2(1-epsilon_t)a_t=3a_(t+1)-a_t`.
Thus vanishing columns become Hankel equations on the sequence already
used in L1011. The restrictions `Gamma_i in 3^O(i) Z`, mu integral,
and this exact filter form remain essential. Clearing odd denominators
preserves the integer kernel and the dyadic selector, but does not
supply a short vector in that kernel. The full E_t bank stays in B.

## Scope and controls

No H2 assumption is needed for alignment; H2 must still do work in a
height theorem. Positive 3x-1 cycles obey the transport but have no
cofinal odd-next selector. With multiplier 5 and z=3x+1 the transport
still holds, whereas the coarse weight is (5/2)^t and n>m leaves no
positive raw margin. This concerns that coarse metric only; the
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|adaptive residue-weight construction]]
and its quinary finite controls leave a selected-height question even
when the endpoint weights are flat. Full-digit expanding integer examples can have
an odd-next vector whose height consumes essentially all its precision.
These controls prevent using existence as an affordable-height theorem.
