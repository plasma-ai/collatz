---
name: research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence
title: "Exact evidence for branching specialization"
desc: "Portable linear and quadratic contacts, preserved original-bank roots, growing branch accounts, and exact conditional image certificates; no cofinal height conclusion is checked."
tags: []
sources: []
created: 2026-10-28T02:49:22Z
updated: 2026-10-28T10:22:16Z
---

# Exact evidence for branching specialization

[[research/spine_potential/g1_tower_kill_l527/branching_specialization/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/produce.py|produce.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

The dependencies are the repository Python environment, its shared
`Checker`, and Python-FLINT. Integer and rational arithmetic decide all
contact, norm, sign and integer-bank checks. The default runs the full
finite scope; allow a few minutes for the polynomial filter comparisons.
Failure produces a nonzero exit, including under `python -O`.
No saved success output is read.

`assets/homogeneous.json` retains 225 distinct full $(A,B)$ certificates
from saturated integer contact kernels. Eight are regular examples; all
209 observed exact original-bank zeros are included, even when $A_0=0$.
`assets/weighted.json` retains 45 unit-constant weighted certificates
and one additional logarithmic $\beta=2$ certificate, including nine
exact digit-bank roots and the opposite-sign critical ramp. The inputs
are complete mathematical witnesses, obtained by exact integer lattice
construction; replay does not require rerunning that search. Their source
kind, degrees, prescribed columns, polynomials, images and claimed contacts
are checked from the full coefficient recurrences, without hash pins.

The checker reconstructs every original convolution, evaluates each full
coefficient norm, removes the entire image gcd where appropriate, and
recomputes exact dyadic residuals. An alleged infinite contact is accepted
only when the known original integer bank is an exact root. Finite scope
is pinned by source and witness counts. No favorable guard removes a root
from the assets.

Additional legs reconstruct 16 restricted regular covering estimates,
then check 503 actual positive shortcut orbit segments and
1,855 finite witness-coverage inequalities, 9,990 ordinary progression
counts, complete logarithmic words through 256 runs, the sparse $-7$
control at four precisions, the nonnegative unit-pivot chain, actual
$3x+1$, $3x-1$, $5x+1$ cycles, $\Delta(7)=0$, and 15 cubic
precision/resultant instances. The theta legs reproduce the four common
Gaussian cases, four quartic trace cases, elementary product coefficients,
four direct-product Padé grids, three modular product checks and all 70
shift-filter rows stated on the [[research/spine_potential/g1_tower_kill_l527/branching_specialization/coupled_theta|coupled-auxiliary page]].

`assets/linear_contacts.json` retains eleven complete lists containing
257 linear relations, with all twenty-four exact bounded-digit bank
roots. The checker reconstructs every numerator and high contact row,
every literal image and norm, exact residual valuations, rank-two
image determinants and their finite-character precision bound.
No assertion that the lists generate a full saturated kernel is needed
or inferred by replay. A separate leg checks the discrepancy-basis
updates on all 1,024 binary prefixes of length ten and retains the
expected-dimension counterexample with reduced degrees seven and eleven.

`assets/quadratic_contacts.json` retains eleven lists containing 173
complete quadratic relations, including seventeen exact digit-bank
roots and forty-eight cycle-bank roots. Every coefficient of every
formal contact, literal norm, evaluated image, and finite dyadic
valuation is replayed. One hundred have a nonsquare discriminant at
$X=1$, certifying formal irreducibility only. Cubic-bank images are
checked against their exact nonzero resultant and conjugate norm;
constant-gap words retain their forced roots modulo the blocked primes.

`assets/adaptive_images.json` retains ten literal variable-prime
combinations and the deficient cycle family. Replay checks the three
input images, exact determinant, bounded odd prime, quadratic
nonresidue, balanced integer combination, full contact and cost, and
exclusion of every integer residue class. The displayed finite margin
bounds use integer power comparisons. The digit-bank cases pay their
actual bank-weighted ceiling. The inputs preserve the raw polynomials;
no favorable sieve discards an original root from the raw lists.

Two further legs reproduce the degree-seven formally irreducible
counterexample and all 6,001 coefficients through degree 6,000 of the
complete TM expansions at branch sizes $M=1,4,16$, including every
outer coefficient and every coordinate denominator/numerator charge.
The additional replay module is `util/contact.py`; it imports only
the retained source recurrences and the repository dependencies, never
scratch data or discovery state.

`assets/specialization_contacts.json` retains 66 complete bivariate
polynomials (50 mixed value-and-derivative contacts and 16 grouped-Newton
contacts), with all 21 exact original-bank roots, and 27 univariate
Newton certificates, with all five exact original-bank roots. Every
coefficient, image, literal cost, contact, leading valuation, scalar
content, and stated minimum is recomputed. The three displayed nonsquare
images retain their exact algebraic root denominators. No assertion that
these retained lists form a full lattice basis is needed or inferred.

`util/specialization.py` also reconstructs the two prescribed-support
integer banks at 128, 512, 2048 and 6000 bits, nine nonsingular modular
contact determinants at degrees 40, 80 and 120, 84 full-word affine and
quadratic transports on actual orbits and cycles, both resultant controls
at four precisions, the clipped polygon and mixed-contact rational areas,
3900 nonzero quotient-height examples, and five exact paid Gaussian shifts.
It depends on the same repository Python environment, using integer,
Fraction, FLINT and SymPy arithmetic. There is no lattice reduction or
scratch-file dependency in this replay. The default main entry point
includes all these checks. Finite zero residues are recorded as lower
bounds; exact original-bank zeros are checked by integer evaluation.

The finite checks support the displayed computations and test the author
proofs. They do not prove L527, the cofinal relation claim L8888, or an
arbitrary-H1 specialization estimate. No independent tier is asserted.

The optional `produce.py` constructs proposed homogeneous or weighted
certificates. Its output must go to ignored storage, then be checked by
`main.py` before adoption as an asset. It is a discovery aid, not an
additional source of standing. The complete derivations and failure
scopes live on the surrounding research and claim pages.
