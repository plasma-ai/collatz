---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests
desc: |
  Whole-word H1 obstructions to componentwise rightward exchange and
  positive-deficit shortening, a zero-count bound on count decreases,
  and exact finite failures of broader comparisons. These scopes do
  not refute availability for a least positive natural H1 seed.
tags: []
sources: []
created: 2026-10-20T22:44:14Z
updated: 2026-10-20T22:44:14Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests

These author-recorded results discriminate constructions for
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/_index|the smaller-seed availability link]].
The notation and the actual-branch argument are from
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus|the replacement calculus]].
No natural H1 counterexample is supplied.

## A rightward exchange needs two consecutive zeros

Let `w,v` have the same length and count, with increasing one positions
`a_j,b_j`, and suppose `b_j>=a_j` for every `j`. If the exchange is
nontrivial and `C_v=C_w mod 3^O`, let `J` be the largest changed index.
Terms with `j>J` cancel. Divide the carry difference by
`3^(O-1-J)` and reduce modulo three. This gives

```text
2^(b_J)=2^(a_J) mod 3.
```

Therefore `b_J-a_J` is a positive even integer, at least two. If there
is a next one, its position is unchanged, so strict order gives
`a_(J+1)=b_(J+1)>b_J>=a_J+2`. Otherwise the word length gives
`N>b_J>=a_J+2`. In either case the two positions immediately after
`a_J` are source zeros.

Consequently a word without `00` admits no nontrivial congruent exchange
that moves every one weakly right. This statement has no displacement or
length cutoff. It concerns an additional sign restriction, not the full
class of ordered replacements: allowing both signs of `b_j-a_j`, or
changing the count, is outside the obstruction.

Small displacement is not the same as a single initial-run rewrite.
For example `100100 -> 010001` has shifts `(1,2)`, carries `11,38`,
and decrement three. It gives the actual join `13 -> 10` after six
steps. Thus a classification of all small rightward moves by only the
first odd run would also be false.

## The word-level H1 interface really fails

Fix `d_0>=2` and form the infinite word

```text
1^(d_0) 0 1^(d_0+1) 0 1^(d_0+2) 0 ... .
```

Let `d_i=d_0+i` and `t_0=0`, `t_(i+1)=t_i+d_i+1`. In the `i`th
odd block, offset `s` has depth `d_i-s`, for `0<=s<d_i`; its following
zero has depth zero. Define the score `H(p)=3d_p-2p`. The peak scores
decrease because

```text
H(t_(i+1))-H(t_i)=3-2(d_i+1)=1-2d_i<0.
```

Within an odd block the score decreases by five at each step. Hence
for a position `t_i+s`, the only possible larger future score is the
next block's peak: all still later peaks are lower. Direct subtraction
gives

```text
H(t_i+s)-H(t_(i+1))=2d_i-1-5s.
```

The pd positions in this block are exactly
`0<=s<=floor((2d_i-1)/5)`. No zero is pd, since the next odd peak,
one step later, has positive depth. Every pd depth in block `i` is at
least `d_i-floor((2d_i-1)/5)`, which tends to infinity. This proves H1
against the entire infinite future, and gives infinitely many pd times.

The word has no consecutive zeros, so every finite prefix fails the
rightward exchange test above. This refutes the proposed forcing law
if its only hypothesis is H1 on arbitrary words. No positive natural
seed realizing this word is established. The natural-seed hypothesis
in the natural-seed availability law is essential and remains untested
by this example. Nor may this example replace H1 by the stronger
condition that all odd-run depths grow on an arbitrary actual orbit.

## Small normalized carry limits the shorter fixed-count operation

The positive-deficit, one-step shortening operation also needs more
than the H1 word condition. Suppose `n=3 mod 4` and `n,n+u` have
equal-length, equal-count joining words, with `u>0` odd. Put
`r=v_2(n+u)>=1`, and let their common count be `O>=1`. The larger
even seed's word begins with `r` zeros, so its carry is at least

```text
C_candidate >= 2^r(3^O-2^O).
```

Indeed its `j`th one position is at least `r+j`, which gives this
lower bound term by term. Equality of endpoints gives
`C_w=C_candidate+3^O u`. If `u=1`, then `r>=2`; if `u>=3`, then
`r>=1`. In both cases,

```text
C_w/3^O >= 5-4(2/3)^O.
```

Now take the whole H1 word above with `d_0=2`. A complete block
`1^d0` contributes `c_d=1-(2/3)^d` to normalized carry and
multiplies all later contributions by `r_d=2^(d+1)/3^d`.
The first block has `c_2=5/9`, `r_2=8/9`. Subsequent blocks have
`c_d<=1`, `r_d<=16/27`. Therefore every prefix satisfies

```text
C_w/3^O <= 5/9+(8/9)/(1-16/27)=271/99 < 29/9.
```

For `O>=2` the necessary bound is at least `29/9`, a contradiction.
The only nonempty prefix with `O=1` has length one, and cannot be
replaced by a shorter word with one one. Thus no prefix of this
abstract H1 word supports positive-deficit one-step shortening at
fixed count. To apply the argument symbolically, a source prefix
starting `11` has `C_w=3^O mod 4`. If `u=1`, the relation forces
`C_candidate=0 mod 4`, so its first one is at position at least two.
For odd `u>=3`, its initial zero already gives `r>=1`. These are
exactly the two cases above. No positive natural realization of the
infinite word is assumed or produced.

The post-mortem is specific. Removing the extra ternary phase by
shortening the time leaves a normalized-carry threshold; H1 alone
does not make that carry large. A retry must use a new natural-seed
implication or change the count as well. The different-prefix family
in the replacement calculus takes the latter option and contracts
with normalized source carry tending to one, but does not prove
access from the actual H1 orbit.

## Varying the two prefix lengths does not remove the ternary condition

The different-prefix family is not an operation on every fixed source
with a long odd run. This can be seen without a search. Use its base
34/33-step join `A+2^34 q -> B+2^33 q`, where
`A=11843133435`, `B=5921566719`, and `A=2B-3`. Fix `d>=2` and a
positive `z` prime to three, satisfying

```text
3^d z=B-1 modulo 2^33,       1+3^d z>=B.
```

The source `n=2^(d+1)z-1` has the actual prefix `1^d w`. Allow every
candidate prefix of the form `1^e(10)^k v`, with `e,k>=0`, to reach
the same endpoint. Its algebraic seed satisfies

```text
m+1=(2/3)^e (2+4^k 3^(d-k) z).
```

If `k>d`, the denominator contains an uncancelled factor of three,
so no integer seed exists. If `k<d`, the bracket has ternary
valuation zero, forcing `e=0`. Such a seed is at least
`1+3^d z>n`, because `3^d>2^(d+1)` for `d>=2`. If `k=d`, put
`a=v_3(4^d z+2)`. Integrality is exactly `0<=e<=a`; the smallest
candidate in this case uses `e=a`. It contracts exactly when

```text
2^a(4^d z+2) < 3^a 2^(d+1) z.
```

In particular, `a=1` cannot contract for `d>=2`: even the largest
allowed `e=1` gives `m=(2*4^d z+1)/3>n`. The binary congruence and
`4^d z+2=3 mod 9` can hold simultaneously by the Chinese remainder
theorem. Hence there are infinitely many sources of this form on
which no choices of `e,k` produce a smaller seed. For odd `d`, they
are divisible by three, have initial odd depth `d+2`, no consecutive
zeros in the source word, and no source forward drop through that
word, just as in the successful family.

Literal examples at `d=3,z=44759718874` and
`d=5,z=57467346826` are checked in the evidence entry point. The
proof covers every pair `e,k`, not just a finite box. It does not
exclude other words, later joins, or a consequence of the whole H1
tail. The post-mortem is that a long binary odd run supplies no such
ternary valuation by itself. Adjusting these two prefix lengths cannot
repair missing actual-residue access. A further construction must
change the replacement word beyond this family or prove a global
H1 implication that forces the displayed valuation inequality.

## Decreasing the count requires enough source zeros

Let an actual source prefix have `O` ones and `Z=N-O` zeros. Suppose
an equal-length candidate has `P<O` ones, and put `r=O-P>=1`.
The largest carry of any length-`N`, count-`P` word is obtained by
putting its ones last:

```text
C_v <= 2^(N-P)(3^P-2^P) < 2^(N-P)3^P.
```

The strict inequality also holds when `P=0`, since its carry is zero.
If the endpoint seed is integral, it satisfies

```text
m=3^r n+(C_w-C_v)/3^P > 3^r n-2^(Z+r).
```

For `n>=2^Z`, the inequality `3^r-1>=2^r` gives `m>n`.
Thus a count-decreasing equal-time contraction requires `2^Z>n`:
the source prefix must contain at least `bitlength(n)` zeros.
This bound has no H1 hypothesis. It does not exclude later replacements
after that many zeros have occurred.

A further elementary boundary case illustrates why a single large odd
block is not enough. If `n>=3` is odd and its source prefix has at most
one zero, there is no equal-time smaller join with any one-count.
Count decreases are excluded by the preceding bound. With equal
counts, moving the only zero earlier is a rightward exchange and is
excluded by the first result; moving it later decreases carry.
For a count increase, the only remaining case is
`w=1^a 0 1^b`, `a>=1`, and `v=1^(a+b+1)`. Here

```text
O=a+b, N=a+b+1,
C_w=3^O+2^a*3^b-2^N,
C_v-C_w=2*3^O-2^a*3^b.
```

The last expression is not divisible by `3^O`, since `a>=1`.
The required integral seed therefore does not exist. This is a
short-prefix statement, not an all-time obstruction for that seed.

## Endpoint order is not a repair

The exact orbits give

```text
n=249, w=10110110, O=5, T^8(n)=238,
m=248, v=00011111, P=5, T^8(m)=242.
```

Although `n>m` and the source word has no `00`, its endpoint is smaller.
Even requiring odd endpoints does not repair the comparison: seeds
`505,504` have the same two words and endpoints `481,485`. Requiring
both starting values and both endpoints odd also fails: seeds
`679,677` have words `1110110110,1000111111`, seven ones, and endpoints
`1453,1457`. These are failures of an endpoint-order comparison, not
equal-endpoint carry exchanges. They alone neither prove nor refute a
general maximal-carry assertion for a prescribed equal-count ternary class.
The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/mixed_exchanges|mixed-exchange family separately refutes that assertion for no-`00` sources]],
including sources with long initial runs, no displayed forward drop and
no smaller direct ancestor. Its whole-H1 availability remains open.

## The complete fixed-count control at 27

For seeds `1,...,27`, exact iteration through time `69` puts every
state in `{1,2}`. No seed `m<27` has both the same state and the same
prefix one-count as `27` at any time through `69`. At time `69`,
seed `27` has state `2` and count `41`.

For each smaller seed, a different cycle phase stays different under
the two-cycle. In an equal phase, the one-count difference stays
constant. Thus there is no equal-time, equal-count smaller join for
`27` at any time. This refutes universal fixed-count availability over
all positive natural seeds. It has no H1 force: `27` terminates, and
changing time or count is outside this obstruction.

## Verification record and reopening conditions

The rightward obstruction, whole-word H1 calculation, normalized-carry
threshold, all-length prefix-lift obstruction, zero-count bound, and
single-zero boundary case are complete author-recorded proofs. The
finite witnesses and the finite part of the `27` argument are checked
by the neighboring evidence entry point. No independent review is
claimed, and no finite search certifies a natural H1 conclusion.

A rightward retry needs a property of actual natural H1 seeds that
excludes the isolated-zero obstruction and supplies the prescribed
residue. A mixed or changed-count retry is not blocked by that proof,
but must solve its own nonlocal residue and contraction problem.
Endpoint monotonicity is not available. The count-increasing controls
in the replacement calculus prove that leaving the rightward class
can matter, including while retaining a positive carry difference.
Their fixed progressions are not a uniform availability law.
Joint changes of count and time also pass the small-carry test, but
varying only the two prefix lengths cannot overcome the fixed-source
valuation obstruction. The surviving obligation uses additional word
changes or a new consequence of natural H1; none is proved here.
