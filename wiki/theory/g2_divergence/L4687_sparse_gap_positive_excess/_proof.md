---
name: theory/g2_divergence/L4687_sparse_gap_positive_excess/_proof
title: A uniform future deposit bound and the failed graph repairs
desc: The F branch has a positive lower bound on normalized carry, with exact tests of short gaps and a selected original bank.
tags: []
sources: []
created: 2026-10-28T02:30:00Z
updated: 2026-10-28T02:30:00Z
---

# A uniform future deposit bound and the failed graph repairs

***

Use I=110, W_r=I^r0, Q=11110110111011011110 W_8 W_8,
A0=129/256 and the fixed original source m=(129n-239)/256.
The [[theory/g2_divergence/L4686_guarded_sparse_gap_descent/_index|guarded descent construction]]
supplies original payment, the entrance A, and its exact reset recurrence.
At each cut, y+1=a(x+1)+b, a=A0*3^delta, and q=b-4a-1.
The latter is an auxiliary rational reference, not a new source.
The result and the finite repair tests below are author-recorded.

## An infinite-alphabet branch with no graph return

After A takes W_16 W_S with any S>=32, its exact state is

    F: a=43/6912,  b=569/576,  (delta,q)=(-4,-1/27).

After W_16 the state is (delta,q)=(12,-669490). The finite certificate
T^91(-669490)=-7 has 47 odd steps. For S>=33, K=3S-8 is at least
91 and differs from it by a multiple of three. Thus q_K=-7 in the
period-three cycle -7,-10,-5, with two odd steps. Hence e=-7 independently of S,
and T^9(-5318/729)=-1/27 with three odd steps proves the state.
S=32 is one further finite identity. Its complete integrality guard is

    y=(43x-41)/6912 integral,
    x=-5 modulo 256,       x=11 modulo 27.

Let every subsequent block be W_r with r>=6, without a bound on r or
on how the lengths vary. Normalize both homogeneous products to one at
F. The total possible future input even-step deposit satisfies

    sum_(input even t) 1/P_x(t) <= C6=1339332/7153.

For one W_r, put u=(8/9)^r. Its deposit is 4-3u and its reciprocal
multiplier is 2u. Since u<1/2 and u<=(8/9)^6,

    (4-3u)+2u*C6 <= C6.

Iteration proves the bound for every finite prefix and the entire future.

The first two output parities at F are 10, since the reference -1/27
goes to 4/9 and the input has at least six I copies ahead. Its even
step adds exactly 2/3 to the normalized output coordinate. Therefore,
at every later clock t>=2, the exact carry identity gives

    b_t/P_y(t) >= gamma
                 =569/576+2/3-(43/6912)*C6
                 =10508/21459 > 0.

In particular, at every subsequent complete W boundary,

    b_t/a_t >= (gamma/a_F)*P_x(t)
             >= 24210432/307579 > 4.

All A,B,C,D,E states, and all negative-reference heads of the displayed
repairs, have b/a<=4. Thus **none can be reached** after F by any
nonempty concatenation of W_r with r>=6. This is an exact no-return
statement over an infinite alphabet, not an uncompleted finite search.
If the actual source diverges, its multiplier tends to infinity by
[[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676 on positive divergent originals]],
and the carry tends to positive infinity. If it does not diverge, it is
eventually a positive cycle. A cycle
containing an odd step has multiplier strictly below one, since its
unshifted affine constant is positive; a positive all-even cycle is
impossible. Thus P_y(t) tends to zero. The input diverges because every
W_r expands by at least 3^12/2^19. L4676 gives a finite limit for
(x_t+1)/P_x(t), so a_t(x_t+1) tends to zero. Consequently b_t tends
to y_t+1 along each phase and exceeds one eventually.
Thus a divergent source cannot have cofinal bounded carry at this
fixed comparison, and neither branch has cofinal b<=1. A convergent
source can have bounded positive carry; that does not supply divergence.
Divergent H2 output with unbounded carry is not excluded.

## Tested repairs of that branch

The obstruction is not caused by loss of positivity or an unpaid source.
Use the word Q W_16 W_32 I^3, append twice its length in zeros, and
let r be the least parity-cylinder residue of that padded word of length L,
and choose the least k in {1,2,3} making n=r+k*2^L divisible by three.
This specifies a 677-bit positive n with full D(n)=12. Every forward J value
through clock 225 is at least J(n). At clock 216 the
following five fixed positive originals are all originally paid.

| Original | Initial a0 | Initial b0 | b/a at clock 216 |
| --- | --- | --- | --- |
| (129n-239)/256 | 129/256 | -7/16 | 6828/43 |
| (43n-21221)/64 | 43/64 | -1325/4 | 2926845388291482924/43 |
| (n-1)/2 | 1/2 | 0 | 675425858836496046 |
| n-32 | 1 | -32 | 4431469059826250547966 |
| n-64 | 1 | -64 | 4431469059826250547966 |

The last four already have b/a>C6, so the input-deposit bound alone
gives positive normalized excess for every future in the same alphabet.
The first needs the actual output-even deposit proved above. Thus this
five-source bank, with these fixed comparisons, cannot supply a divergent
source with cofinal bounded carry on that whole branch. The cut states
hold on the whole cylinder Q W_16 W_32 I^3: changing n by a multiple
of 2^225 changes each original source by a multiple of 2^217 or a
higher power, fixing every source parity through clock 216. This transfers
the carry certificate to any ordinary original in that cylinder whose
whole future has the stated spacing. The displayed finite original itself
is not asserted to have that infinite future. There is no claim about the entire J bank,
about a different comparison for the same sources, or about an actual
divergent minimum.

Allowing W_5 instead is a tested repair. Repeated W_5 from F never
returns to A. The exact reset recurrence reaches a period-three state
at cuts 37,38,39, with cut 40 equal to cut 37. Their coordinates are

| Cut modulo the cycle | delta | q |
| --- | --- | --- |
| 37 | -83 | 1013524482517839949002218526383459776025630 / 3^82 |
| 38 | -83 | 920404919986802017313086103953438298537000 / 3^82 |
| 39 | -87 | 907102125339510884214638615034863801752910 / 3^86 |

The preceding thirty-six states are also different from A. These finite
identities and determinism prove the all-length assertion. This does not
cover mixed W_5/W_r words. For the particular entrance Q W_16 W_32,
eighty-three consecutive W_5 blocks would independently violate the
original minimum floor at the next depth-two cut. To check this uniformly,
let N_Q be the least nonnegative parity residue of Q, and let v be that
whole finite word. The exact integer inequality is

    2^16 * [3^O_v*(N_Q+1)+E_v]^9
      < [2^|v|*(N_Q+1)]^9.

Since n>=N_Q, this implies J(T^|v| n)<J(n) whenever the next cut has
depth two. The finite forward-floor check on one completion is not the
whole ancestor floor; the displayed last inequality is uniform on the
stated entrance and prefix.

A mixed repair with positive but very small homogeneous growth also fails
this bounded-carry test. Put V=W_5 W_6^8 and U=W_6^9. The V word has
length 168 and odd count 106, with 3^106>2^168. For any concatenation
of V and U the input deposit is at most

    C=8898850624474848412102211155951733008129439184468132
      /1565793456925113265436846423769454767917652536873,

approximately 5683.2851. This is E_V/(3^106-2^168); the U budget is
C6, so the same affine deposit inequality proves the uniform bound.
Starting at F, the exact state after V has b/a=64710116268/43, and
after U it has b/a=714852412957356/43. Both exceed C. Thus after
either first word the normalized carry has a strictly positive lower
bound for every remaining V/U future. A divergent source still cannot have
cofinal bounded carry at this comparison. This covers a mixed alphabet with positive input
growth, not arbitrary arrangements of short gaps.

## Controls and remaining link

The reset identities use the literal multiplier three and positive odd
branch. The decisive lower bound at F uses a positive output-even deposit
2/3. In the signed map's natural x-1 coordinate its sign is reversed.
The quinary map instead uses 3x+1 as its natural shifted coordinate;
its multipliers and return table are different. Neither control is
excluded by transferring these numerical identities.

The state recurrence is general for this sparse depth-two family, but
the successful reset words are choices, not words forced by H2. A
universal repair through the displayed graph is false on the F branch.
Repeated W_5 and the selected five-source bounded-carry repair do not
close it. Mixed words, other original sources and sources with unbounded
carry remain possible; none has a complete arbitrary-H2 continuation
proof here. The exact missing input is an original-source comparison
coupled to a whole output-depth envelope, or a real common future,
under the complete minimum hypotheses. The general source supplier is
still L528-equivalent. L528 remains unsettled.


The [[theory/g2_divergence/L4686_guarded_sparse_gap_descent/evidence/_index|shared exact evidence]]
reconstructs both finite originals from the stated words and replays all
rational identities, original prices, floor comparisons and controls.
The general no-return conclusion is proved by the deposit inequality;
the sample values S=33,34,100,500 are checks of its finite certificates,
not an extrapolation to all S.
