---
name: theory/g0_cycles/L2599_ordered_rank_carry_refinement/_proof
desc: Actual rank order determines a minimal residue lift, bounded threshold increments and commuting exact row updates, with integrality as the zero boundary.
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T18:40:00Z
---

# theory/g0_cycles/L2599_ordered_rank_carry_refinement/_proof

***

Write E=sum e_i and D=2^E-m^K. The homogeneous recurrence
2^e_i*v_(i+1)=m*v_i has a nonzero solution only if 2^E=m^K,
which is impossible for odd m>=3. Thus A is nonsingular. Unrolling
the inhomogeneous rows shows that the denominator q divides abs(D).
In particular q is prime to 2*m. A rational number whose denominator
is prime to M has its usual well-defined residue modulo M.

Let r_i in {0,...,M-1} represent y_i. In actual increasing order set

    h_sigma(0) = r_sigma(0)+M*ceil((L-r_sigma(0))/M),
    h_sigma(j+1)-h_sigma(j)
      = the least positive residue of r_sigma(j+1)-r_sigma(j) mod M.

A zero difference of residues has least positive representative M.
The first entry lies in [L,L+M), and every adjacent gap lies in
(0,M]. An induction in rank proves coordinatewise minimality: any
other admissible first entry is at least this one; after a fixed
predecessor, any admissible positive gap is at least the displayed
gap. Both profiles have the same coordinate residues, so the induction
continues. This also proves uniqueness.

For clarity, the single lower bound at i is the least integer at
least L in class r_i. The pair lower bound for y_i<y_j is the least
positive integer in class r_j-r_i. Put d=y-h. Selecting the least
single and the adjacent pair bounds shows necessity of

    d_sigma(0)>=0,
    d_sigma(j+1)-d_sigma(j)>=0 for every adjacent rank.

Conversely these conditions give y_i>=h_i at every rank. Each h_i
is an integer at least L in its required class, so every single
bound holds. A sum of positive adjacent h gaps is a positive integer
in the required longer-pair class. The corresponding y gap is at
least this sum, hence at least that pair's least positive bound.
Thus the conditions are also sufficient. The test needs sorting and
one scan, rather than an enumeration of all pairs.

The same integer h_i appears in its incoming and outgoing rows.
Since h=y modulo M and A y=c*1, every entry of A h-c*1 is a
multiple of M. Consequently k=(A h-c*1)/M is integral and

    y-h = -M*A^(-1)*k.

Now refine the modulus by p=2 or p=m. Modulo two, A is minus the
odd scalar m on the diagonal, so the unique digits solving
A b=-k are

    b_i=k_i mod 2.

Modulo m, A is the cyclic shift with invertible coefficients
2^e_i. The unique digits are

    b_(i+1)=-2^(-e_i)*k_i mod m.

Primality of m is not required for this invertibility. Define t
by the first digit and the least nonnegative adjacent digit
differences, as in the statement. Then t_i=b_i modulo p, and

    h'=h+M*t,
    A h'-c*1=M*(k+A*t)=p*M*k'.

The integer k' exists by the digit congruence. Moreover
(y-h)/M has denominator prime to p and solves A((y-h)/M)=-k.
Invertibility of A modulo p therefore gives
(y-h)/M=b modulo p. Hence h'=y modulo p*M; the row congruence
has selected the actual refined classes, not independent edge classes.

The first entry of h' lies in [L,L+p*M). Every new adjacent gap
is an old gap in (0,M] plus M times an integer in {0,...,p-1}.
It therefore lies in (0,p*M] and is the least positive representative
of its refined class. These two properties prove that h' is exactly
the minimal lift at p*M. The coefficients of t in the basis
consisting of the all-ones vector and the upper-rank threshold
indicators are all between zero and p-1. Their selection depends
on the whole rank order and the current shared-row residual.

Doubling then multiplying by m and multiplying by m then doubling
both give the unique minimal lift modulo 2*m*M. Thus their h and
k agree. In terms of selected increments, the stronger identity is

    t_2+2*t_(m after 2)=t_m+m*t_(2 after m).

This is equality of the actual vectors, not just a moment projection.

If y is integral and its minimum is at least L, each single and pair
bound is sound and passes. Once M is larger than y_sigma(0)-L
and than every adjacent y gap, the first y value and all its gaps
are already the unique minimal representatives, giving h=y and k=0.
For K=1 the gap condition is empty. Conversely k=0 gives A h=c*1,
so nonsingularity forces h=y and y is integral. Zero is absorbing:
its digit vector and threshold increments are all zero.

One exact invariant states the remaining limitation. In the finite
group Z^K/A Z^K, the row update gives p*[k']=[k]. In the unit case
at M=2, 2*[k_0]=-[1]. The group has order abs(D), prime to 2*m,
so both refinements multiply classes by units. The order of [1]
is the least positive integer a for which a*A^(-1)*1 is integral,
namely q. Thus q>1 prevents zero by this invariant, while q=1
permits it. The group forgets the actual rank order. It does not
prove q>1 for the nontrivial ordinary domain.

The construction works on the multiplier-five and negative-unit
integer controls as well, and they reach zero. Offset-q integer
clearings use c=q in the residual, whereas their normalized unit
sources use c=1 and have changed integrality. The trivial ordinary
source uses L=1 and is zero from the start. None of these cases
is excluded by this theorem.
