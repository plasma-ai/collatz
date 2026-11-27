---
name: research/g0_cycles/ordinary_cycle_surgery/profiles
desc: "Binary forcing, Mersenne first gains, mixed signed windows and the remaining full-modulus variable-tail supplier."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:08:36Z
---

# research/g0_cycles/ordinary_cycle_surgery/profiles

***

Use the actual source word, weights W_i and full divisor G from the
[minimum sketch](_index.md). The conditional consumer is
[[theory/g0_cycles/L2940_signed_height_cycle_consumer/_index|L2940]]:
legal f_i=e_i+H_(i+1)-H_i, C_H<0 and G|C_H give a smaller target
with the full source conductor. G=Delta is required for ordinary
transfer from an ordinary source.

## Binary forcing and its direction restriction

For nonconstant H_i in {0,1}, solve
2^e_i u_(i+1)=3u_i+H_i. Then 0<u_i<x_i and
y_i=(x_i+u_i)/2^H_i is the target. Its admission is
G|sum W_i H_i; putting H=1 at the source minimum proves decrease.
A complete finite residue dynamic program keeps the last bit,
whether a zero occurred and the sum modulo G. The transition1->0
is legal only where e_i>=2. Requiring the minimum bit to be1 and
an occurring zero removes both constant profiles. Direct enumeration
on small words independently checks this dynamic program.

It gives strict rational targets on all six retained fixtures,
including S2 with minimum

    9854130743546370012569/99230961571191723127
      <15234940056089100658945/99230961571191723127.

The four native minimum5,17,13,17 controls and the 3x+1 base have
no nonconstant admitted split with the required minimum bit. These
tests are compatible with a conditional consumer but do not prove
an ordinary-source supplier.

Increasing the height bound while keeping its maximum at the
minimum does not remove the following exact restriction. If
0<=H_i<=d, solve the same rows with forcing 2^H_i-1. Positive
inverse coefficients give u_i<(2^d-1)x_i when H is nonconstant.
Putting H_0=d gives y_0<m, but also imposes

    B'_j=B_j+H_j-H_0<=B_j at every prefix.          (1)

Let an ordinary minimum m satisfy m+1=2^nu*u, with u odd. Its first
nu-1 letters are one, since x_j+1=3^j(m+1)/2^j along that run.
Any smaller odd y whose v2(y+1)<nu first differs at its own first
non-one row: its exponent is at least two while the source's is
one. Hence (1) requires 2^nu|(y+1), leaving only

    y=2^nu*v-1,   1<=v<u.

At a Mersenne minimum m=2^nu-1 this set is empty. A source cycle
cannot close before its initial strictly increasing one-run ends,
so the argument applies to full or repeated presentations. It does
not assert that a Mersenne countercycle exists. It shows that the
maximum-at-minimum family requires a separate exclusion of that
branch, at every height bound. The finite test checks all 4083
smaller odd seeds for 2<=nu<=12, without treating their prefixes
as closed cycles.

## Mixed heights and a local arithmetic test

Allow heights on both sides of H_0, normalize min H=0, and retain

    C_H=sum_i W_i(2^H_i-2^H_0),
    2^H_0(rho_f-rho_e)=C_H.                        (2)

All same-count words are represented with max H<=A-K, but this
finite parametrization does not select an admitted negative charge.
The pair e=(1,1,3,2), f=(1,2,1,3) has

    x=(89,157,259,103)/47,
    y=(85,151,125,211)/47,
    H=(1,1,2,0), W=(27,18,12,32), C_H=-8.

It starts smaller while first gaining divisions and later crosses
the source. Its offsets (2,3,67,-54)/47 are nonintegral. Thus the
mixed profile repairs the direction restriction but not ordinary
divisibility.

The adjacent pulse (a,e,b)->(a+r,e-r-s,b+s), with r,s>=1 and
e>=r+s+1, lowers the initial center exactly when

    J=2^(e-s)(2^s-1)-3(2^r-1)>0.

Factoring its two changed numerator terms gives a power of two
times a power of three times -J. Therefore an ordinary source admits
this pulse exactly when Delta|J. The smallest r=s=1,e=3 has J=1,
which cannot supply admission when Delta>1.

On a binary source e_i in {1,2}, an equal-count smaller target
whose first change gains divisions needs at least four changed rows.
Its cumulative exponent difference starts positive and must become
negative somewhere, since otherwise every changed term in rho_f-rho_e
would be nonnegative. Each loss is at most one. Two losses and two
gains are therefore necessary to cross below zero and return to zero.

## Two separated signed windows

At positions p<q<r<s change exponents by (+1,-1,-1,+1), with
e_q,e_r>=2. Set

    P=sum_(p<i<=q)W_i, Q=sum_(r<i<=s)W_i.

The nonzero prefix differences are +1 and -1, so exactly

    2(rho_f-rho_e)=2P-Q.                          (3)

The desired conditions are Q>2P and G|(2P-Q). They must both hold
on the same disjoint source windows. A separation filter further
requires each circular distance between changes to be at most
ceil(K/3). Complete enumeration at the minimum rotations gives:

| Source | Valid edits | Negative admitted charges | Also separated |
| --- | ---: | ---: | ---: |
| q59 | 2 | 0 | 0 |
| affine9 | 4 | 1 | 0 |
| module8 | 8 | 3 | 1 |
| S1 | 140554 | 5635 | 131 |
| S2 | 128489 | 0 | 0 |
| V7 | 140142 | 5713 | 128 |

The checker recomputes whole target numerators for every tested edit.
With D7 as in [the source definitions](dual_returns.md), positions
(18,20,38,57) on the minimum rotation of S1 give start
5410219148717294030145207767/D7, and positions(19,21,37,57) on V7
give 5566267465532317967349740759/D7. Both are below their source
minima, have all phases above one, first gain divisions and retain
the full source gcd7. They remain rational.

The four-event family fails on S2. The nineteen earlier affine
targets, aligned at their separate minima, all first lose divisions;
those successes alone did not test this first-gain repair.

## Variable tails

Choose q>=1 with e_q>=2. Put H_0=1, H_q=2, and keep H_i=1
through q+1 outside that pulse. At later phases put H_i=1-V_i,
where V_i is binary. Its transition0->1 is legal only at a donor
e_i>=2; other transitions are allowed. The bridge at q+1 prevents
an illegal drop from height2 directly to0. Then

    U=W_q, Q_V=sum_i V_i W_i,
    C_H=2U-Q_V,
    Q_V>2U,  Q_V=2U modulo G.                     (4)

In the exact finite construction a terminal suffix of V bits is
fixed to one with weight exceeding2U. The remaining tail bits are
variable. A complete bitset dynamic program retains the preceding
bit, the full residue modulo G, and all forced prefix/suffix bits.
Backtracking produces a complete legal word. This is a particular
sufficient family; its finite failure does not exhaust all profiles.

It gives first-gain targets on affine9, module8, S1, S2 and V7.
The respective numbers of changed rows are4,4,6,14,8. The S2 target
starts at

    13306949070673971764909/99230961571191723127,

below its source minimum, and retains G=2435041. All target states
are recomputed and exceed one. q59 has no target in this restricted
tail family; its separate binary-split target is valid. The native
controls have none here. S2's fourteen-row target is a genuine
repair of the four-event rational failure, not an ordinary witness.

## Exact remaining gap

For an ordinary source G=Delta, closure gives sum W_i=0 modulo
Delta and the adjacent relations 3W_(i+1)=2^e_i W_i, including the
cyclic boundary modulo Delta. Arbitrary integer combinations of
those relations do not keep the tail binary, the prefix fixed, the
transitions legal or the charge negative. Lattice generation alone
does not produce (4).

Nor can this K-bit family cover every residue: the
[[research/g0_cycles/ordinary_cycle_surgery/sparse_edits|full-defect estimate]] gives Delta>2^K on hypothetical
K>=512 sources. At most2^K binary tails leave most residues absent.
The particular source-dependent residue2U might still be forced;
this is the unresolved implication.

If four phases remain after q+1, their combined weight exceeds2U,
because e_q>=2 and subsequent exponents are at least one give the
lower factor

    (4/3)((2/3)+(2/3)^2+(2/3)^3+(2/3)^4)=520/243>2.

That does not select a legal tail or its residue. Similarly the
initial one-run length t satisfies 2^(t+1)|(m+1); the held minimum
bound makes it short relative to K but does not force admission.

**[GAP 11e-P-tail]** The complete positive ordinary source must
force a legal negative charge divisible by Delta, either in this
family or in a larger proved consumer. Mixed height, more support
or repetition without that implication is not a coverage theorem.
The unrestricted selector is equivalent to L526 by least minimum
and vacuity. The next attack therefore concerns the specified
residue under actual cyclic source constraints, not all-residue
mixing or a larger unconditioned census.
