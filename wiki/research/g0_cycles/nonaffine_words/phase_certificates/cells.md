---
name: research/g0_cycles/nonaffine_words/phase_certificates/cells
desc: "Five unit terms admit an exact real and 3-adic cell consumer, but source-forced overlap remains open."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/phase_certificates/cells

***

For positive phase numerators C_i, full divisor D and q=3^p, partition
positive sums by

    cell_p(S)=(S mod q, floor(S/(qD))).

A common cell for S=C_i+C_j+C_k and T=C_u+C_v implies q|(S-T)
and |S-T|<qD. The difference is odd and nonzero, so its core6 is
strictly below D. All five coefficients and the selected unit depth
are paid explicitly. This is a consumer, not a distribution theorem.

For the small-weight counterexample of L11685, among the 64 lowest
phases there are 2080 unordered pairs and 45760 unordered triples,
with repetitions allowed. For p=0,1,2,3,5,8,12 the exact numbers of
triples whose cell meets a pair cell are 7,9,6,7,7,14,10. For example,

    C_3705+C_3586+C_3610-C_3683-C_3731

has v2=v3=0 and absolute ratio to D approximately 0.1373273455.
The combination

    C_3705+C_3633+C_3708-C_3713-C_3691

has v2=0, v3=2 and core/D approximately 0.05357892255. Exact
integer inequalities establish both certificates. The unit trinomial
counterexample also has the five-term certificate
C_3704+C_3736+C_3708-C_3586-C_3693, with no removable unit factors.

A tuple count is not the number of occupied cells. For p=0 the
small-weight test has 2078 occupied pair cells and 45455 occupied
triple cells; their observed intersection is not an elementary
pigeonhole consequence of the formal counts.

There is an exact ordinary boundary. If C_i=D x_i with x_i positive
odd integers, write S=D s and T=D t. Equal residues imply s=t mod q,
since D is a unit modulo q. Equal real cell coordinates put s,t in
the same interval of q consecutive integers. Hence s=t, impossible
because s is odd and t is even. Thus every ordinary source has the
two cell sets disjoint for all p. A 3x+1-specific source theorem
forcing their intersection would prove exclusion by contradiction;
no such theorem is supplied by generic counts or parity.

The same proof uses q=m^p for multiplier m, stripping only 2 and m.
The positive 3x-1 cycles through 5 and 17 and 5x+1 cycles through 13
and 17 have disjoint cells in the retained tests, using each actual
full divisor and its own multiplier prime. In particular the 5x+1
tests retain divisor 3 and use q=5^p. The abstract integer set
{330751(6i+1): 0<=i<64} also has disjoint cells at D=1 and q=3^p,
despite its large minimum,
oddness and prime-to-three elements. This last set is not a Collatz
source; it only refutes an inference from those generic conditions.
The live question is a quantitative intersection bound using the
actual phase recurrence while paying support and coefficient heights.
