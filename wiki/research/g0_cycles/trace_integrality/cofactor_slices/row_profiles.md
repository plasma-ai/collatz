---
name: research/g0_cycles/trace_integrality/cofactor_slices/row_profiles
desc: "Every actual cofactor row determines a full residual; adjacent sums and integer quotients give tested profiles but no universal ordinary selector."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/cofactor_slices/row_profiles

***

The [[research/g0_cycles/trace_integrality/cofactor_slices/_index|descent sketch]]
needs a source-conditioned literal target, not merely an integral vector.
Let m,b be odd, D=2^A-m^K nonzero, b/D>0 and
(LH)_i=H_(i+1)-mH_i, with H_K=2^A H_0. All claims below are
author-recorded. Source-dependent profile existence remains open.

## Valuations and the complete defect

Call a rational vector legal when every coordinate is nonzero and its
valuations have strictly positive cyclic increments, with the last
increment using the wrap by 2^A. Then H is legal exactly when LH is;
in that case their valuations are equal. In the forward direction, an
odd m and the unequal adjacent
valuations give nu_2(H_(i+1)-mH_i)=nu_2(H_i). Conversely the full
cyclic formula for D H_i is a sum of the forcing terms, with powers of
m and the necessary factors 2^A. A positive forcing valuation profile
has a unique term of lowest valuation, the term from phase i. Since D
is odd, nu_2(H_i)=nu_2((LH)_i). This also handles signed forcing;
positivity of H is a separate requirement.

For a positive dyadic H with a legal profile set

```text
q_i=nu_2(H_i), h_i=q_i-q_0, Q_i=2^q_i,
n_i=H_i/Q_i, a_i=(LH)_i/Q_i,
c_i=m^(K-1-i)*2^h_i, R=sum_i c_i.
```

Both n_i and a_i are odd integers. Every ordered row, including the
closing row, gives the exact identity

```text
D n_0 = sum_i c_i*a_i = bR+sum_i c_i(a_i-b).
```

At ordinary parameters b=1,D>0 and LH>0, write a_i=1+2d_i with
d_i>=0. The full residual is

```text
R=-2 sum_i c_i*d_i modulo D.
```

A one-height repair at phase i therefore requires
c_i(2^z-1)=2 sum_j c_j*d_j modulo D. This is a consequence of the
actual dyadic cofactor, not an assumption that the projected target is
integral. It supplies a residue, but does not force it to be an available
power in the legal lower-rank region.

For a fixed linear combination of source shifts, LH can be computed
from the source forcing alone. The valuation result then says that any
legal profile already has those forcing heights. Evaluating the same
linear combination on the states adds no further valuation equation.
This observation does not cover coefficients chosen from actual values,
nonlinear envelopes or order-statistic switches.

The larger cone is insufficient. At ordinary operator parameters,

```text
H=(7,22,68), K=3,A=5, LH=(1,2,20),
h=(0,1,2), n=(7,11,17), a=(1,1,5), D=5,R=19,
D*n_0=35=19+4*4.
```

No one- or two-height change produces an admitted positive word in the
whole (3,5) cell. This is an integer cofactor, not an ordinary source
countercycle. The [[theory/g0_cycles/L2665_one_height_isolation/_index|one-height isolation theorem]]
gives uniqueness of a possible ordinary hit; it gives no existence.

## Adjacent source rows

For an actual source cofactor C_i=2^S_i*x_i define, for r>=1,

```text
H_i=2^S_i*((m+2^r)*x_i+b)=2^r*C_i+C_(i+1),
(LH)_i=b*2^S_i*(2^r+2^e_i).
```

The forcing valuation shift is f_r(e)=min(r,e)+1_(e=r).
For r>=2, the profile S_i+f_r(e_i) is legal exactly when no adjacent
pair is (r,1). Indeed at e_i=r its increment is
f_r(e_(i+1))-1; every other increment is positive. For r=1 a
nonconstant word containing 1 is illegal at the last 1 of a run. For
r>max e_i the profile is just the next source rotation. Thus this
family gives no new legal profile for a nonconstant binary source.

The fixed-source test uses r=1,...,max e_i+1, verifies every row and
the valuation criterion, and adds three profiles to the arithmetic
envelope family. Full residual admission and rank are still required;
the omitted carry is precisely the defect above. Other linear
combinations and nonlinear cofactor choices are not excluded.

## Integer quotients and their signed forcing

For a positive integer source and q=m^r<min_i x_i use any of the three
integer roundings with offset 0,(q-1)/2,q-1:

```text
n_i=floor((x_i+offset)/q), r_i=x_i-q*n_i,
H_i=2^S_i*n_i,
(LH)_i=2^S_i*a_i,
a_i=(b+m*r_i-2^e_i*r_(i+1))/q in Z.
```

These are identities from the same ordered source, whose preceding rows
also give

```text
x_i = b sum_(j=1)^r m^(j-1)*2^(-sum_(k=1)^j e_(i-k)) modulo m^r.
```

No target integrality is assumed. At b=1,D>0, any strictly smaller
positive integer vector n_i<x_i must have a nonpositive a_i somewhere.
Otherwise a_i>=1, and the positive cyclic inverse would give
H=L^(-1)(2^S*a)>=L^(-1)(2^S)=C, contradicting n<x.
Thus a smaller integer quotient cannot supply the positive-forcing
majorization shortcut. Signed profiles remain possible and need their
own rank test.

On the thirteen retained sources plus the ordinary fixed cycle there
are 138 quotient vectors, eleven legal vectors and nine profiles counted
by source. Seven descending pairs pass the complete signed replay, all
already in the forty-nine-pair coupled-profile family. Two legal positive
forcing quotient vectors occur at b=2617, where positive forcing can be
smaller than b; this does not contradict the unit-forcing obstruction.

## Local binary quotient graphs

At multiplier 3 and fixed r, the preceding-row residue depends on r
previous letters. Each a_i depends on the block
(e_(i-r),...,e_i). Remove blocks with a_i=0 and join overlapping blocks
exactly when

```text
e_i+nu_2(a_(i+1))-nu_2(a_i)>=1.
```

Recurrent strongly connected components therefore check every possible
period at that fixed precision. A graph cycle is only a locally
compatible word; actual ordinary integrality still requires its full D.

At r=1, floor rounding has a_i=2-e_(i-1), so only all-1 words avoid
zeros. Nearest rounding has a_i=2(e_(i-1)-e_i), so only alternating
words avoid zeros; both cases have D<0. Ceiling is legal only without
adjacent 1s and gives the preceding rotation. At r=2, the floor and
nearest recurrent components forbid adjacent 2s, so A/K<=3/2 and D<0.
The sole nonconstant positive-density ceiling component is

```text
112,122,221,211,222,
coefficients 2,2,-1,-2,1; valuations 1,1,0,1,0.
```

Its words have every 1-run of length two and every 2-run of length at
least two. This supplies the shape of
[[theory/g0_cycles/L2663_paired_one_run_descent/_index|the exact paired-run multiplier]],
which itself no longer needs the quotient condition min x_i>9.

The complete r=3,4 graphs include rotation components and formal
nonrotation profiles, without a general global admission or rank law.
For example the r=4 ceiling graph allows e=(1,2,1,2,2,2,2,1), whose
profile raises the rational maximum from 32863/1631 to 33343/1631.
This denominator-1631 word is not an ordinary integer source.

The [[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|evidence owner]]
retains all graphs, fixed sources and exact checks. The next unsolved
input is a source-conditioned profile whose full residual meets the
[[research/g0_cycles/trace_integrality/cofactor_slices/coupled_repair|literal coupled-height and rank conditions]],
including singular source support. Local legality alone does not supply
that input.
