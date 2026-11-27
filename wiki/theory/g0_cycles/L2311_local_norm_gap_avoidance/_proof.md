---
name: theory/g0_cycles/L2311_local_norm_gap_avoidance/_proof
desc: "Fixed temporal and relative-height windows can avoid strict members and close distinct norm gaps on proper rational cycles."
tags: []
sources: []
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:23:44Z
---

# theory/g0_cycles/L2311_local_norm_gap_avoidance/_proof

Use the literal-source, norm, and original-coefficient conventions in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/_index|the block-completion formulation]].

## Fixed-window norm-gap avoidance

For a nonzero integer-form value V on denominator d prime to six, N(V)=strip23(dV)/d is a unit at two and three. If the difference of two such normalized values is a constant in R=Z[1/6], it belongs to Z_2 and Z_3 and has 2-adic valuation at least one. Since R cap Z_2 cap Z_3=Z, the constant is an even integer. It is zero or has absolute value at least two.

This proves harmlessness of constant normalized gaps. A deterministic relation need not be a unit ratio. Relations with a remaining variable are not covered, and non-formal evaluated zeros remain zeros.

In addition to L2307, the following local norm-gap conclusion holds: for a fixed exponent window and a finite set F of integer forms, proper positive primitive literal completions with minimum tending to infinity can simultaneously have every F-member zero or nonstrict and no two distinct nonzero F-norms less than two apart. Any prescribed finite family of actual primitive unit combinations can be included in F before constructing the cylinders.

Proof: L2307's future and past cylinders fix valuations of every nonconstant A*X+B. For X large signs are fixed, so each norm is alpha*X+beta with alpha,beta in R. Different slopes separate as X grows; equal slopes give the constant even gaps just proved. Constant forms are integers. Finiteness makes all conclusions simultaneous. The unique large drop and strict distant pair retain L2307's proof of primitiveness and properness.

For all 675 primitive zero-sum coefficient-bound-three forms on W=(1,1,2,1), completions (K,E)=(306,485),(15601,24727),(190537,301994), with future 4^6 and past 3^6, give two zeros, 273 distinct nonzero norms, no strict member and no gap below two. The least norm is one and least distinct gap two. There are 405 checked equal-slope constant-gap identities on each source. Literal closure and a strict pair outside W are checked using the exact long-run identity. These fixed-window completions differ from the sparse-source word used for the short-window margin sample.

## Growing buffers and fixed-relative-height protection

A constant future exponent f>=2 can move the minimum outside a protected temporal window. That version of L2307 alone does not certify a mountain's bottom.

A growing-buffer construction uses U_r=1^r,2 for r>=1. It has multiplier and fixed point

```text
A_r=(3/4)*(3/2)^r>1,
fixed point=-1-1/[2*(A_r-1)].
```

Every prefix has multiplier greater than one and positive translation. Its distinct negative fixed points still avoid a finite set of roots after pullback through a fixed window. Thus U_r^T supplies a future 2-adic cylinder while raising height. A constant past b>=2 supplies the 3-adic cylinder and raises height when traced backwards.

This gives an author-recorded fixed-relative-height version of the local barrier. For any fixed L and bounded original recipes, choose a finite central word P with an interior minimum and endpoints more than 2^L times that minimum for large initial parameter. Inner 3^T, W=(1,1,2,1), and (12)^T blocks supply such a P.

Ratios between P's finitely many states stay bounded as the parameter grows. There are finitely many relative-height patterns, literal orders, actual primitive canonical vectors and bounded extensions on P. Include their entire union in F. Apply the fixed-window normalized-gap argument above using outer growing U_r and contracting past b buffers chosen to avoid F's roots. Complete with a long one-run and one unique large drop.

The growing side stays above P's high right endpoint. The past side, read backwards, stays above its high left endpoint. The one-run rises; its drop lands at the high start of the past buffer. Hence every cycle state less than 2^L times the minimum lies in P. Near-critical completions make P's initial parameter arbitrarily large, so all finite-family conclusions hold.

Therefore every fixed relative-height band can be protected against all original bounded members supported entirely inside it, and against close distinct gaps between the protected original members. This theorem has no bound uniform in L, does not cover mixed support outside the band, and does not certify the untested 900-label family of the existing sparse source. The constructed one-run still has a strict pair outside P. This is a local barrier, not the proposed global rational barrier.

First test: U=12 has fixed point -5 and pulled-back W-centre -233/81, avoiding all nonconstant roots of the 675 test forms. With six U blocks and six past 3 rows, all states below twice the minimum lie in W's five states, checked literally. At K=306,E=485 the parameter is insufficient: seven forms are strict and twenty adjacent distinct norm gaps are below two. At K=15601,E=24727 the same cylinders yield two zeros, no strict window form and no close distinct gap; minimum gap is two. Both keep a strict pair outside W. The eventual threshold cannot be omitted.

The first test concerns the 675 specified forms. The fixed-band theorem for the full original families uses the finite-union construction in its proof; it is not an assertion that this small test enumerated every larger bounded vector.

## Verification and controls

This is a complete author-recorded argument for the stated restricted claim. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared replay]] specifies each finite test, retains its input words, and checks the four literal integer controls. No finite sample is used as an induction or a global exclusion.
