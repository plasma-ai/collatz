---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/open_transport
desc: "Full lower-barycenter transport, nonliteral obstructions and remaining residual estimates."
tags: []
sources: []
created: 2026-10-28T11:08:15Z
updated: 2026-10-28T11:08:15Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/open_transport

***

Two type-L forms can cancel their higher coefficients only if their lower
barycenters satisfy a full affine transport identity. Orient c<=c', and
let the actual upper word have affine map T(x)=P*x+C. From (LR), matching
A1/A2 and B1/A2 is exactly

```text
z_a'b'(x0)=T(z_ab(x0)) as affine functions of x0.   (BT)
```

Matching A2 additionally requires the ACTUAL unit/primitive-divisor
amplitudes to agree. The remaining constant part of the gap is

```text
Z=(u*H_c/g)*(x_b-x_a)
  -(u'*H_c'/g')*(x_b'-x_a').                     (LP)
```

These are complete identities, with no deleted affine offset. They are
not yet a projection onto one original member. The odd primitive divisors
g,g' may be nonunits, and (LP) is a four-label pair difference.

Two attempted repairs stop at precise points:

* The odd virtual-cycle argument of the endpoint return classification cannot be transferred to (BT).
  Ordinarily B is nonintegral at 2, asthe mixed-type exclusion shows. Thus the transported
  virtual barycenters are not literal odd states, and deterministic
  valuation-word synchronization is unavailable. For example, the lower
  pair(0,3) in an all-one prefix has b3=19/8. Its two possible large-source
  height gaps1 and 2 give B=19/4 and 19/6, both nonintegral at 2.
* Applyingthe synchronization lemma directly to two low labels does not force the prescribed
  upper word. Divisibility forces a common binary prefix for those two
  low states, but does not identify that prefix with the upper word.
  Moreover equality of the primitive ordered vectors and equality of the
  lower return lengths have not been derived from (BT). Replacing these
  inputs by observed finite agreement would be circular.

The specific missing input is a rigidity/projection theorem for (BT) with
canonical dyadic heights and matching ACTUAL A2: either it forces Z=0,
or a distinct close (LP) forces an original strict pair or canonical form.
No counterexample to that input was found. **Standing: open, not assumed.**

The first test deliberately uses long periodic prefixes and suffixes so
that (BT) is highly nonunique before the actual units are imposed. With
radius32 at both ends, it checks93,419 pairs of matching full higher-ratio
recipes on four sources. There are 66,223 comparisons whose actual leading
amplitudes also match; every one has equal normalized values, hence Z=0.
No ratio bucket has different lower return lengths. Random endpoint words,
all-one endpoints, and repeated3111 and 1113 endpoints are included.
This supports testing the missing rigidity statement; it does not prove it.

Pair-reduced, fallback and one-sided polynomial presentations still need
their own explicit coverage wherever they are not already ordinary pairs
or the alias class. The theoremthe endpoint return classification is for genuine crossing triangles;
none of these remaining classes is silently included.

## Other unpaid residuals

**B-G2 remains open:** a quiet, bottom-anchored actual residual with a long
terminal arc, outside the paid/alias classes above. Three repairs were
examined:

1. Planar dissociation is false as a strip argument (the planar counterexample). Actual unit
   congruences might add a transverse restriction, but no such independent
   estimate has been derived; overlapping prime windows cannot be multiplied.
2. The proposed Matveev repair assumes a local bound on the rational height
   of s_top/s_bottom. The closing-polynomial account shows the missing
   global height dependence.
   Even the asserted reason for failure needs care: a logarithmic loss by
   itself is not an endless escalation with only finitely many labels. If a
   suitable local-height bound were available, one could choose
   Theta_j=Theta0*(C log K)^j through eight bands, obtaining a long gap
   larger than the cluster allowance times log K. The cutoff would be a
   fixed power of log K. The scale inequality works, but the necessary
   canonical coefficient-height reduction is **unproved**, so this is not
   a completed logarithmic-form argument or an invocation of a new theorem.
3. Exterior type dilation pins a count with only inverse-square-root mass.
   For genuinely long terminal arcs the top cluster can occupy O(K)
   positions, before counting intermediates. The current union bound does
   not tend to zero. Failure of that union is not a lower bound on the
   probability of bad gaps. The full short-wrap polynomial repair works
   because its endpoint positions have only polylogarithmic multiplicity;
   no analogous low-complexity parameterization of long arcs is proved.

An exact zero response is not the hard case: L2322 excludes it for a
distinct close actual gap. The unresolved case is nonzero response below
the dissociation threshold across the relevant long gaps, with legal
canonical coefficients and realized valuations.

**LOW remains open.** When the top height is below the revised fixed
multiple of log K, the number of recipes is polylogarithmic. What is missing
is a uniform decay bound for their complete six-label actual-normalizer
residuals. L8587 controls each original form, not the difference of two
normalized forms. L8572's local tails require a threshold larger than the
local coefficient-size allowance; growing supports and unit denominators
can use that allowance. Merely naming a finite local family at each K does
not make it a fixed family. EA has the same outstanding size-versus-content
interface, additionally carrying the terminal word's affine constants.

**GAP A remains open** outside L8586's stated matched-top and both-aligned
classes: one aligned, high-binary-content form paired with an unmatched
canonical form. Neither the logarithmic truncation nor the short-wrap
small-coefficient accounting silently includes it.
