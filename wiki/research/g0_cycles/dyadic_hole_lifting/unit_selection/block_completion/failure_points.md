---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/failure_points
desc: "Exact raw-tail, occupancy, interior-height, and loss-six failures with tested repairs."
tags: []
sources: []
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:23:44Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/failure_points

For two one-row clusters, with internal exponents a,b and coefficients (c0,c1,c2,c3), the exact forward expression is

```text
Z=(2^a*c0+3*c1)*X/2^a
  +(2^b*c2+3*c3)*Y/2^b+c1/2^a+c3/2^b.
```

Backward collapse to the two right endpoints has variable coefficients
(2^a*c0+3*c1)/3 and (2^b*c2+3*c3)/3 and constant -(c0+c2)/3. These expressions keep the actual primitive vector, including the same-height pair term. Their respective minimum two- and three-valuations are the contents in [[theory/g0_cycles/L2310_cluster_content_reduction/_index|the cluster-content construction]].

A universal extrapolation of the sampled bound |Z|/gamma >= 2^(h_max-6) is FALSE. The retained word block306.json has 152 blocks of type 12 or 21, an exponent-one row, and closing exponent 28. Its literal positive primitive proper rational source gives the following counterexample. Its canonical triangle on labels (65,73,74), with actual vector -2*e65+e73+e74, has all three heights 18, s2=s3=0, and

```text
2^9 <= |Z| < 2^10 < 2^(18-6).
```

The first cluster is (65,66), the second (73,74). This is actual cancellation, not a formal zero. It refutes only the proposed loss-six margin, not a margin with a larger justified loss.

The same sample also has a strict ordinary pair x13-x19, represented as the canonical triangle on (13,18,19). Its norm is strictly between zero and one, as checked from the retained word. Thus an arbitrary realization of the block law does not automatically avoid the original family. A probabilistic existence argument remains necessary.

The sparse 190537-state source is reconstructed from its retained exponent word. Forty-eight two-window packets give 192 canonical and 392 bounded presentations: twenty zero vectors and 564 nonconstant values, no strict member, worst effective floor loss six. This is a sample, not a complete source certificate.

## Other failed inputs and their exact repairs

The generic raw valuation-tail lemma for arbitrary height recipes is false:
on an 11 window the primitive vector
$((3+3^H)/2,-(5+3^H)/2,1)$ evaluates to
$3^H(x_0-x_1)/2$. Its forced three-valuation can be arbitrarily large.
This recipe is not asserted to be an original bounded member. The repair is
the exact cluster-content reduction, including formal zero contexts.

Independent mantissas do not follow from random exponent counts, which shift
logarithms by integers. Endpoint-preserving permutations can change interior
heights by twenty in the retained 306-row witness. The repaired finite union
fixes support arc sums, or uses the fixed-sum block law and conditions only
on label-containing block bits.

A uniform constant occupancy per height is false for arbitrary sources:
the balanced 306-row word has 265 labels in one height and 164 comparable
slopes at one anchor. A complete slope sweep needs a range certificate;
the advertised asymptotic cost does not follow from this failed premise.
The one-leg block law supplies a proved occupation bound for its own sources.

A constant future exponent can move the minimum outside a protected window.
Growing 1^r,2 buffers repair the fixed-band construction. The small protected
completion still has seven strict forms and twenty close distinct gaps;
an eventual threshold is essential.

High real margins do not imply small prime-adic content probabilities when
the fixed closing row lies in a needed cylinder. The terminal residual
repairs a single terminal cluster. General mixed support remains open.
Large individual norms do not bound distinct norm gaps: the exact block
test has 224 nonconstant close-gap instances. Neither failure refutes L526
or either original global supplier.
