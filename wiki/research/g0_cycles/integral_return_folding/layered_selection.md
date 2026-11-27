---
name: research/g0_cycles/integral_return_folding/layered_selection
desc: "Complete growing exit redistributions, ordinary admission gaps, and the exact limits of height and bounded-run repairs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:03:01Z
---

# research/g0_cycles/integral_return_folding/layered_selection

***

The target is L526. The whole-source argument chooses one primitive
positive ordinary countercycle minimizing (E,m), its exit count and
minimum. Complete restricted folds and the one-exit base are retained
in the [main sketch](_index.md) and the
[ordinary landing account](closure_and_landing.md). They do not cover
every surviving source. All new statements here have author standing.

## A complete growing operation, with admission still separate

[[theory/g0_cycles/L2466_layered_exit_redistribution/_index|L2466]] gives
all positive redistributions among the old exits. Partition the source
into blocks 1^k_j b_j, b_j>=2, and sum its numerator terms into W_j.
Normalized integer block labels s_j satisfy

    b_j+s_(j+1)-s_j>=1,
    f_i=e_i+s_(i+1)-s_i,
    N_target=2^(-s_0) sum_j W_j2^s_j.

Every label, intermediate carry, and cyclic seam is represented. For
a binary source with E exits, all binomial(2E-1,E-1) positive exit
compositions occur at height at most E-1. Every nonidentity one saves
exits. For a general source the number is binomial(A-K+E-1,E-1),
with height at most A-K. Old one rows stay fixed.

The remaining arithmetic condition is

    Delta | sum_j W_j2^s_j,  Delta=2^A-3^K.              (S1)

For a binary ordinary source, a nonconstant legal solution contradicts
minimal E. For a nonbinary source, additionally verify a strict exit
saving or a smaller minimum without an exit increase. A proper admitted
bit subset always has a complementary choice lower at the source
minimum. For higher labels this complement need not be legal.

**Open link.** Force a useful solution of (S1) from one actual primitive
ordinary source, or exclude the source when all legal nonconstant
labels fail. The full-target supplier, including nonbinary survivors,
remains equivalent to the target, without a claim of a weaker keystone.
Operation-language completeness does not settle ordinary admission.

## First tests decide which repairs survive

The full-donor selector places receivers at every 21 boundary and
chooses an equally sized set of donors among old twos. A local repair
restricts each donor to its receiver's maximal two-run. The complete
K58,A92,g2435041 test has only identity among 131072 local choices,
but three nonidentity width-one full-donor repairs. Thus independent
run choices lose essential interactions across runs.

Arbitrary exit-block bits repair that source and the small word
(1,1,2,2,2,2), but fail on the two exact sources in L2466. The stronger
source has K29,A46,g39409, minimum between 169 and 170, maximum below
K^3, and every simple-run pin magnitude. All 19448 donor choices and
131072 bit masks give only identity. Its proper rational denominator
is essential: this is a counterexample to a size-and-proper-gcd
supplier, not an ordinary cycle. The complete height-two operation
repairs it in 293 ways, all with fewer exits. The K25 source has 60
such repairs. A fixed universal height is not inferred.

The ordinary endpoint formulation asks for an integral point in
M^(-1)[0,1]^K, with Mv=2^e_i v_(i+1)-3v_i and forcing constant on
each exit block. Volume 1/Delta and the two opposite vertices 0,x
do not force another lattice point. The global affine trials
v=alpha*x+beta are exhausted: besides 0,x they give (x+1)/2,
which rotates the source, and (x-1)/2, which gives a zero exponent
at a 12 boundary. A context-dependent integer selection is still live.

The next useful input is an ordinary-specific selection or exclusion
argument for the legal dyadic weights in (S1). It must use full Delta
closure and exact integer pins; proper gcd, source height and pin
magnitudes have failed their first tests. No outside-frame theorem
is assumed.

## Exact affine rounding cells

[[theory/g0_cycles/L2469_affine_rounding_transfer/_index|L2469 supplies
a conditional integer selector]] using one affine floor
z_i=floor((a*x_i+b)/d). Its exact integer remainders must satisfy

    2^e_i*r_next=3r_i+a+b*(2^e_i-3)-d*2^s_i,
    0<=r_i<d, s_i>=0, f_i=e_i+s_next-s_i>=1.

For d coprime to Delta, a complete cyclic remainder walk transfers
the whole ordinary conductor and identifies the actual floor.
Taking d dyadic removes that coprimality obstruction. On a primitive
binary source, labels constant across source-one rows and nonconstant
around the cycle give strict exit descent. These conditions are not
automatically satisfied by rounding.

All293 height-two repairs of the K29 rational source fail the unshifted
unit strip, even with an arbitrary real slope. Exactly one admits a
common offset; an explicit dyadic integer-remainder certificate gives
its target with9 exits instead of17. For a rational source, a strip
and integer remainders do not imply an ordinary floor identity.
The native5x+1 rounding of the17 cycle to the13 cycle is retained.

The next link is to force a useful cell from one least-rank positive
ordinary source, or contradict that source when every legal cell
fails. The finite test supports retaining the common offset, but does
not provide that existence theorem. Nonbinary rank, arbitrary old
suffixes, and the complete language and height bounds remain separate
obligations. No full-target gap is closed by the conditional operation.

## What sparse surgery really forces

[[theory/g0_cycles/L2467_two_edit_cycle_isolation/_index|L2467]] rules
out two site edits between distinct ordinary cycle point sets, and
rules out any unequal-length two-edit target from a nontrivial ordinary
source. Its aligned-window proof also rules out a different equal-length
word with at most two substitutions. In particular the full-Delta guard
for a single nonzero L2465 exponent transfer is impossible on an
ordinary source. Disjoint or more general growing edits remain outside
that conclusion. Equal-length delete-and-insert rotations are allowed.

For r changed positions at equal length K, some common window has
L>=ceil((K-r)/r) rows. Integer subtraction there gives

    delta_start=2^(D_window+1)Q,
    delta_end=2*3^L Q,  Q an integer, Q!=0.

Hence max(X_source,X_target)>=2*3^L+1. This is a pair maximum,
not automatically a source maximum. The rational words
(1^19,13)^3 and (1^59,37), K60,A96, differ at three positions and have

    X_source=146432511259/12433583
       < 2324522935 = 2*3^19+1 < X_target.

They are a numerical countermodel to consuming only a pair-height
inequality as a source-height inequality, not to an ordinary theorem.
The [supplemental profile evidence](../../../theory/g0_cycles/L2467_two_edit_cycle_isolation/evidence/_index.md)
regenerates this and the exact profiles below.

The repair is the L2466 phasewise comparison. With
t_(i+1)-t_i=f_i-e_i and H=max t-min t,

    2^(-H)x_i<=y_i<=2^H x_i,
    2^H X_source>=2*3^ceil((K-r)/r)+1.                  (S2)

If X_source<=K^c then

    r > K log_2(3)/(H+c log_2 K+log_2(3)-1).

Thus fixed width requires order K/log K changed rows. Without a width
bound let D=sum max(e_i-f_i,0) and let s count donor rows. Then

    H<=D,
    2^D<=((3X+1)/(2m))^s, s<=r-1,
    log_2 X > ((K-r)/r^2)log_2(3)+(2-r)/r.

Here each donor contributes at most 2^(e_i-1), bounded using its actual
source row. A polynomial source maximum alone therefore gives only
order sqrt(K/log K) support by this argument. Neither estimate is a
polynomial upper bound on the source maximum.

## Run pins and the mountain attempt

For k exponent-one rows followed by e>=2, put s=x+1. Exact composition
and the literal valuation at the exit give

    s_next=3^(k+1)s/2^(k+e)+1-2^(1-e),
    s=2^(k+1)u, u a positive odd integer,
    2^(e-1)x_next+1=3^(k+1)u.

Successive runs in the same ordinary source satisfy

    2^(e_i+k_(i+1))u_(i+1)
       =3^(k_i+1)u_i+2^(e_i-1)-1.                     (S3)

For qx+b the run center is b/(q-2), not always +1. The native minus
and multiplier-five controls satisfy their own centered equations.

A general cycle need not have A=floor(K log_2 3)+1. For one primitive
period its odd states are distinct; order them above m to obtain

    0<Lambda=sum_i log(1+1/(3x_i))
      < (1/3)sum_(j=0)^(K-1)1/(m+2j)
      <=1/(3m)+(1/6)log(1+2(K-1)/m).                   (S4)

The last estimate integrates the decreasing reciprocal function.
It gives A-K log_2 3=O(log K), not the least-count identity. A repeated
presentation cannot use distinctness as though it were primitive.

A large pair maximum combined with L2921's minimum bound forces a
long ascent and substantial return divisions. If the target is a
power, apply distinctness and the minimum bound at its primitive
period. The constants in L2921 are not negligible at small periods.
No contradiction follows from this geometry alone.

More explicitly, write p for the primitive period of whichever member
of a three-site pair meets the maximum threshold, and alpha=log_2 3.
Its minimum-to-maximum ascent of n rows and S divisions satisfies

    n >= (log_2 X-log_2(m+1))/log_2(3/2),
    S-n <= p*((2/3)alpha-1)+log_2 m+Lambda_p/log 2+O(1).

These follow from x_next+1<=(3/2)(x+1), the path product, and
log_2 X>=alpha*p/3+1-alpha. The returning path has more than
(p-n)alpha+log_2(X/m) divisions. With L2921 and (S4), the leading
ascent fraction is alpha/(3 log_2(3/2)), about 0.903, and its extra
division allowance has leading coefficient (2/3)alpha-1, about
0.05665. The logarithmic losses and L2921's large explicit constant
remain; these asymptotic fractions are not small-period estimates.

Explicit primitive rational tests at K94,147,200 use A=floor(K log_2 3)+1,
initially all ones, twos at the ends of successive lengths
6,7,11,15,18,18,... before the final row, and all remaining divisions
in that final row. Each has minimum greater than 33, a maximum above
the three-site spacing threshold, literal rational valuations, and
u>=1 at every run. Every u is nonintegral. The K60 profile fails the
size requirements and is retained as a negative control. Full cyclic
closure and pin magnitudes therefore do not supply the missing
integer solution of (S3).

**Open link.** Exclude a closed near-mountain satisfying (S3) in
positive odd integers, uniformly in the number and lengths of runs,
or construct a descent from it. Real height alone is insufficient.

## Bounded dictionaries and arbitrary interiors

[[theory/g0_cycles/L2468_bounded_return_seed_obstruction/_index|L2468]]
classifies all 23949 seeds in its declared a,b,d box and proves that
every nonidentity seed escapes the free four-return grammar. Infinite
escape, rather than exceeding a numerical state cap, is certified.
Separately all 24 retained nonidentity memory-five P/Q boundary cores
and the complete mu7,mu23,mu211 boundary sets escape on O Z O Z O Q.
The final Q marker is included. This is the least positive triple
(1,1,1), not a bound on arbitrary larger context dictionaries.

An actual ordinary source of height X limits P^j by 4*8^j<=X+5.
A growing dictionary retaining that restriction lies outside the free
grammar obstruction. Increasing the same fixed cores has no support
from these tests; source dependence or a global operation changes the
failed premise.

For A0=110,B0=11100, C=A0^p B0^q has the exact U row

    C(U)=(M U+c)/D,
    M=3^(2p+3q), D=2^(3p+5q),
    c=(11/5)8^p(32^q-27^q).

The three-interior rational test (p,q)=(1,2),(2,3),(4,1) checks all
667 shared windows, longest length 19, by
2^length delta_end=3^odd_count delta_start. Two companion tests have
negative conductor and are not positive examples. These identities
do not control both endpoint heights by the same minimum. L2461's
factor G_tau=sum_(i<tau)(9/7)^i remains; its removal by cross-segment
matching is unproved, not refuted for every stronger argument.

The ordinary supplier, the unbounded-interior height comparison, and
full nonbinary return coverage therefore remain separate gaps. H19
nesting, normalized aliasing, and L2918's arbitrary finite open
continuations are all preserved. The current algebra makes no
local-to-cyclic inference from them.
