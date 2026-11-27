---
name: theory/g0_cycles/L2943_one_preserving_local_affine_rigidity/_proof
desc: "Padding by ones fixes the affine boundary chart, and positive-word injectivity forces every finite output word to agree."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2943_one_preserving_local_affine_rigidity/_proof

***

Let the all-one state have u=p>0. Its self-loop gives v=lambda-p.
On a current-one edge the heights agree by hypothesis. If the source
state has (u,v)=(p,lambda-p), its edge equation gives the same pair
at the target state. Conversely the same conclusion propagates
backwards from the target state. Thus the pair propagates in both
directions along any interval of current-one edges.

Embed an arbitrary finite binary word w in a two-sided sequence of ones.
Sufficiently far from w the window is the all-one state. Propagation
through the preceding and following current-one edges shows that the
entry and exit charts for w both have (u,v)=(p,lambda-p). This
remains true with anticipation: a boundary state may already see w,
but the current-one edges still connect it to the all-one state.

First take w=(2). The two boundary heights agree, hence its target
exponent is also two. The edge identity becomes

    p=lambda+4(lambda-p)-3(lambda-p)=2lambda-p.

Therefore lambda=p and both boundary corrections are zero. The
boundary chart is the identity.

For arbitrary w define the formal affine chart

    y_i=(lambda*x_i+v_i)/u_i.

Substitution of the edge identity into 3x_i+1=2^e_i x_(i+1)
proves 3y_i+1=2^f_i y_(i+1). Since both boundary charts are the
identity, the composed finite affine maps for f and w are equal.
Their lengths K agree, and telescoping heights gives equal total A.

The map of a positive exponent word z is

    F_z(x)=(3^K*x+rho_z)/2^A,
    rho_z=sum_(j=0)^(K-1) 3^(K-1-j)2^(sum_(h<j)z_h).

This encoding is injective at fixed K,A. Indeed equal maps have the
same rho and rational fixed point rho/(2^A-3^K). The denominator
is nonzero and odd, and every rotated cyclic numerator is odd.
The identity

    3*rho_i+(2^A-3^K)=2^z_i*rho_(i+1)

therefore gives the exact two-adic valuation of 3x_i+1. Starting at
the common rational fixed point, the deterministic valuation decoder
recovers every letter. This works even when the real fixed point is
negative; it makes no assertion about positive integer periodic points.
Consequently f=w for every padded word.

Every edge of the full binary window graph occurs inside such a padded
word. Thus H(t)=H(s) on every edge. Strong connectivity makes H
constant. With lambda=p=u, the edge identities reduce to
3v_s=2^e v_t. Every state has a path to the all-one state, where v=0,
so backward propagation makes v vanish everywhere.

The argument depends on exact identities for every binary edge. It does
not apply to identities required only on the unknown ordinary source,
a restricted grammar, congruences modulo its conductor, unbounded carry
states, or rules allowed to change source-one rows. A reflected binary
shadow with a zero exponent also violates the positive-letter premise.
The theorem therefore gives no spurious exclusion of the native minus
or multiplier-five control cycles.

**Verification record.** Complete author proof; no independent review or
Lean warrant. The finite kernel computations are exact calibration only.
