---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/rotated_prefix_join
desc: |
  A joint count/time attempt at a smaller original seed: rotate an
  actual prefix AB to BA, with an odd prelude and even padding.
  Exact guards and a positive joining family hold. Unless a smaller
  join already occurs at an intermediate cut, both copied blocks
  have lengths below four times ceil(log2(n+1)). H2 availability is open.
tags: []
sources: []
created: 2026-10-21T10:08:55Z
updated: 2026-10-21T10:08:55Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/rotated_prefix_join

This is an author-recorded failed supplier for
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|PF-H2-minus]],
not an exclusion of that class. If a least positive seed `n` in the
class exists, any `0<m<n` joining its future contradicts minimality:
Div, H2, NT and reciprocal convergence are unchanged by a finite
prefix or a time shift. Such a least seed is odd.

The attempted operation splits an actual prefix `w=AB` and tries
`v=1^e BA0^h`, with `e,h>=1`, as the actual prefix of a smaller seed
joining `x_N=T^N(n)`. This changes the early itinerary, odd count and
elapsed time. The general
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus|endpoint
calculus]] is the existing interface; the issue here is availability
of this particular operation on one original integer.

## Exact source and size guards

For a word of length `N`, odd count `O` and odd positions `a_j`, put
`C_w=sum_j 2^(a_j)3^(O-1-j)`. Its affine equation is
`2^N x_N=3^O n+C_w`. An integral endpoint equation forces the
displayed word to be actual: reduction modulo two forces its first
parity, and division gives the suffix equation. Induction finishes.
A positive endpoint forces an integral starting value to be positive,
since the actual map preserves the nonpositive integers.

Write `|A|=l`, `|B|=b`, `N=l+b`, and let their odd counts be `p,q`.
Then, for `u=BA`,

\[
 C_w=3^q C_A+2^l C_B,\qquad C_u=3^p C_B+2^b C_A,
 \qquad C_v=3^O(3^e-2^e)+2^e C_u.
\]

Set `Y=2^(N+h)x_N-C_u+3^O`. The candidate is exactly

\[
 m+1=\frac{2^eY}{3^{O+e}}.                                  \tag{1}
\]

Integrality means `3^(O+e) | Y`. First it requires

\[
 2^h C_w\equiv C_u\pmod{3^O},\qquad
 D_h=(2^h C_w-C_u)/3^O\in\mathbb Z,                         \tag{2}
\]

then `3^e | 2^h n+1+D_h`. The seed formula becomes
`m+1=(2/3)^e(2^h n+1+D_h)`, and the original-seed contraction
condition is `m+1<=n`. The first guard depends on the source word;
the second still depends on the actual source's ternary phase.
For `O>=1` the two carries are units modulo three. Thus (2) specifies
one class of `h` modulo `2*3^(O-1)`, by
`ord_(3^O)(2)=2*3^(O-1)`. An unrestricted representative need not
satisfy the size condition. Moreover, the actual odd prelude gives

\[
 2^e\mid m+1,\qquad 2^e\leq n.                              \tag{3}
\]

Its precision is bounded by the original seed, not a late orbit value.

The contact with the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/real_completion_payment|real
completion]] is exact. Put `L_N=x_N/A_N`, `alpha=A_l` and
`B_A=x_l-alpha*n`. Concatenation gives

\[
 \frac{C_u}{3^O}=\alpha L_N-x_l+B_A/A_N.
\]

For fixed `l` under NT and `(F)`, this tends to the completion error
`e_l=alpha L-x_l`. Thus (1) asks for a dyadic phase balancing that
error while satisfying both ternary guards. A varying `h` retains
the exact term `2^h(L_N-L)`; a fixed-parameter limit supplies no
uniform approximation or H2 forcing.

## The two copied blocks bound access to the future

Suppose a successful actual candidate has `0<m<n`, and set
`y=T^e(m)`, `z=T^b(y)`, `K=ceil(log_2(n+1))`.
The block `B` is actual at both `x_l` and `y`; the block `A` is
actual at both `n` and `z`. Two integers with the same first `r`
parities differ by a multiple of `2^r`, by subtraction of their
affine endpoint equations. There are therefore two alternatives:

- `x_l=y` or `z=n`: an intermediate cut already gives a smaller
  join, respectively `T^e(m)=T^l(n)` or `T^(e+b)(m)=n`;
- neither equality holds, and
  `2^b<=|x_l-y|`, `2^l<=|z-n|`.

For the second case, every positive path satisfies

\[
 T^r(t)+1\leq(3/2)^r(t+1).                                 \tag{4}
\]

By (3), `e<K`, and `m+1<=n<2^K`. Using only `3^5<2^8`,

\[
 \begin{split}
 y+1&<3^K<2^{8K/5},\\
 x_l+1&<2^{(3l+8K)/5},\\
 z+1&<2^{(3b+8K)/5}.
 \end{split}
\]

The difference of two positive integers is smaller than the larger
successor-by-one. The two divisibility bounds thus imply
`5b<3l+8K` and `5l<3b+8K`. Combining them yields

\[
 l<4K,\qquad b<4K,\qquad N<8K.                              \tag{5}
\]

Finally `2^h x_N=T^l(z)` and `x_N>=1`, so (4) gives
`h<(3N+8K)/5<7K`. The total candidate length is below `16K`.
This bound uses neither H2 nor FLOOR.

Thus the operation has a finite region of **nondegenerate** tests for
each fixed seed. It does not decide all smaller joins: the equality
alternatives may have long presentations after an earlier join.
An asymptotic argument using this splice must prove such an earlier
join or force a hit in the bounded region (5). No implication from
the H2 future cone to either conclusion is established here.

## A genuine positive joining family

For every integer `a>=0`, take

\[
 n=62739+472392a,\quad m=34815+262144a,\quad
 x=70582+531441a.
\]

Use `w=110`, `A=1`, `B=10`, `e=10`, `h=5`, hence
`v=1^11 0 1 0^5`. The exact equations are

\[
 9n+5=8x,\qquad 3^{12}m+529393=2^{18}x,
 \qquad16n+9=3^{10}(17+128a).
\]

Endpoint induction makes both words actual and
`n-m=27924+210248a>0`. Every noninitial state of the displayed
source prefix exceeds `n`. Also `9 | n`, so `n` has no smaller
positive ancestor: each inverse of a multiple of three is its even doubling.
At `a=0`, the candidate's intermediate values are
`y=2007665`, `z=1505749`, while `x_l=94109`; neither equality
alternative occurs. This is a finite positive control, not an H2
orbit or a uniform availability result.

## Post-mortem and reopening condition

Rotating a full block escapes a fixed local displacement rule and
really changes count and time. The positive family verifies this
capability. The intended use of later H2 records nevertheless stops
at the source guard and the two crossed literal matches: absent an
earlier smaller join, those matches enforce (5), while the odd
prelude is bounded by (3). Lengthening the copied blocks and padding
does not furnish the missing source theorem.

The bounded region is not proved empty and may still be the subject
of a uniform forcing theorem. More general inverse words that alter
the matched letters escape this particular access bound. No such
forcing mechanism is constructed here, so neither option is a
replacement proof sketch with a supplied new link. The full
PF-H2-minus exclusion and the original-seed availability problem
remain open. The owner's
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/evidence/_index|evidence]]
recomputes the positive family and exact guards, with a rejected
mutated seed; the universal bound is the displayed proof.
