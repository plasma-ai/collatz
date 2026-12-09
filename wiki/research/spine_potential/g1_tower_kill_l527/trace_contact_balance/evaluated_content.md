---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evaluated_content
desc: "Full evaluated content pays a confluent quotient; the cofinal weighted-height input is open and generic repairs have exact obstructions."
tags: []
sources: []
created: 2026-10-29T09:45:00Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evaluated_content

***

The target remains [[theory/g1_tower/L11749_cofinal_trace_root_separation/_index|cofinal paid separation]].
[[theory/g1_tower/L11751_triple_content_confluent_quotient/_index|The full-triple denominator theorem]] proves H|g_U^t and a
complete direct-quotient bound. [[theory/g1_tower/L11752_weighted_anchor_separation_supplier/_index|The adaptive residual-budget theorem]]
then shows that one cheap anchor with log2^+(g_U N(U)/M(U))=o(kT) suffices.
No cofinal anchor selection is proved. Its stronger integer-plane supplier is
[[theory/g1_tower/L11753_trace_weighted_image_height/_index|the open weighted-image estimate]].

Use T=4^k-1, c=(T-1)/2, h=c+2k+21, A=2^(2k+25), B=a^(2k+18),
w=A/B, D=BX-A and the same central-flip trace polynomial G throughout.
For U=(Q,R), S=(QG-R)/X^T; g_U is the gcd of
(B^h Q(w),B^(h-1)S(w),B^(h-1)R(w)). N is the full triple Euclidean norm
and M is the largest absolute triple evaluation. Every coefficient of Q,R
remains paid, because ||U||_pair<=N(U)<=sqrt(1+T^2)||U||_pair.

## Conditional estimate and exact remaining link

For a nonzero cross of multiplicity t, the local scalar quotient J/H has
H|g_U^t. The integer contact W=(HV-JU)/D^t satisfies

    N(W)<=t[11g_U N(U)/(M(U)(B-A))]^t N(V),
    det(U,W)(w)!=0.

This is one division by the entire multiplicity, before content reduction.
The complete proof is in [[theory/g1_tower/L11751_triple_content_confluent_quotient/_index|the denominator claim]]. Choose an
adaptive residual budget C tending to infinity slowly, instead of paying
t as large as k+19 without a corresponding content estimate. The large
space theorem gives height O(kT/(C+1))+O(k^2), and its residual multiplicity
is at most C. [[theory/g1_tower/L11752_weighted_anchor_separation_supplier/_index|The supplier proof]] establishes that the weak
anchor hypothesis suffices with C[T+log2^+(g_U N/M)]=o(kT).

Writing P_U=E_h(U)/g_U and L_B(x,y,z)=max(|x|,B|y|,B|z|),

    g_U N(U)/M(U)=N(U)B^h/L_B(P_U).

Thus the missing input is a lower bound for one cheap anchor's primitive
evaluated direction. Bounding every nonzero point of
Omega={(x,y,z):x N_G=A^T y+B^T z} is sufficient and may be stronger.
There is no converse or independently confirmed weaker keystone assertion.

## Strict contraction and actual-root tests

[[theory/g1_tower/L11754_one_anchor_contact_contraction/_index|A separate strict-descent theorem]] proves that
g_U[1+(8/7)||U||_pair/max(|Q(w)|,|R(w)|)]<B-A forces a cheap transverse
vector to evaluate independently. Its globally minimal transverse vector
argument handles all multiplicities. The weak full-triple supplier permits
a much larger logarithmic loss and avoids a small Q,R evaluation when S is
large. Neither sufficient hypothesis is proved cofinally.

Call this strict inequality (AC), and write M_pair for its two-component
evaluation maximum. Its exact guard is B-A>g_U and
[7(B-A-g_U)M_pair]^2>(8g_U)^2||U||_pair^2.
The first test in `evidence/util/anchor_criterion.py` checks that guard on every retained full
basis row. At T=255 all 58 rows pass for a=3 and5, with minimum slack
log2((B-A)/kappa)=18.8400 and18.4765. At T=1023 all 62 ternary rows
pass with minimum slack27.2595. At T=63 only4 of54 ternary rows and3 of54
five-map rows pass. In particular the shortest ternary row FAILS, with
kappa log2=368.9446 against log2(B-A)=38.0281; its Q,R evaluation is
about2^-366. This refutes an all-k shortest-anchor shortcut. The first
good ternary row has full norm8 and slack5.6901.

The same-source direct-quotient test builds the FULL integer root hyperplane
of a retained anchor with g_U=1, reduces its full metric, selects its short
nonparallel rows, and repairs their genuine clock roots. At T=255 the first
anchor qualifies; at T=1023 the fifth length-sorted row qualifies. The first
four ternary evaluated contents at T=1023 are10,20,12,8, so primitive
coefficient pairs do not automatically have primitive evaluated triples.
All contact coefficients, complete quotient contents, evaluated crosses and
original-prefix margins are checked.

| T | a | anchor log norm | selected rooted input log norm | output log norm | original-prefix margins |
|---|---|---|---|---|---|
|255|3|8.9439|50.1439|8.9698|1403,1447|
|1023|3|31.0418|76.0210|31.6727|9060,9104|
|255|5|8.9439|69.3052|8.9698|-3026,-2963|
|1023|5|31.0418|96.6563|31.6727|-8460,-8390|

Both offset signs give the displayed ternary margins; the direct-quotient
content is1 in each displayed test. These are full root-hyperplane LLL
rows, not a claim about optimal minima. The test deliberately imposes a
root; it does not assert that the original L11744 selected space has one.

Controls. L11747 has G(w)=0 and U=(1+X^n,D). Then E_h(U)=(x,0,0),
x=B^(h-n)(B^n+A^n), and g_U=x. Its huge evaluated content prevents (AC),
even though M_U is close to1. Thus dropping g_U would be invalid. For the
actual trace source G(w) is nonzero because |w|<1/8 and its constant is a
sign, but that alone does not bound g_U. Both signs leave the lattice
criterion invariant. The a=5 criterion can pass, yet L10760 still has a
negative closing margin. Delta(s)=9(s-7)/4096 retains its root at s=7.



### A same-source counterexample to a universal anchor guard

Cheapness and complete
coefficient primitivity do not imply (AC), even cofinally on this exact trace
source. Take a primitive cheap V in K_(h-1) with nonzero evaluation and put
U=(1+X)V. Then U remains a primitive complete contact of log norm O(T), but

    E_h(U)=(A+B)E_(h-1)(V),    g_U=(A+B)g_V>B-A.

The first identity is exact with the indicated ambient grades. Such a V
exists without assuming a new height estimate at grade h-1. Take three
independent O(T)-log-height contacts from L11744 and impose the two leading
coefficient cuts. Their two-by-two minors give a nonzero integer relation
of O(T) logarithmic height; if the cut matrix has smaller rank, a one-row
relation or one vector suffices. Independence of the three contacts keeps
the resulting pair nonzero. A shortest nonzero pair in K_(h-1) is therefore
cheap and primitive, and cannot evaluate to zero because division by D
strictly decreases its norm. Thus every stage has cheap primitive
BAD anchors. This refutes an attempted source-independent bound for ALL
cheap contacts, not the existential anchor supplier. Dividing the factor
1+X and silently keeping the original ambient grade does not repair the
criterion: the newly padded evaluated triple gains a factor B instead.
Regrading must also pay for a transverse contact at that smaller grade.
The minimum-grade bound alone does not guarantee a two-direction space
at the resulting grade. A source-specific selection or primitive-image
argument, rather than a universal cheap-vector bound, is required.


## Confluent tests and controls

`evidence/util/confluent_content.py` obtains COMPLETE K_(h-t) by both leading-coordinate
cuts of the retained full K_h, then uses

    U=(1+X)U_0+D^t V_0,  V=U_0,

with an evaluated-independent seed pair. All planted inputs remain in the
ORIGINAL K_h, including t=20. It checks every contact coefficient, every
component's jet equation, the integer-jet divisibilities, H|g_U^t, the
complete primitive X relation, the direct-quotient inequality with exact
rational outward norm bounds, quotient content, evaluated
cross and both original-prefix offset signs. Here H=(A+B)^t; multiplicity
cannot be dropped from the denominator estimate. These constructed roots
do not assert a root in the actual selected shortest space.

At T=255,t=20,a=3 the reduced H has 825 bits versus 128039 bits for the
raw one-component denominator; the complete quotient has log2 pair norm
846.355015, content one, and prefix margins (2222,1396). At T=1023 they
are 888 versus 481632 bits, norm965.827229, and margins(9901,9011).
Both offset signs agree. For a=5 the corresponding margins are
(-1826,-3035),(-7204,-8503), as required by the negative closing margin.
The t=1,3 tests also pass at both orders and both multipliers.

`evidence/util/anchor_triple_score.py` checks the RETAINED shortest pair row, without
asserting global shortestness in either metric. Its log2(g_U N(U)/M(U))
at k=3,4,5 is respectively (3.403678,3.349021,8.125276) for a=3 and
(3.403678,3.352514,5.800692) for a=5. In particular the T63
failure using only Q,R evaluation disappears when S is included: the pair
evaluation was about2^-366, but the residual has absolute value about2.
These are finite checks of the repaired input, not a cofinal selection proof.

`evidence/util/evaluation_image.py` finds the FULL image index [Omega:E_h(K_h)]=2 at
T=63,255,1023 for both a=3,5 by the gcd of ALL two-minors in an exact
Omega basis. These are finite equalities, not a cofinal index theorem.
The parity obstruction is expected: modulo2 a sign source makes the
three evaluated components equal, while Omega only forces x=z.

The new denominator and metric arguments are algebraic and retain both
offset signs. Only the final positive coefficient
((8-5log2(3))/3)kT-o(kT) is ternary; the five-map coefficient is negative.
Delta(s)=9(s-7)/4096 retains its actual root at s=7. Nothing here acquires
an arbitrary H1 word from one original positive ordinary integer.



## Weighted integer-plane and continued-fraction first tests

Set mu=N_G A^(-T) modulo B^T. The exact bound proved in
[[theory/g1_tower/L11752_weighted_anchor_separation_supplier/_index|the supplier theorem]] is

    lambda_Omega>=sqrt(B^(T+1)/(a_max+2)),
    log2(B^h/lambda_Omega)<=(2k+20)log2 B+(1/2)log2(a_max+2),

where a_max is the largest regular continued-fraction quotient of mu/B^T.
The cofinal requirement log2(a_max+2)=o(kT) is open. Bounding all quotients
is stronger than bounding only the central jump relevant to the weighted
minimum. The finite evidence checks both formulations without asserting
an asymptotic implication from the sample.

| k | a | exact a_max | CF outward loss bits | Gauss outward loss bits |
|---|---|---|---|---|
|3|3|2915|995|991|
|3|5|1996|1455|1451|
|4|3|152036|1163|1155|
|4|5|33505|1698|1692|
|5|3|87019|1340|1333|
|5|5|148239|1960|1952|

An outward loss L certifies lambda_Omega>=B^h/2^L by integer inequalities.
No floating logarithm decides these certificates. The Gauss test checks
unimodularity in an exact Omega basis, reduction inequalities and the norm
comparison; its centered Euclidean deficits from B^((T+1)/2) are under one
bit at these orders. None of these finite numbers bounds a later order.

The exact one-flip source relation can be written at this scalar interface:
if N_0,mu_0 are the clean values and s_c the original central sign, then

    N_G=N_0-2s_c A^c B^c,
    mu=mu_0-2s_c A^(-(c+1)) B^c (mod B^T).

This is a genuine identity, but control of the Euclidean quotients under
this particular middle-digit perturbation is still missing. Congruence
information alone is not an estimate for those quotients. A tested
mechanism is to exploit that perturbation together with the clean trace
autocorrelation to bound the central Euclidean jump; the exact CF and Gauss
first tests above make the numerical target explicit, not proved.

The test checks the displayed clean-to-flipped identity at all six clocks.
A monotone maximum-quotient transfer is FALSE even on the trace source:
at k=4,a=3 the clean maximum has log2=13.600494 while the flipped maximum
is 152036 (over 17 bits). At k=5,a=5 the corresponding clean log2 is
15.270587 while the flipped maximum is148239 (over17 bits). The log losses
are finite and small here; no cofinal small-loss estimate follows.

Nor is there a source-independent small-loss theorem for a central sign
flip. Let G_0=1+...+X^(2c), G_1=G_0-2X^c, and 0<A<B with B odd,
gcd(A,B)=1.
For G_1, reduction of the Omega relation modulo B^c gives
x+(B-A)y=0 modulo B^c. If L_B(x,y,z)<B^c/2 this is an integer equality.
Substituting x=-(B-A)y back gives

    B^(c+1)(z+y)=2(B-A)A^c y.

Hence B^(c+1) divides y, forcing x=y=z=0 under that size bound. Thus
lambda_Omega(G_1)>=B^c/2 and its IG loss is O(k^2). Flipping its center
back gives G_0 with lambda_Omega<=B and loss Theta(kT). All coefficients
are signs. This rules out a generic central-flip stability bound, not the
specific clean-trace-to-one-flip direction or the conjunction of every trace
rank and grade property. A further repair must actually use the trace source.

## The degree-for-denominator shortcut has a precise obstruction

A proposed repair tries to replace a large scalar relation
by two small polynomial multipliers using the O(k) available grade allowance.
For V(w)=(beta/alpha)U(w), gcd(alpha,beta)=1, suppose polynomials P,Q of
degrees at most L satisfy P(w)V(w)=Q(w)U(w) with P(w)!=0. Then

    p=B^L P(w), q=B^L Q(w) are integers,
    beta p=alpha q, so p=alpha m, q=beta m for nonzero integer m.

As 0<w<1, coefficient l1 norms therefore obey

    max(||P||_1,||Q||_1)>=max(|alpha|,|beta|)/B^L.

In L11747's sparse control, alpha=B^n+A^n, beta=A^(n-1)B,
n=(T+1)/2. Even the full one-division degree allowance L=h-n=2k+20
leaves the lower bound B^(n-L), with log Theta(kT). The exact checks
give ternary lower logarithms 228.235,4120.903,21390.654 at k=3,4,5.
Short solutions furnished by a generic many-variable Siegel estimate can
all have P(w)=Q(w)=0 instead; these do not solve the scalar relation.
This refutes that generic shortcut, not a source-specific trace estimate.
The full-triple theorem supplies a different repair: it controls the denominator
using all three evaluations before estimating the single direct quotient.


## Proper-subfield boundary

[[theory/g1_tower/L11750_proper_subfield_contact_collapse/_index|The exact proper-subfield collapse]] proves F L=pK and L=D_s K
for every proper subfield and k>=7, with both cuts imposed. The complete
quadratic-subfield first tests give congruence ranks (16,58,58) at k=4 and
(32,62,62,62) at k=5, image indices 2^132 and 2^218, and common full-pair
contents 4 and 8. The binary image has rank zero before division and rank
two after division. At k=4,5,6,7 the compressed fiber-parity ranks are
16,32,64,70 on contact dimensions 58,62,66,70. The all-order proof explains
the injective k=7 test. A separate geometric estimate is not ruled out,
but the coordinate round-trip F D_s U=pU has identically zero cross.

## Controls and scope

The reported margins use [[theory/g1_tower/L10760_one_flip_paid_space/_index|the same complete original-prefix pullback]].
Both offset signs remain, and the multiplier-five leading coefficient
(8-5log2(5))/3 is negative. Delta(s)=9(s-7)/4096 still vanishes at s=7,
M=1,Y=8. Every contact calculation uses the original prescribed sign
source. It does not acquire such a source from one arbitrary ordinary
positive integer H1 orbit. All proofs and tests here are author-recorded.
