---
name: theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_proof
desc: >-
  Return identities strip factors two and three from a least eventual
  period. Two affine permutations then force a unit translation,
  and the exact identities propagate tail constancy to every input.
tags: []
sources: []
created: 2026-10-21T22:52:30Z
updated: 2026-10-21T22:52:30Z
---

# theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_proof

This proves
[[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_index|L975's restriction-rigidity statement]].
Let `g(n)=f(3n+2)`. The hypotheses give two identities for every
`n>=0`:

\[
 \begin{aligned}
 g(4n)&=f(12n+2)=f(6n+1)=f(9n+2)=g(3n),\\
 g(4n+2)&=f(12n+8)=f(6n+4)=f(3n+2)=g(n).
 \end{aligned}                                                   \tag{1}
\]

They retain the literal offset. Define `A(n)=4n+2`, so
`g(A^j(n))=g(n)` and

\[
 A^j(n)=4^j n+\frac{2(4^j-1)}3.                               \tag{2}
\]

## Remove the factors of two and three

Suppose `p=2^a q`, `q` odd, is an eventual period of `g`.
Choose `j` with `2j>=a`. For every sufficiently large `n`, the
arguments `A^j(n+q)` and `A^j(n)` lie in the periodic tail and
differ by `4^j q`, a multiple of `p`. Equations (1)--(2) then give
`g(n+q)=g(n)`. Thus there is an odd eventual period.

Choose the least positive eventual period `q`. It is odd by the same
argument. Define `h` on `Z/qZ` by the values of `g` on sufficiently
large representatives. Since every residue has arbitrarily large
representatives, (1) gives

\[
 h(4x)=h(3x),\qquad h(4x+2)=h(x)\quad(x\in\mathbb Z/q\mathbb Z).
                                                                  \tag{3}
\]

If `3` divided `q`, then

\[
 h(4(x+q/3))=h(3(x+q/3))=h(3x)=h(4x).
\]

Since four is invertible modulo odd `q`, and `4q/3=q/3 (mod q)`,
this says `h(y+q/3)=h(y)` for every residue `y`. It would give the
smaller eventual period `q/3`. Consequently `q` is prime to six.

## A unit translation

If `q=1` the tail is constant already. Otherwise, in `Z/qZ` put

\[
 A(x)=4x+2,\qquad B(x)=3\cdot4^{-1}x.
\]

Both are permutations. By (3), `h(A(x))=h(x)` and
`h(B(x))=h(x)`. Therefore their two compositions have equal values:

\[
 h(3x+2)=h(A(B(x)))=h(x)=h(B(A(x)))=h(3x+3\cdot2^{-1}).       \tag{4}
\]

The two arguments on the outside differ by `2^(-1)` modulo `q`.
As `x` varies, `3x+2` covers all residues. Hence `h` is invariant
under translation by this unit, whose additive multiples cover
`Z/qZ`. Thus `h` is constant and `g` is ultimately constant.

## Restore every argument and the actual basin

For each fixed `n>=0`, `A^j(n)` tends to infinity. Equations
(1)--(2) propagate that tail constant back to `g(n)`. Thus `g` is
constant on all nonnegative integers. Every positive integer has the
form `2^t(2u+1)`, so

\[
 f(2^t(2u+1))=f(2u+1)=f(3u+2)=g(u).
\]

This proves constancy of `f` on the positive integers. Its value at
zero is not reached by this argument and is not constrained by the
hypotheses.

There is also a direct consumer for one state identity. Suppose
`f(3n+1)=f(3n+2)` for every `n>=0`, and denote the common function
by `h`. Using the second representation at even arguments and the
first at odd arguments gives

\[
 h(2n)=f(6n+2)=f(3n+1)=h(n),\qquad
 h(2n+1)=f(6n+4)=f(3n+2)=h(n).                              \tag{5}
\]

Deleting binary digits shows `h(n)=h(0)` for all `n>=0`.
The same positive odd-part argument then makes `f` constant on
positive integers. Conversely such constancy gives the state identity
and makes `g` constant, hence ultimately periodic.

For an actual cycle basin, the common positive value is one because
each point of the cycle is in its basin. In particular one enters
that cycle. Its actual trajectory is `1,2,1,2,...`, so the specified
cycle is `{1,2}`. Constancy then says every positive integer enters
it. The argument constructs neither the eventual period nor a
finite-state description of the basin.
