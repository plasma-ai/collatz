---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/separator_obstruction
desc: |
  A surviving positive prefix with one exponent-two separator can defeat
  every half-neighbor pullback with a prescribed bounded excess of odd
  inverse steps, even when its shortcut clock is unrestricted. A signed
  integer shadow gives the uniform bound; no divergent orbit is constructed.
tags: []
sources: []
created: 2026-10-21T16:14:29Z
updated: 2026-10-21T16:14:29Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/separator_obstruction

This is an author-recorded obstruction to the bounded-count supplier in
the [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/_index|paired
inverse construction]]. It allows every legal inverse exponent, not
only the two smallest choices. It does not refute the fixed divergent
orbit forcing statement.

Write `T` for the positive shortcut map and
`I_ell(y)=(2^ell y-1)/3`, `ell>=1`, for an accelerated odd inverse.
Every intermediate inverse value must be a positive odd integer.
The inverse exponents are listed in backward execution order.

## The obstruction

Let `J>=0`, `d>=2J+4`, and let `u` be a positive odd integer such that

\[
 n=2^d u-1,\qquad z=\frac{3^d u-1}{2}
\]

are positive odd integers. Thus the actual accelerated exponent prefix
from `n` to `z` is `1^(d-1) 2`. Suppose `z` has depth
`D=v_2(z+1)>=2`. For `0<=s<=D-2`, set

\[
 x_s=(3/2)^s(z+1)-1,\qquad y_s=(x_s-1)/2,
 \qquad k=d+s.                                      \tag{1}
\]

The value `x_s` is the actual odd point at rank `k` from `n`, and
`y_s` is positive and odd. **No positive `m<n` reaches `y_s` using
at most `k+J` odd steps**, regardless of the number of even steps.
Equivalently, no such `m` is supplied by at most `k+J` accelerated
odd inverses of `y_s`, even with unrestricted exponents and temporary
overshoot. An even origin adds only initial halvings; its smaller odd
part would give the same forbidden ancestor.

When the run from `z` has at least two following even steps, each
`y_s` shares a future with `x_s`. This additional condition makes the
obstruction a test of a real merging construction. It is not needed
for the inverse bound itself.

## A height inequality for every inverse word

For a word of `r>=1` inverse exponents put
`H=sum_(i=1)^r(ell_i-1)`. Direct composition gives

\[
 I_{\ell_r}\cdots I_{\ell_1}(y)
 \ge 2^H\left((2/3)^r(y+1)-\frac23\right)-\frac13. \tag{2}
\]

No integrality hypothesis is needed for this inequality. At `r=1`
it is equality. If it holds for a prefix with excess `H_0`, applying
the next `I_ell` gives the right side for the longer word plus
`2^ell(2^(H_0)-1)/9`, which is nonnegative. Thus induction proves
(2). Equality is attained when all exponent excess is at the last
inverse. This is a lower bound, not an assumption that a legal word
can put its excess there.

Set `N=n+1=2^d u`, `w=(z-1)/2`, and `delta=(2/3)^d`. From (1),

\[
 w+1=\frac{3^d u+1}{4},\qquad
 (2/3)^k(y_s+1)=\frac{N+\delta}{4}.                \tag{3}
\]

For `r<=s`, monotonicity and `I_ell>=I_1` show that every
`r`-step inverse value is at least `w`. Since `d>=4`,

\[
 w-n=\frac{(3^d-2^{d+2})u+1}{4}>0.                \tag{4}
\]

For `r>s`, all first `s` inverses cannot have exponent one: they
would reach `w`, which is divisible by three and has no odd inverse.
While those inverses still follow the half-neighbor inside the run,
their value is two modulo three. The first changed exponent must be
odd and at least three. Consequently every legal continuation beyond
`s` steps has `H>=2`. The case `s=0` has no such continuation at all.

If `s<r<=k`, put `q=r-s<=d`. The bracket in (2) is positive,
and `H>=2` gives

\[
 m\ge (2/3)^q(3^d u+1)-3
    \ge N-3+\delta>n-2.                            \tag{5}
\]

Both `m` and `n` are odd, so `m>=n`. This proves the statement
through count `k`, including `J=0`.

## The exceptional signed shadow is impossible

The following elementary fact prevents a cost-free inverse loop from
invalidating the argument for extra odd steps. Starting from `b_0=1`,
suppose every value in

\[
 b_i=\frac{2^{\ell_i}b_{i-1}+1}{3}
\]

is an integer, and let `H=sum(ell_i-1)>=2`. Then

\[
 b_r\ne 2^{H-2}+1.                                \tag{6}
\]

All `b_i` are positive odd integers and `b_i<=2^(H_i)`, where
`H_i` is the excess used so far. This follows from
`(2^ell b+1)/3<=2^(ell-1)b` for `b>=1`. Remove initial
exponent-one steps at `b=1`; they change neither the final value
nor `H`. After leaving one the inverse path cannot return to one.
In the forward direction it is therefore a first-hit path to one
for the accelerated negative companion `(3b-1)/2^a`.

Let that first-hit path have `p` odd steps. Each odd value before
the hit is at least three, so its correction factor is at least
`8/9`. Since the total exponent is `p+H`,

\[
 1\ge b_r(4/3)^p2^{-H}.
\]

If the forbidden value in (6) held, then
`b_r>2^(H-2)`, whence `(4/3)^p<4` and `p<=4`.
For `H>=3`, the input `2^(H-2)+1` has exactly `H-2`
consecutive odd shortcut steps for `3b-1` before its first even
value. Hence `p>=H-2`, leaving only `H=3,4,5,6`.
For `H=2` the proposed value is even. The remaining exact controls are:

| `H` | Proposed value | Accelerated negative-companion control |
| --- | --- | --- |
| 3 | 3 | Reaches one in one odd step of exponent 3, so its excess is 2. |
| 4 | 5 | The first four odd steps give `5,7,5,7,5`, with no hit of one. |
| 5 | 9 | The first four give `9,13,19,7,5`, with no hit of one. |
| 6 | 17 | The first four give `17,25,37,55,41`, with no hit of one. |

These controls prove (6). No general convergence assertion for
negative integers or rational shadows is used.

## The cost of crossing the earlier long run

Suppose now that a legal inverse word has length `r=k+j`, `j>=1`.
Let `H_s` be its excess after the first `s` inverses. For those
steps, the actual starting value has the form
`y_s=3^s 2^(D-1-s)q-1`, with `q` odd. Thus the same inverse
word applied to `-1` has integer values `-b_i` for all `i<=s`:
the difference is an integer divisible by `3^(s-i)`.
At the cut after these `s` inverses the actual alternative value is

\[
 2^{H_s-2}3^d u+E,
 \qquad E=2^{H_s-2}-b_s.                           \tag{7}
\]

Continuing past the cut forces `H_s>=2`, as above. Thus `E` is
an integer and `|E+1|<=2^(H_s)`. Equation (6) gives `E!=-1`.
Also `E!=0`: for `H_s>=3` this follows from the oddness of `b_s`,
and for `H_s=2` it would require a nontrivial return to `b_s=1`.

Throughout the next `d` inverses the coefficient of `u` in (7)
is an integer divisible by the appropriate remaining power of three.
Hence their signed shadows `E_i` are integers. None equals `-1`,
since `I_ell(E)=-1` with integer `E` forces `ell=1,E=-1`.
For any such step,

\[
 |I_1(E)+1|=(2/3)|E+1|,
\]

and, when `ell>=2`,

\[
 |I_\ell(E)+1|
 \le(2/3)2^{\ell-1}2\,|E+1|.                     \tag{8}
\]

The latter uses the integer bound `|E+1|>=1`. If these `d`
steps have excess `H_t`, at most `H_t` of them are nonunit.
The final nonzero integer `E_d+1` therefore satisfies

\[
 1\le |E_d+1|
 \le 2^{H_s+2H_t}(2/3)^d
 \le 2^{2H-2}(2/3)^d.
\]

Every such path consequently pays

\[
 (3/2)^d\le 2^{2H-2}.                             \tag{9}
\]

This is a bound on the actual accumulated inverse exponent excess.
The signed shadow only proves the bound; it is never substituted for
the positive integer path.

## Height and shadow costs are incompatible at the stated count

Assume `1<=j<=J`, and suppose the final positive odd value has
`m<n`. Put `A=(2/3)^j`. The hypothesis `d>=2J+4` implies

\[
 AN\ge 2^{2J+4}(2/3)^J
      =16(8/3)^J>32.
\]

Equations (2) and (3), and `m<=n-2=N-3`, give

\[
 2^H\left(\frac{A(N+\delta)}4-\frac23\right)
       \le N-\frac83.
\]

The bracket is at least `11AN/48`, so

\[
 2^H<\frac{48}{11A}.
\]

Combining this with (9) yields

\[
 (3/2)^d < \frac{576}{121}(3/2)^{2j}.
\]

But `d>=2j+4` and
`(3/2)^4=81/16>576/121`, a contradiction. Together with
(4)-(5), this covers every odd count through `k+J` and proves
the stated obstruction.

## Arbitrarily deep actual surviving prefixes

The hypotheses can be realized with any `d>=2J+4` and any `D>=2`.
Choose a positive odd `q` satisfying

\[
 2^{D+1}q\equiv1\pmod{3^d},\qquad
 q\equiv3^D\pmod4,
\]

and put `u=(2^(D+1)q-1)/3^d`. These coprime congruences have
arbitrarily large positive solutions; `u` is positive and odd after
choosing a positive solution. Then
`z=2^D q-1` has exact depth `D`, and the run from `z` has at
least two following even steps. The original shortcut word is

\[
 1^d\,0\,1^D\,00.                                \tag{10}
\]

Every point of (10) is at least `n`. The first run increases and
`z>n`; the final value is `(3^D q-1)/4`, which exceeds `n`
because `d+D>=6` and `3^(d+D)>2^(d+D+3)`. All intermediate
even values are at least that final value. If desired, impose also
`u=2^(-d) (mod 3)`, by choosing the next ternary digit in the
first congruence. Then `3` divides `n`, so `n` itself has no odd
predecessor. These are exact positive finite controls, with `D`
unbounded; no common infinite origin is constructed.

## What this changes

Keeping more inverse exponents, permitting temporary overshoot, or
adding a fixed number of inverse odd steps cannot make the proposed
finite separator rule universal. The obstruction already allows all
of those choices. A rule whose allowance depends on the fixed original
integer is outside it, as is a direct inverse of an actual orbit
endpoint instead of its half-neighbor.

Neither exception is supplied by this proof. On a fixed orbit a
smaller coalescent, if it exists, has a fixed count difference on its
shared future. Merely postulating an origin-dependent finite count
allowance therefore renames the original coalescence demand. A repair
must construct a cheaper guarded path, or use an actual whole-orbit
restriction not implied by the finite word (10).
