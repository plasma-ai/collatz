---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/argument
desc: "The boundary and fixed-fiber sketch keeps the existential selection, top image and complete phase-price gaps explicit."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/argument

***

Let k>=3, T=4^k-1, c=(T-1)/2, b=2k+21, h=c+b, and R_k=2b.
Fix a primitive alpha in F_(2^(2k)), set s_i=(-1)^Tr(alpha^i), and flip
only s_c to obtain epsilon_i. Put G=sum_(i=0)^(T-1) epsilon_i X^i.
The complete lattice K_n consists of integer pairs U=(Q,R) satisfying
QG-R divisible by X^T and grade(U)=max(deg Q,deg R+1)<=n. Every norm
includes all coefficients of BOTH Q and R. Write
E_U=(QG-R)/X^T and Delta(U,V)=(Q_U R_V-R_U Q_V)/X^T.
The clock is w=A/B, A=2^(2k+25), B=a^(2k+18), a in {3,5}.

## End-to-end argument and its open links

1. [[theory/g1_tower/L10758_one_flip_contact_border/_index|Full contact rank]] and the polynomial module argument give
   algebraic evaluated rank two. [[theory/g1_tower/L11743_two_window_contact_grade/_index|Minimum grade c-k]] and
   [[theory/g1_tower/L11745_one_flip_partner_defect/_index|complete covolume]] supply
   [[theory/g1_tower/L11744_cheap_trace_contact_space/_index|many cheap polynomially independent contacts]]. Their
   common cross residual has degree at most C, but can contain BX-A.
2. [[theory/g1_tower/L11762_contact_boundary_reversal/_index|Boundary divisibility]] is a sufficient local certificate:
   v_a(I_tau)<2k+18 or v_2(I_0)<2k+25 gives a separating pair. The
   nonexistence of a root is not equivalent to those tests passing.
3. **[GAP TS]** Select a cheap family passing a certificate, or prove another
   form of existential root escape. [[theory/g1_tower/L11761_cheap_trace_root_families/_index|Actual trace counterexamples]]
   rule out a universal cheap-family statement even after coefficient
   primitivity, nonzero evaluations and saturation. Modular independence
   and polynomial rank two modulo a also fail to force the top test in
   the exact finite witnesses. This does not refute TS for a suitable
   extremal selection; no such selection theorem is proved.
4. An alternative is [[theory/g1_tower/L11764_fixed_top_contact_supplier/_index|two fixed top fibers]]. **[GAP TOP]**
   Prove pi_h(K_h)=P_2 cofinally. The complete pencil premises suffice,
   but those premises are open cofinally too. This grade-h assertion is
   weaker than requiring the same image already at c+2.
5. **[GAP PRICE]** For both top classes, prove the real perpendicular
   norm and the full dual phase supremum have logarithm o(kT), on the
   same cofinal sequence. [[theory/g1_tower/L11763_pointwise_dual_price/_index|Pointwise transference]] makes this
   equivalent to paying these two fibers, up to O(log k) bits. The
   geometric criterion is not itself a source-specific bound.
6. With TOP and PRICE, the lifts have leading cross 2 and separate at
   both prescribed odd-prime clocks. At a=3,
   [[theory/g1_tower/L10760_one_flip_paid_space/_index|the complete original-prefix consumer]] gives margin
   ((8-5log2(3))/3)kT-o(kT)>0 for both offset signs. At least one
   independent original-bank form is nonzero. The multiplier-five leading
   margin is negative; separation alone cannot close that control.
7. **[GAP H1, separate]** Acquire this paid structure from one arbitrary
   ordinary positive integer H1 orbit. A prescribed finite trace word,
   an algebraic code or changing finite realizers does not give it.

## The exact source-specific estimate

For an integer row basis B_0 of L=K_(h-1), use the COMPLETE Gram matrix
G_0=B_0 B_0^t, D_0=det G_0, C_0=adj G_0. For either integral top lift v_i
put r_i=B_0 v_i and a_i=C_0 r_i. The two quantities to bound are

    ||v_i,perp||^2=||v_i||^2-r_i^t G_0^(-1)r_i,
    nu_i^2=sup_(z!=0)dist(z^t a_i,D_0 Z)^2/(D_0 z^t C_0 z).

The phases and the real part are unchanged by the representative of the
fiber, and the supremum is unchanged by an integer basis change. A large
Gram denominator alone neither pays nor obstructs this ratio. The needed
trace-specific estimate couples the residues to the short dual directions.
Replacing each residue distance by D_0/2 loses that distinction and
returns to a uniform dual shortest-vector or covering estimate.

Finite phase orders have logarithms exceeding 3600 at T=1023, but
pointwise transference charges no factor equal to that order. This removes
one invalid price, not the open cofinal numerator/metric estimate.

## Other sufficient routes and implication direction

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/_index|complete pencil-dual and reciprocal routes]]
retain N, G, PC, metric distortion A, complete dual D, and variable-scalar
primitive-output selection P as open inputs. The
[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evaluated_content|weak-anchor quotient route]] retains
log2^+(g_U N/M)=o(kT). None is refuted by a bad freely chosen cheap family.
The pointwise fixed-fiber route is a sufficient strengthening of the native
calibrated B target; strict weakness and converses from L527 or the conjecture
are unknown. No K standing is inferred.

The two sign offsets and the negative multiplier-five closing margin are
retained. For Delta(s)=9(s-7)/4096, the actual root s=7 is not excluded:
after clearing 4096 its denominator 1 divides 9 and its numerator 7 divides
63. The ordinary-positive-integer condition has not entered through a
proved acquisition theorem. Integrality of coefficient pairs is not that
missing orbit premise.
