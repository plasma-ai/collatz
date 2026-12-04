---
name: research/moving_height_block_potential/source_carry_phase/carry_states
desc: |
  Exact failures of compressed carry recognition and state-count normalization, with an interval recurrence and balanced native multiplicities.
tags: []
sources: []
created: 2026-10-29T08:50:00Z
updated: 2026-10-29T09:19:35Z
---

# research/moving_height_block_potential/source_carry_phase/carry_states

***

The [[research/moving_height_block_potential/source_carry_phase/terminal_guards|terminal interval construction]]
recovers a candidate endpoint, but exact acceptance also needs the
unsigned middle carry language

    C_(M,e)={sum_(r=1)^e a^(e-r)2^i_r : 0<=i_1<...<i_e<M}.

Here a is an odd multiplier at least 3; the sign of the affine map is
handled separately. The exact recognizer and parity-disjoint recursion
are supplied by
[[theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction/_index|L12156]].
This page tests two proposed shortcuts: recognizing membership from a
fixed residue and mesh, and paying an initial population by the number
of states. Both shortcuts fail. Neither failure excludes an exact
source-dependent transition or a cover with a proved overcount price.

## Compressed acceptance fails

[[theory/models_computation/moving_height_blocks/L12335_compressed_carry_acceptance/_index|L12335 refutes the compressed recognizer]]
using actual admitted originals 737 and 895 at h=9,k=7. With the same
retained prefix 1 and proposed suffix 111, required middle carries 58
and 59 have the same compressed state (19,29,true); only 58 is in the
native carry language. The refutation retains the exact endpoints,
actual counts, both core families and the candidate survival guard.
Keeping x and recomputing its required carry repairs recognition; the
transition then uses that additional information.

## Fixed precision fails on an unbounded carry language

For 1<=e<M set

    c0=(a^e-2^e)/(a-2), G=2^(e-1), c1=c0+G.

These are the two least carries. The first uses positions 0,...,e-1;
the second moves only the last position to e. Every other position set
has a last position at least e, with no earlier position below its
minimum. Hence there is no carry strictly between c0 and c1.

Fix d,m. Put delta=2a^d and W=2^(M-m), and choose M,e with
M>=e+1 and min(G,W)>2delta. If c0 mod W+delta<W, take
(good,bad)=(c0,c0+delta); otherwise take (c1,c1-delta).
The bad carry is in the empty gap. The two carries have equal parity,
residue modulo a^d, and bucket floor(C/W). To check the last assertion
in the second case, write c0 mod W=W-epsilon with 0<epsilon<=delta.
If G>=W, G is a multiple of W, and subtracting delta stays in the
bucket. If G<W, the new residue is G-epsilon>delta, so subtracting
delta again stays in the bucket. M=100q,e=98q satisfies these inequalities
eventually for every fixed d,m. The first and second examples are both
odd, and an integral odd candidate of height M is obtained from
x=2^M+[-C a^(-e)]_(2^M).

This is a membership theorem, not a claim that every phantom satisfies
all native core guards. The finite collision above supplies the latter
test at its stated height. The shared evidence checks 54 language pairs
with a=3,5, d=2,3,4, m=4,6,8 and q=1,2,4.

## The initial Bellman norm cannot be replaced by state count

For a nonnegative transition matrix P the valid implication is

    phi>=f>=0, P phi<=theta phi, mu>=0
      => mu P^r f <= theta^r mu phi.

The initial price is mu phi. Consider a unit-weight chain with N edges,
terminal payoff 1, theta=1/2, phi_i=2^(N-i). Kill its terminal row.
Every Bellman inequality holds, and its matrix has spectral radius zero,
but its start-to-terminal payment at time N is 1. For N=4 the substitution
theta^N times the number of states gives 5/16, which is false; the correct
price theta^N phi_0 is exactly 1. Scaling phi to dominate a payoff scales
its initial cost too.

The exact carry graph with remaining length M is acyclic, so its spectral
radius is also zero when terminals are killed. Absorbing terminals instead
introduce a unit eigenvalue. Neither convention supplies a uniform native
source norm. Fixed carry modulus and mesh do not even give a uniform state
count, since their normalized carry range depends on M,e. Pruning a
nonnegative transition lowers its spectral radius; it cannot justify the
opposite inequality. Splitting states has no general monotonicity of the
kind needed here.

## Exact interval counts and the remaining native conditions

Let N(M,e;L,U) count carries in C_(M,e) lying in the integer interval
[L,U]. Parity disjointness gives the exact recurrence

    N(M,e;L,U)
      =N(M-1,e;ceil(L/2),floor(U/2))
       +N(M-1,e-1;ceil((L-a^(e-1))/2),floor((U-a^(e-1))/2)).

The count is zero outside 0<=e<=M or when L>U; for e=0 it is the
indicator of 0 in the interval. The extreme carries are c0 and
2^(M-e)c0. An interval containing both has count binom(M,e).
This recurrence has exact finite meaning but supplies no uniform work
bound. Recovering x and imposing its first tail, height, and second
continuation guards are additional constraints. Its interval counts are
not automatically the native cell counts needed for HIGH.

## Large native multiplicities at critical count

For a=3 let k=ceil(h/log2(3)), alpha_h=3^k/2^h, so 1<=alpha_h<3.
Call an h-bit word balanced if every prefix of length i and count j has
3^j>=2^i. Rotating any count-k word immediately after a minimum of
j log3-i log2 makes it balanced: prefixes not wrapping the minimum have
nonnegative increment, and wrapping prefixes also add the nonnegative
total. A rotation class has at most h words. Thus at least binom(h,k)/h
words are balanced. Their first bit is odd. The parity-word bijection
gives one distinct actual odd original of height h for each word.

Before the odd position i_j one has 2^i_j<=3^(j-1). Consequently

    R=C_h/3^k<=k/3,       C_h/2^h<=alpha_h*k/3<k.

For any fixed terminal length ell and mesh m in the source-cost
partition, its length-(h-ell) prefix carry divided by 2^(h-ell) is
less than h*2^ell. It has at most h*2^(ell+m)+1 mesh values; the
terminal residue has at most 2^ell values. The raw first block has
t in {k,k+1}, A<3(h+1), and -1<=H<2(h+1). For the bound on A,
each shortcut before the last odd edge at position at most h increases
the positive state by at most a factor 2. The last numerator has fewer
than 2h+3 valuation bits, giving the stated loose bound. Also
C/(3^t x)<1/2, since each earlier accumulated valuation is at most h.
The raw endpoint is at least 1, so its homogeneous part exceeds 2/3;
the upper H bound follows from t<=h+1,A>=h+1 and x<2^(h+1).
Hence the balanced originals occupy at most

    S_h=6(h+1)(2h+3)2^ell [h*2^(ell+m)+1]

cells. Some cell therefore contains at least
ceil(binom(h,k)/(h*S_h)) actual originals. For h>=55,
k/h<12/19+1/h<=13/20, using 3^12>2^19. The binomial type bound
binom(h,k)>=2^(h H_b(k/h))/(h+1) and

    20^100>2^93*13^65*7^35

give binom(h,k)>2^(93h/100)/(h+1). The type bound follows by taking
the modal atom of Bin(h,k/h), which is at least 1/(h+1).
Thus fixed-mesh native multiplicity is exponentially large on this
class, even though its cell count is only polynomial in h.

**Scope.** These cells are counted before imposing A_h and before requiring
a positive second payoff. Neither condition is proved for the large cell.
The result is not an unbounded HIGH counterexample. At h=2000 an exact
balanced-word dynamic program makes its unconditional cell lower bound
exceed (27/10)W_0 rho^(2h), but the same two missing conditions remain.

**Verification record.** The arguments are author-recorded. The
[[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared carry-moment evidence]]
reconstructs the collisions, interval counts through length 10, balanced
native words through height 14 for both signs and multipliers 3,5, and
the finite large-count examples. No independent review or all-height
native continuation bound is asserted.
