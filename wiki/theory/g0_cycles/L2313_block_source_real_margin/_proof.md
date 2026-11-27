---
name: theory/g0_cycles/L2313_block_source_real_margin/_proof
desc: "High original bounded forms on the fixed-sum block model have a uniform real margin after cluster-content removal."
tags: []
sources: []
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:23:44Z
---

# theory/g0_cycles/L2313_block_source_real_margin/_proof

Use the literal-source, norm, and original-coefficient conventions in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/_index|the block-completion formulation]].

## Statement and partition convention

Consider a canonical original member, an ordinary pair, or an original bounded pair-plus-triangle member on such a one-leg block source with all states greater than one. Remove the actual combined coefficient gcd. Suppose every label with nonzero coefficient has height at least 12001. There is a partition into literal temporal clusters, specified by the cases below, for which either the member is a formal constant or

```text
|Z|/gamma >= 2^(h_max-12000).
```

A formal constant is an integer: it lies in Z[1/2] by forward collapse and is integral at two by the literal source. It is zero or nonstrict. No non-formal evaluated zero survives the nonconstant cases of this theorem.

A fact used repeatedly is that if one cluster has length ell, exponent sum S and forward leading coefficient a/2^S, its backward leading coefficient is a/3^ell. For a != 0, the two-prime content gamma of the WHOLE partition divides the integer a. Thus bounding one nonzero cluster coefficient bounds gamma, without deleting any original coefficient or changing its primitive division.

### Case 1: total active height spread at most 192

All active labels lie in a temporal window of length at most J_192=2343. Its S is at most 2*ell, since this linear window excludes the closing exponent. The original coefficient bound from [[theory/g0_cycles/L2310_cluster_content_reduction/_index|the single-cluster real-margin bound]] applies with B=3,C=4. Its sufficient premise is

```text
X >= 48*2^(2S)*(3/2)^ell <= 2^(5*ell+6) <= 2^11721.
```

The left endpoint is itself active and has height at least 12001, so the assumed height implies this. The single-cluster lemma gives a formal constant or margin at least h_max-ell-S-1 >= h_max-7030. This proves the stated weaker bound.

### Case 2: three distinct triangle heights and top gap b>=5

Write their heights h0<h1<h2, a=h1-h0, b=h2-h1, and g=2^gcd(a,b)-1. Up to overall sign the actual primitive triangle coefficients, in height order, are

```text
c0=(2^b-1)/g,
c1=-(2^(a+b)-1)/g,
c2=2^b*(2^a-1)/g.
```

Here c2>=2^b and |c1|/c2<2. For b>=2, x1/x2<2^(1-b), with the sharper worst case at b=2 giving

```text
T >= c2*x2/8.
```

The same-height pair has absolute value below x2. If added, its second label is outside the distinct-height triple. The primitive triangle has coefficient gcd one, so a divisor e of every combined coefficient divides p at the new label and divides q times every triangle coefficient; hence e divides both p and q and in particular e<=3. For b>=5, c2>=32, and therefore the actual combined value satisfies

```text
|Z| >= |q|*c2*x2/96.
```

The coefficient supremum after primitive division is at most 7*c2. Take the highest label and its paired same-height label, if present, as one cluster. Its length is at most J_0=39 and S<=78. The other labels cannot lie inside this high interval: between two same-height high labels the block-envelope bounds prevent a fall of five heights. Its actual contribution has absolute value at least c2*x2/4. If its forward leading coefficient vanished, its constant would have absolute value at most 14*c2*(3/2)^ell, forcing x2<=2^45, a contradiction. Its nonzero integer a has magnitude at most c2*2^(S+ell+4). Hence gamma obeys the same bound and the effective loss is at most S+ell+11<=128. The remaining labels can be single clusters. This proves the asserted margin.

### Case 3: distinct heights, b<=4, and a>=188

The top two labels, and any same-height partner attached to them, lie in one high cluster of length at most J_4=87. A low attached pair lies in a separate cluster of length at most J_0. The gap 188 makes these temporal intervals disjoint.

Let X=x1,Y=x2. On the literal window joining X and Y, length ell<=87 and exponent sum S<=174, the homogeneous multiplier is 3^ell/2^S, which is not one. Its nonzero integer difference numerator and the bounded affine translation give

```text
|Y-X| >= Y/2^(S+b+2).
```

Indeed a nonzero leading integer dominates its translation when the left input exceeds 2^(S+1)*(3/2)^ell; the assumed height is much stronger. The left input is at least Y/2^(b+1).

Before the divisions g and e the triangle and correction have expression

```text
q*2^(a+b)*(Y-X)
  +q*[X-2^b*Y+(2^b-1)*x0]+p*g*(x_t-x_s).
```

The remainder has magnitude below 144*Y, while the first term has magnitude at least 2^(a-S-2)*Y, greater than 288*Y. Since g<=15 and e<=3,

```text
|Z| >= 2^(a+b-S-13)*Y.
```

The same leading dominance holds for the high cluster alone, omitting the tiny low term. Its actual coefficient supremum is at most 4*2^(a+b). If its leading coefficient vanished, the bound on its affine constant would force Y<=2^278. Therefore that coefficient is nonzero. Its integer a_high has magnitude at most 2^(a+b+S_high+ell_high+4), giving effective loss at most S+S_high+ell_high+17<=452. This is stronger than the claimed bound.

If b<=4 but a<188, the height spread is at most 191 and Case 1 applies.

### Case 4: degenerate triangles, fallback triangles, and pairs

If all triangle heights agree, the triangle and any nonzero bounded correction lie in one height bin. If exactly two heights agree, the canonical triangle is the ordinary pair on that height. An attached same-height pair either keeps all active labels at that height, reduces to one pair or zero, or is disjoint at the height of the triangle's zero-coefficient label. The last case is a sum of two pairs with coefficients of magnitude at most three. The zero-coefficient label is retained in deciding this incidence.

If the two pair heights differ by at most 192, use Case 1. Otherwise the high pair lies in a window of length at most 39 and S<=78. Its literal nonunit homogeneous multiplier gives high difference at least Y/2^(S+2). The low pair cannot cancel half of it when the height gap exceeds 192. The high cluster's leading coefficient is nonzero, and gamma divides its integer numerator, of size at most 2^(S+ell+3). The resulting effective loss is below 202. An ordinary pair with height spread at most 192 uses Case 1; at larger spread take two singleton clusters, whose content is one and whose value exceeds half the larger state. These cases exhaust the actual original family.

### First tests

The height-gap real inequalities in Case 2 were checked on 271 original presentations of the 306-state block source, 24 of the retained sparse-source sample, and 84 of a retained 190537-state block source. Every exact inequality passed.

The large block source has 95268 independently generated blocks (word retained in block190537.json), K=190537,E=301994, and closing exponent 16190. Its literal rows and closure were reconstructed. Eighty packets sampled only at heights above 12000 give 320 canonical and 896 bounded presentations: 39 zero vectors, one formal zero and 1176 nonconstant values. All 1176 pass the theorem's stated margin after the indicated merge for height spread <=192, or the separated partition otherwise. No sampled member is strict; the empirical worst loss before merging is nine. The maximum observed free-leg occupation is eighteen, below the proved thirty. These checks exercise the theorem with its high-height premise satisfied; they do not cover the full family.

## Verification and controls

This is a complete author-recorded argument for the stated restricted claim. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared replay]] specifies each finite test, retains its input words, and checks the four literal integer controls. No finite sample is used as an induction or a global exclusion.
