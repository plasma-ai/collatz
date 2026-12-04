---
name: theory/models_computation/L9639_contracting_parent_interleavings/_proof
desc: "Exact argument, coefficient costs, scope and controls."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9639_contracting_parent_interleavings/_proof

***

For a nonempty exponent word W, use the native affine map
f_W(x)=(3^{|W|}x+B_W)/2^{sum W}. Its numerator is defined by
B_empty=0 and B_(W,e)=3B_W+2^{sum W}. Write T_W=2^{sum W},
Q_W=3^{|W|} and D_W=T_W-Q_W. A complete source of positive
conductor D has rotations x_i=rho_i/D with the original, unreduced D.

Use the block notation and source-derived window consumer of [[theory/models_computation/L9638_joint_source_energy_congruences/_index|L9638]].

**Author-proved theorem.** Generate parent pairs from ((1),(2)) by
(U,V) -> (U,UV) and (U,V) -> (UV,V). If D_U,D_V > 0, every cyclic
concatenation of U and V using both letters is nonintegral. This includes
arbitrary interleavings and arbitrarily many blocks, not merely powers of UV.

Here is the entire proof. The Wronskian is

    X = B_U D_V-B_V D_U = 2^(a_V-1) 3^(k_U-1).            (SB)

At the root this is 2. The left child multiplies X by T_U, while increasing
a_V by a_U; the right child multiplies X by Q_V, while increasing k_U by k_V.
This proves (SB) by induction, independently of any analytic premise. It is
the explicit exponent form of the Wronskian in L375.

For the two-block cyclic source let delta=pi(VU)-pi(UV). Composition gives

    delta = X/D_UV > 0,
    D_UV = T_U D_V+Q_V D_U = T_V D_U+Q_U D_V.

Since both individual conductors are positive integers,

    delta < 2^(a_V-1),       delta < Q_U/6 < T_U/6.       (SB-size)

Indeed D_UV > T_U > Q_U for the first inequality, and D_UV > T_V for the
second. Also v_2(delta)=a_V-1. At depth a_U+1 or a_V+1, a nonzero integer
in delta's 2-adic class has absolute value at least
2^min(a_V-1,depth). Both bounds in (SB-size) put delta strictly below it.

Use unit weights. Write p_U=B_U/D_U and
alpha_U=(T_U+Q_U)/D_U, with analogous notation for V. Set

    t = (alpha_V p_U+alpha_U p_V)/(alpha_U+alpha_V).

The two-block identity gives

    2(p_U-t)/alpha_U=delta,
    2(p_V-t)/alpha_V=-delta.

The edge UV has the class of delta and VU the class of -delta, so their
strict windows contain t by (SB-size). The UU and VV classes are zero;
their least nonzero magnitudes are 2^(a_U+1) and 2^(a_V+1), which also
exceed delta. All four windows contain t. Finally p_U-p_V=X/(D_U D_V)>0,
so every mixed cyclic word has the required nonzero condition. The relative-class consumer of L9638
excludes its ordinary integrality. QED.

**Literal cost.** All cut values are in [p_V,p_U]. Choose any cut value a
and its nearest positive odd integer r=2 floor(a/2)+1. Nonintegrality makes
0<|a-r|<1. Some exponent-one edge j exists in the mixed word. On the original
rotation list the vector

    v = e_cut-r(-3e_j+2e_(j+1))

has even coefficient sum, support at most three, mass at most 5p_U+6 and
height at most 3p_U+4. Its original numerator N=D(v dot x) satisfies
0<|N|<D, hence the literal strict band. Coincident indices are merged.
No reduced conductor or normalized residual is substituted.

All 8,191 parent pairs through depth 12 satisfy (SB); all 3,302 with both
conductors positive satisfy the four windows at the displayed t. On 160
complete mixed sources, the literal vector, original numerator, parity and
costs were checked directly. These finite checks test the formulas; the
induction and inequalities prove the unbounded statement.

**The separate straddling test.** For a contracting U and expanding V with V
isolated, the grammar uses UU,UV,VU. If D_UV <= 0, no two vertex weights can
contract both cross edges. This is an exact product obstruction. Buffering V
by enough copies of U repairs the tested such cases. On the positive pairs
through Stern--Brocot depth 10, explicit weights were found. The small-box
misses at depths 9 and 10 are repaired by joint-congruence weights (175,177)
and (213,215), respectively. No uniform weighted straddling theorem is proved.

The same-type collision pair U=(1,1,2,1,1,3,3), V=(4,1,2,1,1,1,2)
also has a uniform relative grammar
certificate, with weights (3,5) and common interval
(-14423287/13919, 96336649/13919). This checks all four edges, so it proves
the lift for every mixed word, at arbitrary concatenation length.
