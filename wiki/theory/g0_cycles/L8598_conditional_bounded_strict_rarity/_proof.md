---
name: theory/g0_cycles/L8598_conditional_bounded_strict_rarity/_proof
desc: "Conditional full bounded-family rarity via local ternary content and an affine reset."
tags: []
sources: []
created: "2026-10-28T08:30:00Z"
updated: "2026-10-28T08:30:00Z"
---

# theory/g0_cycles/L8598_conditional_bounded_strict_rarity/_proof

***

## 1. Statement, conventions and standing

This is the conditional author argument for [[theory/g0_cycles/L8598_conditional_bounded_strict_rarity/_index|L8598]].
The explicit external premise is (SU3) in section 3. Without it, no full
bounded-family rarity conclusion is asserted here. No independent examination
of this argument is included. The finite evidence tests its algebraic
interfaces and exact failed reductions, not its asymptotic conclusion.

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the literal BOD source and original-family conventions]].
Write alpha=log2(3), x_i=n_i/D with D=2^E-3^K prime to six, and
N(z)=|z| |z|_2 |z|_3. A strict member means a nonzero original primitive
integer-coefficient form T with N(T)<1. The bounded enlargement uses
nonzero coprime |p|,|q|<=3 and an anchor at any triangle presentation label,
including inactive labels; s is a distinct label of the same height as t.
All combined gcds are actual gcds. Reversing the overall sign does not
change strictness, so q>0 suffices for displayed formulas and finite tests.
The limit is along the upper-convergent BOD source sequence, whose minimum
height b0 tends to infinity. Positions and proposed height recipes are
enumerated before asking that a literal source realizes them.

## 2. Exact transfer and failed reductions

### 2.1 SCT-1 and SCT-2: proved, with the stated hypotheses

For a connector G from the last label of X to the first label of Y, write

    A_G = sum_m c_m 3^nu_m 2^(F_W-Phi_m),
    L_X = sum_(m in X) c_m 3^(steps f_X->m) 2^(exp m->l_X).

All other clusters are separated from X by a complementary connector.
Modulo 2^E_min, A_G=3^nu_(f_X)*L_X. Modulo 3^n_min,
A_G=2^(F_W-Phi_(l_Y))*L_Y. Consequently the two predicted valuations
are exact when respectively v2(L_X)<E_min and v3(L_Y)<n_min.
Zero slopes give no prediction. Interleaving clusters are excluded.

The five-band pigeonhole for at most four presentation/anchor labels is
also valid. In the proof below choose C sufficiently large, rather than
fixing C=8, and choose eps_0 sufficiently small. With

    eps_i=eps_0*C^(-i),  i=0,...,5,

an empty band produces connectors of length at least eta*J, eta=eps_i,
and total internal cluster span at most 3*eta*J/C. There are only five
possible choices. If only one connector remains, all labels lie in one
short ordinary interval or one short closing wrap, covered respectively
by L8593 or L8595. No numerical epsilon or onset is asserted.

### 2.2 Binary decoding requires a nonclosing window

Length of an outgoing connector does NOT by itself provide binary digits
before its closing step. A connector leaving label K-1 encounters the
closing exponent immediately. The binary window must be specified to
avoid that step. The existence of small slopes does not justify choosing
an arbitrary payer. This refutes that inference, not the probability
conclusion as a standalone statement.

The useful corrected criterion is more general. If actual binary and
ternary gap carriers sigma2,sigma3, possibly from different gaps, satisfy

    sigma2 + alpha*sigma3 <= log2(A)+J/2,

and the selected binary gap has cJ NONCLOSING steps after its endpoint,
while the selected ternary gap has cJ steps before its endpoint, then
L8587's |T|>=c0*A*2^J and L8591 pay strictness. A is the original genuine
triangle's leading coefficient. Add the two tail probabilities; never
multiply overlapping prime tails. The carriers need not each be small:
the coefficient factor A supplies a real-size allowance.

This criterion is proved by the same residue implication as L8591.
One valuation must exceed its carrier by a fixed multiple of J. A fixed
physical subwindow of the relevant connector supplies linearly many
blocks. Its conditional permutation bound averages to (5/8)^number_of_blocks.
Height realization is kept in the event, never conditioned on.

### 2.3 Zero slope does not automatically invoke L8594: false inference

On literal BOD seed 10 take triangle (5216,5217,3), same-height pair (4,3),
p=-2,q=1, with the canonical triangle oriented positively at the top.
The heights are (1806,1805,17,17). Put d=1788 and A=2^(d+1)-2. The ACTUAL
primitive member is

    T=A*x_5216-(A+1)*x_5217+3*x_3-2*x_4.

The lower edge has exponent one, so its slope vanishes and its entire
contribution is -1. The upper edge has exponent three. Exactly,

    3*T=(5*A-3)*x_5217-(A+3).

The lower local fixed point is -1 and the upper one is 1/5. The surviving
shift (A+3)/(5*A-3) is neither, and depends on the remote height gap.
L8594's common-fixed-point hypothesis is therefore not automatic.
The form is not strict; this is a counterexample to the reduction, not
to B-S. The shared replay's `projection.py` retains the literal reconstruction.

A first repair keeps the affine constant. With Q=2^(d+1), the projected
pair is R=5Q-13, C=-Q-1 and R+5C=-18. Thus its joint ternary content is
at most two, and R is odd. If R's ternary carrier is large, the actual
ternary valuation is bounded by C's; otherwise a residue tail applies.
This pays this subfamily whenever the surviving state has a nonclosing
binary window. The identity, content bound, and size inequality were
checked for d=1,...,2000. The reset below handles the blocked window more
generally, without assuming a common fixed point.

### 2.4 Nonzero post-closing slope need not have local binary size: false

Another literal seed-10 member has triangle (15595,4265,3), pair (4,3),
p=2,q=1, heights (5349,1472,17). Here m=3877,d=1455,gcd(m,d)=1.
The one-step post-closing cluster has coefficients 2^m-3 and 2, and

    L_post=2*(2^m-3)+3*2=2^(m+1).

It is NONZERO and has v2=3878 despite span one. This defeats the proposed
local-size shortcut that the post-closing slope is local unless it vanishes.
The untouched middle coefficient is odd and has v3=1; it supplies a
valid alternative payer. The repair scan found 122 such large nonzero
post slopes among 17864 original wrap forms. No zero post slope occurred
in that declared sample; this is not an emptiness proof.

Thus the claimed reduction to only "zero post slope AND no other small
ternary payer" was not established. The proof below replaces it.

## 3. Qualified source input: local ternary content without root counting

### 3.1 Exact premise and its standing

The source is the already held transcription
`library/evertse_1984_sums_of_s_units/evertse_1984_sums_of_s_units.md`,
Theorem 2, display (14), with the norm/height conventions (2)--(3).
The source card says claims checked, proof unverified. Its theorem proof
and underlying Schlickewei input are not reconstructed here. The T={3}
specialization is an explicit premise of this conditional
argument. No reconstruction of the source proof, additional visual
inspection, or independent examination of this specialization is included.

The precise additional premise used below is: for each epsilon>0 and
fixed n, integer signed pure 2,3-units z_1,...,z_n having no nonempty zero
subsum obey

    |sum z_j|_3 >= c_(epsilon,n) * max_j |z_j|_3
                              * (max_j |z_j|)^(-epsilon).       (SU3)

This is display (14) with K=Q, S={infinity,2,3}, T={3}.
For each signed pure unit, the product of its three S-absolute values is
one. The source's vector norm on Q is the maximum ordinary coordinate
size, so no projective height is substituted for an arbitrary unscaled
vector. This is a direct conditional specialization. Constants and onset
are ineffective. No source standing is increased.

### 3.2 Conditional lemma: every nonzero short-cluster ternary carrier

For a genuine triangle put

    w=m+d,  g=gcd(m,d),  G=2^g-1,
    c_top=2^m(2^d-1)/G,
    c_mid=-(2^w-1)/G,
    c_bot=(2^m-1)/G.

An original bounded member has coefficients
(q*c+p*(e_s-e_t))/h, where h is its ACTUAL combined gcd (h<=3).
For any cluster X of step span r and exponent sum F, multiply its slope
by hG. Each triangle entry expands into two signed pure 2,3-units;
the perturbation adds four. There are at most TEN terms. Every term has
ternary exponent between zero and r+1, and ordinary size at most

    2^(w+F+alpha*r+O(1)).

Delete exact zero subsums only in this slope expansion until none
remains. If L_X!=0, a nonempty residual remains, with the same term bounds.
Its sum is hG*L_X. Apply (SU3) with the minimum constant for up to ten
terms. Since v3(hG)>=0,

    alpha*v3(L_X)
      <= alpha*(r+1)+epsilon*(w+F+alpha*r+O(1))+C_epsilon.  (TC)

The actual primitive divisor has not been replaced. Deletion does not
change the slope and removes NO affine constant from the source form.
The residual need not retain the largest original term; only an upper
bound on coordinate size and a lower bound on its ternary maximum are
used, so the inherited largest-term-loss examples do not invalidate this
step.

For a nonclosing cluster F<=3r. For a closing cluster, its labels include
both sides of the closing step, so k<=J+2r+O(1); hence F<=J+5r+O(1).
Always w<=J, since all source heights are nonnegative. Thus (TC) makes
v3(L_X) smaller than eta*J/10, uniformly over EVERY nonzero cluster at the
chosen scale, by first choosing C large and then epsilon small relative
to eps_4, and finally taking J sufficiently large. The fixed ineffective
C_epsilon is absorbed only at that last step.

This supplies the nonzero cluster ternary bounds, CONDITIONALLY on SU3. It needs no distribution of roots and no
binomial atom bound times a polynomial number of recipes.

First test: the shared replay's `unit_expansion.py` checks 1123 clusters on three literal
sources, 4410 pure-unit terms and 87 exact zero-group deletions. All
expansions, term-count/height bounds, and retained sums pass. This verifies
the interface algebra, not the external theorem or an effective constant.

## 4. Structural simplification: anchors are local

Equal-height labels in BOD have bounded NONCYCLIC temporal separation.
Indeed an interval of r nonclosing steps has at least floor(r/4)-2 full
blocks. The product of its two boundary partial multipliers is at least
(3/8)^2, and every complete block multiplier is at least 81/64. The
positive affine increments give

    x_j/x_i >= (9/64)*(81/64)^(floor((j-i)/4)-2),  i<j.

At j-i>=64 this exceeds two, impossible at equal heights. Consequently
|s-t|<64 for every legal bounded anchor. This also excludes a same-height
anchor joining the two ends across the closing step when k is large.
The exact sample maxima were 28,35,25 on seeds 10,27,2473.

For sufficiently large J the smallest internal cutoff eps_5*J exceeds
64. Therefore s and t belong to the SAME pigeonhole cluster. A genuine
bounded member has at most three clusters, with triangle labels
partitioned among them. This is a uniform structural argument, not an
extrapolation from the sample. Pair-based and all-equal cases retain
L8597's separate coverage, including inactive presentation anchors.

Nonclosing intervals separated by eta*J have their height bands strictly
ordered, because their linear block growth dominates the O(J/C) internal
spans once C is large. A cluster containing the closing step in a
multi-cluster genuine presentation must contain its highest and lowest
triangle labels; the middle triangle label forms the other cluster.
The anchor lies with its triangle label. Three triangle labels in the
closing cluster would force the anchor there too, leaving only one
cluster. These facts exhaust the arrangements below.

## 5. Conditional completion of B-S

Work at the source/ordinary-size/short-support standings already held in
L8581, L8587 and L8591--L8597, and add the explicit premise (SU3).
Use presentation labels, including a coefficient that becomes zero after
combined division, whenever they affect legality. Let A be the original
genuine triangle's top coefficient. Actual bounded coefficients have
absolute value at most 9A. Outside the bounded-width local exceptions,
L8587 gives |T|>=c*A*2^J; those exceptions are in the held short-support
or integer-constant cases.

Let L be the sum of internal cluster spans, n_*=eta*J the prescribed
connector lower bound, with L<=3n_*/C. All constants below are absolute
and independent of the coefficient recipe and the source word. Choose C
large enough for ALL of the displayed elementary comparisons, then
choose eps_0 and epsilon small enough. This is one compatible ordering
of constants; it supplies no usable numerical onset.

### 5.1 Three nonclosing clusters

The anchor is in one of them. One of the low or middle triangle labels
is unperturbed and alone in its cluster. Its primitive canonical
coefficient is odd; multiplication by |q|<=3 and actual division leave
binary valuation at most one. Its outgoing connector is nonclosing.
SCT-1 therefore gives a binary carrier at most one with n_* steps of
room. Any nonzero cluster, in particular an untouched singleton, supplies
a small ternary carrier by (TC) and SCT-1 at its incoming connector.
The corrected payer criterion proves the required exponential tail.

### 5.2 A closing cluster and a middle cluster

If the anchor lies in the closing cluster, the middle cluster is a
singleton. Its coefficient is q*c_mid/h, has binary valuation at most
one, and its outgoing gap is nonclosing. It also has a small ternary
carrier, either by its repunit formula or (TC).

If the anchor lies with the middle label, the closing cluster consists
of the untouched top and bottom triangle labels. Its slope is

    L_wrap=(q/h)*(c_top*2^F+c_bot*3^r),

where F includes k, and c_bot is odd. For large J its binary valuation
is precisely v2(q*c_bot/h)<=1. Its outgoing connector starts AFTER the
closing step and is nonclosing. SCT-1 transfers this binary carrier.
The same nonzero closing-cluster slope, or the middle slope when nonzero,
has a small ternary carrier by (TC), transferred at its incoming gap.
Both cases are paid by the corrected criterion. In particular the
large-post-slope counterexample in section 2.4 is handled by the middle
singleton, not by a false local bound on its post slope.

### 5.3 Two nonclosing clusters, nonzero lower slope

Write the lower cluster [a,b] and upper [c,d], with spans r_L,r_U,
exponent sums F_L,F_U, slopes L_L,L_U. The nonclosing connector b->c has
length n and exponent sum E_G; the wrapping connector d->a has length n'
and exponent sum E'. Both n,n'>=n_*. Exact identities are

    A_(b->c)=2^(E'+F_L)*L_U+3^(r_U+n')*L_L,
    A_(d->a)=2^(E_G+F_U)*L_L+3^(r_L+n)*L_U.             (CC)

Suppose L_L!=0. Coefficient size and the local word give

    v2(L_L) <= log2(A)+(3+alpha)*r_L+6.                (LB)

The actual cyclic affine relation, with its positive corrections, gives

    E' >= w+alpha*n'-2*(r_L+r_U)-O(1),

where w is the total triangle height width. Since log2(A)<=w, choosing C
large makes E'>v2(L_L). The first identity (CC) has binary carrier exactly
v2(L_L), including when L_U=0. The outgoing connector is nonclosing.
By (TC), v3(L_L)<n/10; the second identity transfers it as the incoming
ternary carrier. Their weighted sum is at most log2(A)+O(L)+o(J), which
is below log2(A)+J/2. The two different connectors pay the two tails.
This is the coefficient allowance required by section 2.2.

### 5.4 Two nonclosing clusters, zero lower slope

If also L_U=0, both cluster contributions are dyadic constants. Their sum
lies in Z[1/2] and also in D^(-1)Z with odd D, so it is an integer. A
nonzero one is not strict. Otherwise L_U!=0 and (CC) simplifies to

    A_(b->c)=2^(E'+F_L)*L_U,
    A_(d->a)=3^(r_L+n)*L_U.                            (ZC)

If at least delta*n_* nonclosing steps remain after d before the closing
step, use the second coefficient for binary decoding. Its binary carrier
is v2(L_U)<=log2(A)+(3+alpha)*r_U+6. Use the first coefficient for ternary
decoding, with carrier v3(L_U) supplied by (TC). Thus (ZC), (LB) and the
corrected criterion pay this case without a common-fixed-point claim.

It remains to treat an upper cluster close to the closing step. Fix delta
small, so R=K-c<=r_U+delta*n_*+O(1). The lower cluster's entire
contribution is a dyadic constant C_L. Let a_i be the standard backward
pullback of zero from the closing step (L8581), and put

    beta=C_L+sum_(i in upper) c_i*a_i.

Every a_i has denominator dividing 3^R and absolute value below 64.
C_L has denominator dividing 2^F_L; its cleared numerator, from the
actual local affine maps and coefficients bounded by 9A, is at most
A*2^(C0*r_L+O(1)). Therefore, if beta!=0,

    v2(beta) <= log2(A)+C1*L+alpha*R+C2.               (BR)

This uses the size of the COMPLETE cleared numerator. The lower affine
constant is retained. No root classification, joint injectivity, or
unbounded family of independently selected rational shifts enters.

The missing margin comes from the positive block growth on the two
boundary arcs. With gamma=log2(81/64)/4>0,

    k-w >= gamma*(n'-1)-C3.                           (BM)

To derive it, compare h_(K-1)-h_top along the upper boundary arc and
h_bottom-h_0 along the lower one. Their total length is at least n'-1;
each nonclosing interval has height growth at least gamma times its
length minus an absolute boundary constant. Finally
k>h_(K-1)-h_0+alpha-1. This proves (BM) with an absolute C3.

Choose C large and delta small so that C1*L+alpha*R+C2 is less than
(gamma/2)*n_* for large J. Since log2(A)<=w, (BM) and (BR) give

    v2(beta)<k.

The exact virtual recurrence yields T-beta in 2^k*Z[1/3], because the
lower cluster has identically zero slope. Hence

    v2(D*T)=v2(beta)<=log2(A)+O(L+R).                  (RESET)

If beta=0, T is an aligned original integer-coefficient form, and
L8581 gives N(T)>=x0. If beta!=0, strictness and ordinary size force a
ternary valuation exceeding v3(L_U) by a fixed multiple of J. The first
coefficient in (ZC) has exactly this ternary carrier. The incoming
nonclosing connector has n_* steps and pays the tail. This closes the
blocked-binary case without discarding any affine constant.

First test: the shared replay's `reset.py` reconstructs 3480 genuine original
members on seeds 10,27,2473 with zero lower slope, lower contribution -1,
and upper clusters within 80 steps of the closing edge. In every case
k>v2(beta), v2(DT)=v2(beta), and the incoming actual ternary carrier
equals v3(L_U). The pure-unit upper expansion also agrees exactly.
This is a test of the pivotal reset, not a numerical proof of (BR)--(BM).

### 5.5 Probability and complete family coverage

Single clusters use L8593/L8595. Pair-reduced presentations, inactive
anchors, and all-equal fallback use L8597. Sections 5.1--5.4 treat every
remaining genuine presentation, with the anchor locality of section 4.
All original combined gcds and every affine constant remain.

For a fixed proposed recipe, condition on local cluster words, all types,
and the complement of the chosen decoder gap. The relevant coefficient
and thresholds are fixed, and realization of the proposed heights stays
in the event. In the reset case the extra upper boundary word is outside
the ternary decoder gap. Select deterministic physical windows from the
positions and the prescribed scale BEFORE averaging types. Each contains
at least c*n_*-O(1) complete blocks. L8591 therefore gives a bound
C*(5/8)^(c*eps_4*J), uniform in the conditioned data.

There are only polynomially many proposed positions, heights, cluster
choices and bounded p,q at height J. Deterministic BOD height occupation
also bounds the indices of labels at height <=J by O(J). Summing a fixed
polynomial times exp(-c'J) from b0 to infinity proves B-S because b0 tends
to infinity. The source theorem's uniform but ineffective constant costs
only an ineffective starting height, not a union over types or words.

**Standing:** this is a conditional author argument for the complete B-S
statement. Its external premise is SU3 at the explicit qualified scope
above. It is not an independently examined theorem, an effective bound,
a complete rational-supplier refutation, or progress past the integral
full-return obstruction by itself.

## 6. Verification scope and controls

Standing: conditional author deduction, tier 0. Its premise (SU3) is
identified exactly; the source theorem and its underlying Schlickewei input
have not been reconstructed here. The complete deduction has not undergone
independent adversarial examination. The source specialization, cluster
exhaustion, full reset denominator and boundary margin, and fixed-window
conditioning are the specific examination obligations.

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/cluster_transfer/evidence/_index|finite replay]]
retains every tested witness and actual primitive coefficient. It certifies
neither an effective onset nor the external premise. The carrier algebra
also holds on native 3x-1 cycles through 5 and 17 and 5x+1 cycles through
13 and 17. It therefore supplies no exclusion of those controls.

The probabilistic argument uses specifically the positive 3x+1 affine
increments, BOD block multipliers at least 81/64, constants 65,89,125,179,
the prime set {2,3}, and the held ordinary-size and virtual-offset lemmas.
All BOD states are literal positive rationals. The integer obstruction
N(z)>=1 for nonzero integer forms is a separate fact about one integral
orbit. This conditional source estimate supplies neither that orbit's
strict member nor uniform integral full-return exclusion.
