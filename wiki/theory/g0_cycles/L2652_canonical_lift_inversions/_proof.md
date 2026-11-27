---
name: theory/g0_cycles/L2652_canonical_lift_inversions/_proof
desc: "Canonical exponents stay binary at every ordinary height; integer numerator inversions have an exact dyadic defect. Argument and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2652_canonical_lift_inversions/_proof

***

The canonical band is M/2<Z_i<=M, and

    2^v_i*Z_(i+1)=3Z_i+b*2^h_i=Z_i*(3+b/x_i)<4M.

If v_i<=0, its next lift exceeds 3M/2 and leaves the band. If
v_i>=3, its next lift is below M/2. Hence v_i is 1 or 2.
The hypothesis m>b is used explicitly. At forcing b=31 the cycle
(13,35,17,41,77,131,53,95,79,67,29,59) has m<b and includes
canonical exponent 3; it is not a control satisfying that hypothesis.

For the inversion assertion, N=3Z+2^h>N'=3Z'+2^h' forces h>h'.
Writing Z=2^h*x, Z'=2^h'*y gives

    d=y-2^(h-h')*x>0,   d odd,
    N-N'=2^h'*(2^(h-h')-1-3d).

Thus 3d<2^H-1 and H>=3. On an actual cycle, equal numerators
are also impossible: equal canonical exponents repeat a successor,
and unequal exponents put two successors at a ratio at least two,
outside the strict canonical band.

Using y=2^H*x+d gives

    3y+1=2^H*(3x+1)+(3d+1-2^H).

Here 0<3d+1<2^H, so c=nu_2(3d+1)<H. Divide by 2^c and
substitute 3x+1=2^a*x' to obtain the asserted pair recurrence.
Its error d' is negative and integral; H'=H+a-c>=2.

The odd trajectory of 27 has maximum 3077 and contains both 5 and
161. Their canonical heights and lifts are (9,2560) and (4,2576).
Their numerators are 8192 and 7744, in reversed order. Both canonical
exponents to the next states are two, giving lifts 2048 and 1936.
The odd successors are 1 and 121, so H'=7,d'=-7. Exact trajectory
regeneration checks the witness. Integrality of a single orbit segment
therefore does not eliminate inversions or contract a positive defect.

The unresolved global input is whether closure and least original
rank force coalescence or a lower integral return from such a pair.
No periodic-source exclusion follows just from the local recurrence.
