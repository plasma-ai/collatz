---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus
desc: |
  Integer-endpoint actualness and automatic positivity, ordered carry
  defect equations, exact count and time scaling, and explicit and
  parametric replacement families. Different prefix lifts allow long
  initial odd runs and small normalized carry; common lifts expose
  anchor and ternary phase conditions.
tags: []
sources: []
created: 2026-10-20T22:44:14Z
updated: 2026-10-20T22:44:14Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus

This author-recorded calculus supplies the exact joining operations in
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/_index|the carry replacement sketch]].
It does not prove their availability on H1 seeds.

## Integer endpoints force the branches

For a binary word `w` of length `N` with `O` ones at
`0<=a_0<...<a_(O-1)<N`, define

```text
C_w = sum_(j=0)^(O-1) 3^(O-1-j) 2^(a_j).
```

The empty sum is zero. If integers `m,x` satisfy

```text
3^O m+C_w=2^N x,
```

then the first `N` actual shortcut parities of `m` are exactly `w`, and
`T^N(m)=x`. This is the integer-endpoint argument also used in
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_proof|L827's actual-branch lemma]].
For completeness, the proof extends to all integer starting values.

For `N=0` the equation is `m=x`. If the first bit is zero, write
`C_w=2C_u`; reduction modulo two forces `m` even. Divide by two to obtain
the suffix equation for `m/2`. If the first bit is one, write
`C_w=3^(O-1)+2C_u`; reduction modulo two forces `m` odd. Division by two
gives the suffix equation for `(3m+1)/2`. Induction proves the assertion.

The shortcut map preserves the nonpositive integers. Therefore `x>0`
and an integral starting value in this equation imply `m>0`. This proves
positivity without an independent carry estimate.

For an actual prefix of a positive `n`, an equal-length, equal-count
word `v` with `C_v=C_w mod 3^O` has integer seed

```text
t=(C_v-C_w)/3^O,       m=n-t.
```

The same endpoint is positive, so `m>0` automatically. If `C_v>C_w`,
then `0<m<n`. In particular the often stated upper bound
`C_v<C_w+3^O n` follows from these hypotheses; it cannot fail for an
integral candidate with a positive endpoint. No counting argument is
being used to obtain such a candidate.

## Ordered defect flow

For equal counts, put `s_j=b_j-a_j`, where the `b_j` are the increasing
candidate positions. The exact signed recursion is

```text
R_0=t,
R_(j+1)=3R_j+2^(a_j)-2^(b_j),
R_O=0.
```

Iteration gives `R_O=3^O t+C_w-C_v`, so terminal zero is equivalent to
the carry identity. This remains valid for mixed directions; the
intermediate defects need not be nonnegative.

For the subclass `s_j>=0`, an integral terminal solution has
`R_j>=0` and `2^(a_j)` divides `R_j`. To see both facts, solve backwards:

```text
R_j = sum_(k=j)^(O-1) (2^(b_k)-2^(a_k))/3^(k-j+1).
```

Every term is nonnegative. Its numerator is divisible by `2^(a_j)`;
the odd common denominator and integrality of `R_j` imply the divisibility.
For `O>=1`, set `e_j=R_j/2^(a_j)`, put `a_O=N`, and set `e_O=0`.
With `h_j=a_(j+1)-a_j`, the normalized equations are

```text
3e_j-(2^(s_j)-1)=2^(h_j)e_(j+1),
t=2^(a_0)e_0.
```

The order constraints are `h_j+s_(j+1)-s_j>=1` for `j<O-1`, together
with `a_(O-1)+s_(O-1)<N`. Conversely, nonnegative integer `e_j,s_j`
satisfying these equations, the order constraints, and `e_O=0` give a
valid congruent rightward exchange. A nonzero shift gives `t>0`. This is
a sign-controlled simultaneous exchange identity. No theorem here makes
the terminal constraint solvable from the H1 floor.

For example,

```text
w=11010000,       (a_0,a_1,a_2)=(0,1,3),       C_w=23,
v=00101001,       (b_0,b_1,b_2)=(2,4,7),       C_v=212.
```

The shifts are `(2,3,4)`, and `C_v-C_w=7*3^3`. Every seed
`n=75+256q`, `q>=0`, has this source prefix. It joins `m=n-7` at
time eight with endpoint `8+27q`. The first even gap has length one;
the exchange therefore goes beyond the initial-run `1^d00` reduction.

## Changed counts and times

A candidate of length `M` and count `P` has the positive endpoint `x`
exactly when

```text
m=(2^M x-C_v)/3^P
```

is an integer. The branch lemma then gives both actualness and positivity.
Strict contraction `m<n` remains to be proved. If `M=N+h`, `P=O+a`
with `h,a>=0`, write

```text
C_v-2^h C_w=3^O t,
m=(2^h n-t)/3^a.
```

The necessary and sufficient integer conditions are that `t` is integral
and `2^h n=t mod 3^a`. Contraction is precisely
`t>(2^h-3^a)n`. The upper positivity inequality follows from the branch
lemma as before. The first formula covers shorter candidates or smaller
counts as well, without using negative exponents as integer moduli.

Once the endpoints agree, all later states agree. For different prefix
lengths the future is shifted in time; pd decisions on that common
future and the eventual H1 floor are unchanged by this shift.

Here is a count increase that succeeds on a source with no `00`:

```text
N=30, O=19, P=20,
w=110110101110110101010110110101,
v=111111101111111101011000100100,
C_w=6218214599,       C_v=3893691665,
C_v-C_w=-2*3^19,     m=(n+2)/3.
```

For every `q>=0`, the exact joining family is

```text
n=1901874043+3*2^30*q,
m= 633958015+  2^30*q,
x=2058665195+  3^20*q.
```

The endpoint equations verify both displayed words and `0<m<n`. The
source begins with `11`, and `n=1 mod 3`. The control bypasses the
rightward obstruction, but its binary and ternary restrictions are
essential. A least H1 seed need not belong to this progression.

A positive carry difference is also possible with an increased count:

```text
N=30, O=19, P=21,
w=110110110110110101010110110101,
v=111111111111111101011000100100,
C_w=6014141255,       C_v=10663187123,
C_v-C_w=4*3^19,      m=(n-4)/9.
```

For every `q>=0` this gives the joining family

```text
n=9203023867+9*2^30*q,
m=1022558207+  2^30*q,
x=9961724306+  3^21*q.
```

It has the same no-`00` and initial-`11` properties, with `n=4 mod 9`.
More generally, for a same-length count increase `a>=1`, a positive
normalized carry difference `t>0` and the congruence `n=t mod 3^a`
already force `0<m<n`. This follows from `m=(n-t)/3^a` and the
positive endpoint. It is the sign-controlled count-changing replacement
whose full-H1 availability remains to be proved.

Both 30-step examples also have a forward drop below their initial seed:
the first at time eight, to `1805294503`, and the second at time 21,
to `6996437371`. Moreover the second lies in the residue class
`n=4 mod 9`, which already has the smaller predecessor
`(8n-5)/9` with actual word `110` ending at `n`. These examples verify
operations, but do not test their compatibility with the least-seed
hypothesis.

A further count-increasing family passes the forward comparison
throughout its entire displayed prefix:

```text
N=34, O=22, P=23,
w=1101101101101011010110110110110101,
v=1111111111111011101101011000100100,
C_w=160921024637,      C_v=98158905419,
C_v-C_w=-2*3^22,      m=(n+2)/3,
n=29023002619+3*2^34*q,
m= 9674334207+  2^34*q,
x=53013941237+  3^23*q,       q>=0.
```

For every prefix length `1<=k<=34` of this source word,
`3^(O_k)/2^k>=531441/524288>1`; the minimum is attained at `k=19`.
The exact evidence checks this finite list of integer inequalities.
Since every prefix carry is nonnegative, every member of the progression
has `T^k(n)>n` for all these `k`. Its source has no `00` and starts
with `11`. The base seed is `7 mod 9`, outside the two elementary
smaller-predecessor classes `2 mod 3` and `4 mod 9`.
This is a finite compatibility test, not a claim of global ancestor
minimality or a natural H1 example. It still supplies no replacement
for a seed divisible by three.

There is a useful exact interpretation of the one-extra-one examples.
Suppose `n` and `n+u` have an equal-time, equal-count join, with `u>0`,
`n+u` even, and `n+u=1 mod 3`. Change the first bit of the latter
word from zero to one and leave its remaining bits fixed. This gives

```text
m=(n+u-1)/3,       T(m)=T(n+u),
P=O+1,            t=1-u.
```

For `u<2n+1` this is a positive smaller seed. The 34-step example is
the case `u=3`. The corresponding case for `3|n` would be `u=1`,
giving `m=n/3` and zero carry difference. This neighbor-joining premise
is stronger than general availability and is unproved under H1; the
interpretation does not supply a coupling theorem.

## Shorten the even larger seed instead

The extra ternary condition in the one-extra-one construction can be
removed by changing the time. Suppose odd `n>1` and its larger even
neighbor `n+u`, with odd `0<u<n`, have a common endpoint at time `N`.
Then

```text
m=(n+u)/2,       0<m<n,
T^(N-1)(m)=T^N(n).
```

Only the first even step of the larger seed has been deleted. The
entire future is shared, with a shift of one time unit. No condition
on `n mod 3` is needed. If the two length-`N` words have equal
one-count `O`, the shorter candidate has count `O` as well.

Equivalently, given the actual source carry `C_w`, seek a word `v`
of length `N-1` and count `O`, and an integer `u` with

```text
C_w-2C_v=3^O u,       0<u<n.
```

The carry `C_w` is odd, so an integral `u` in this equation is odd.
The source endpoint equation gives
`3^O((n+u)/2)+C_v=2^(N-1)x`; the branch lemma verifies the whole
shorter prefix. Conversely, inserting an initial zero in `v` recovers
the equal-time, equal-count larger-seed word. This is a different carry
inequality from the equal-time smaller-seed operation: its deficit is
positive, and the first halving supplies contraction.

The 34-step larger-neighbor control therefore gives a family independent
of any additional ternary class:

```text
N=34, M=33, O=P=22,
w=1101101101101011010110110110110101,
v=111111111111011101101011000100100,
C_w=160921024637,      C_v=33388922905,
C_w-2C_v=3*3^22,
n=11843133435+2^34*q,
m= 5921566719+2^33*q=(n+3)/2,
x=21632881628+3^22*q,       q>=0.
```

The source word is the same one whose prefix multipliers are all
strictly above one. Consequently there is no forward drop at any
source time `1,...,34`, for every member of this progression. The base
seed has bit length 34 and is divisible by three. Every integer
predecessor of a multiple of three is even: the proposed odd predecessor
`(2x-1)/3` is not integral, and doubling preserves divisibility by
three. Induction shows that all positive ancestors of the base seed
are its multiples by powers of two. None is smaller than the seed.
Thus this base does not obtain its contraction from a smaller direct
ancestor or a forward drop during the displayed prefix.

This removes the ternary-class limitation of the preceding count
controls. It does not prove that a least H1 seed admits the required
carry deficit, or that any member of the progression satisfies H1.
The actual-residue availability problem survives in the displayed
equation for `C_w-2C_v`.

## Different prefix lifts with normalized carry tending to one

Joint changes of count and time also give replacements with arbitrarily
long initial odd runs and small normalized carry. Use the preceding
34/33-step words `w,v` and write their base seeds and endpoint as

```text
A=11843133435, B=5921566719, X=21632881628, A=2B-3.
```

Fix an integer `d>=1`. Choose a positive integer `z` satisfying

```text
3^d z = B-1 modulo 2^33,
4^d z = -2 modulo 3^(2d),
1+3^d z >= B.
```

Both coefficients are invertible in their respective moduli. The moduli
are coprime, so the Chinese remainder theorem gives infinitely many
such `z`, including the lower bound. Define

```text
q=(1+3^d z-B)/2^33,
n_d=2^(d+1)z-1,
m_d=2^(2d)(4^d z+2)/3^(2d)-1.
```

The congruences make `q` a nonnegative integer and `m_d` an integer.
The source and candidate words are respectively

```text
1^d w,                 N=34+d, O=22+d,
1^(2d) (10)^d v,       M=33+4d, P=22+3d.
```

They have the same endpoint `X+3^22 q`. To prove this, the source's
first `d` odd branches end at

```text
2*3^d z-1=A+2^34 q.
```

For the candidate, the inverse of the block `10` acts algebraically
as `x -> (4x-1)/3`. Its `d`th iterate sends
`B+2^33 q=1+3^d z` to `1+4^d z`. Inverting the initial `2d` odd
branches gives exactly `m_d`. These are integer-endpoint equations
for the whole words; the branch lemma, rather than a separate choice
of inverse branches, proves actualness and positivity.

For contraction, put `rho_d=(8/9)^d/2`. Then

```text
m_d+1=rho_d(n_d+1)+2(4/9)^d.
```

Here `rho_d<=4/9`, `2(4/9)^d<=8/9`, and `n_d+1>=4`. Thus
`m_d+1<n_d+1`. This proves `0<m_d<n_d` for every allowed parameter.
The general scaling formula has

```text
h=M-N=3d-1, a=P-O=2d,
t_d=3^(2d)-2^(3d-1)-2^(2d+1),
m_d=(2^h n_d-t_d)/3^a.
```

In particular `t_1=-3` and `t_2=17`. The identity
`t_(d+1)=9t_d+8^d/2+10*4^d` proves `t_d>0` for all `d>=2`.
This is a sign-controlled count-and-time replacement, beyond common
prefix lifting.

The source has no consecutive zeros. Since `v_2(B-1)=1`, its binary
congruence forces `v_2(z)=1`, so `v_2(n_d+1)=d+2`: the initial odd
run has exactly that length. The first `d` source steps grow, and the
34-step multiplier certificate proves that every remaining source
state through time `N` is larger than the initial `n_d`. The ternary
congruence gives `z=1 mod 3`; when `d` is odd, `3` divides `n_d`.
For these parameters there is no smaller direct ancestor either.

Let `S=C_w/3^22`, so `1<S<11/2`. The source's normalized carry is

```text
C_(1^d w)/3^(22+d)=1+(2/3)^d(S-1).
```

It tends to one and is less than three for every `d>=2`. The
small-carry obstruction in
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/scope_tests|the scope tests]]
therefore does not prevent this joint count-and-time operation.
Exact witnesses for `d=1,3,5` are retained in the evidence entry point;
for example `d=3,z=766314224602` gives

```text
n_d=12261027593631, m_d=4305655780479,
N=37, M=45, O=25, P=31,
x=75587224420100.
```

This family does not prove H1 availability. Increasing `d` changes
the source seed; it does not inspect progressively later pd times of
one fixed natural seed. The construction is free to choose `z` in two
congruence classes and imposes the fixed suffix `w`. Neither that
suffix nor those simultaneous congruences are consequences of H1.
The family settles a limitation of the tested operations, while the
actual-seed access theorem remains the missing link.

## Common-prefix lifting and its anchor

Suppose a same-length gadget has count increase `a>=1` and carry
difference `3^O t`. Prepend the same word `u`, of length `L`, count `Q`
and carry `A`, to both sides. The concatenation rule is
`C_(uw)=3^O A+2^L C_w`. Consequently the new normalized difference is

```text
t_u=((3^a-1)A+2^L t)/3^Q.
```

This quotient must be an integer, followed by the condition
`n=t_u mod 3^a`. A fixed gadget cannot be placed at an arbitrary actual
prefix. For `u=1^d`,

```text
t_u=(3^a-1)+(2/3)^d(t-(3^a-1)).
```

The first count-changing control has `a=1,t=-2`. Thus for every `d>=1`,
`t_u=2-4*2^d/3^d` is not an integer. Prepending a long forced odd
block is not a valid generalization of this control.

More structurally, if `t=-(3^a-1)r` with a positive integer `r`, then

```text
r_u=(2^L r-A)/3^Q,
t_u=-(3^a-1)r_u,
m=r_u+(n-r_u)/3^a.
```

Since `3^a-1` is prime to three, integrality of `t_u` is equivalent to
integrality of `r_u`. The branch lemma says that an integral `r_u` is a
positive seed with actual prefix `u` ending at `r`. Contraction requires
`r_u<n`. The first control has `r=1`: its common-prefix extensions therefore
use positive inverse paths to `1`. This calculation is a reason not to
treat its prefix closure as a new unrestricted H1 mechanism.

The second control instead has the algebraic anchor
`r=-t/(3^a-1)=-1/2`. It is outside the positive integer anchor case;
no positive-anchor lower bound or integer-branch assertion about this
fraction is imported. Its common-prefix quotient must still be checked
by the displayed formula. In particular it too fails on every common
nonempty all-one prefix, since that quotient is
`8-4*2^d/3^d`.

For any two distinct positive seeds sharing their first `L` parities,
the common-prefix equations imply `2^L` divides their difference. Thus
`0<m<n` and a common prefix of length `L` imply `2^L<n`. In the anchor
case, the same bound follows from `0<r_u<n`. A construction using
arbitrarily late H1 data must alter an early parity as well; keeping the
entire earlier prefix common cannot work indefinitely.

## Verification record

These are complete author-recorded derivations, with no independent
verification warrant. The consumed L827 interface is its integer-endpoint
branch lemma, rederived above; no greedy policy is imported. Exact finite
witnesses are checked by the neighboring evidence entry point. The signed
recursion and changed-count formula leave availability open, including
the prescribed residue, order, and contraction constraints.
