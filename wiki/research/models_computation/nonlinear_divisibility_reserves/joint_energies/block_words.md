---
name: research/models_computation/nonlinear_divisibility_reserves/joint_energies/block_words
desc: "Exact joint source/image arithmetic gives a strictly decreasing signed inverse-clock reserve and excludes periodic block choices; its uniform lower bound remains open."
tags: []
sources: []
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T17:57:18Z
---

# research/models_computation/nonlinear_divisibility_reserves/joint_energies/block_words

***

GE_bin is the assertion that no ordinary positive integer has an infinite
halted shortcut parity itinerary formed by concatenating the blocks
M0=1101110 and M1=1110110. Here 1 denotes an odd source step. This is
an additional open exclusion target, not a proved consequence of the
profile construction. All deductions below are author-recorded; there
is no independent review, natural global reserve, or proof of GE_bin.

## Compatible finite prefixes

The exact block maps and source guards are

```text
M0(n)=(243n+287)/128, n==91 mod 128,
M1(n)=(243n+251)/128, n==39 mod 128.
```

Every interior parity and halt guard comes from the same positive
integer. For a prefix with map (A n+B)/D and source residue r,
append a block with constant C_i and residue r_i by

```text
j=(r_i-(A r+B)/D)*A^(-1) mod 128,
r'=r+D j, A'=243A, B'=243B+C_i D, D'=128D.
```

The divisions are integral and A is odd. Let m_j be the minimum
positive source admitting j complete blocks. The prefix sets are
nested, so GE_bin is equivalent to m_j tending to infinity: bounded
integer minima eventually stabilize at one source belonging to every
prefix set. The exact finite-prefix test gives minima39,4699,244391,
16339547 for the first four depths and 4303799675737232407719 at depth12.
These finite values provide no uniform bound.

## Exact interior dynamics and a signed reserve

An interior boundary of an infinite chain has n==3 mod 4 from its next
source guard and n==4 mod 9 from its preceding image. Thus n=36t-5,
t a positive integer. At consecutive interior boundaries,

```text
128t'=243t-d, d=8 for M0 or d=9 for M1.
```

The joint source/image conditions force t==88 mod 128 for d=8 and
t==19 mod 128 for d=9. A naked block source alone has a weaker guard;
the image continuation condition is essential. Conversely either forced
integer transition replays the corresponding native seven-step block.
Every such edge satisfies t<t'<2t. Infinite positive-integer chains of
this partial map are equivalent to GE_bin counterexamples, after removal
of the first native block.

There is an incoming edge at t exactly when a=128t mod 243 belongs to
{234,235}. Its unique predecessor is

```text
P(t)=(128t+243-a)/243=floor(128t/243)+1<t.
```

Define B(t) as the number of successive defined predecessor steps.
This is finite without any Collatz assumption because the positive
integer strictly decreases. Along every allowed forward edge,
B(t')=B(t)+1. Thus, with H(t)=bitlen(t),

```text
R(t)=H(t)-2B(t), R(t)-R(t')>=1.
```

**[GAP: uniform lower bound.]** A constant C with R(t)>=-C for every
positive integer would turn this into a natural rank. None is known.
The zero-slack candidate H>=2B survives the stated first tests; it is
not proved. An unbounded signed expression is not a solution.
The elementary estimate obtained by shifting by 9/115 is only

```text
B(t)<=log_(243/128)((t-9/115)/(1-9/115)),
```

which does not bound H-2B below. No necessity or weaker-keystone claim
is made for the stronger uniform reserve condition.

## Exact finite test of the missing bound

After k inverse steps write P^k(t)=(A t+D)/M with
A=128^k, M=243^k, and t==r mod M. Appending inverse digit d chooses
the unique j mod 243 with

```text
128*((A r+D)/M+A j)+d==0 mod 243.
```

Replace r by r+M j, D by 128D+dM, A by 128A and M by 243M. For a
terminal upper bound U, discard a branch if its least positive residue
exceeds U. Future lifts cannot lower that residue, so this pruning
exhausts all ordinary integers1<=t<=U, not freely chosen coordinates.

For L=1,2,3,4,5,6,8,12,16,24,32,48,64 and U=2^(2L-1)-1, the
exact tree empties before L steps. In particular every positive t<2^127
has B(t)<=18; at inverse depths16,17,18,19 the retained branch counts
are 65536,600,5,0. The replay also checks 2048 native block edges.
The certificate is finite. The update allows j=0, and no all-depth
induction controls those zero lifts. Large moduli alone do not prove
growth of the least positive residue.

The sufficient connection to m_j is quantitative. A uniform R>=-C
would imply, on a transformed chain of L edges,

```text
t0>=2^(-C-1)*(512/243)^L,
```

because B(tL)>=L and tL<=(243/128)^L*t0. A naked j-block prefix has
interior boundaries1 through j-1 and hence L=j-2 such edges. Its
original source would obey

```text
n0>=(4608/243)*2^(-C-1)*(512/243)^(j-2)-927/243, j>=2.
```

The two-block loss preserves the missing endpoint continuation guards.
This implication would settle GE_bin, but its uniform premise is open.

## Eventually periodic block choices are impossible

For a fixed L-digit word W, let

```text
128^L*tL=243^L*t-D,
D=sum_(i=0..L-1) d_i*243^(L-1-i)*128^i,
M=243^L-128^L.
```

Since each d_i is 8 or 9, 8M/115<=D<=9M/115. If W repeats r times
from a positive integer t, multiply its r-fold affine equation by M
and reduce modulo 128^(Lr). Since243 is invertible modulo powers of 2,

```text
128^(Lr) divides M t-D,
0<M t-D<243^L t.
```

The fixed positive integer M t-D cannot have arbitrarily large such
divisors. Therefore no positive integer has an eventually periodic
allowed block-choice itinerary. Its forced periodic rational starting
value D/M lies in[8/115,9/115], outside the positive integers. This
excludes periodic choices even though the boundary values would increase.
The exact first test checks all words of lengths 1..6 with repetitions
1,2,3,7:504 literal checks, using t=D M^(-1) mod 128^(Lr).

**The remaining input is aperiodic control.** An arbitrary infinite
binary word supplies no fixed periodic tail, so the divisor argument
does not prove GE_bin. Nor do the finite inverse-clock tests prove its
uniform bound. The actual block constants use3x+1; signed3x-1 changes
them and 5x+1 changes the multiplier. These partial statements give no
descent on the other edges of those maps and do not evade their cycles.
The [[research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/_index|exact evidence contract]]
identifies the deterministic prefix, clock and repeated-word replays.

The [switch-arithmetic argument](switch_arithmetic.md) retains an
ineffective source-height law for each fixed switch bound, derived in
[[theory/models_computation/L9906_bounded_switch_source_height/_index|L9906]],
and a signed integer clock that pays every compatible edge, proved in
[[theory/models_computation/L9907_integer_switch_clock/_index|L9907]].
Its lower bound must be uniform as the number of switches grows; the
fixed-switch constants and finite checks do not supply that input.
