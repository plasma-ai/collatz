---
name: research/models_computation/base_six_costs/binary_block_interface
title: "Guarded binary block payment and its open cone interface"
desc: "Complete products and gated exclusions leave branching payment open; a corrected backward-depth potential needs a quantitative survivor bound."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Guarded binary block payment and its open cone interface

The [full matrix sketch](registers.md) seeks a natural readout paying odd
shortcut edges and weakly paying even edges on ordinary units. Binary
normalization H(n)=f(oddpart(n)) solves all halving equalities, leaving

    (P) f(n)>=f(oddpart(3n+1))+1 for every odd unit n>1.

P, the divisibility-by-three flag and a numerical final coordinate give
strict lexicographic natural descent and convergence. Conversely convergence
gives an unrestricted f counting the remaining odd steps. Necessity of a
finite matrix representation and rational cone certificate is unknown.

## Exact block interface

[[theory/models_computation/L9497_binary_block_integer_exclusion/_index|GE_bin]]
excludes an infinite positive ordinary tape in {1101110,1110110}. Universal
P would pay five drops per block after the first boundary. Thus P implies
GE_bin; no converse or strict weakening is proved.

[[theory/models_computation/L9500_guarded_signed_radix_product/_index|L9500]]
rewrites an infinite block orbit after its first boundary as

    E={nu>=98:nu=98 mod115}, D={nu in E:nu=+1 or -1 mod128};
    G(nu)=s+243(nu-s)/128, s the indicated sign;
    n=(18nu-269)/115.

Its canonical products have 28061 states for D to E and 28062 for D to D.
The gate H_k=L_k+1_(D_k)g pays exits automatically, leaving D_k to D_k.
Every source, residue, carry and end guard refers to one ordinary integer.
The positive fixed point nu=1 lies outside E.

Only eligible internal boundaries of a finite original word translate to
this domain; its last block output may be even. The original residue 39
would translate to 2377/9 and cannot be fed directly to a nu-reader. The
switching lifts 1751719->3325531 and 463963->880807 translate to
11191553->21246463 and 2964223->5627393, retaining the valuation resets
and the ordinary class modulo18.

## Tested comparisons and the remaining certificate

Two positive sums of affine binary outputs, with matrix coefficients bounded
by one and two respectively, fit 559 literal D to E edges each. Their 48
and76 positive terms and exact failures are fully retained in
[[theory/models_computation/L9500_guarded_signed_radix_product/evidence/_index|L9500's finite-readout evidence]].
The first has negative drop at 4082943->7751213; the second at
4141823->7862993. Negative drops survive scaling. Other retained margins
between zero and one only refute their chosen normalization. These failures
do not exclude the larger coefficient classes.

[[theory/models_computation/L9501_gated_reader_cone_obstructions/_index|L9501]]
excludes five fixed gated cones: linear-growth two-register readers; binary
patterns through lengths three and five with quadratic position weights in
both orientations; the register/pattern union; and a two-block lookahead
pattern bank. Their positive duals also exclude finite lexicographic tuples
from each same cone. The union has its own certificate, so compensation
between those two banks was tested.

Dropping the linear row-sum restriction leaves 16392 sign-controlled
coefficient-one features: both outputs of all 4096 affine digit-map pairs,
tail length, constant and two valuation features in each sign channel.
Finite feasibility is unresolved. Exact forced-zero dual pruning leaves
331 of339 constraints in one retained instance. Two ordinary CRT lifts per
six-sign word near anchors in [2^64,2^65) give another 640 internal edges,
of which639 remain. Actual sources and pruning witnesses are in L9501's
evidence. Numerical infeasibility messages and timed-out dual searches are
not mathematical infeasibility certificates.

A surviving readout still needs all complete-product inequalities. Let its
binary matrices be M_0,M_1, initial vector v and output row o. Assign each
product state a finitely generated rational cone on (x,y,t). For each
four-prefix case (B,R,C,r), include (P_B v,P_R v,1), where B is read at
width fourteen and R at width seven. Every paired bit edge (a,b) must preserve
the cones under (x,y,t)->(M_a x,M_b y,t). At terminal carry c, require

    o*x-o*P_c*y-t >= 0,

where P_c flushes the complete canonical target carry. Exact nonnegative
rational combinations can verify fixed generators. No paying cone family
is held. Nor is there a theorem that every universal readout has such a
finite polyhedral certificate. Settling a finite core alone would not pay
the unbounded input domain.

## Survivor growth and the corrected potential

Let m_K be the least positive original source realizing K blocks. Each word
has one residue modulo128^K. Nested survivor sets make m_K nondecreasing.
GE_bin is equivalent to m_K tending to infinity: a bounded nondecreasing
integer minimum eventually stabilizes at one source surviving all lengths.
The exact census through K=20 gives m_20>2^119, with its witnesses retained
in L9500. No asymptotic rate follows from these finite data.

A G predecessor of nu in E is unique when it exists: nu=s modulo243 and
x=s+128(nu-s)/243. It is in E and D and is smaller than nu. Its finite
backward depth sigma therefore satisfies sigma(G(nu))=sigma(nu)+1. With
a=243/128, the exact inequalities are

    G(nu)+1 <= a(nu+1),   G(nu)-1 >= a(nu-1).

Thus Phi(nu)=A*log2(nu+1)-B*sigma(nu), with A>0 and
B>=A*log2(a)+1, drops by at least one. Its lower bound remains open: it
requires sigma(nu)<=kappa*log2(nu+1)+C with kappa<1/log2(a). Replacing
log2(nu+1) by log2(nu) fails on the negative-sign branch; for example
2964223->5627393 has 128G(nu)-243nu=115>0.

Let m^G_K be the least E-source surviving K G steps. The required depth
bound is equivalent, up to constants, to m^G_K+1>=c*a^(d*K) for some d>0.
Indeed, applying it to G^K(p) and using the upper growth bound yields
K<=kappa*(K*log2(a)+log2(p+1))+C, hence that exponential lower bound.
Conversely take the maximal K-step ancestor p of nu. Since p>=98, p-1
is a fixed positive fraction of p+1. Combine nu-1>=a^K(p-1) with the
exponential bound to obtain
K<=log2(nu+1)/((d+1)log2(a))+O(1). This quantitative estimate is stronger
than GE_bin, not a proved easier replacement for the rank gap.

## Flip-series limit and external connections

On an infinite orbit, t=(nu-s)/128 is even because G(nu) is odd. Thus
tau=(nu-s)/256 is an integer and satisfies
128tau'=243tau+(s-s')/2; its nonzero signed digits alternate. This exact
identity alone gives no external open-problem equivalence.

An infinite G orbit has infinitely many sign flips; after a last flip,
the nonzero ordinary nu-s would need arbitrarily large powers of128 as
divisors. Let f_1<f_2<... be flip times. The integer

    A_m=243^(f_m)(nu_0-s_0)
        +2*sum_(i<=m) s_(f_i-1)*128^(f_i)*243^(f_m-f_i)

equals 128^(f_m)(nu_(f_m)-s_(f_m)) and is positive. At the next flip the
active difference has valuation one, so v2(A_m)=1+7f_(m+1). Alternating
signs and decreasing real terms give
A_m<=(nu_0-s_0+256/243)*243^(f_m). This only yields
f_(m+1)<=(log2(243)/7)f_m+O_(nu_0)(1), consistent with dense flips.

The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|recorded Subspace Theorem]]
does not directly settle the attempted formulation: assigning one term to
each flip makes its proposed dimension grow, while a moving-window carry is neither a fixed coefficient nor an
S-unit with a controlled outside-prime part. Fixed forms, uniform smallness
and control of exceptional subspaces are missing.

[[../library/akiyama_frougny_sakarovitch_2008/_index|Rational-base numeration]]
and [[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|fractional-part confinement]]
are context, not imported exclusion theorems. A single-interval result does
not directly exclude disconnected confinement; inability to adapt its method
is not proved. No implication to or from the classical 3/2 Mahler Z-number
problem follows here. Beyond Collatz itself, no recognized
open-problem implication is established. Resemblance is not an implication.

## Full sketch standing

The unit flag and halving normalization are held. General odd payment P and
its cone certificate are open. GE_bin's coordinate, products and exit gates
are held, while universal block payment is open. The five exclusions rule
out specific repairs, not general branching dynamics. The next construction
test is an exact decision on a retained finite branching core; a positive
answer still owes every terminal inequality of the complete product.

Native 3n-1 cycles through 5 and17 and 5n+1 cycles through 13 and17 defeat
complete all-edge descent. A partial G gate need not transfer to these maps.
The full comparison must still pay 41->62, the retained eight-odd-step path
and every other unit edge; the mod3 flag pays 9->14. All results have author
standing, and no remaining obligation is replaced by a finite sample.
