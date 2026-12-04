---
name: theory/models_computation/L7975_finite_quotient_shadow_obstruction/_proof
desc: |
  A complete five-state congruence policy lifts every finite phase word and has positive return drift incompatible with an infinite integer path.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/L7975_finite_quotient_shadow_obstruction/_proof

***

Use the maps and digit sets of
[[theory/models_computation/L7972_native_a_return_maps/_index|L7972]].
The following states specify the current integer residue modulo81.
The correction on each edge is the numerator correction in
\(Qz'=pz+c\).

| State | Residue | U successor, correction | V successor, correction |
|---|---:|---|---|
| A |10| C,1 | E,4 |
| B |71| C,-1 | E,-4 |
| C |27| absent | D,0 |
| D |11| A,2 | absent |
| E |9| B,0 | absent |

An edge from residue a to residue b is compatible precisely when
\(b\equiv(pa+c)/Q\pmod{81/Q}\). Direct substitution verifies each
displayed edge. Whether a native edge admits the quotient representation
in the statement depends only on z modulo3Q: translating z by3Q
translates its quotient sources by Q and quotient targets by p.
The two possible quotient-source sets for the displayed residues are
small enough for direct inspection; substituting their native images
shows that all seven edges have no quotient shadow. The
[[research/record_depth_duality/evidence/_index|exact policy checker]] performs
these complete residue checks as well.

For completeness, the quotient sources for residues10,71,27,11,9 are
respectively {3,4}, {23,24}, {9}, {3,4}, {3}. For the displayed U edges
all these source quotients fail the U guard. On the V edge from10,
only quotient4 is native and its image5 differs from the required4;
on the V edge from71, only quotient23 is native and its image27 differs
from the required28. Quotient9 fails the V guard at state C.

Every word avoiding VV and UUU has a policy path. Start in D for an
initial U or C for an initial V, and use the table. At A or B either
letter is permitted; a U forces the next letter V through C, while
a V forces the next letter U through E. The true phase language avoids
VV and UUU, so this covers every finite true-phase word.

## Coherent positive integer lifting

After a prefix write \(z_j=(P_jz_0+C_j)/Q_j\), where P is a power
of2 and Q a power of3. Requiring the prescribed final state residue
\(a_j\) modulo81 gives exactly one initial class

\[
 z_0\equiv(a_jQ_j-C_j)P_j^{-1}\pmod{81Q_j}.
\]

The next edge's compatibility congruence guarantees that its new initial
class reduces to the old one. To see this directly, varying an initial
representative by81Q_j varies its next image by
\(81P_{j+1}/Q_{\rm edge}\). Modulo81 this covers exactly the residue
class modulo \(81/Q_{\rm edge}\), since \(P_{j+1}\) is a unit modulo3.
Induction retains every earlier residue and native guard. After the whole
finite word is fixed, add a sufficiently large positive multiple of the
final modulus. All values then exceed2, since each affine slope is
positive. This chooses one ordinary integer for the entire finite word.

Infinite compatible residue lifting gives at most a3-adic candidate.
It does not justify choosing a single positive ordinary integer for all
lengths. Indeed the next argument rules that out for this policy.

## No infinite positive integer path in the policy

After four letters, the state is a fixed function of the last four:

    UUVU -> A; VUVU -> B; UVUU -> C; VUUV -> D; UVUV -> E.

Thus the correction depends on those four letters and the current letter.
By [[theory/models_computation/L7974_finite_phase_memory_boundedness/_index|L7974]],
an infinite integer path in this policy would be bounded.

At the VU boundaries, the state is A or B. The next complete return is
either L=UVU, ending at A, or S=VU, ending at B. Put
\(h_A=0\), \(h_B=1/4\), and \(Y=z-h_{\rm state}-3\).
Composition of the displayed affine edges gives, for either entering state,

\[
 L:\quad Y'=\frac{2048}{2187}Y+\frac{325}{2187},\qquad
 S:\quad Y'=\frac{256}{243}Y+\frac{41}{972}.
\]

The phase multiplies by the same slope. Hence Y/t increases by at least
\((3/4)(41/972)>0\) at each return. There are infinitely many returns,
each of length at most3. Since \(1\le t<4/3\), the ordinary values
are unbounded, contradicting L7974. This proves the last assertion.

The argument is author-recorded. The finite policy tests exhaust all
allowed words through length10 and all true phase factors of lengths
4,8,16,32,64, with coherent positive lifts. The exact affine return formulas
and all quotient failures are checked. The infinite assertions follow
from the written induction and L7974, not from finite samples.
