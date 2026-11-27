---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/asynchronous_mixing
desc: "Admitted asynchronous mixing gives four strict rank languages; native exact tests expose the unresolved ordinary scalar-carry selector."
tags: []
sources: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:50:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/asynchronous_mixing

***

The conditional theorem
[[theory/g0_cycles/L10821_asynchronous_integer_cycle_mixing/_index|L10821]]
supplies complete integer returns for four explicit languages. For an actual
source WUWV with connector maps ux+cb and vx+cd, it takes r+s=1 and
literal output maps px+ch, qx+cj satisfying

    q=rv+su,  pq=uv,  j=rd+sb,  qh=rvb+sud.                 (18)

The target is WPWQ. If r=a/M, actual connecting-path contents g give the
sufficient admission condition gcd(M/gcd(M,g),D)=1, denoted (21), where D is the full
source determinant. These are the equations referred to below; the linked
proof gives their derivation, four all-parameter families and the exact
admission qualifications. No arbitrary-source selector is proved.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/escape_flux|marked-return account]] retains the native
sources and the x_9+x_14-c repair used to test the stronger two-path law.

## Whole-target argument and remaining supplier

Suppose a nontrivial positive ordinary cycle exists. Choose a primitive odd
word e of globally least lexicographic rank

    R(e) = (A-K, number of letters of e greater than 1).

Here A-K is a positive integer. Exact positive ordinary closure gives
3^K<2^A<4^K, so A<2K. The affine encoding supplies the same source's
odd integer states and the whole determinant D=2^A-3^K; no rational source
replaces this integer premise.

A literal positive ordinary target of the same (K,A), with fewer letters
above1, contradicts this choice. If its displayed word is primitive, the
second rank coordinate falls. If it is a d-fold repetition, d>1, its
primitive first coordinate is (A-K)/d<A-K. A target whose displayed word is
already the square of a half word also falls in the latter case. Since
A<2K, none of these same-count targets is the all-two ordinary base word.

The four constructions in the linked proof supply such targets for specified complete source
words. **[GAP18]** From every remaining globally least ordinary source,
select an admitted strict asynchronous affine return, or a closed scalar-carry
repair with the same rank consequence. No arbitrary-source selection theorem
is proved. On this least-source domain the full supplier is equivalent to
L526: it implies the well-ordering contradiction, and L526 implies it
vacuously. It is not a strictly weaker K claim. No implication to another
recognized published open problem is established.

The proposed tool for this equivalent form is an asynchronous affine mixing
system with exact literal block decoding and actual-path content admission.
Its four useful transitions are proved in L10821; a nonunit repair is
worked out below.
Representation by that system is not uniform selection. The earlier
nonbinary GAP15 and binary GAP16d remain open outside these supplied languages.

This rank choice is separate from the separate least odd minimum. The exact high-minimum separator in the linked proof requires that separation.

## The scope of fixed-scalar transport and its repair

For a binary source put z_i=x_i-c. A candidate

    y=c+sum_j a_j z_(i+j),  a_j>=0,

with its scalar coefficient kept fixed at c has, on a formal transported
row, constant term c(4-2S_1), where S_1 is the sum of coefficients attached
to source-one letters. Matching a literal target exponent g therefore needs
2^g=4-2S_1. With positive g and nonnegative coefficients, this allows only
g=2,S_1=0 or g=1,S_1=1. The total coefficient mass H is unchanged in the
first case and becomes 2H-1 in the second. Starting with H=2, it cannot
return after a source lap: some occupied mixed source strand eventually
meets a one, and that step strictly increases H. This rules out that formal
fixed-scalar transport. It does not rule out rewriting coefficients using
the actual source equations, signed coefficients, or a moving scalar carry.

A further guess, that a two-phase sum can never close to a binary target,
is false. The retained source

    (1,1,2,1,2,2,2,1,1,2,1,2,2,2,2,2,1,2)

at c=149450423 has a literal target

    (2,2,2,2,2,2,2,1,1,2,2,1,1,1,1,2,2,1)

starting at x_4+x_13-c. Both have (K,A)=(18,29); their minima are
1412137229 and1142868929. The numerator equality and every actual row are
replayed. Binary target letters alone are not an obstruction.

The repeated pattern behind this example has source WU_0WV_0, with
W=2^r for r>=1, U_0=(1,1,2,1,2,2), V_0=(1,2,1,1,2,1). In the centered coordinate
(x-c)/(2c), U_0 has slope u=729/512 and offset b=549/512; V_0 has slope
v=729/256 and offset d=731/256. The target has first connector
(2,2,2,2,1,1) and second connector (1,1,1,1,2,2,1), the second W losing
its final two. Its initial centered value is the sum of the two source
boundary values when W is a pure two-run.

Replacing W by an arbitrary binary word ending in two is not that identity.
If W has centered affine map lambda*z+beta, the source-sum minus proposed
target is exactly

    u*beta*(v*lambda-1)/(1-u*v*lambda^2).

For a binary W containing a one, beta>0, and v*lambda cannot equal1 by
unique factorization of powers of2 and3. This is an exact failure of that
extension, not of all mixed-phase returns. The admitted mixing construction makes the
mixing weights sum to one, so every common intervening affine map commutes
with the mixing.

## Complete finite test of the two-path law

To test whether the four patterns were only the beginning of a universal
automatic rule, every cyclic cut of each retained odd-period source was
tested with W empty. For each cut U,V, u!=v. Every possible output
allocation (|Q|,sum(Q)) fixes q and hence

    r=(q-u)/(v-u),
    b_Q=r*d+(1-r)*b,
    b_P=(r*v*b+(1-r)*u*d)/q.

No bound on r is imposed. Signed, nonunit, and arbitrarily large rational
weights within these complete allocations are included. Empty output
connectors are also checked. The cases r=0,1 are source rotations and
are omitted from the nontrivial counts.

A prescribed length k, sum a and integer candidate numerator n has at
most one positive-letter word. With d=2^a-3^k, its first letter is forced
by v2(3n+d), and its rotated numerator is (3n+d)/2^e. Iterating k times
and checking the sum and original affine numerator is therefore a complete
decoder. This proves the completeness of the finite tests; a guessed
height or trajectory cutoff is not used.

| source | all output allocations | literal nontrivial laws (18) | strict rank laws | admitted by actual content (21) |
| --- | --- | --- | --- | --- |
| native19 | 48 | 0 | 0 | 0 |
| native187 | 48416 | 0 | 0 | 0 |
| pole17 | 48416 | 96 | 24 | 96 |
| c14303 source in the marked-return account | 48416 | 0 | 0 | 0 |

These counts are certificates, not distinct primitive cycles. All source
cuts have unequal slopes, since their source periods are odd; no continuous
equal-slope weight family is silently omitted. This exhaustion concerns
the four equations (18), which commute with an arbitrary common W. It
does not exhaust source-dependent affine identities outside those equations.

Initially requiring gcd(denominator(r),D)=1 lost every pole return.
Actual-path content repairs this loss. At pole phase8, cut5, take

    U=2^5,
    V=(2,2,2,2,1,1,1,1,1,1,1,2),
    P=(2,2,2,2,1,1,1,1,1,1,1,1,2),
    Q=(2,2,2,3),  r=-128/6177.

Here g_U=2^10-3^5=781, M=6177, M/gcd(M,g_U)=87, and
gcd(87,5077565)=1. The actual segment difference pays the common prime71.
At c=71515 the literal target minimum is3268261, below3496357, its
maximum is85523291, above60888923, and its second rank coordinate falls
by one. Every one of the96 pole laws is similarly content-admitted;
24 have a strict rank fall. The source content, full target determinant,
and every actual target row are checked. This is not a claim that local
content alone selects a target on an arbitrary source.

The c14303 source passes the high-minimum and binary-source guards but has
no nontrivial law (18), even with nonunit and signed weights. The stronger
native coverage claim for this entire construction class is therefore
false. Enlarging a bound on its weights or adding more literal connector
words at the same counts cannot repair that particular absence. Ordinary
forcing-one coverage is not refuted by this changed-forcing example; it
still needs an additional source-conditioned argument.

## Moving scalar carry and the remaining selector

The last native failure has a tested repair outside (18): the marked-return account's
target starts at x_9+x_14-c. For two synchronously advanced source tracks
X_i,Y_i and a target exponent g_i, keep the full scalar chart

    z_i=a_i X_i+b_i Y_i+t_i c,
    a_next=2^(e_i-g_i)*a_i,
    b_next=2^(f_i-g_i)*b_i,
    t_next=(3t_i+1-a_i-b_i)/2^g_i.                  (22)

Starting with (a,b,t)=(1,1,-1), the retained seventeen target rows return
to exactly (1,1,-1). Every coefficient is dyadic and every actual chart
value equals the previously reconstructed target state. Its exponent
word is nonbinary and lowers the original binary second rank coordinate
by four, as well as lowering the native minimum. Thus the scalar-carry
repair is concrete; the failure of (18) does not prohibit it.

For an arbitrary complete source, however, choosing positive target
letters that close (22), pay its whole determinant and lower the original
primitive rank is still a selection problem. A formal coefficient
recurrence, a low transient, and the ability to represent an already
admitted target do not choose that target. In particular (22) at the fixed
two-phase seed reduces its closing condition to the full numerator
identity in the marked-return account; it supplies no automatic ordinary return.

The next named tool is therefore an actual-source scalar-carry selector
using the new literal mixing transitions and full connecting-path contents,
with asynchronous odd-step allocation allowed. Its retained test cases are the
four symbolic languages, the paid nonunit pole return, and the exact
moving-carry c14303 target after the complete failure of (18) there. No
finite-state bound, fixed-chart coverage or statistical source premise is
asserted. If that selection cannot be obtained from the full ordinary
source equations, a different selector is required; more certificates
from the same finite native cell will not close GAP18.

The whole-target remaining distance is explicit: GAP18 is unproved and
target-equivalent; GAP15/16 lack arbitrary-source coverage; GAP17's
minimum supplier remains open; the other routes retain their separate qualified suppliers. The current progress is a proof of conditional source-paid
returns on unbounded languages, a sound denominator repair, and an exact
boundary of the universal two-path law. It is not L526 or a K result.
## Controls and verification scope

The construction uses one actual positive integer source for admission.
Native c>1 and rational identities do not replace ordinary forcing one.
Positivity uses c>0 and D>0; the negative ordinary controls do not satisfy
these hypotheses. The retained positive 3x-1 controls and their negative
3x+1 conjugates lack the required connectors. The displayed multiplier-three
identities fail when replacing three by five, so the 5x+1 controls are not
excluded by them. The ordinary base remains a control.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/_index|portable exact replay]] verifies the
symbolic identities, the 1008 declared parameter/common-word cases (1003
with positive determinant), all four high-minimum examples, the rank/minimum
separator, every declared cut and output allocation, nonunit admission and
the moving-carry seam. These are author checks, not independent review or
extrapolation to all sources. The whole target remains open.
