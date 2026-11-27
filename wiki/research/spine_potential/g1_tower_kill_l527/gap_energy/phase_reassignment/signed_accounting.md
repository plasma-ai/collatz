---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_accounting
desc: Exact signed subgroup and whole-row prices, sharp positive grouping bounds, and scoped failures of free cancellation and count-only capacity.
tags: []
sources: []
created: 2026-10-27T12:30:00Z
updated: 2026-10-27T12:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_accounting

This supplies the accounting needed by the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/_index|complete original-source sketch]].
Everything on this page is author-recorded. All logarithms are base two,
alpha=log2(3), and out removes factors two and three. For a nonzero integer
zero relation, put g=gcd, H=max absolute primitive coordinate,
W=product of all primitive outside parts, and Phi=log H-log W.
The identities below do not require nondegeneracy; applying a
fixed-dimensional arithmetic upper theorem does require it.

## Exact subgroup and whole-row identities

For nonzero signed integers x_1,...,x_s with nonzero sum y, write

    h=gcd(x_i), M=max |x_i|, lambda=log(M/|y|),
    delta_p=v_p(y)-min_i v_p(x_i), p=2,3.

Directly substituting the full gcd and outside product gives

    Phi(x_1,...,x_s,-y)
      =max(lambda,0)+delta_2+alpha delta_3
       -sum_i log out(x_i)+s log out(h).                 (1)

Indeed the height is max(M,|y|)/h and the outside product is
out(y) product out(x_i)/out(h)^(s+1). Expanding log out(y) proves
(1). For a signed coefficient x_i=c_i t_i, its smooth factors can
change both delta values; its outside coefficient is also charged.

Three small examples distinguish the terms. The relation (9,2,-11)
has Phi=0 while lambda<0. The relation (27,9,-36) has delta_2=2 and
Phi=2. The relation (27,54,-81) has delta_3=1 and Phi=alpha. As an
operation on 27+9=36, the last example must retain the complement:
81+(-45)=36. Thus signed improvement is not confined to ordinary
absolute-value cancellation. Smooth coefficient changes can create
new prime-adic collisions, with their full complement still owed.

Conversely, a degenerate subgroup gives no arithmetic contradiction.
The smooth relation (H,-H,1,-1) has unbounded Phi at fixed size and
contains a zero pair. Adjacent unit-toll terms can also have exact
smooth-coefficient circulations. A large internal cancellation ratio is
not a useful improvement in the complete row unless its residual and
nondegeneracy are retained.

For a complete signed operation y_1+...+y_R=z>0, all coordinates
nonzero, let g=gcd(y_G), M=max(z,|y_G|) and N=v2(z). Then

    Phi=log(M/z)+N-v2(g)+alpha(v3(z)-v3(g))
         -sum_G log out(y_G)+R log out(g).               (2)

If z is the largest coordinate, an equivalent endpoint-cancelled form is

    Phi=N-v2(g)+alpha(v3(z)-v3(g))
         -sum_G log out(y_G/g).                         (3)

There is no additional log out(g) in (3). The relation (15,5,-20)
has g=5 and H/W=4, not 20. Every operation in the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_transport/_index|terminal-transfer tests]]
uses this same complete norm.

## Positive partitions and their complete chain rule

The paid normalization and bounded source absorption give the row

    z=2^N m_f=t_0+...+t_m,
    t_0=3^p_0 C_0, t_i=2^b_i 3^p_i C_i,
    0=b_1<b_2<...<b_m<N,
    p_0>p_1>...>p_m, gcd(C_i,6)=1.                       (4)

All terms are positive. Partition them into R>=2 nonempty groups and
write Y_G for the group sums. Let J be the first toll outside the source
group, g0=gcd(t_i), gR=gcd(Y_G), and D_G=out(Y_G).
The minimum ternary valuation stays p_m. The dyadic valuation of gR
is b_J: replace the initial source-group prefix by its exact sum and
compare it with the first omitted toll. Consequently

    Phi_full=N-sum_i log C_i+(m+1)log out(g0),
    Phi_R=N-b_J-sum_G log D_G+R log out(gR),
    Phi_full=Phi_R+b_J
      +sum_G(log D_G-sum_(i in G)log C_i)
      +(m+1)log out(g0)-R log out(gR).                   (5)

The common-factor terms cannot be dropped. An actual seed-33 four-row
prefix has terms (37179,729,972,2592,1536), endpoint 43008 and N=11.
Its full outside gcd is one. The partition {0,3,4}/{1,2} gives sums
41307 and 1701 and outside gcd seven, so the last contribution in (5)
is -2 log 7. The evidence regenerates the actual shortcut orbit.

Let D_k be the sum of the k largest consecutive b-gaps after b_J,
with D_0=0 and with all available gaps used if k exceeds their number.
The sharpened span bound is

    Phi_R<=N-b_m+D_(R-2)+R log out(gR).                 (6)

To prove it, replace t_0+...+t_(J-1) by its exact positive sum S.
It has dyadic order b_J and ternary order p_(J-1). All remaining terms
have distinct increasing dyadic starts and decreasing ternary phases.
The new source group and the group containing t_J both begin at b_J.
Each group's least ternary phase is unique, and its largest-index term
is a lower bound for its positive sum. Its outside part therefore pays
at least the group's dyadic span. The R support intervals have at most
R-1 connected components, since two start together. They miss at most
R-2 gaps between b_J and b_m. Summing their span prices and applying
(5) proves (6). An exact source-prefix group has span zero and causes
no exception.

For two groups this simplifies to

    Phi_2<=N-b_m+2 log g*, g*=out(gR).                  (7)

At the short good terminals in the
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/short_reset_interface|short-reset selector]],
N-b_m=o(N). Retaining Phi_2>=delta N-O(1) would require
log g*>=delta N/2-o(N). If the source is isolated, g* divides the
fixed source coefficient C_0, which cannot meet this requirement.
For a consecutive prefix cut, g* is exactly the outside gcd of the
cut bank and final bank. An interleaved source group is generally not
an actual orbit bank.

## Source-containing groups and the final toll

Let Y0 be the positive source group in (4), with p_s=v3(Y0).
Since v2(Y0)=v2(gR), cancelling its primitive outside coefficient gives

    H/W=(z/Y0)3^(p_s-p_m)
         /(out(z/gR) product_(G != source) out(Y_G/gR)).  (8)

If the source group contains the final toll, its least ternary phase is
p_m. Therefore H/W<=z/Y0<=z/t_0, regardless of the number of groups
or their common outside factor.

For a divergent positive integer orbit, no state repeats. In the chart
y=x+1, the exact ratio z/t_0 is the product of 1+1/y over even input
states in the prefix. These states are distinct positive integers.
Ordering h of them bounds the product by
product_(a=1..h)(1+1/a)=h+1<=N+1. Thus every such source-last positive
partition satisfies Phi<=log(N+1). The same estimate applies after a
bounded actual-prefix absorption using its remaining clock.

An earlier-ending positive source group can retain a linear Phi only if
its remaining phase reserve is linear. In the two-group case it must
also meet (7). Neither condition constructs that group. A useful large
outside gcd is not refuted by failure of an auxiliary short-vector
construction; the group equation must be assessed in its own norm.

## The direction of the two-scale comparison

For a positive subgroup consisting only of tolls, both least valuations
are unique. Its subgroup norm from (1) is

    Phi_sub=-sum_i log C_i+s log gcd_i(C_i)<=0.          (9)

In the deep unit-toll example this is exactly zero even when the merged
outside coefficient is enormous. A fixed-dimensional upper bound on
Phi_sub cannot be reversed into an upper bound on that coefficient's
excess in (5). A useful two-scale argument needs an additional relation
with a justified direction and its own coefficient price.

The formal two-adic root has a related limitation. For
Psi(Y)=B_0+sum A_i 2^N_i Y^(O_i+o_i), the infinite prefix equations
give Psi(1/3)=0 when the series is defined. If a_n are its coefficients,
v_n=sum_(e<=n)a_e 3^(n-e) gives the exact factorization
Psi=(1-3Y)sum v_n Y^n. With a positive constant coefficient a_0,
v_n>=a_0 3^n in the ordinary absolute value, even when v_n tends to zero
two-adically. A free linear factor does not make the quotient height
cheap. If the first exponent is zero, its contribution belongs to a_0;
it must not be treated as a separate unpriced constant cancellation.

## Scoped rephasing failures and a real paid gain

An uncorrected change of one raw phase p to b requires
2^Q to divide 3^|p-b|-1, where Q=N-N_i and Q-p>=G_i>=1.
For h>0, v2(3^h-1) is one for odd h and 2+v2(h) for even h.
Thus no lower phase is possible for p>=3. The small exception is
p=2,Q=3,b=0, realized by the seed-25 row
8*45=9*39+9 and 9*39+1=8*44. The latter has a different endpoint;
it is not the original orbit. An upward change has exponent cost at
least 2^(Q-2) for Q>=3. This defeats a linear height estimate only when
Q is large relative to log N, not uniformly at every short terminal.

Paid phase changes can improve Phi. If the final unit toll is
t=2^b 3^p and the full common ternary order is p, split it, for even
2<=h<=p, as

    t=2^b 3^(p-h)+2^b 3^(p-h)(3^h-1).

The endpoint stays largest, the outside gcd stays unchanged, and the
common ternary factor drops by 3^h. The exact gain is

    Phi_new-Phi_old=2+v2(h)-log(1-3^(-h)).              (10)

It is logarithmic in h. Re-merging restores a ternary charge h; the
two pieces are not an assigned pair of ranked binary supports.
The fully charged two-toll and whole-row folding tests in the evidence
all lose the original norm on their declared deep/CRT grids. They are
finite exclusions, not a prohibition of stronger signed constructions.

## Why term count alone cannot supply the missing bound

At the fixed exit bank B_0=3 of the positive seed-one cycle, every n has

    3*4^n=3^(n+1)+3(4^n-3^n).                           (11)

Greedily expand the positive difference into smooth monomials 2^r3^b,
with b<=floor(sqrt(2n)). The finite irrational-rotation-net argument
used in
[[theory/g1_tower/L3832_sparse_source_rephasing/_index|L3832]]
applies to any O(n)-bit positive integer: for each fixed mesh precision,
a fixed finite collection of b values gives a geometric reduction of
the residual, hence at most O(n/log(1/epsilon))+O_epsilon(1) summands.
The growing cap eventually includes that collection. Taking the upper
limit in n and then epsilon down to zero proves o(n) terms.

All outside coefficients in (11) are then one after division by its
common factor three. The height is 4^n and Phi=2n, with o(n) terms.
Expanding 3^n as well puts every copied phase under the same cap without
changing this norm or the fixed bank. The terms need not obey the strict
phase order or single-use raw-toll ancestry of (4), and the seed-one
orbit is not H1. This refutes a generic count-only upper supplier,
not the actual ordered-row gap. It is an extension of the existing
arbitrary smooth-equation obstruction, not a solution of that gap.

The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/signed_transport/evidence/_index|exact evidence]]
checks these formulas, finite counterexamples, paid gains and declared
failure domains. The remaining opportunity is actual-word structure
stronger than term count or a free regrouping identity.
