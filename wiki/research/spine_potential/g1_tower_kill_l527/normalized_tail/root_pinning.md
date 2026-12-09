---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/root_pinning
desc: The full-source primitive supplier after exact root pinning, signed transport and cofactor conversion; the surviving gap uses one positive integer bank across cofinal cuts.
tags: []
sources: []
created: 2026-10-27T08:10:00Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/root_pinning

***

The target is
[[theory/spine_potential/L527_g1_tower_kill/_index|the exclusion of a positive integer H1 orbit]].
The full-source route uses one fixed bank Y=x_0+1, all even-step
deposits, and the complete odd image content. The exact identities
below are author-recorded, tier 0. The cofinal arithmetic upper
estimate remains open.

## Whole argument and the surviving arithmetic gap

1. H1 supplies unbounded odd runs; a hypothetical positive integer
   H1 orbit is divergent and injective. The full source has arbitrarily
   long zero strings and infinitely many nonzero coefficients, so its
   rational linear complexity is unbounded. Normal Hankel cuts are
   cofinal, and their full Pade kernels and images have rank two.
2. At a normal cut n, use weights 2^l 3^(n-l) and the complete
   odd-saturated image Lambda_n with its unique-lift metric Q_n.
   Select the minimum nu_n(Y) over images nonzero at the original
   bank Y. The prime-guard minimum mu_n is an upper bound for it,
   but can be exponentially larger even when its rejected short
   direction has a negative root.
   [[theory/g1_tower/L3348_primitive_character_quotient/_index|L3348 pays the complete coefficient lift]], and
   [[theory/g1_tower/L3379_positive_bank_guard_gap/_index|L3379 computes the bank-specific selection and proves this separation]].
3. [[theory/g1_tower/L3349_weighted_pade_h1_reduction/_index|L3349 pays the entire positive source]]:
   S_n=O_Y(n+1), using distinct positive integer chart states.
   [[theory/g1_tower/L3350_root_pinned_quotient/_index|L3350 retains the sharper precision M_n=2n+J_(n-1)]].
   Consequently nu_n(Y)>=2^M_n/((Y+S_n)sqrt(n+1)).
4. [GAP] Prove a cofinal upper estimate incompatible with this ceiling
   for the same source and integer. For example
   log2(nu_n(Y)/(3^n*2^J_(n-1)))<=2n/5+o(n) suffices,
   since 3^5<2^8. This charges the full retained prefix precision.
   This conditional input is target-equivalent by the vacuity converse,
   not an independently confirmed weaker keystone.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/_index|The complete nonroot continuation gives the exact lower bound, all-order odd-cancellation calibration and retained-prefix first tests]].
Its missing estimate concerns both reduced directions over full
normal-cut episodes after complete odd saturation. Neither the
prescribed unit-value construction, the unsigned per-cut estimates
nor the empty-prefix divisor establishes that estimate.

The metric has two distinct costs. If ell_n is the primitive root
length, g_n is its value ideal and d_n is its area, L3350 gives

    d_n=ell_n g_n/|z_Pi|,
    g_n/|z_Pi|<=mu_n<=sqrt(g_n^2/|z_Pi|^2+9ell_n^2/4).

The source projection norm is already O_Y(n^(3/2)); the area and
inactive-direction estimates are not. A cofinal area estimate alone
does not control the guarded minimum. A balance assumption can be
sufficient, but its necessity has not been established. Cross-cut
small determinants can pin a rational bank; rationality alone cannot
exclude the integer in question.

## Matching costs and a paid transport alternative

For the same source and cut, changing from Y=x+1 to x shears images
by (u,v)->(u,u+v). This integer unimodular shear preserves full gcd,
odd saturation, the modulo-three guard and the coefficient lift norm.
It does not identify a different source family or give an inverse lift
for a smaller coefficient band.

If g=2^nu o is the full image gcd, using a fully primitive pair costs
D/g and loses nu precision bits. Odd normalization costs D/o and
retains the original M bits. Exactly

    2^M/(D/o)=2^(M-nu)/(D/g).

There is no extra gain from combining the cheaper norm with unreduced
precision. A factor 2-3q in P instead makes its evaluated slope zero;
after full primitive division the image is a constant plus or minus
one. Deflating P alone does not preserve contact. At a normal cut a
nonzero pair cannot have zero image, so simultaneous free deflation
is unavailable.

A different explicit conditional supplier keeps both paid directions.
Let Gamma_n be the slope-divisible sublattice of Lambda_n. Choose an
integer basis R_n whose first row has intercept zero modulo three
and whose second has nonzero intercept. Such a basis follows from
Gauss reduction and an integral swap or one signed subtraction. Its
admissible coefficient vectors are exactly c with c_2 nonzero modulo
three. Define

    g_n(c)=D_n(P_(c R_n)),
    C_(n,m)=sup_(c!=0) g_m(c)/g_n(c).

All preimages have odd denominators, and these norms pay them. If
g_n(c)=sum_j |c dot t_(n,j)|, the supremum is attained at a vertex
of its polygonal unit ball. It can therefore be evaluated at the
finitely many nonzero directions (t_(n,j,2),-t_(n,j,1)). Convexity
of g_m proves this assertion on each edge, without numerical optimization.

Fixing one admissible c across a chain of cuts gives a contradiction if
the cumulative gain

    M_m-M_n-log2 C_(n,m)-log2((Y+S_m)/(Y+S_n))

tends to positive infinity. One may instead estimate the direct
large-block constant; multiplying adjacent constants can overpay.
What remains open is an H1 bound for these source-dependent constants
or for a particular active vector. Generic rank, area and reduction
give no such bound.

## Exact failures and repairs

[[theory/g1_tower/L3351_source_root_cofactors/_index|L3351 supplies the signed root recurrence]]
and a global cofactor formula. At seed 27, cuts 2 to 5, the correction
has squared norm 473850 while the next root has squared norm 437689.
The discarded cross term is -44226. At cuts 7 to 8 the cross term
is positive, and at 8 to 9 even the primitive-root energy decreases.
Thus neither a termwise correction bound nor orthogonal/monotone
energy accumulation is available. A bound on a signed sum could still
use H1, but it must retain the complete saturation and all coefficients.

The replacement W=(Y+f)/(1-3q/2) has integral current-value coefficients
at an actual bank. Its root is exactly the same Pade denominator under
polynomial division. Its neighboring pencils have resultant h_n^2,
and their source cofactor is exactly the higher-contact source ray.
Thus they do not create an independent small supplier. Positivity of
W does not imply positive Hankel minors: the seed-27 minors 28 and
-64 have opposite signs. Individual primitive-pencil smallness is
still an open possible input; negative finite margins do not refute
a cofinal statement or L1467.

The global root formula is

    p_n=K_n/(epsilon_n 2^n h_n),
    E_n(p_n)^2=(6)^(n(n+1))det(N_n N_n^t)/(4^n h_n^2).

It replaces signed accumulation by a positive Gram determinant, but
leaves the cofactor-to-Hankel ratio unbounded. Its exact common
denominator is 2^n h_n/gcd(K_n), including all prime multiplicities.
No chosen support or finite list of minors estimates that ratio.

[[theory/g1_tower/L3352_bounded_source_area_family/_index|L3352 rules out a uniform finite-word area repair]]
from formal H1 and a bounded positive source: its selected-cut area
has logarithm log2(3/2)n^2+O(n) although S_infinity<1. The words
vary with n, and their initial odd depth requires Y>=2^n. It does
not refute a cofinal estimate for one fixed positive integer source.

## Remaining input and first test

The fixed-bank repair retains at every ordinal

    Y+S_m=2^(m+J_m)V_m/3^m>=2^(m+J_m+d_m)/3^m.

These inequalities immediately exclude a fixed bank from the growing
initial-depth area family. They have not bounded the later inverse
Hankel or cofactor sizes. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/rectangular_contact|rectangular continuation]]
keeps all congruences while adding zero-image fibre directions.
[[theory/g1_tower/L3353_rectangular_odd_filters/_index|Complete odd division pays arbitrary mass-one scalar filtering]],
but dimension alone supplies no strict one-norm saving. Affine jets
and optimized filters retain an unproved amplitude and arithmetic
cost. The sufficient cofinal rectangular rate is n/5 after dividing
the norm by 3^n at contact floor(9n/5).

[[theory/g1_tower/L3354_critical_density_h1_sources/_index|Critical-density formal H1 sources]]
satisfy one full real envelope and a bounded positive source without
any exponential real-source decay rate. Thus the single-row
projection shortcut cannot supply a positive linear exponent on
that family. A joint-current-row estimate coupled to the actual
image ideal and root multiplier remains a credible continuation.
The real envelope must not replace the original congruences; it
admits arithmetically incompatible banks. Additional rank, formal
positivity or negative finite margins do not close the named gap.

The algebraic formulas transport to 5x+1 and 3x-1. Any further estimate
must isolate its 3-specific input and retain chart admissibility for
five. The exact original root control remains Delta(s)=9(s-7)/4096,
with reset bank M=1 and chart bank Y=8 at s=7. A finite residue family
or a rationality conclusion cannot replace one positive integer bank.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/_index|Geometric current windows and exact contact payments give a direct implementation of the joint-row route]].
The finite shorter-contact certificate and successful block comparison
leave the same-bank cofinal estimate open. Their complete odd-content
and prefix-price formulas prevent a local reset or a uniform scalar
containment from being counted as an unpaid gain.
