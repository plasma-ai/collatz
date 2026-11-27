---
name: research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/discrepancy_payment
title: "Complete discrepancy payment and source-plane separation"
desc: "The missing shift-correction direction, exact native defect payment, rational Hankel controls and the open source-plane price."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Complete discrepancy payment and source-plane separation

***

The target is L529. The survivor, finite-limit and nonrationality inputs
in the [[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/widening_payment|complete widening sketch]] retain their hypotheses and standing.
L6001 reduces the target to excluding one ordinary positive coefficient
survivor; L6000 and L11424 supply the inherited finite positive limit and
nonrationality. Under those premises,
[[theory/spine_potential/paid_excursion/L12958_critical_energy_divergence/_index|L12958 forces the complete finite-bank energy to diverge at unbounded height]].
An original-paid bound along coherent feasible widths would contradict it
and cover forced, other bounded and unbounded offset classes.

That bound remains open. The results below are author-recorded finite
identities and counterexamples. They do not promote any inherited premise
or prove a strict weakening of L529.

## Correct units for the coherent update

At four-step block times use X_j=x_(4j), lambda_j=3^O_j/16^j,
Gamma_j=X_j/lambda_j and h_j=Gamma_(j+1)-Gamma_j. The bank (h,K)
annihilates the h carry rows r_i=(h_(i+j))_(j=0,...,K). Its source is
S(a)=sum a_j Gamma_j, its coefficient norm is N(a)=sum(j+1)^2 a_j^2,
and its complete energy is the minimum of N on source-one vectors.

[[theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve/_index|L12959 retains the full source quotient E=R/Q and the net reserve charge]].
For old, widened and next reserves d,dw,dn, put A=dw-d and B=dw-dn.
Their energies Eo,Ew,En satisfy

    G=Eo-Ew=A/(d*dw),
    L=En-Ew=B/(dw*dn),
    En-Eo=L-G=(B-A)/(d*dn).

A bound U for the energy loss L must therefore pay U-G by C_m I_h.
Subtracting the reserve gain A instead is invalid. On the wholly live
native triple m27,(2,4)->(2,6)->(3,6), the monic degree-three
shift correction has energy price between68/100 and69/100, while A is
between29 and30 and En>Eo. Thus subtracting A can falsely report zero
positive charge. Coherent monotonicity itself also fails on this triple.
The full-overlap summability supplied by L12953 needs a correctly
normalized energy estimate; it is not obtained by matching discrepancy
symbols in neighboring ratios.

## The correction space that shifts miss

Let u be the source-one minimum at the widened bank, V its carry kernel,
W=V intersect ker S, ell(a)=sum a_j and D=W intersect ker ell.
[[theory/spine_potential/paid_excursion/L12985_complete_discrepancy_correction/_index|L12985 gives the complete row-loss identity and exact shift subspace]]:

    D=(z-1)V_(h+1,K-1).

Every admissible (z^k-1)p lies in this same D, for any k. Larger shifts
can improve a selected list of p's but cannot reach the omitted direction.
When ell is nonzero on W, let q minimize N on W with ell(q)=1, set
tau=N(q), gamma=r_h.q, delta=r_h.u, and let g_D be the squared dual
norm of r_h on D. Then

    W=D orthogonal-direct-sum span(q),
    g_DC=gamma^2/tau,
    L=delta^2/(g_D+g_DC)   when delta!=0.

If delta=0 the old minimum already satisfies the new row and L=0.
If a nonzero discrepancy has no feasible correction, the next bank is
infeasible; one does not use a singular inverse or omit that case.

[[theory/spine_potential/paid_excursion/L12986_shift_only_width_payment/_index|L12986 refutes payment using even the optimal shift-only direction]]
on the two unchanged originals m_s=(2^s-211)/179:

| s | old bank | widened bank | next bank | final shortcut time |
| --- | --- | --- | --- | --- |
| 183 | (42,43) | (42,44) | (43,44) | 348 |
| 1073 | (265,266) | (265,267) | (266,267) | 2132 |

Both complete prefixes are live. The exact calculation gives

    delta^2/g_D > G > L > 0,
    delta^2/g_DC < G.

The first ratio (delta^2/g_D)/G lies between147/100 and149/100 in the
smaller example and between12 and13 in the larger. The full correction
and even its complementary direction alone pay the row, while the entire
shift-difference subspace cannot. Every primitive endpoint source,
cofactor content and complete Q is retained; the middle three-dimensional
kernel retains all source contractions. These examples do not refute
larger widths or an eventual original-dependent budget.

## What the Hankel floor does and does not supply

For an actual rational shortcut orbit of odd denominator, with odd
multiplier a and affine sign plus or minus one, the four-step carry

    kappa_j=16 X_(j+1)-a^(O_(j+1)-O_j)X_j

is an integer. This follows by composing the four affine branch maps;
integer input is unnecessary. Therefore

    h_j=16^j kappa_j/a^(O_(j+1)),
    H_n=det(h_(i+j))_(i,j<n)
       =16^(n(n-1)) det(kappa_(i+j)/a^(O_(i+j+1))).

The inner matrix reduces over F_2 to (X_(i+j) modulo2). If its determinant
is one, H_n is nonzero and v_2(H_n)=4n(n-1). Every nonzero H_n has at
least that valuation; an exact denominator a^M then yields
|H_n|>=2^(4n(n-1))/a^M. This is an elementary floor, not an
ordinary-integer separation theorem.

The positive rational center2531/1053, the actual rational perturbation
2531/1053+2^252/(2^504+1), and the ordinary integer lift
(2531+979*2^252)/1053 from
[[theory/spine_potential/paid_excursion/L12979_positive_rational_tangent_energy/_index|L12979's admitted tangent control]]
have identical carries and Hankel determinants throughout their common
252-step word. At h3,K6 the center is source-infeasible, the rational
perturbation has E>1, and the ordinary lift has E<1. Their determinant
profiles cannot distinguish the actual source prices. The fixed negative
shadow -211/179 and actual signed-three17/native-five7 satisfy the same
floor identity in their own arithmetic.

For H_r nonzero, the monic degree-r polynomial p annihilating rows
0,...,r-1 has delta_r(p)=H_(r+1)/H_r, by the block determinant formula.
With r=h+1 this is an admissible shift-difference price. It need not be
affordable: at m27,h3 its price exceeds1, though the full new bank ends
at48 before the first coefficient drop59. At m703,h4 replacing its
exact discrepancy by the Hankel floor gives price>2^77 while the actual
row loss is<2^-16. Those are exact fraction inequalities.

Singular sections also matter. At m=2^32-1, H7=0 and H8 is nonzero;
the monic construction is not defined by the quotient at order7. The
two native late-tail witnesses have H4 through H8 zero. In the repeated
111110 prefix of the variable-tail family, the exact carry recurrence
h_(j+3)=(4096/59049)h_j gives rank at most three while the required
blocks fit. None of these finite singularities refutes complete EC.

The separate source integrality floor retains a different input. For a
primitive integer relation c with actual nonzero integer source
S=sum c_j X_j and beta_j=c_j lambda_j/S,

    delta_i(beta)=(16^i/S) sum_j c_j kappa_(i+j)
                              3^(O_j-O_(i+j+1)).

Consequently S*3^(O_(i+K+1))*delta_i/16^i is an integer. A nonzero
discrepancy has magnitude at least16^i/(|S|3^(O_(i+K+1))). This is a
lower bound with unpaid coefficients and powers of three, not the
required upper correction price. A rational original does not acquire
an integer primitive source automatically.

## An explicit source-plane supplier

When gamma!=0, the complementary direction alone constructs

    v=u-(delta/gamma)q,
    N(v)=Ew+delta^2/g_DC.

[[theory/spine_potential/paid_excursion/L12987_source_plane_energy_supplier/_index|L12987 proposes this explicit price at most one]]
on every wholly live step (h,2h)->(h,2h+2)->(h+1,2h+2). It includes
existence of the source-one construction, uses u when delta=0, and treats
an unavailable correction as failure. It would supply the bounded-energy
contradiction at every height at least two. It is not known necessary for
L529 or strictly weaker than it.

Let P be the weighted carry-kernel projector, alpha=P1,
f=P(Gamma-m), z=P r_h, zeta=<z,alpha>_w and t=<z,f>_w. The
unnormalized vector

    v0_j=w_j(zeta*f_j-t*alpha_j)

is independent of the real initial value on a fixed word. Dividing by
its actual source gives v. With

    a=||alpha||_w^2, r=-<alpha,f>_w/a,
    f_perp=f+r alpha, e=||f_perp||_w^2, omega=<z,f_perp>_w,

its exact price is

    N(v)=(e*zeta^2+a*omega^2)/(e*zeta-a*omega*(m-r))^2.

L12985 proves the identity; it does not bound it. Primitive integer
coordinates keep the actual source divisible by16^(h+1), not a replaced
source equal to that power.

The proposal survives all131 applicable banks with odd positive m<4096,
h<=6 and liveness through the complete NEW endpoint12(h+1). A bank
ending beyond its first coefficient drop is outside this finite domain.
Signed-three17 violates this proposed price already at h1. The actual
native-five full-energy counterexample at h27 also blocks a
multiplier-blind proof. Cycles do not refute a divergence-only theorem,
and finite unit-price failures do not refute all eventual C_m budgets.

An immediate proof input fails: the rational zero of this source-plane
relation need not share the complete word. At m27,h1,K4 that zero is

    r_CM=-1971259996967016929503655/1037455315698557988418203,
    v_2(27-r_CM)=20<24.

The whole new bank is live. All eight specified m27/m703 root tests fail
complete-word admission. The admitted-center toll of L12979 cannot be
applied automatically; a negative root also leaves the coefficient norm
unpaid.

A complete-word test does not need the root itself to be admitted. On a
fixed word the norm of v0 is fixed and its source is A m+B. If A!=0,
its price is C/(m-r_CM)^2. The positive integer realizers are one
residue class modulo2^N. L12985 reduces the largest price over all those
realizers to the one or two permitted integers nearest r_CM, with
source-zero exceptions explicit. The seven wholly live words among the
eight root tests satisfy the price for ALL positive integer lifts, by
that exact reduction. This is seven finite-word families, not an
infinite ordinary orbit or a uniform bound over all words.

The remaining input is an inequality between the norm and the nearest
permitted original-source value for every live word, or a coherent
original-dependent replacement. The integer source floor and the Hankel
floor do not provide it. Source-dependent constants, an unbounded history
window and full optimized Q remain available.

## Whole-target limits and evidence

The [[research/spine_potential/paid_excursion/offset_admission/endpoint_mass|endpoint-mass route]]
still needs Z<=C_(m,B) to cover all bounded classes, or the quantitative
L12984 supplier to cover sublinear envelopes. Linear and faster unbounded
envelopes remain. Neither forced-class escape nor any finite lift closes
those obligations; the full energy supplier is the route covering all of
them at once.

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact source-payment entry point]]
rebuilds the complete corrections, monic and floor controls, both large
source-quotient defects, primitive source-plane relations,131 live banks
and seven integer-lift families. All new results retain author standing.
L529, EC, L12981, L12984 and L12987 remain open.
