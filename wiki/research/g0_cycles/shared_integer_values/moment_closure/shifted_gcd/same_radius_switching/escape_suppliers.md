---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/escape_suppliers
title: "Exact escape suppliers and their remaining gaps"
desc: "Cycle range estimates and exact lift digits isolate the open lifetime estimate; narrow ordering does not survive general induced offsets."
tags: []
sources: []
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# Exact escape suppliers and their remaining gaps

***

The target remains D(w) not dividing C*S(w) for every positive-closing word,
where a=3^266,b=2^422 and

```text
K=1551848006402113504948370330097145984603738386486617026684794267558205
C=310369601280422700989674066019429196920747677297323405336958853511641
N=11839660693375499763094865902530833059878748532867040171455559530.
```

The original physical source is Z=2^17*(3^82*u+N), u=2 modulo 243,
with 5|Z exactly when 5|u. Letter x has s=422+x,r=266+x and sends
Z to 3^r*Z/2^s+K at its exact valuation s. Every path here follows one
ordinary source, rather than choosing independent residues. The target
includes the q=1 closing case and excludes no other return alphabet.

## Range estimates and the exact consumer

[[theory/g0_cycles/shifted_gcd/L11923_cycle_height_denominator_bounds/_index|L11923 gives the height and full-denominator bounds]]:

    h_min < 3463/10+(143/10)*log2(m),
    D > 2^(408m-113) > C*5^m.

The proof consumes Rhin's published effective two-log measure through
L328. It does not reconstruct that external proof. In particular the
three-jump gcd bound of L11914 now excludes that class at the actual C;
general profiles and noncoprime-count components remain open.

The exact finite range check in evidence/util/source_census.py tests
all least complete sources through radius seven. No source continues
one letter past its full future. The radius-seven count is 32768; the
separate forward/backward reconstruction check covers radii zero through
five. Changed offsets b-a and d0(01) retain their complete periodic
controls. This is the finite source exclusion already present in the
source-switching approach, not a mechanism for arbitrary radii.

For any cycle it implies Z_min>=2(ab)^8>2^6749. The retained
24000-bit interval for log2(3) supplies 6975 common continued-fraction
terms, whose largest partial quotient is 8228. The exact comparison
with 0<Lambda<(b/a)Km/Z_min gives m>2^3254. Its proof and reproducible
integer comparisons are part of
[[theory/g0_cycles/shifted_gcd/L11924_repaired_lifetime_consumer/_index|L11924's range calculation]].
No new uniform conclusion follows from enlarging this finite census.

Set c=4218/5. The remaining lifetime hypothesis actually consumed is:
for every integer j>=1625, a segment of pairwise distinct valid-input
phases in I={Z>0:5|Z, Z=K modulo a}, all below 2^(c(j+1)+1), has at
most 6000(j+1)+600000 phases. L11924 proves that this excludes the
ordinary target, using the long proper low arc from L11920. The last
counted phase must itself be an allowed input.

A sufficient one-sided auxiliary is

    log2 Lambda_I(L)>=(703/5000)*L-84359,

where Lambda_I(L) is the least member of I following L allowed inputs.
The equalities 6000*(703/5000)=c and
600000*(703/5000)=84360 give the implication at the exact height cap.
Neither this estimate nor the segment bound is proved. They are stronger
auxiliaries, not replacement targets known to follow from Collatz.
Restricting the segment assertion to the particular proper arcs of
hypothetical ordinary cycles makes a Collatz-implied form equivalent to
the target by its consumer; that equivalence does not certify a keystone
or a method barrier.

The height direction matters. Since 3^1330>2^2108,
2(ab)^(j+1)>2^(c(j+1)+1), not the reverse. For the larger cap
Q_min=2(ab)^(j+1), the sufficient constants are instead
theta=211/1500 and kappa=84399, using ab<2^844. The full context
modulus can reach (2/3)(6ab)^(j+1)<2^(1+847(j+1)); the weaker
one-sided estimate is not shown to bound every such least source.

## The digit recursion preserves the source but supplies no gain

[[theory/g0_cycles/shifted_gcd/L11925_exact_future_lift_digits/_index|L11925 gives the exact future lift]].
For least beta modulo 2^(S_tot+1), endpoint Y and multiplier numerator P,
the appended digit is

    e_x=(2^(421+x)-(Y/2)*P^(-1)) mod 2^(422+x).

Its vanishing is exactly continuation of this same least source. The
finite test through prefix length nine has minimum digit bit lengths
421,421,419,418,412,416,414,413,413 and no zero digit. The proposed
bound e>=2^(422-n) already fails on future 111000 at n=5, whose digit
has 412 bits. An induction beginning with zero digits has no actual-K
starting example in this finite test.

For past alpha modulo 3^R and future beta modulo 2^F, set
t=((alpha-beta)2^(-F) mod 3^R). If an extension adds exponent E and
has beta'=beta+2^F*delta, extension of the simultaneous source means
t=delta modulo 2^E. It means equality only when 2^E>=3^R. The
shortcut that more than j+1 extra letters ensures this is false:
j=1000, all-B past and 1002 all-A extra letters have
2^(422*1002)<3^(266+267000). The exact criterion passes 4680 full
comparisons over j=0,...,3. Future-only minima for j=0,...,4, with
prefix j+1 and extension j+2, have bit lengths
843,1263,1682,2103,2522, exceeding the corresponding maximum
ternary-cap bit lengths 422,845,1268,1692,2115. This remains finite.

Retain the five filter and physical congruence by forming the least
representative modulo 5*a*2^F. The least physical-source bit lengths
for L=1,...,10 are 846,1265,1689,2111,2532,2953,3374,3797,4215,4641.
The checks retain the positive physical u, every future valuation and
the endpoint class. For a fixed full past use 3^R instead of a, and
still require the original zero-source inequality Z<M. The weaker
class I is not a substitute for this complete past in a zero-edge claim.

On a hypothetical cycle, once the dyadic modulus exceeds the fixed
source, later lift digits can all vanish. Excluding that path requires
the missing arithmetic estimate. Counting the other branches or treating
blocks as independent random data cannot exclude this one source.
Changed-offset fixed and word-01 cycles and native 3x-1 and 5x+1 cycles
correctly stabilize under their own exact recursions.

## Minimum offset, ordering, and the induced-return obstruction

Another sufficient auxiliary is d0(w)=D/gcd(D,S)>=b-a for every
positive-closing word at the actual a,b. It is stronger than the target
and remains open. The finite actual-slope test through length fourteen
has 7497 positive-closing mixed spellings and no smaller offset. Further
finite tests through length 22 at (r,s)=(3,5),(5,8),(6,10),(8,13),(11,18)
also find none. The executable probe visits every mixed cyclic spelling
through a cut beginning A and ending B, so no cyclic word is omitted
by that normalization. No unbounded offset theorem follows.

The adjacent rows for odd three-unit cores are

    b*2^x_(i+1)*t_(i+1)-a*3^x_i*t_i=d.

They hold automatically at every word's clearing offset d0. Their
valuations are not an additional independent filter. The proposed real
inequality min(t_i/d)<=1/(b-a) is false already for the actual-slope
rational word 011 at offset one. It is not an ordinary countercycle.
With the pure-three-power condition dropped, even odd three-unit cores
permit a small-offset cycle: a=35563441810040345098324859208294800478537,
b=2^135,d=2b^2-3a^2 gives word 01, 0<d<b-a and v3(a)=4. Its ratio
a/b exceeds 4/5; it does not refute the actual slope domain. The smaller
generic control a=209,b=256,d=29 likewise remains outside that domain.

[[theory/g0_cycles/shifted_gcd/L11926_narrow_cycle_ordering/_index|L11926 proves a narrow-interval ordering repair]].
A primitive cycle with (z_max-d)/(z_min-d)<=3/2 must permute the
ordered phases by a rank rotation. It therefore has coprime counts and
balanced discrepancies, so its full gcd is one. For d<b-a the
denominator bound excludes it. This is a geometric entrance to a
controlled word class, not a bound on every cycle's width.

The first-return extension fails at a particular arithmetic step.
[[theory/g0_cycles/shifted_gcd/L11927_induced_offset_obstruction/_index|L11927 retains one actual-K ordinary source]]
with full past A and future 1111011011111000. Its first three returns
to low A landings are B^4 A, B^2 A and B^5 A^2. After translating by
2bK/(3a-2b), the first two have additive term aK/(3a-2b), but the
third has an extra a^2 K/[b(3a-2b)]. No translation makes all three
terms equal. Deleting the positive excess changes its valid next input
from valuation 422 to a noninteger of valuation -422.

This actual finite physical source is not a cycle or a fixed-radius
zero-path counterexample. It refutes the unconditional algebraic
simplification and the lower-offset replacement. A repair must keep
every induced coefficient, the complete future and the same ordinary
source. No paid rank for those data is currently supplied.

The explicit remaining alternatives are an actual-source lifetime bound,
a paid actual-phase difference, a fully paid reference selector, or a
bound on the full selected gcd for all feasible profiles including
noncoprime counts. Neither the controls nor the finite tests exhaust
those possibilities. All new statements are author-recorded, tier 0;
the overall ordinary-cycle target is still open.
