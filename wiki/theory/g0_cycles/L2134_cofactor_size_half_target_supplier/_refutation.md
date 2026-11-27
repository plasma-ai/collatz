---
name: theory/g0_cycles/L2134_cofactor_size_half_target_supplier/_refutation
desc: "A denominator-24917 source has ordinary sum and minimum above nine, while all 5005 half words fail integrality."
tags: []
sources: []
created: 2026-10-27T04:08:23Z
updated: 2026-10-27T04:08:23Z
---

# theory/g0_cycles/L2134_cofactor_size_half_target_supplier/_refutation

***

Take the positive exponent word

```text
w=(1,1,1,1,1,1,1,3,5,1,1,1,1,1,2,3,1,1,3,2),
t=10, a=16, D=6487, M=124585=5*24917, p=24917.
```

The letter 5 occurs exactly once, so w is primitive. Trial division
through 157 verifies that p is prime. The rational cycle is defined
at every phase by the rotated numerator rho divided by DM. Its
exact reduced denominator is p, its minimum is 240235/24917>9,
and 3^10<2^16<4^10. At the displayed cut the coupled coordinates are

```text
S=(30,46,70,106,160,241,363,549,207,39),
p*U=(1888,2832,4248,6372,9558,14337,9047,-73639,-49417,-10823).
```

All S phases are integers; the second half repeats them. For the
actual half heights and normalized exponents, put

$$c_j=3^{t-1-j}2^{\sum_{i<j}\alpha_i},\quad
F=\sum_{j<t}c_j(1+2^{H_j}),\quad
g=\sum_{j<t}c_j\operatorname{sign}(h_j)(2^{H_j}-1).$$

The exact values are F=194610=D*30 and g=9440=5*1888.
The height is nonconstant. Since x_0 has reduced denominator p
and full denominator DM, D(M/p) divides rho(w). Thus the
cofactor condition is nonvacuous: the factor 5 is already present.
Every U phase has exact denominator p. The source is rational,
not ordinary at unit forcing.

It remains to exclude every possible half target. Every positive
ten-letter word of total sixteen corresponds to choosing nine cuts
among the fifteen internal positions of sixteen. There are
binomial(15,9)=5005 such compositions. The evidence evaluates rho
exactly on all of them; none is divisible by 6487. This is a
complete finite check of the claimed conclusion for this instance.
It uses neither a literature cycle bound nor a restricted target
ansatz. The positive rational solution for any such word starts at
rho(v)/6487, so ordinary closure would require precisely the
divisibility that was excluded.

For reproducibility the evidence implements rho by starting with
r=0 and A=0, then replacing r by 3r+2^A and A by A+v_i at
each letter. The cut construction covers each positive composition
exactly once. It also reconstructs every source phase as a fraction,
checks all literal transitions, S and U recurrences, the exact
minimum, the cofactor and primitivity. All checks use integers and
fractions and remain active under Python optimization.

A smaller witness shows the same issue under the weaker lower
bound x_i>1:

```text
w=(1,1,2,2,1,1,3,3), t=4, a=7,
D=47, M=209=11*19, rho(w)=11609=47*19*13,
x=(13,25,43,35,29,49,79,31)/11,
S=(5,9,15,6), U=(-3,1,7,4)/11,
alpha=(1,1,3,2), H=(1,1,1,0), F=235, g=-57.
```

All twenty positive four-letter words of total seven fail the
target congruence modulo 47. Scaling by 11 makes the source
ordinary at forcing 11; coprimality of 11 and 47 leaves the half
cell empty. This smaller witness is supplementary and does not
satisfy the stronger bound x_i>9 in the claim.

Both examples leave the full ordinary-U premise available to the
original unit-source selector. They refute neither that selector
nor every possible prime-specific or stronger lattice estimate.
