---
name: theory/g0_cycles/L9055_inserted_run_descent/_proof
desc: "A common multiplier61 gives strict literal descent for padded lone ones and long two insertions."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9055_inserted_run_descent/_proof

***

Put phi(x)=(61x-100)/81. Each substitution satisfies
T_target phi=phi T_source and preserves K,A separately.
The token C has fixed point -5 and commutes with phi. For the one
insertion, N(11212)=251, N(11311)=331 and D=-115, so
81*331=61*251-100*(-115).

For the unbounded two-insertion family put z=(3/4)^j. Direct composition is

$$T_{2^jC^2}(x)=\frac{83}{32}+\frac{81}{64}z(x-1),$$

$$T_{2112^{j-2}114}(x)=\frac{23}{32}+\frac{3}{64}z(27x+13).$$

Substitution of phi proves the identity for every j>=2, not just a
finite test range. Concatenation cancels all internal copies of phi
and gives the full numerator identity in the statement.

The token savings in b are zero, one and two, respectively. A positive
source cannot contain only C and 1C^2: their A/K are at most 3/2 and
2^(3/2)<3. Thus at least one two-insertion token occurs, and the target
has strictly fewer letters above one. It is a positive literal word in
the same positive-D cell.

Modulo D the smooth denominator 81 is a unit. Factoring G from the
numerator identity gives the exact gcd G*gcd(61,D/G). In particular
ordinary closure transfers on the entire D, hence at every rotation.
The source is binary and contains a one, so A<2K; the target cannot
represent the positive unit cycle. On one primitive source turn, a
shorter target root strictly lowers A-K; an equal-length root has
smaller b. A repeated state path is not a substitute for that turn.

The compatible formal entry, exit and one-return equations are witnessed
by M=211, Q=114 and R=11311, with slopes 61/81 and 61/64. The exit
equation is T_Q(1)=-5+6*(61/64); it is an affine equation, not an
assertion that Q is the exact odd itinerary of 1. The resulting two-run
core requires j>=2. At j=1 the virtual point -527/81 follows exact
exponents 22123 to -1, so it cannot reach -5. This refutes an entry/exit/
return incompatibility claim but does not decide the all-j insertion
question. The full identities use the positive unit-three coefficients;
they do not transfer unchanged to multiplier five.
