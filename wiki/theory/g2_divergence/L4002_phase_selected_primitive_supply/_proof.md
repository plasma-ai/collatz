---
name: theory/g2_divergence/L4002_phase_selected_primitive_supply/_proof
title: Cofinal primitive supply for two phase selectors — proof
desc: |
  Complete author-recorded proof of L4002, with its precise scope.
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# Cofinal primitive supply for two phase selectors — proof

***

**Verification record.** Author-recorded proof; no independent review.
The finite checks and their limitations are specified in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|evidence contract]].

Paths beginning with `evidence/` are relative to the shared evidence home
linked above.

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/coordinates|shortcut, depth, fixed-seed and height conventions]].

Put beta=log2(3), D=j+8, and take the four depths D,D+1,D+2,D+c,
where c is in {3,...,66}.
Keep r=D+1 shallow blocks and use

    o=6D+c+5, b=7D+c+10,
    e=floor((o+1)beta)-b-2.

Select c so that e is even and theta={(o+1)beta}>=3/4. Such a selection
exists at every stage. To see this, put delta=beta-1 and
psi=(6D+6)beta-D modulo 2. The condition is exactly

    psi+c delta mod 2 in [3/4,1).

The rational enclosure 389/665<delta<179/306 verifies a finite covering:
the 64 intervals enclosing c delta modulo 2, c=3..66, have disjoint
ordered interiors and maximum possible circular gap
5674/101745<1/4. The maximum two-gap is 9664/101745<1/4 as well.
These exact rational comparisons, recomputed in
`evidence/util/phase_biased_excursions.py`, give at least two eligible choices. Different
eligible c have different e, since delta>1/2 and the target interval has
length 1/4. Thus an optional selector may also avoid the previous e.

These are formal H2/DIV* constructions, as verified below. The depth bound inside stage i
is i+74, so the same pd estimate works cofinally (after the finite initial
stages). Each complete stage multiplier is now at least
2^(11/4-beta)>2, and its constant is still between zero and two.

## Failure of three simpler families

At stage boundaries the content of the all-odd form is exactly one.
Writing q for the cut before the shallow plateau and r=D+1, the deposit
after its terminal zero run is

    E_end=9^r(E_q+4*2^q)+2^(q+3r)(2^e-5).

Since e is even, the second term is a three-adic unit. At the first deep
cut, therefore,

    S_odd <= D-log2 P_j
          <= 8+(beta-7/4)j -> -infinity.           (7.1)

At the first shallow cut, the immediately preceding deep depth exceeds
two. Expanding E_q+4*2^q shows its exact three-adic valuation is two,
so the complete content is nine. Its exact precision ends where the extra
zero follows the plateau. Using c>=3 gives

    S_shallow <= 69-36beta+(17/4-3beta)j -> -infinity. (7.2)

For continuation by the trailing zero run, the form z-1 has complete gcd
one because E_q-2^q is a three-adic unit at the end of the plateau.
Its height is at least 3^O_q, giving

    S_zero <= -log2 P_j-log2 lambda_j <0.           (7.3)

These are proofs for those cuts and those forms. They do not bound the
whole periodic family.

Write beta=log2(3), delta=beta-1, alpha=6beta-9. Keep the stage
definitions above, including D_j=j+8 and c in {3,...,66}. At each
stage boundary let P_j=3^O_j/2^t_j and Y_j=(3^O_j+E_j)/2^t_j. The local affine-constant estimate in [[theory/g2_divergence/L4001_distinct_depth_primitive_supply/_index|L4001]] gives

    4/3 <= lambda_j < 8/3,  0 < c_stage,j < 2,
    Y_j < 7 P_j,  P_j <= (8/3)^j.

These bounds hold for every eligible-offset selector considered here.

## Common terminal word gives a quantitative primitive supplier

Suppose j>=1 and the terminal zero lengths of stages j-1 and j+k-1 are
equal, where k is fixed. Consider the period W consisting of stages
j,...,j+k-1, pulled back through the entire prefix before stage j. Both
that prefix and W end with

    U=(110)^D_j 0^e.

The earlier plateau has exactly D_j depth-two blocks; the later plateau
has at least that many. Thus the complete integral pair

    (A0,B0)=(3^O_(j+k)-2^(t_(j+k)-t_j)3^O_j,
             E_(j+k)-2^(t_(j+k)-t_j)E_j)

has gcd at least 3^(2D_j). Here no assertion about a prime-to-three
numerical divisor is needed. To check the divisibility directly, write the
prefix p=p'U and W=W'U in the affine deposit law. Both entries of the
pulled pair have a factor 3^O(U); after division they are the pair for the
rotated period UW' at the shorter prefix p'. This is complete backward
cut movement, not free prefix transport.

The repeated-period tape and the actual formal tape first disagree at

    M=t_(j+k)+D_j:

after W, its periodic continuation has D_j ones followed by a zero, while
the actual next stage begins with D_(j+k)>D_j ones. All prior bits agree.
Since A0 is odd, primitive division is by an odd number; the precision
remains M. In particular the primitive evaluation at this same formal
seed is nonzero. No new lift is chosen between certificates.

For k=1, positivity of the coefficients and the stage bounds give

    |A0|+|B0|
      =2^t_(j+1) [(lambda_j-1)Y_j+c_stage,j]
      <14 * 2^t_(j+1) P_j.

For k=3, the three-stage multiplier is below (8/3)^3 and its additive
constant is below 2[1+8/3+(8/3)^2]. Consequently

    |A0|+|B0| < 148 * 2^t_(j+3) P_j.

Let C_1=14 and C_3=148. The primitive height h therefore satisfies

    M-log2 h
      > D_j+2D_j beta-log2 P_j-log2 C_k
      >= (3beta-2)j+8+16beta-log2 C_k.            (10.1)

The coefficient 3beta-2 is positive. Cofinal equal-tail events with k=1
or k=3 suffice, regardless of other numerical content. This proves exactly
which occurrence statement is needed in these fixtures.

## Least eligible offset: cofinally many one-stage periods

Define the phase

    u_j=((6D_j+6)beta-D_j) mod 2.

It advances by alpha modulo 2. Offset c is eligible precisely when

    (u_j+c delta) mod 2 is in [3/4,1).

On the interval I=(9/100,3/25), the least eligible offset is 8, and on
the following phase it is 4. This is an exact finite interval check using

    1054/665 < beta < 485/306,

which follows from 3^665>2^1054 and 3^306<2^485. The preceding offsets
3,...,7 miss the target interval, while offset 8 has phase in
(10237/13300,3059/3825). At the next phase offset 3 misses and offset 4
has phase in (12497/13300,3709/3825). Both displayed intervals are
strictly inside (3/4,1).

For this transition c changes by -4, and the two eligible fractional
parts differ by 2beta-3. The zero-run change is therefore

    (6beta-7)-4(beta-1)-(2beta-3)=0.

Every visit u_(j-1) in I produces the equal-tail event of (10.1) with k=1.
The rotation is irrational: a rational alpha would make beta rational,
which would give a positive power of 3 equal to a power of 2. An
irrational circle rotation visits every nonempty open interval cofinally.
For completeness, the pigeonhole principle gives nonzero integer multiples
of its angle arbitrarily close to zero; their finite successive multiples
give arbitrarily fine nets of the circle. The closure of the forward orbit
is the same as that of the full integer orbit, because positive multiples
approach zero and hence approximate each negative iterate. Every forward
tail is dense by the same argument. Applying this to I proves cofinal
occurrence, not merely a positive density heuristic.

It follows that the least-offset grammar has a nonzero primitive supplier
whose surplus tends to infinity along these occurrences. Its unique formal
two-adic seed is irrational: if it were p/q, a nonzero primitive evaluation
would obey 2^M <= (|p|+|q|)h after clearing the odd denominator. That
contradicts (10.1). In particular no positive integer realizes this tape.

## Avoid adjacent equal zero runs: cofinally many three-stage periods

The selector chooses the least eligible c whose zero length differs from
the preceding stage's. It is a state-dependent selector, so the simple
one-step phase argument alone would be insufficient. A short interval
itinerary synchronizes it, independently of the earlier state.

Take a stage n with u_n in J=(969/500,1939/1000). At relative stage h,
an eligible offset c has relative zero length

    e_(n+h)-K = 2h+2 floor((u_n+h alpha+c delta)/2),

where K is one common even integer, and its residue modulo 2 is in
[3/4,1). The same rational beta enclosure certifies the following table:

| Relative stage h | Selected c | e_(n+h)-K |
| --- | --- | --- |
| 0 | 5 | 4 |
| 1 | 4 | 6 |
| 2 | 10 | 12 |
| 3 | 16 | 18 |
| 4 | 5 | 14 |
| 5 | 4 | 16 |
| 6 | 3 | 18 |

At h=-1 all possible eligible zero lengths, relative to K, are
{2,8,12,16,22,26,32,36}. None is 4, so c=5 at h=0 is forced whatever
the prior selector state. Thereafter checking the offsets up to the
displayed selection proves each row; at h=3 the otherwise first choice
c=6 would repeat 12 and is excluded. The exact rational interval checks
are retained in `evidence/util/cross_stage_supply.py`, including all 64 prior offsets.

Thus e_(n+3)=e_(n+6). The three-stage period beginning at j=n+4 has the
equal tails required by (10.1) with k=3. Irrational rotation visits J
cofinally; state dependence has been eliminated by the first table row.
This proves the cofinal supplier and irrational seed for the adjacent-avoidance selector too. A finite high score has become a uniform theorem
for each of the two stress fixtures.

## Exact checks and scope

`evidence/util/cross_stage_supply.py` retains the rational interval certificates, full
prefix coefficients, primitive gcds, height inequalities, and exact first-disagreement valuations at the same formal seed cylinders. It tests 160
least-selector stages and 128 adjacent-avoidance stages. The base-five
control uses the same tape on the shifted lattice z=3x+1. Its prefix cost
has the extra term O_j log2(5/3), quadratic in j, while the common-tail
cancellation has only linear logarithmic size; the base-three height
bound does not transfer. The signed 3x-1 cycle remains outside these
nonperiodic grammars, and its vanishing periodic form still cannot enter
the integer consumer.

The theorem does not assert that any general H2 history has these phases,
linearly increasing deep depths, or these selectors. The next issue is
whether long backward contact is forced under less rigid selection, or
whether a coverage theorem must also use genuinely new numerical content.
This is a specific remaining occurrence problem, not a residual error in
the two fixture proofs above.

## Formal H2 and DIV* scope

At the first depth-two block of stage j>=55, the current tail has depth
at most two. A future deep depth in stage i>j is at most i+74, and
its offset from this anchor is at least 3(i+8). Its pd score is at most
174-3i<=6. These cofinal anchors therefore have depth two. The stage
multiplier is greater than two and every intermediate multiplier is at
least the stage-start multiplier. Hence DIV* holds. The growing deep
depths exclude eventual periodicity.
