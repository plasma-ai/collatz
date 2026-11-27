---
name: theory/g0_cycles/L2291_nonsparse_circuit_certificate/_proof
desc: "Four rational states have a strict integer-kernel certificate although every pair and canonical triangle passes."
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T21:35:00Z
---

# theory/g0_cycles/L2291_nonsparse_circuit_certificate/_proof

***

The four odd localized rational states have reduced denominator five
and numerators prime to six. Their ordinary binades give
l=(1,2,4,8) and u=(731,794,892,1048)/5 in [128,256).
For a nonzero rational z, N(z)=|z|*|z|_2*|z|_3 is obtained by removing
all factors of two and three from its numerator and denominator.

The six norms of odd-coordinate pair differences, in lexicographic
index order, are (167/5,127/5,5,29/5,133/5,23/5).
For each triple in increasing u order, divide
(l_j-l_k,l_k-l_i,l_i-l_j) by its gcd. The four resulting values for
(0,1,2), (0,1,3), (0,2,3), (1,2,3) are respectively
(28/5,124/5,176/5,8), with norms (7/5,31/5,11/5,1).
All exceed or equal one.

The coefficient vector c=(-6,13,-9,2) is primitive and satisfies
sum(c)=sum(c*l)=0. Direct substitution gives sum(c*u)=4/5 and
N(4/5)=1/5. In fact it is nine times the first triangle value minus
twice the second: 9*(28/5)-2*(124/5)=4/5. The coefficient identity is
the same one, not just an accidental equality of these values.

None of the four literal odd successors of x_i is in this set; they
are respectively (1099,299,337,199)/5. Thus the construction does not
respect cyclic 3x+1 rows. It isolates the exact missing input in a
compression argument that uses only the kernel and its value ideal.
