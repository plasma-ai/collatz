---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_returns
title: "Mixed first returns and the ordinary closing divisibility problem"
desc: "An unbounded family of expanding and contracting returns, its valuation repair, exact rational cycles and an open mixed closing denominator."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-28T03:26:10Z
---

# Mixed first returns and the ordinary closing divisibility problem

***

A complete finite pair graph can exclude infinite persistence by ranks on its recurrent components. That approach does not automatically extend to unbounded return families: exact first crossings can grow at the same state. The replacement problem below retains the full closing equation and ordinary integrality.

## The same-state family

Work in (delta,d)=(2,1), so n=6U-1 is an odd physical numerator and allowed exponents are odd. The crossing S(4,32)=(u,256u-32) has

    R_t(u)=3^t u/2^(t+8)+1/8,  t>=11,
    u=2^(t+5)z, z odd positive, 3^t z=-1 modulo eight.

[[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|L2759 proves every exact first-return word and its swapped endpoint]]. At t=14 the two entries both grow, for example

    (3670016,939524064)->(4185098,1071385056).

Every finite number of these expanding returns has a positive ordinary realization. Thus weighting the same state's coordinate cannot make every first return decrease. A separate exact first-crossing growth witness is

    S(3,8): (56734800,3631027192)
      -> (327530861,5240493774) at S(2,2),
    u'=(3^18*u+16*2958419)/2^26.

Its two full exponent words are retained and replayed. Neither finite path is a closed countercycle.

For repetition of R_14 alone, Z=588665u+524288 is a positive ordinary integer and

    Z(R_14(u))=(3^14/2^22)Z(u).

Its valuation drops by 22, excluding infinite repetition. This is a successful arithmetic repair after real size descent has failed. It does not cover switching: R_11 and R_14 have different fixed points, 65536/347141 and -524288/588665. There is no common affine shifted center for the entire family. A positive scalar cycle must mix t=11,12,13, which decrease every ordinary u>=1, with t>=14, which increase it.

## The closing equality

For a cyclic word t_0,...,t_(m-1)>=11, put T=sum t_i and

    Q=2^(T+8m), D=Q-3^T,
    Q_0=1, N_0=0,
    Q_(j+1)=2^(t_j+8)Q_j,
    N_(j+1)=3^t_j N_j+2^(t_j+5)Q_j.

[[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|The exact closure reduction]] gives the unique positive rational parameter N_m/D when D>0. Each cyclic phase automatically has the required valuation and residue. Ordinary integrality is exactly D|N_m, which is [[theory/g0_cycles/shifted_gcd/L2761_mixed_return_nondivisibility/_index|the open mixed-return divisibility question]]. A divisible word would give a nontrivial ordinary integer 3x+1 cycle and refute the global shifted-gcd bound. A nondivisibility theorem would exclude this family only; it would not cover other first returns or the crossing-free branch.

For m<=6, positivity itself bounds T by 13,27,41,54,68,82. All 84371 resulting ordered words fail divisibility. This first test does not extrapolate to unbounded m.

Real positive closure is possible. The return words (13,14) and (13,14,14) give primitive rational cycles of respectively 27 and 82 phases. The latter has

    q=420491770248316829, G=6,
    min x=72273399988737783907/q>1.

Their complete literal numerator rows and closing rows are retained. Their raw U values are nonintegral; denominator clearing does not turn them into failure-cell integer sequences. Both controls obey G<=2q. This identifies the indispensable input as ordinary integrality, not a missing real closing condition.

## Odd-integer reformulation and the limit of a scalar bound

[[theory/g0_cycles/shifted_gcd/L2765_mixed_closing_length/_index|L2765 rewrites integral closing]] as

    2^(t_(j+1)+8)z_(j+1)=3^t_j z_j+1,
    z_j=u_j/2^(t_j+5) positive odd ordinary.

With X_j=3^t_j*z_j and v=v2(X_j+1), this is also the single-map problem

    X_(j+1)=3^(v-8)*(X_j+1)/2^v,  v>=19.

Ordinary integrality forces X_j>=2^19-1 and therefore

    0<(T+8m)ln2-T ln3<m/(2^19-1).

Exact rational logarithm bounds exclude m<460. The aggregate pair
(m,T,E)=(460,6291,9971) passes this necessary inequality; it is not an
integral closing witness. Every m>=212581 has an eligible T passing the same
inequality, so it cannot by itself settle arbitrary length. The complete
closing recurrence and ordinary integrality remain the missing inputs.

These counts concern returns in a constructed traversal. At return word
(13,13,13,13), the fixed coordinate is 262144/502829. Its constructed walk
has 52 phases and twelve blocks, while its primitive rational cycle has
26 phases and six blocks. No primitive-block floor follows without a
multiplicity argument, and two closed paths need not be distinct primitive
cycles.

The rational closing is automatically admissible at two and integral at three.
Since its denominator divides D, ordinary integrality is equivalent to
nonnegative valuations at every prime dividing D. This equivalence does not
show that every possible proof must factor D or inspect primes separately.
The exact alternative congruence is

    sum_(j=0)^(m-1) (2/3)^(t_0+...+t_j)*256^j = 0 modulo D,

where two and three are units modulo D. It is equivalent to D|N_m,
not an established exclusion of that condition. Nor does one prime test suffice: for the literal word (1,1,1,4) repeated three
times, D=1565711, W=2165345 and v7(D)=v7(W)=1, but W/D=65/47.
The denominator-47 near-control retains full closure.

## Closed subfamilies and failed uniform suppliers

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|The closing-repair argument]] proves the
qualified all-parameter two-run exclusion and the elementary exclusion of
every concatenation of (13,14) and (14,13). It also records exact
counterexamples to grouped residue growth, termwise run-gap divisibility
and every fixed multiple of the product of run gaps. These do not
resolve arbitrary switching; the remaining full boundary-sum and
complete-domain gaps are stated there.

## Coverage still needed

The tested next attack is to use the explicit mixed numerator and positive denominator together, through a congruence or valuation invariant that survives switching, or to construct a divisible word. A proof for this family would need to be joined to a complete description of the other returns. Current residue exploration does not supply that coverage even for the integer-cell pairs S(2,2), S(3,8), or all branches at S(4,32).

In the least noninteger consumer cell (3,5), complete finite covers exclude all crossing levels through four and 32 of the 51 level-five shadow survivors. The nineteen remaining offsets are

    8048,8192,8503,8608,8936,9047,9152,9242,9559,9712,
    9767,9840,10240,10455,10472,10664,10880,11176,11200.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/shadow_boundary_rank|Exact partial covers and sibling lifting]] leave 98 cylinders at roots 11176,8048,10472, with the other sixteen fifth-level roots outside that test. These incomplete covers are not evidence of countercycles. Existing tests in that cell found contracting first-crossing returns where a return was found, but do not prove a special descent theorem there. The integer-cell expanding family refutes the unrestricted descending-rank supplier without deciding that narrower possibility.

These two tasks remain distinct: resolve an explicit closing arithmetic family, and identify which additional return branches a full cell proof must handle. Neither requires enlarging a blind census of closed words.
