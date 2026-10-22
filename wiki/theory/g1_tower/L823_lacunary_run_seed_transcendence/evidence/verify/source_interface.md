---
name: theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/source_interface
desc: "Printed-source fidelity and proof examination for the exact-unit input."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/source_interface

Read depth: printed p. 320, the notation section ending before the Laurent
series discussion; printed pp. 324–330, all of Section 1, including Theorem 4,
the truncation definitions, Lemma 1 and its proof, and the full proof of
Theorem 4; printed p. 340, bibliography entry [Sc] only. These regions were
read in text and checked visually against the supplied primary PDF on
2026-10-20. No other section or source was read.

The inspected source is *Some New Applications of the Subspace Theorem*,
by Pietro Corvaja and Umberto Zannier. The source premise remains precisely
its Theorem 4. The examination does not substitute a different general
unit-height assertion, reconstruct the separately cited Subspace Theorem,
or audit other Mahler results.

## The interface actually consumed

For a fixed number field K, fixed finite S containing the archimedean
places, a selected place v in S, fixed nonzero coefficients, and fixed
positive δ, the source gives finiteness of tuples under its smallness and
nonvanishing conditions. Its coordinates lie in K*. The printed coefficient
domain is the nonzero algebraic closure of K; the application uses only the
smaller permitted domain of rational signs.

The print defines scalar heights with the absolute normalization relative to
K. Its hhat is the **sum of scalar logarithmic heights**, and Hhat their
product. It is distinct from the projective height used inside the proof.
Condition (ii) contains

```text
(H(w_0) H_S(w_0)^(N+1))^(-1) Hhat(w)^(-δ).
```

Condition (i) is strict, and δ must exceed (N+2)ε. The exceptional subsum
condition concerns every subsum containing coordinate zero.

For the specialization used in L823, w0 is an S-integer and all other
coordinates are S-units of positive height. Consequently H_S(w0)=1 and
both outside-S heights of each unit vanish. Choosing any
`0<ε<δ/(N+2)` gives the strict condition (i). Thus the packet's
specialization is faithful. Treating w0 as a unit, using projective height
in place of Hhat, or omitting positive unit height would have changed the
interface. None is needed in the examined application.

## Examination of the printed proof

The following reconstructs the consequential proof steps used to assess that
interface. The separately published Subspace Theorem, as invoked in the
print and identified by [Sc], remains a foundational assumption. The
product formula, basic height inequalities, and finiteness of bounded-height
elements in a fixed number field are also used explicitly.

At the selected place, replace the first coordinate form by the sum
`σ=Σc_i w_i`; at the other places use coordinate forms. Their independence
follows from c0≠0. The source's product-formula calculation gives its
inequality (1.3): the product of normalized linear-form values is at most

```text
|σ|_v H(w0) H_S(w0)^(N+1)
       (product_(i>=1) H(w_i)^(ε(N+1))) H_projective(w)^(-N-1).
```

Here the bound on the outside-S projective norm is obtained from the product
of the scalar outside-S heights. Negative local logarithms are not silently
discarded in an equality: they enter only the stated upper bounds.
The Subspace Theorem gives the complementary lower bound away from finitely
many hyperplanes. Combining it with
`H_projective(w)≤product_i H(w_i)` yields the source's (1.5), which
contradicts condition (ii) because δ>(N+2)ε. The full sum is nonzero by
the subsum hypothesis. The exceptional hyperplanes are then handled; they
are not omitted from the result.

Choose an infinite set of exceptional tuples and a space V of their common
coefficient relations having maximal possible dimension among such choices.
It is nonzero. For x in V, an index i with xi different from both zero and
x0 permits elimination of coordinate i. The retained indices are those
j with xj≠xi, so coordinate zero is retained. The new coefficient of wj is
`(1-xj/xi)cj`, and the represented value of σ is unchanged.

The smaller tuple still satisfies the source's inequalities: its Hhat
does not increase, the exponent of H_S(w0) becomes smaller, and the
condition on δ becomes weaker. The retained tuples must be infinite.
Otherwise σ would take only finitely many nonzero values, whereas its
absolute value tends to zero along distinct original tuples. The last
statement uses bounded-height finiteness in the fixed field and condition
(ii), not an assumption that an arbitrary infinite sequence has growing
height without removing repeats.

Induction now produces a vanishing subsum containing coordinate zero on an
infinite subsequence. Fixing its index set and using the maximal dimension
of V shows that the corresponding truncated relation belongs to V. This is
exactly the hypothesis of Lemma 1. The induction reduces the number of
coordinates, not a putatively terminating Collatz trajectory. At N=0,
the local Liouville bound and bounded-height finiteness give the base case.

For completeness, I checked the linear-algebra step as follows. If a nonzero
0–1 vector in V has zero at coordinate zero, the truncation hypothesis
applied at one of its coordinates equal to one produces such a vector with
coordinate zero equal to one. A coordinate identically zero, or identically
equal to coordinate zero, can be removed by induction. After these
reductions, for each nonzero index i the bad subspaces `xi=0` and `xi=x0`
are proper. The finite union of these and the inverse images associated
with the finitely many truncations cannot cover V unless one truncation
works on all of V. This is where the infinitude of the field is used.

Under a hypothetical absence of a nonzero 0–1 vector, choose a decomposition
`V=V1⊕V2` maximizing the number of initial coordinates equal to coordinate
zero on V1, with the complementary high coordinates zero on V2. The
decomposition with V2=0 starts this argument. At the maximal index i,
choose ℓ>i and its truncation T; set
`Λ(x)=T(x)-x_ℓ T(1)` and `L=projection_to_V1 ∘ Λ` on V1.
The ℓ coordinate of Im L is zero. A vector in ker L has Λ-image in V2
with at most one nonzero coordinate value; a nonzero such image already
supplies the forbidden 0–1 vector. Otherwise ker L is contained in ker Λ.

For x in both ker L and Im L, write `x=Λ(y)+z` with y in V1 and z in V2.
The support conditions imply x0=0 and that z also has at most one nonzero
coordinate value. Hence z=0 under the same contrary assumption. Then x
lies in both the image and kernel of the coordinate truncation T, and is
zero. Rank-nullity therefore splits V1 as ker L⊕Im L. In ker L the
coordinates on the old initial set, ℓ, and the support of T all equal x0;
on Im L+V2 the coordinates outside that union and at ℓ vanish. Put ℓ last
in that enlarged initial set. This strictly enlarges the maximal index,
a contradiction.

This checks the support and direct-sum distinctions obscured by the text
extraction's lost Λ glyph. In the final containment step only the relation
`x=Λ(y)+z` is needed; no directness assertion about Im Λ+V2 is used.
The print's preceding reference to x0 not vanishing identically is
consistent: if x0 vanished throughout V, a nonzero xi and the truncation
hypothesis would produce a vector in V with nonzero coordinate zero.
The earlier coordinate-removal step separately excludes identically zero
xi for i>0.

Lemma 1 supplies a 0–1 relation with coordinate zero equal to one, hence a
forbidden subsum. This closes the exceptional-hyperplane argument. No
uncovered mathematical inference in the consumed source interface was
found. The foundational Subspace Theorem itself is an explicit published
input, not a theorem independently reproved by this examination.

## Outcome and source limits

The attack on source fidelity and exception handling failed for the
exact-unit specialization. The distinction between the printed theorem
and that specialization is preserved, including its arbitrary selected
place and the permitted algebraic coefficients. No conclusion is drawn
about unsupplied source sections or the unconsumed alternative arguments
mentioned in the packet.
