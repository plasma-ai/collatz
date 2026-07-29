---
name: wall/foundations/L66_no_affine_linearization/leads/aadic_duality_orbit_transport
desc: |
  Open lead: Kaliszewski-Omland-Quigg a-adic duality gives an
  explicit imprimitivity bimodule exchanging a finite-adele
  (sign-blind) crossed product with a crossed product over R -- the
  one known functor moving solenoid-grade data to archimedean-grade
  data. Open question: does it transport the orbit partition, which
  by Mori's Lemma 4.2.2 is the reducing-subspace lattice of his
  concrete representation? P_+ sits outside the C*-diagonal, so
  transport of the pair (rep, P_+) is the entire content.
tags: []
sources:
  - https://arxiv.org/abs/1211.4806
status: open
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T00:00:00Z
---

# wall/foundations/L66_no_affine_linearization/leads/aadic_duality_orbit_transport

[[wall/foundations/L66_no_affine_linearization/leads/_index|..]]

***

**Status: open.**

**The question.** Kaliszewski-Omland-Quigg a-adic duality (source
above; hypotheses unaudited against this use) gives an explicit
imprimitivity bimodule exchanging a crossed product over a
finite-adele -- hence sign-blind -- side with a crossed product
over R: the only known functor in this territory that moves
solenoid-grade data to archimedean-grade data. The open question
this lead records: does that bimodule transport the ORBIT PARTITION
-- which by Mori's Lemma 4.2.2 (see
[[wall/foundations/L66_no_affine_linearization/leads/mori_reducing_subspaces/_index|mori_reducing_subspaces]])
is exactly the reducing-subspace lattice of his concrete
representation -- from the blind side to the archimedean side? A
proved transport would supply the first representation-relative
invariant candidate that the
[[wall/foundations/L66_no_affine_linearization/doors/nonabelian_home/_index|nonabelian-home
door]]'s wake condition demands: a rigidity mechanism whose
conclusion is pointwise on the integer basis or a countable trace.

**Why the pair, not the algebra, is the object.** The sign first
exists in the pair (concrete representation, positivity projection
P_+). In the (2,3) Cuntz-Li ring algebra on l^2(Z) the Collatz
contraction is the explicit element
V_+- = s_2^*(P_even + u^{+-1} s_3 P_odd); the flip
W: delta_n -> delta_{-n} normalizes the algebra and carries V_+ to
V_-, while P_+ (the indicator of Z_{>0}) lies in the l^infinity
diagonal and NOT in the C*-diagonal -- it is not continuous on the
profinite completion. Morita equivalence canonically matches
representation categories, but the orbit partition is defined via a
concrete representation plus a projection outside the C*-diagonal;
proving the bimodule sees that non-canonical datum is the entire
content.

The same concrete object -- V_+-, the flip W, and P_+ outside the
C*-diagonal -- is the mechanism paragraph of the sibling
[[wall/foundations/L66_no_affine_linearization/leads/covariance_flip_no_go/_index|covariance-flip
lead]], which reads it in the opposite direction: there it shows the
functorial layer cannot see the sign at all. Stated against that
card, the question here is whether the a-adic bimodule can transport
the pair (representation, P_+) that no functorial invariant
distinguishes -- so a positive answer must come from the bimodule's
concrete action on the diagonal, never from a functorial property it
enjoys.

**The priced import shelf,** honest grades attached -- pointers to
check, never facts, until re-derived or re-verified:

- Bratteli-Jorgensen permutative-representation theory
  (memory-grade, unverified): the canonical branching system is
  computed to live on the tail-saturation of Z in Z_2, exactly
  Z[1/3] intersect Z_2 -- an elementary computation to re-derive
  from scratch, never to assume as recorded here.
- Kennedy's wandering-vector dichotomy for free semigroup algebras
  (memory-grade, unverified).
- Laca-Raeburn KMS structure on the Toeplitz algebra of
  N semidirect N^x (the paper stands; whether its hypotheses apply
  here is unaudited).

**Instrument import, not a reformulation.** Constructing or citing
the bimodule alone implies nothing about Collatz; the bridge
obligation is the transport theorem itself, and the door's wake
condition prices it.

**Upgrade condition.** Acquire the paper; verify its hypotheses
apply to the (2,3) Cuntz-Li ring algebra where V_+- is an explicit
element. The decisive check is whether the bimodule respects the
concrete diagonal and the positivity projection P_+ -- since P_+ is
outside the C*-diagonal, transport of the pair (representation,
P_+) must be proved, never assumed. Calibration obligation: any
sound transport must carry at least three orthogonal reducing
subspaces on the 3n - 1 side (the cycle classes). Kill test: if the
equivalence matches only algebra-level data -- O_2 on both sides --
then the functor is sign-blind too, and the outcome is recorded as
an extension of the door's price note.
