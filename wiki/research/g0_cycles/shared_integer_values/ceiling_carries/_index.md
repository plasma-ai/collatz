---
name: research/g0_cycles/shared_integer_values/ceiling_carries
desc: Closed ceiling order gives uniform carry integrality tests; literal non-return remains open.
tags: []
sources: []
created: 2026-10-28T02:14:50Z
updated: 2026-10-28T02:16:03Z
---

# research/g0_cycles/shared_integer_values/ceiling_carries

[[research/g0_cycles/shared_integer_values/_index|..]]

[[research/g0_cycles/shared_integer_values/ceiling_carries/evidence/_index|evidence/]]: Exact replay of ceiling criteria, critical carries, residue trees and physical controls.

***

These are author-recorded arguments and finite tests. L526 remains open.
No independent verification or new claim tier is asserted.

Let (Mx)_i=b_i x_(i+1)-a x_i, where a is positive odd, b_i are positive
powers of two, and D=product(b_i)-a^K>0. Its inverse is strictly positive.
Write sigma for legal stabilization and Z for the greatest nonnegative
integer closed ceiling orbit z_(i+1)=ceil(a z_i/b_i). Such orbits form a
finite chain: order propagates, and z<=M^-1(b-1).

For integral q>=0 with Mq>=0, least action shows that M^-1 sigma(Mq)
is the greatest closed orbit below q. Indeed the stabilizing odometer u
is at most q; comparison with each admissible q-v gives q-u>=v.
Put x_base=M^-1 1. Since b-1=M1+(a-1)1, Z<=1+(a-1)x_base.
For positive integral x=M^-1 F with integer F>=1, this implies Z<=a*x.
Thus for every m>=a coprime to D, x is integral if and only if
sigma(mF)=MZ. The reverse implication uses that the denominator divides
odd D. In particular ceil(log_2 a) doublings always suffice.

When a=3 and F is not the all-ones vector, the integer vector
delta=2x+1-Z satisfies M delta=2(F-1)+(b-1-MZ)>=0 with a strict coordinate.
Strict positivity of M^-1 gives delta>=1, so Z<=2x. For
h_0=sigma(F), h_(j+1)=sigma(2h_j), integrality is therefore equivalent
to h_2=h_1. Conversely equality implies 2x is integral by the odometer
identities. For F=1, use h_3=h_2: the one-state trivial source has
h_0=1,h_1=2,h_2=3 and disproves the shorter forward implication.

For the cell (K,E)=(47468,75235), balanced epsilon and
F_i=1+1_{i in {1,5,6,11}}, the actual two carries differ, giving a proper
true divisor without assuming primitivity. Three unmarked rows have their
two odometer forcings (2,0),(2,-1),(2,-2). A literal remainder from an
integer combination with coefficients A,B would require
1-2A,1-2A+B,1-2A+2B all positive powers of two. No three distinct powers
of two form an arithmetic progression; B=0 and then A=0. This obstruction
is scoped to those two carries, not arbitrary adaptive constructions.

The literal equation is b_i x_(i+1)=3x_i+lowbit(x_i). Exact residue trees
exclude normalized heights H<=3 in the stated cell only. Cutting at a
maximum height bounds the original odd seed by max(M^-1 1) and gives
S_j<=ceil(Ej/K), retaining exact closure. The uniform supplier is open.

For a word put C=sum_j 3^(K-1-j)2^S_j and Q=2^(E+1). Its least positive
odd integer lift is r=C D^(-1) mod Q. Its actual endpoint r' obeys
C-Dr=Q Delta, Delta=(r'-r)/2, hence gcd(D,C)=gcd(D,Delta).
The desired strict inequality r>C/D is sufficient for non-return but
unproved for all cap-admissible words. The prefix bound alone cannot
supply it. The word 1^4 2^6 closes rationally at 7789/499; its integer
lift 71199 reaches 64153 and has divisor 13. Removing the prefix caps
is false even for integer seeds: 257 reaches 263 in 17 odd steps with
total exponent 27. All signed and changed-forcing controls remain closed.

The evidence entry point regenerates 480 criterion cases, 300 tree/brute
comparisons, physical controls, the explicit critical ceiling comparison,
critical legal carries, the H<=3 trees and the bounded endpoint searches.
The latter searches are calibration, not a uniform proof. Default execution
includes the expensive critical reconstructions; --quick explicitly omits
the critical carries and height census. C++17 and Python are required.
All binary products live in a temporary directory and are removed afterward.

The retained helpers contain assertion checks; the entry point starts fresh
Python processes without optimization, including when its own caller uses
-O. Cached success files are not read. Detailed ongoing mathematical notes
are not prerequisites for running this evidence.
