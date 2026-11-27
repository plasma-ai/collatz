---
name: research/g0_cycles/shared_integer_values/closed_subsolutions/literal_descent
desc: >-
  Literal-power remainders preserve integer cycles and can lower the original
  maximum, but the tested floor corrections do not supply them uniformly.
tags: []
sources: []
created: 2026-10-28T00:02:33Z
updated: 2026-10-28T00:02:33Z
---

# research/g0_cycles/shared_integer_values/closed_subsolutions/literal_descent

This is the alternative consumer for the
[[research/g0_cycles/shared_integer_values/closed_subsolutions/_index|closed-subsolution construction]].
The implication below is proved; its universal supply hypothesis is open.
The
[[research/g0_cycles/shared_integer_values/closed_subsolutions/evidence/_index|evidence]]
retains a real literal return and the finite failed correction windows.

## Integral literal-return implication

Normalize a positive literal source as in
[[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]],
so that Mx=f, f_i=2^r_i with r_i>=0, x_i=f_i y_i, and
(Mx)_i=2^epsilon_i x_(i+1)-3x_i. Suppose an ordinary integral vector
u has

```text
f'=f-Mu,       f'_i=2^s_i, s_i>=0,
e'_i=epsilon_i+s_(i+1)-s_i>=1.
```

Then x'=x-u=M^(-1)f'>0, because the cyclic positive-D matrix has
a positive inverse. Define y'_i=x'_i/f'_i. Substitution gives
3y'_i+1=2^e'_i y'_(i+1), including closure. The total exponent is
still E, because the changes telescope.

If the original y is an ordinary integer source, x' is integral and
y' is dyadic. Its closed affine equation also expresses each y'_i as
an integer divided by D=2^E-3^K, an odd number. Thus y' is an ordinary
integer source. The positive recovered labels ensure odd values: an
even y'_i would make 3y'_i+1 odd. This transfers integrality from the
same original integer cycle, rather than inserting a separately
integral matching.

If also max(y')<max(y), a least-maximum nontrivial integer source
would give a contradiction. Indeed the original minimum at least
three implies E<2K by multiplying 2^e_i=3+1/y_i<4. A returned unit
cycle containing one consists entirely of ones, and would require
E=2K, so this return cannot be trivial. Repeated words in the return
cause no difficulty: their primitive component still has smaller
maximum. A sufficient, stronger rank condition is u_i>0 and f'_i>=f_i
at every phase; then y'_i=(f_i y_i-u_i)/f'_i<y_i.

This implication does not construct u. The finite real returns in
[[theory/g0_cycles/L2496_literal_global_return/_index|L2496]]
show that it is not forbidden merely by preservation of the true divisor.
Existence on every unknown nontrivial integer source remains the gap.

## Exact correction-window tests

Seed u using the greatest ordinary floor-cycle of the critical
(47468,75235) source defined on the parent page. First try ordinary
integral unbalanced subtractions z_i-d_i, with 0<=d_i<=W. A cyclic
finite-state solver requires the new forcing to be a positive power
of two and every recovered label to be positive. A state remembers
the correction and the preceding forcing exponent; composition around
the full word requires the initial state to return to itself. Thus
the last label and the closing edge are checked.

The repair first uses the correct balanced integer lattice
u_i=f_i z_i-d_i. This includes half-integral literal subtractions at
marked phases. The second repair removes f'_i>=f_i, leaving the
actual maximum comparison for any surviving candidate. The finite
tests give:

| Lattice and restriction | Widths W | First empty phase, indexed from zero |
| --- | --- | --- |
| Unbalanced integral, remainder at least one | 0,1,2,4,8,16 | 0,0,2,2,5,8 |
| Balanced integral, f'>=f | 2,4,8,16 | 2,2,6,8 |
| Balanced integral, arbitrary positive powers | 2,4,8,16 | 2,2,16,19 |

No candidate survives any listed window, even before a final maximum
test is needed. This excludes those specific seeds and windows only.
It does not exclude a wider correction, another seed, or a construction
that uses the original source's integrality.

At width zero the same solver retains the genuine closed return

```text
old e=(2,5,1,1,1,1,1,1), f=(1,1,8,8,4,2,2,1), D=1631,
u=(13,9,6,12,10,8,12,9), f'=(4,4,2,4,2,2,2,2),
new e=(2,1,2,1,2,1,2,2),
max(y)=12889/233, max(y')=4201/233.
```

Every returned row and the equality to the new closed numerator are
checked. This is calibration on a rational source, not an integer
cycle exclusion. The missing input is an integer-specific admissible
u with strict original maximum decrease; larger finite windows alone
do not constitute that input.

## Signed least-residue carries

A second possible constraint comes from carrying the same source
through its least dyadic residues. Put

```text
Q=2^E, rho_i=N_i D^(-1) mod Q,       0<=rho_i<Q,
t_i=(N_i-D rho_i)/Q,
m_i=(2^e_i rho_(i+1)-3rho_i-1)/Q.
```

The numerator recurrence proves the exact integral relations

```text
2^e_i t_(i+1)=3t_i-Dm_i,       -2<=m_i<=2^e_i-1.
```

The range follows from 0<=rho_i<Q and integrality of m_i. It is
not a nonnegative range: e=(1,1,3) gives rho=(23,19,29) and
m=(-1,0,3). On the actual critical word the counts are

```text
m=-2:5565, -1:11056, 0:13720, 1:10244, 2:4615, 3:2267, 4:1.
```

The constructor transports one initial residue at precision 2Q^2
through every actual row, rather than selecting unrelated phases.
Divisibility and the final residue are checked exactly. If all m_i
vanish, the homogeneous closed equation gives D*t_0=0, hence all
t_i=0 and y=rho is integral. Conversely an integral source whose
values are all below Q has m=0. This is a recognition identity.
A positivity estimate based on m>=0 is false, while a useful estimate
retaining both signs is unproved here.

The two live supplier questions are therefore explicit: extract an
admissible literal-power return from actual integer-source carry
constraints, or couple the signed carries to the quantized prefix
losses to force a strict true-divisor bound. Neither bridge follows
from the identities alone. The critical first tests and the shallow
countermodels specify what a proposed bridge must handle.
