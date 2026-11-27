---
name: theory/g0_cycles/L2283_convex_return_completion/_refutation
desc: "A carry-77 false edge with guarded rational antecedents, and an integer-supported false moment-balanced self-loop."
tags: []
sources: []
created: 2026-10-26T16:17:53Z
updated: 2026-10-26T16:17:53Z
---

# theory/g0_cycles/L2283_convex_return_completion/_refutation

***

For a positive rational h with odd denominator, call h a hole at
scale H when 2^H<=h<2^{H+1}, h=3 modulo 4 (invert the denominator),
and 3h+1>=2^{H+2}. A literal rational path uses e=v_2(3x+1) at
each step. A first return has hole endpoints, no intermediate hole,
and every state below 2^{H+2}. These definitions retain all return
guards except ordinary integrality.

## Equal slopes do not complete a carry

At H=10 take the following two paths, with all numerators over 257:

| Exponents | Complete numerator path | Carry |
| --- | --- | --- |
| (1,1,2,2) | 362567, 543979, 816097, 612137, 459167 | 73 |
| (1,1,3,1) | 362807, 544339, 816637, 306271, 459535 | 89 |

Each path has exact prescribed valuations, hole endpoints prime to
three, no earlier old hole, and no top exit. Weight the first by 3/4
and the second by 1/4. The projected endpoints are ordinary holes
1411 and 1787, both prime to three, and

\[
 64\cdot1787=81\cdot1411+77,
 \qquad 77=(3\cdot73+89)/4.
\]

The positive four-step exponent words starting with 1 and summing to 6
are exactly
(1,1,1,3), (1,1,2,2), (1,1,3,1), (1,2,1,2),
(1,2,2,1), (1,3,1,1). Their carries form
{65,73,85,89,101,125}, which does not contain 77.
The actual path begins 1411,2117,397: its second exponent is 4.
This refutes the statement with complete finite inputs.

The failure is not already present in the shortest analogous test.
For K=3,E=5 with first exponent 1, the carries are 19,23,31, from
(1,1,3), (1,2,2), (1,3,1). Integral hole endpoints in
32y=27h+r force r=3 modulo 4; y prime to three forces r nonzero
modulo 3. In the interval [19,31] these filters leave exactly those
three carries. The corresponding source residues modulo 128 are
55,107,83 and reconstruct the exact words. The middle word occurs
as the actual first return 107,161,121,91 at H=6. Its successful
completion does not extend to four steps.

## Moment balance can fail even on ordinary edge support

At H=8 the ordinary first-return paths

\[
 379,569,427;\qquad443,665,499;\qquad467,701,263,395
\]

have weights 90/262,63/262,109/262. The weighted source mean and
target mean are both 431, an ordinary hole prime to three. But the
actual trajectory is 431,647,971,1457 and exits above 1024 before
returning. Equality of the first moments of the boundary does not
give equality of the actual source and target measures or a literal
self-loop. This example does not claim a common exponent total or
full-conductor equality across its component paths.

## The common-lattice repair restores the original condition

Suppose a rational cyclic configuration has every pairwise hole
difference in 4Z and contains a P edge y=(9x+5)/8. Then
y-x=(x+5)/8 belongs to 4Z, so x=32t-5 is an ordinary integer.
All its holes are therefore ordinary integers in the same residue
class modulo 4. Restoring this lattice condition does restore the
integrality lost above, but it is not a weaker convex substitute
for the original shared-source problem.

These are failures of relaxations, not exclusions of the control
maps or refutations of L526. Their carries use q=3,c=1 explicitly.
