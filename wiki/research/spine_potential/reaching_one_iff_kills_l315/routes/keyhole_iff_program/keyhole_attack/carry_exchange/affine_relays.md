---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/affine_relays
desc: |
  Exact affine relays fixing minus one fail at a single zero and,
  on a whole H1 word, after arbitrarily many deferred resets.
  A smaller join at 111 escapes the functional restriction.
  Shadowing a different negative cycle gives actual smaller paths,
  but its reset can reach zero or return with a negative zero-count
  difference. Whole-H1 availability remains open.
tags: []
sources: []
created: 2026-10-21T03:39:08Z
updated: 2026-10-21T03:39:08Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/affine_relays

These are author-recorded arguments by Plasma AI for the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/_index|fixed-source smaller-join problem]].
The target remains an actual positive seed `m<n` joining a fixed least
positive natural H1 seed. A relation between formal affine maps is a
possible construction, not an additional requirement on a valid join.
The distinction matters: the exact join below succeeds where the proposed
functional relation does not. No whole-H1 availability link is proved.

## Proof map and deciding tests

Write `F_A(x)=(3^O x+C_A)/2^N` for a word of length `N` and count `O`.
At an alignment of two words keep the exact map from the source state
to the candidate state. The three attempts are:

| Construction | Proposed forcing step | Outcome |
| --- | --- | --- |
| Relays fixing `-1` | Start with an integral smaller seed `m+1=lambda(n+1)`, follow long odd runs, and restore this form across each source zero until the relative slope is one. | Long common odd stretches explain the choice of reference point, but the first one-zero reset is impossible for the stated least-seed parameters. |
| Deferred resets | Process several source blocks before restoring the same form. Use unbounded H1 depths to make a reset available. | An infinite H1 word defeats every such reset, with no bound on the number of blocks or candidate letters. This rejects word-only forcing, not natural-H1 availability. |
| Another negative cycle | Replace the fixed point by `-5,-7,-10` and let the relative slope vary. Use its actual smaller shadow and the next reset to reach a join. | The shadow and two resets are exact, but a whole H1 continuation also rejects every functional joining identity for this shift. Point-specific joining remains outside that obstruction and unproved under H1. |

Every actual integer endpoint with `m<n` would finish the argument by the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus|branch lemma and whole-future transfer]].
The tests below concern the missing construction of that endpoint. They
do not replace it by a depth profile or by a negative reference orbit.

## Why a finite set of common-step states selects minus one

Let `H(x)=lambda*x+mu`. A common odd step conjugates `H` by `F_1`:

```text
lambda' = lambda,
mu' = (3mu+1-lambda)/2,
mu'-(lambda-1) = (3/2)(mu-(lambda-1)).                 (1)
```

If `mu != lambda-1`, the states at all consecutive common odd cuts
are distinct. Consequently a model with at most `S` exact affine
states cannot contain `S` consecutive common odd transitions from
such a state. This is an exact finite-set argument, not a bound on the
real size of a slope. The form left invariant by arbitrarily long
common odd stretches is

```text
H_lambda(x)=lambda(x+1)-1.                             (2)
```

This observation does not say that two actual trajectories have common
odd steps whenever the source does. The different-cycle construction
below deliberately uses different letters during the source's odd run.
Nor does it exclude an unbounded register holding the states in (1).

## The first one-zero reset fails at every length

Let `n` be odd and `3` not divide `n+1`. These include the relevant
least-H1 seeds: an odd `n=2 mod 3` has the smaller positive predecessor
`(2n-1)/3`, so cannot be least. Suppose

```text
lambda=2^h*3^a > 0,
m=H_lambda(n) is an integer,       0<m<n,
a,h are integers.
```

The ternary condition forces `a>=0`. Contraction forces `lambda<1`
and hence

```text
h<0,        k=a+h<=-1.                                (3)
```

Indeed `a+h>=0` would give `lambda>= (3/2)^a>=1`.
If the initial odd run has length `d`, integrality also gives `d+h>=0`.

Take the source block `A=1^d0`. A reset after this block would be a
finite candidate word `B` for which

```text
F_B o H_lambda o F_A^(-1)
```

again fixes `-1`. The source's formal inverse of `-1` is

```text
z_A=F_A^(-1)(-1)=-1-(2/3)^d.
```

Thus the reset requires an actual rational path from

```text
H_lambda(z_A)=-1-2^(d+h)*3^(a-d)
```

to `-1`. Here and below a rational with odd denominator has the parity
of its reduced numerator. The integer-endpoint induction extends to
this ring: reduction modulo two at each step shows that a formal word
ending at the integer `-1` must use these actual rational branches.

The displayed rational has exactly `d+h` initial odd steps. They lead to

```text
b_k=-1-3^k,       k<=-1.                               (4)
```

It is even in the odd-denominator sense and lies in `[-4/3,-1)`.
Its next, forced, even step lies strictly above `-1`. Both affine
branches preserve the real interval `(-1,infinity)`, so it can never
reach `-1`. No reset word `B` exists, regardless of its length or count.

This kills the proposed reset rule, not the desired smaller join. The
post-mortem changes the construction to allow several source zeros
before returning to (2); increasing the initial run length does not
change the core (4).

## Deferring arbitrarily many resets does not supply word-level forcing

Consider any word beginning with an odd run of length `d_0`, followed
by isolated zeros, where every later complete odd run has length at
least three. Let `A` be a finite prefix containing at least one zero.
For `O_j` the number of ones before position `j`, direct composition
gives

```text
z_A=F_A^(-1)(-1)=-1-S_A,
S_A=sum_(j<length(A), A_j=0) 2^j/3^(O_j).              (5)
```

Appending a one leaves `z_A` unchanged. Appending a zero to a prefix
of length `N` and count `O` subtracts `2^N/3^O`; these facts prove
(5), starting from `z_empty=-1`.

Factor out the contribution of the first zero:

```text
S_A=(2/3)^(d_0) W_A.
```

The ratio of successive zero contributions across a run of length
`D>=3` is `2^(D+1)/3^D<=16/27`. Thus

```text
1 <= W_A < 1/(1-16/27) = 27/11 < 3.                  (6)
```

Also `W_A` is a rational with odd denominator and odd numerator:
its first summand is one and each later summand is even. No estimate
on a candidate word has entered.

More generally let `lambda=2^h3^a` have `k=a+h<=-1` and
`d_0+h>=0`; `a>=0` is not needed for this step. The first `d_0+h`
actual rational branches from `H_lambda(z_A)` are odd. They end at

```text
r_A=-1-3^k W_A.
```

By (6), `-2<r_A<-1`. Its numerator is even, so the next actual
branch sends it above `-1`, where it stays. Therefore

```text
F_B(H_lambda(z_A)) != -1                              (7)
```

for every finite word `B`. This covers every prefix containing a
zero and every number of deferred resets. Before the first zero,
`z_A=-1`; any word taking `-1` to itself consists entirely of ones.
For such words the sum of the two slope exponents, `a+h`, stays
equal to `k`, so it cannot become zero as a slope-one join requires.
There is consequently no functional identity `F_B H_lambda=F_A`
at any prefix under these hypotheses.

The word `1^3 0 1^4 0 1^5 0 ...` meets them and has H1 against its
entire infinite future, by the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests|explicit pd inventory for increasing odd-run lengths]].
This is not a natural H1 example. Its role is to refute a forcing
step that uses only the H1 word and this reset form. Natural realization
could supply additional information; none has been used to overcome (7).

The deferred-reset repair therefore fails in the stated word-level
form. Its next repair must change the reference image or use a join
valid at the actual source input without demanding a functional identity.
It cannot merely add more source blocks to the same reset search.

## A point-specific join escapes the failed functional requirement

The actual words

```text
n=111,          A=1,                              F_A(n)=167,
m=55=(n-1)/2,   B=111001111010110111011110100,      F_B(m)=167
```

give a positive smaller join. The source is divisible by three, has
initial odd depth four, and increases on its displayed prefix. The
candidate has length 27, count 18, and carry `1106233681`.

With `H_0(t)=(t-1)/2`, the relative map at this endpoint is

```text
H(x)=F_B(H_0(F_A^(-1)(x)))
    =(129140163*x+847953355)/134217728.
H(167)=167,
H(-1)=89851649/16777216 > -1.                          (8)
```

The same map is not the identity. Thus a failed requirement to fix
`-1` cannot be turned into absence of an actual smaller join, even
for the very half-neighbor used in the reset proposal. This finite
control asserts no H1 property or whole-H1 availability.

For a general relative map write `H(x)=lambda(x+1)+c`, where
`c=H(-1)`. An actual join at a positive source endpoint is exactly

```text
(1-lambda)(x+1)=c+1.                                  (9)
```

When `lambda<1`, it requires `c>-1`. Restricting the reference to
`c=-1` has removed these possible joins by assumption. Equation (9)
is a useful deciding condition for a changed policy, but is still an
exact equality at the actual endpoint; an inequality or a real crossing
without equality supplies no join.

## A different negative cycle gives exact paths, but no terminal law

To change both the reference image and the letters followed during a
long source odd run, start with `m=n-4` and use the negative cycle
`-5 -> -7 -> -10 -> -5`, whose word is `110`. For `r>=1` and
positive odd `u`, put

```text
n=2^(3r)u-1,       m=2^(3r)u-5,
A=1^(3r),         B=(110)^r.
```

Both seeds are positive, `m<n`, and the integer endpoint equations give

```text
F_A(n)=27^r u-1=x,
F_B(m)=9^r u-5=y,
y=3^(-r)(x+1)-5.                                     (10)
```

The words are actual by the branch lemma. In particular the relative
slope tends to zero as the source run length grows; no finite exact
slope state is being presumed. But
`x-y=(27^r-9^r)u+4>0` for every parameter, so this shadow does not
itself give a join. A smaller positive path and a small relative slope
are not terminal conditions.

Append one actual zero to each word. In coordinates of the new source
endpoint the reference image becomes

```text
c_r=-(5+3^(-r))/2,
H_r(x)=3^(-r)(x+1)+c_r.                              (11)
```

The rational phase of this reset is substantive. Two exact continuations
are

```text
c_1=-8/3  --0001--> 0,
c_2=-23/9 --1010--> -1.                              (12)
```

If the new source endpoint has depth at least four, its actual candidate
state differs from `c_r` by a multiple of 16 in the odd-denominator ring.
The four branches in (12) are therefore also the candidate's actual
branches. Equivalently, this follows from the integer endpoints in
the identities

```text
F_(11000001)(n-4) = (F_(1110)(n)+1)/16,
F_(11011001010)(n-4) = (F_(1111110)(n)+1)/16-1.         (13)
```

The corresponding natural controls are

```text
n=615,  m=611:   source endpoint 1039,  candidate endpoint 65;
n=3519, m=3515: source endpoint 20047, candidate endpoint 1252.
```

Both source seeds are divisible by three, both source endpoints have
depth four, and every later source state in the displayed prefix exceeds
its initial seed. The endpoints on each row differ. The first reset reaches
a scaled core, not the source's future. The second returns to (2) with
`lambda=1/16`, so `a+h=-4`; if it is followed by the run pattern of
(6), the deferred-reset obstruction applies again. No assertion is made
that an arbitrary H1 orbit has that pattern.

There is an all-parameter explanation for this return's negative
exponent sum. If a rational path `Q` takes `c_r` to `-1`, with
length `L`, count `P` and zero-count `Z=L-P`, its new slope is

```text
lambda'=3^(P-r)/2^L,
(P-r)-L=-r-Z<0.                                      (14)
```

Thus reaching `-1` through this negative cycle never yields slope one
at that cut. Further common odd steps preserve this exponent sum.
It is an exact count difference, not a decreasing resource for an
arbitrary correction policy. Later source zeros or a different reference
image can change it and are not ruled out by (14).

There is also a complete word-level failure for this changed initial
map, not merely the two finite controls. Take

```text
W=1^6 0 1^7 0 1^8 0 ...,
A_0=1^6 0,       B_0=11011001010,
H_0(x)=x-4,      H_*(x)=(x+1)/16-1.
```

This word has H1 by the same exact pd inventory as before. The second
identity in (13) is `F_(B_0) H_0=H_* F_(A_0)`. No prefix `A` of
`W` admits a functional joining identity `F_B H_0=F_A`:

- Before the first zero, `z_A=-1` and `H_0(z_A)=-5`. Its actual
  rational orbit is the three-cycle, so no `B` takes it to `-1`.
- Write any later prefix as `A=A_0 U`. If `U` has no zero, then
  `z_A=z_(A_0)`. Its transformed completion first reaches `-1` by
  `B_0`: that word ends in zero, so it cannot have visited the fixed
  point earlier. Every further candidate letter is then one. At the
  corresponding relative cuts the exponent sum is still `-4`, so
  the slope cannot equal one.
- If `U` has a zero, the rational `H_*(z_U)` has odd denominator,
  since `U` starts with seven ones. The identity forces `B_0` to be
  the actual initial candidate word from `H_0(z_A)` to `H_*(z_U)`.
  The endpoint is strictly below `-1`, so that initial path has not
  already reached `-1`. The deferred-reset argument, now with
  `d_0=7`, `a=0`, `h=-4`, excludes every later return to `-1`.

The rational branch induction justifies the forced word in the last
case with an arbitrary odd-denominator endpoint as well as with `-1`.
Thus the classification covers all candidate lengths. A functional
identity for the translation `H_0` would in fact have equal total
counts and lengths, by equality of slopes; the result does not exclude
a different-count join holding only at one actual natural input.

This replacement escapes the first reset's fixed-reference premise and
has actual integer controls. Its word-only functional forcing step
fails even after the change, by the full continuation just proved.
No full-H1 argument supplies point-specific choices satisfying (9).
Continuing it would require a source-dependent reference sequence
and its actual phase and terminal proofs. Core tracking is not a
substitute, by the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/distributed_corrections|complete failure of tracking successive odd cores]].

## Scope and remaining obligation

The useful choice is to retain the general affine point condition (9),
not the extra requirement of resetting to `-1`. The exact failures
above do not make that broader construction available. A policy still
has to use the complete H1 tail to select actual candidate branches,
retain an integral positive starting seed below the original `n`, and
force (9) at a finite actual source endpoint. No preserved region or
termination law with those properties has been constructed here.

The proof map has no new positive whole-H1 exclusion link. Its scoped
failures and explicit escape control are retained to prevent the
functional obstruction from being mistaken for an obstruction to
the commissioned point-specific join. All arguments are author-recorded,
without an independent review warrant. The neighboring evidence entry
point replays the named actual and rational paths; the unbounded reset
and infinite-word deductions rest on the proofs, not on its finite checks.
