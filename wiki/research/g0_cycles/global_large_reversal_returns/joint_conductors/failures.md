---
name: research/g0_cycles/global_large_reversal_returns/joint_conductors/failures
desc: "Exact failures of minimum placement, real-product floors and graph contraction, with the surviving joint-unit gap."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# research/g0_cycles/global_large_reversal_returns/joint_conductors/failures

***

These witnesses refute particular proposed inputs, not the positive
ordinary-integer unit-forcing target. The
[evidence entry point](evidence/main.py) regenerates them.

| Proposed input | Exact failure | Remaining possible repair |
|---|---|---|
| Integer $qd$-normalized cores imply an integral source | $f=(2)$, $H=1$ has core $1$, $Y=5/7$ | Correct $G_H$ normalization and both divisibilities |
| A returned minimum is a small positive reversal output | The word below has negative minimum and no positive seed output | A source-integrality premise beyond the real identities |
| At a seed the gain is below $1/2$ and the extra correction vanishes | Same closed word has $\mu>1/2$, $C_->0$ | Control of the exact signed correction |
| A real floor implies the product estimate | $f=(1,3)$ gives $\bar x\lvert v\rvert=1/7>1/16$ at its reversed output | Arithmetic cancellation; $qd=35$ still passes |
| The fixed-base slot floor supplies the unequal-block threshold | Lengths $(4,5,6)$ below give a floor less than 64 | Varying sums and exact cancellation |
| Signed cycles have one scalar period | $f=(2)$, $d=25$, cycle $(7,-1)$ | Exact projective period |
| There is at most one odd cycle | $f=(2)$, $d=337$ has two below | Uniqueness per projective residue |
| Branch gain $3/4$ makes the selected graph contract | $7\mapsto79$, $47\mapsto-49$: distance 40 becomes 128 | Integer comparison retaining residues |
| The seed return reverses real order | $7\mapsto79\mapsto103\mapsto7$ in $0<3r<337$ | Projective rather than real uniqueness |
| The difference conductor bounds primitive itinerary length | L2077 has fixed $d=7$ and primitive length $5+2n$ | Both unit conditions and reversal eligibility |
| The projective comparison transfers to the sum coordinate | Cleared numerators $qr,-ds$ are nonunits in different classes; the closed weighted comparison has even parity | A new joint arithmetic invariant |

## Minimum and correction

With zero-based indices, put

$$H=3,\quad f=(2,1^8,4,4,1^5,4),\quad R=\{9,10,16\}.$$

Then $q=1015513$, $d=263357891$. The reversal output numerators
over $d$, at phases $0,10,11$, are $373136453$, $204203825$,
$-21828349$. None lies in $0<v<1/3$.
All ordinary phases exceed 30; the minimum at phase 11 is

$$Y_{11}=\frac{8133958720422709}{267443361963083}.$$

At the unique small crossing phase 5,

$$v_5=\frac{13548707}{d},\quad
Y_5=\frac{45457949359596661}{qd},\quad
\mu=\frac{129140163}{134217728},\quad C_-=\frac{2970619}{524288}.$$

These satisfy
[[theory/g0_cycles/L2074_odd_return_signed_correction/_index|L2074's corrected identity]].
Alternating orientation at each reversal regenerates the 34-letter
ordinary word with positive literal exponents. Multiplying every phase
by $qd$ gives one primitive positive odd integer orbit of $3x+qd$,
not two unrelated trajectories. A forcing-equivariant argument which
omits the correction would exclude that actual control.

The local pair $(213,35)\mapsto(5,53)$ has ordinary exponents
$(7,1)$. In oriented coordinates the output is $(53,5)$,
$U=-67\mapsto13$, $S=493\mapsto93$, normalized exponent four.
The one-reversal identity holds exactly. The subsequent exponents
break constant height, so this is an open segment, not a closed source.

## Near-cycle and unequal-block tests

For $(t,a)=(190537,301994)$, exact integers give

$$0<2^{20}(2^a-3^t)<3^t.$$

The evidence generates three words with reversal letters $L=3,8,32$
at $0,\lfloor t/3\rfloor,\lfloor2t/3\rfloor$; other letters are
1 or 2 and the total is exactly $a$.
Every reversal output violates $\bar x|v|\le4^{1-L}$, while every
conductor product satisfies the proposed bound. The unsigned
denominator has 301971 bits; the signed denominators have
301993, 301995 and 301995 bits. This exact near-cycle test
does not prove a uniform gcd estimate.

The unequal blocks of lengths $(4,5,6)$ have normal letters one and
final reversed letter four. Their denominators are $q=2428309$,
$d=31126123$. The integer-slot floor is

$$\max\left\{
\frac{818340133}{34768459},
\frac{1833373295}{35004331},
\frac{2081060813}{52994107}\right\}<64.$$

The actual $qd$ exceeds 64. This source family is already covered by
[[theory/g0_cycles/L2056_constant_height_one_run_exclusion/_index|L2056's one-normal-run exclusion]];
this is a test of the proposed floor, not additional source coverage.

## Closed graph controls

Over the scalar fixed point $q=1$, $\bar x=1$, $f=(2)$ and $L=2$,
the modulus $337$ has odd cycles

$$(-121,175,47,-49),\qquad(7,79,-25,103).$$

They have respectively one and three reversals. All values are odd
units modulo 337, lie in the cone and have literal exponent two.
They supply the real contraction and seed-order failures.

For every $m\ge1$,

$$d_m=4^m+3^m,\qquad r_i=2\,3^i4^{m-i}-d_m\quad(0\le i<m)$$

gives primitive signed period $m$, exponent two everywhere, and only
its last edge reversed. L2076 identifies its exact projective order.
For $d=17+24j$, $7\nmid d$, the allowed edges

$$(d+4)/3\longmapsto-1,\qquad(d+4)/3+8\longmapsto7$$

have distance ratio one, larger than $3/4$.
The graph calibration also retains $q=5$, scalar cycle $(19,31,49)$,
$f=(1,1,3)$, $d=59$, $L=3$, with odd signed cycle $(19,-1,-31)$.
Its full and seed-only graphs retain the same odd cycles.

## Literal map controls

For multiplier $m$ and forcing $F$, affine composition gives
$x=F\rho_m(e)/(2^{\sum e}-m^{|e|})$. The evidence evaluates it on:

| Map and start | Literal word | Conductor |
|---|---|---:|
| $3x-1$, $5$ | $(1,2)$ | $-1$ |
| $3x-1$, $17$ | $(1,1,1,2,1,1,4)$ | $-139$ |
| $5x+1$, $13$ | $(1,1,5)$ | $3$ |
| $5x+1$, $17$ | $(1,3,3)$ | $3$ |
| $3x+1$, $-1$ | $(1)$ | $-1$ |
| $3x+1$, $-5$ | $(1,2)$ | $-1$ |
| $3x+1$, $-17$ | $(1,1,1,2,1,1,4)$ | $-139$ |

Their primitive length and exponent totals are coprime, so the
even-even restriction passes them vacuously.
For multiplier five the product proposal is itself false:
$f=(1,4)$, $R=\{1\}$ gives $\bar x=1$, $v=7/57$,
$q=1$, $d=57<64$. At $H=3$ this yields the literal forcing-57
cycle $(281,731,29,101)$ with exponents $(1,7,1,1)$.
The projective-period proof remains valid for multiplier five;
it is a structural constraint, not an exclusion.

The height-31 difference loop remains the separate control of
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/evidence/_index|L1083's constant-memory recurrence]].
It has $t=11545611$, $a=23091106$, one reversal and peak
$4948022932601471$, with $q=D=2^a-3^t$, $d=2^{31}-1$.
Its ordinary denominator is still $D$, and its reconstruction has
$1<X<2$, $0<Y<2^{-31}$. Difference closure does not erase sum
integrality. The existing entry point regenerates this long control;
the present evidence does not duplicate that replay.
