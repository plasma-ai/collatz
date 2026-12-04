---
name: theory/g0_cycles/L8577_one_drop_matched_top_gaps/_proof
desc: "Low-branch matched-top close gaps are rare jointly with absence of original strict members."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8577_one_drop_matched_top_gaps/_proof

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

## MT: middle-height reduction and equal lower-width exclusion

Take two genuine three-height canonical forms sharing their unique highest
actual label of height J. Orient their top coefficients positive. Suppose
the ACTUAL signed normalized top coefficients cancel. Use

    h_b=J-m=B,       h_c=B-d,
    h_b'=J-m'=B',    h_c'=B'-e,
    Q_d=(x_c-x_b)/(2^d-1),  Q_e=(x_c'-x_b')/(2^e-1),
    V_i=s_i+log2(3)t_i,
    A=|u_1 gamma_top,1|=|u_2 gamma_top,2|.

The symbol Q_d here denotes a state difference, not the repunit Q(n,a).
Both Q_d,Q_e are negative. Put

    W_d=x_b-(1-2^-m)Q_d,
    W_e=x_b'-(1-2^-m')Q_e.

The exact gap is |Z|=A|W_e-W_d|, and

    2^B <= W_d < 2^(B+2),
    A >= 2^(m-V_1),                                 (MT1)

with analogous estimates on the second side. Thus if |B-B'|>=3,

    |Z| >= 2^(J-V_i-1),                             (MT2)

where i is the side of larger middle height. In particular a distinct close
gap with both V_i<=J/16, for sufficiently large J, requires

    delta=B'-B=m-m' in {-2,-1,0,1,2}.               (MT3)

The normalization ratio is then drawn from a fixed finite set: Q gives
|t_1-t_2|<=2 and matching top coefficients gives s_1-s_2=delta. This is a
consequence of actual cancellation, not a truncation imposed on branches.

If another label is shared, G applies on the no-strict-original event.
Hence assume that the four lower labels are distinct. UOD height locality
puts b,b' in a bounded-length nonclosing interval. Their homogeneous
multipliers are distinct, because 3^n cannot equal 2^S for n>0. A finite
set of such local maps therefore gives

    |x_b'-x_b| >= c 2^B                             (MT4)

once the global minimum height is large. Constants in their affine
difference are retained in obtaining this eventual inequality.

**Proved.** If d=e, there is no distinct close gap with both V_i<=J/16 on
the no-strict-original event, once the minimum height is sufficiently large.
This includes unequal actual normalizers.

For large d, the Q_d,Q_e corrections are bounded by C 2^(B-d), and MT4
dominates them. For the finitely many remaining d, write the whole difference

    W_e-W_d = F+2^-m G,
    F=x_b'-x_b+Q_d-Q_e,
    G=-Q_d+2^delta Q_e.                             (MT5)

After multiplication by 2^d-1, F has four distinct-label coefficients
+/-1,+/-2^d. On the uninterrupted climbing arc the earliest label is the
unique minimum ternary term in its homogeneous coefficient. Thus F is
not formal constant. Since d and delta are bounded, only finitely many
local affine maps occur, and their nonzero slopes are bounded away from
zero. For all sufficiently large m, F dominates 2^-m G and MT1 excludes
closeness. For bounded m, the whole form in MT5 lies in a finite family.
If its slope is nonzero, the same real estimate excludes closeness. If its
slope is zero, the actual-normalization alias rule gives Z=0 or |Z|>=2:
the constant lies in Z[1/6], while Z is an even numerator over D, with
gcd(D,6)=1. This retains, rather than discards, the affine constant.

## ZG: a legal reduction using an exact zero lower pencil

The following also handles a remaining bounded unequal-width case. Suppose
F in MT5 is zero as an ACTUAL value. Let U_j=2^j-1 and g0=gcd(d,e). Its
primitive integer coefficient vector, on (b,c,b',c'), is

    f=(-2^d U_e/U_g0, U_e/U_g0,
        2^e U_d/U_g0, -U_d/U_g0).                   (ZG1)

It annihilates both the constant vector and the annular-weight vector.
If either U_d/U_g0 or U_e/U_g0 is a power of three (including one), at least
one entry of f is a unit in Z[1/6]. For any actual normalized gap vector w,
subtract (w_i/f_i)f at such an entry. This preserves its value Z and the
two annihilation identities, keeps every coefficient in Z[1/6], and removes
at least one label. The remaining labels include a pair of different
heights unless further coefficients vanish; in the latter event the
remaining two-label kernel is an ordinary pair. G therefore produces an
original strict canonical form or pair from every distinct close gap.

This is a proved saturated zero-relation reduction. It does not enlarge the
original member family. In particular it applies when d divides e or e
divides d. It does NOT assert the same conclusion if neither quotient in
ZG1 is a unit in Z[1/6].

## ML: the entire low-branch matched-top class is summably rare

Fix V_1,V_2<=J/16 and the no-strict-original event. Work after MT3 and G.
The repunit classification Q is used with its full Q=1 exception.

**Proved, author.** The probability of the INTERSECTION of the
no-strict-original event with existence of a distinct close gap in this
class tends to zero as the deterministic lower
bound for the source's minimum height tends to infinity. Outside a fixed
finite set of lower widths (d,e), there is no close distinct gap. Inside
that finite set, every case is excluded, paid by full cyclic responses at
height J, or projected to a bounded local small-norm event at its LOWER
height B. The last projection is essential: it is not summed over top labels.

If both d,e are sufficiently large, MT4 dominates both Q corrections.
If one is bounded, say d, and e is sufficiently large, Q implies that the
wide repunit equals one; hence e divides m'. Set F_d=x_b'-x_b+Q_d, a
member of a fixed finite family of local affine maps. If it is nonconstant,
its real lower bound dominates Q_e and 2^-m Q_d, since m>=e-2. If F_d=C
is constant, keep the exact expression

    W_e-W_d = C-(1-2^-m')Q_e-2^-m Q_d.              (ML1)

Both terms after C are positive. Moreover |Q_e|>=c 2^(B'-e), and
B'-e is at least the global minimum height. It therefore dominates the
bounded C. Since e<=m' and B'-e>=H_min,

    J-e >= (J+H_min)/2,
    |Z| >= c 2^(J-e-V_1+delta) > 2.

Thus no variable-width exception survives. The bounds used to choose the
finite width set are absolute, albeit deliberately inefficient.

For bounded d,e, use F,G from MT5. A nonconstant F is handled exactly as
in MT. If F=C!=0 is formal constant and G is nonconstant, a close gap
requires m=B+O(1); outside this range one term in 2^m C+G dominates.
The complete normalized response coefficient is that of

    Z=epsilon*2^-s1 3^-t1 Q(d,gcd(m,d)) [2^m C+G].   (ML2)

The repunit in ML2 belongs to a finite set. The nonzero slope of G belongs
to a finite local family. Since B=J/2+O(1), V_1<=J/16 and
x0(1-rho)<=64, a positive multiple of J complete climb blocks have response amplitude at least eight, after the full denominator 1-rho is included. A block before the fixed lower interval has response R_*/((1-rho)P_end); a block after it has response rho*R_*/((1-rho)P_end). Since rho>1/2, both sides satisfy the same amplitude bound after changing an absolute constant. The first min(M,floor(c(B-V_1-C))) blocks supply a positive multiple of J; remove the bounded fixed lower interval and top-label block, then keep a consecutive subinterval on one side. This covers lower labels near the beginning as well as those in the middle of the climb. Choose every tenth remaining block and condition each
four-choice block on one of the pairs of affine offsets (65,89) and
(125,179), all divided by 64. The surviving fair choices have geometrically
separated amplitudes: their ratio is at least
(81/64)^10*(24/54)>3, allowing for the different pair spacings. Distinct sums are
separated by more than four, so the probability of |Z|<2 is at most
C 2^(-cJ). The proposed branches and height recipe are counted, not
conditioned on. Their count is polynomial in J, as in EP. Hence this
bounded class is summable over J>=H_min. If G also is constant, the
actual-normalization alias rule excludes distinct closeness.

If F=0, ZG excludes close gaps whenever its unit-entry condition holds.
For two NONTRIVIAL top repunits, Q leaves either d=e (already excluded by
MT), or {d,e}={2,6} or {3,6}. In both unequal cases one width divides
the other, so ZG applies. Therefore the entire common-top class with two
nontrivial top repunits and both branches <=J/16 is summably rare on the
no-strict-original event. No global ternary-tail transfer is needed for
this restricted low-branch conclusion.

### LP: projection pays the zero pencil without enlarging the supplier family

Suppose F=0 is formal constant and ZG does not apply. One must not declare
G an original strict member. Nevertheless the exact identity is

    Z=eta G,   eta=epsilon*2^-s1 3^-t1 Q(d,gcd(m,d)),
    N(eta)=strip23(Q(d,gcd(m,d)))>=1.                (LP1)

A distinct close gap between two actual norms has N(Z)<1, because its
numerator over D is even. Multiplicativity therefore gives N(G)<1. Choose
an integer M, from a fixed finite set, clearing every coefficient of G.
Then the integer-coefficient local form T=M G satisfies

    T!=0,   N(T)<N(M)<=M.                           (LP2)

If G is formal constant, Z is formal constant and the actual-normalization
alias rule excludes distinct closeness. Otherwise the local small-norm
consequence of LT applies to LP2, with fixed coefficient bound, fixed arc
length and fixed threshold M. Aligned T has N(T)>=x0, so it is absent once
x0>M. Every other case has probability C exp(-c B).

Crucially, G depends only on the four lower labels, bounded d,e and
delta in {-2,-1,0,1,2}. It does not depend on the top label, on m separately,
or on the chosen branch. The existence of ANY top completion producing a
close gap is contained in the SAME event LP2. Count that local event once,
then sum over lower height B. UOD gives a bounded number of candidate
locations per bounded height band: x0(1-rho) lies in a fixed interval,
so the possible starting heights differ by a fixed constant, and the climb
locality bound is uniform. Even the looser polynomial recipe count gives

    Pr(any LP exception) <= C sum_{B>=b0} (B+1)^C exp(-c B) -> 0,

where b0 is the deterministic lower bound for H_min from the UOD law.

No factor K or number of possible top completions is introduced. No
independence between those completions is assumed. This is a probability
payment for an auxiliary local form, not an enlargement of the original
strict-member acceptance condition.

Combining LP with MT, ML1, the nonconstant finite-family cases and the full
cyclic response estimate proves the stated ML claim. ZG remains a useful
deterministic legal reduction, but is not needed to assume away the
other zero pencils. The first test found no four-distinct-label constant F
among its lower pencils; LP deliberately covers that unobserved case too.

ML includes low-branch pairs in which one carrier is aligned. It does not
pay the high-branch one-aligned case. High ternary carriers, high unequal-unit
classes and nonshared-label leading cancellations remain open. No all-height
gap theorem or combined rational-supplier refutation is claimed.

### Exact finite tests for MT, ML and LP

evidence/util/matched_top.py checks 79,540 actual canonical forms on two complete
UOD words. It verifies the exact W identity and 73,936 matched-top comparisons;
3,028 of those exercise MT2 with separated middle heights. The equal-width,
four-distinct-lower-label comparisons number 26,454, including 5,165 with
unequal actual units. It also checks 537,964 lower pencils with widths at most
32 and nearby middle heights; there is no four-distinct-label constant F in
that finite sample. None of these counts asserts a uniform exclusion.

evidence/util/projection.py checks 7,040 literal local remainders G, clearing
their rational coefficient denominators exactly and testing 28,160 top-factor
norm identities. Its 2,860 nonunit-entry templates include d=3,e=4 with
primitive pencil entries 15 and 7. These test why ZG is not universally
available and why LP must keep a possibly nonunit clearing denominator.
There is no small local norm in this finite sample. The script does not
assert that a zero pencil occurs: the proof of LP is conditional on that
case and covers it whether or not the local search happened to see one.

All tests use exact integer or rational arithmetic. The large-period tail
onsets are not tested by these finite words. No result's proof depends on
the absence of a witness in a finite sample.
