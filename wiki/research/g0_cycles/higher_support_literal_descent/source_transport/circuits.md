---
name: research/g0_cycles/higher_support_literal_descent/source_transport/circuits
desc: "Three disjoint commutators give an explicit full-D lower literal return on five actual odd phases."
tags: []
sources: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/circuits

***

For disjoint adjacent shortcut-bit swaps, each local block preserves length
and number of odd steps. After choosing a cyclic cut outside the swapped
pairs, their carry defects add with no interaction terms. This is the local
commutator law of L2575. A 10->01 atom at position i contributes
`+2^i*3^(number of later ones)`; 01->10 has the negative of that value.
For an ordinary source, total defect divisible by **the entire D** proves
target admission. All word rows and the seam still have to be evaluated;
cyclic maximum and primitive period are separate checks.

Take the primitive source and source phases

    w=(1,1,3,1,2), bits=11100110, (K,A)=(5,8), D=13,
    x=(331,503,761,287,437)/13.

Swap the disjoint pairs starting at bit positions 2,4,6. The new bits are
`11011001`, with target word v=(1,2,1,3,1). Its weighted defects are

    36, -48, 64;          36-48+64=52=4*D.

Hence the new root is `y_0=x_0+4` and the full target is

    y=(383,581,439,665,251)/13,
    2*y_1=3*y_0+1, 4*y_2=3*y_1+1, 2*y_3=3*y_2+1,
    8*y_4=3*y_3+1, 2*y_0=3*y_4+1.

Both periods are primitively five and `665/13 < 761/13`. This is a changed
literal return and a lower original maximum. The defect is nonzero over the
integers but zero modulo the full determinant, not merely one chosen factor.

The actual-boundary law gives a five-odd-phase certificate with all
coefficients nonzero:

    y_0=(-99*x_0+160*x_1+36*x_2+48*x_3-192*x_4)/13.     (C)

For completeness, before eliminating even boundaries, the three commutators
give

    36*(-3*X_2+X_3+2*X_4)
      +48*(X_4+X_5-2*X_6)
      +64*(-3*X_6+X_7+2*X_0)=52*b.

Here X_i are the actual shortcut source phases. Add `13*X_0`, substitute
the original even rows, and eliminate b using `b=2*x_1-3*x_0`; the result
is (C). Thus (C) is derived from actual incident equations, not a Bezout
representation chosen after seeing a seed. At general odd forcing b it
gives `y_0=x_0+4b` and the displayed cycles scaled by b. At b=13 both are
ordinary and their maxima fall from 761 to 665. At b=1 both are rational;
no ordinary nontrivial unit source is claimed.

This proves that restricting to two disjoint elementary commutators misses
a real full-D circuit, and that "rotations are the only zero defects" is
not a valid general limitation. It does not prove a uniform circuit supplier.

### Complete finite scope and a second repair

All primitive cyclic exponent words with K<=10, coprime counts and
`3^K<2^A<4^K` were enumerated once up to rotation: 13 cells, 8947 sources.
Each source is made ordinary for its own exact native offset
`b=D/gcd(D,C)`; 616 sources have nontrivial remaining native admission
modulus `gcd(D,C)>1`. Every two- and three-atom disjoint swap set was tested,
including seam-crossing sets after moving to a safe cut.

- Two atoms: 327640 operations, 327578 nonrotations, no nonrotation defect
  zero modulo the full D.
- Three atoms: 707816 operations, 707466 nonrotations, exactly two full-D
  zero operations, the two directions of the period-five pair above.
- Among sources with nontrivial native admission modulus, 118 sources
  have an accepted lower three-swap target and no accepted lower two-swap
  target in this elementary class.

For example `(1,1,2,1,3,3,2)` has D=6005, native forcing 1201 and native
admission modulus five. Swaps at 2,5,8 give total defect 1380, divisible by
five but not 6005; its native maximum drops from 5309 to 3905. This is a
repair of two-swap coverage at the native modulus, **not** a second full-D
unit example. The evidence retains eight exact examples and recomputes their
target rows separately in Python.

This finite census is for adjacent **single-bit** swaps. It does not cover
all swaps of arbitrary adjacent blocks. Nor does a finite search decide
whether a residue equality is "forced by an identity" in an unspecified
formal system. The exact algebra of the full-D witness supplies its identity;
the other numerical coincidences are not promoted to uniform identities.

All named ordinary controls were then tested with their actual forcing,
including their coprime totals. The elementary swap class has no accepted
lower target on minus5, minus17, five13, five17 or the least five-cycle;
the known broader constructors that descend from the nonterminal controls
remain valid. Negative conjugates fail the positive-target acceptance.
The raw offset-59 six-cycle has two accepted elementary operations, while
the least six-cycle and the eleven-cycle have none in this class. The
native eight-source has two accepted operations. The retained fifteen-source
has no accepted ordinary unit output among its 12 two-atom and nine
three-atom operations. None of these finite absences refutes the ordinary
unit supplier or justifies extending the conclusion to all block circuits.

The [[theory/g0_cycles/L2575_literal_boundary_gluing/_index|actual-boundary identity]] is the consumed commutator law. The [[research/g0_cycles/higher_support_literal_descent/source_transport/evidence/_index|complete finite replay]] retains the witness and all declared controls.
