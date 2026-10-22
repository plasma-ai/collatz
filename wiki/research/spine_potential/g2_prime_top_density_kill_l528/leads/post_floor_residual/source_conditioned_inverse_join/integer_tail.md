---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/integer_tail
desc: |
  Deleting a head with two odd letters turns the first carry guard
  into the complete guard of an integer joining tail. A same-time
  nonnegative surplus gives strict descent without an extra mod-nine
  source phase. An exact 39-step family exercises signed shifts and
  a positive source with no smaller direct ancestor or displayed drop.
tags: []
sources: []
created: 2026-10-21T12:07:34Z
updated: 2026-10-21T12:07:34Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/integer_tail

These are author-recorded constructions for the
[whole-residual sketch](_index.md). They prove conditional gain and
admissibility, not the missing full-H2 supply of the carry congruence.

## Extract an integer tail before trying to repair the extra phase

Let an actual source prefix `w` have length `N`, count `O`, and positive
endpoint `x`. Let `v` have length `N+h`, count `O+2`, where `h>=0`.
Assume only

\[
 t=(C_v-2^hC_w)/3^O\in\mathbb Z.                            \tag{1}
\]

Split `v=uv'`, where the head `u` has length `r` and exactly two ones;
the suffix `v'` therefore has exactly `O` ones. The cut may include any
zeros following the second one, up to the next one. Concatenation gives

\[
 C_v=3^O C_u+2^r C_{v'}.
\]

Equation (1), the source endpoint equation, and coprimality of two and
three imply

\[
 y=\frac{2^{N+h-r}x-C_{v'}}{3^O}\in\mathbb Z,
 \qquad
 2^r y=2^h n-t+C_u.                                        \tag{2}
\]

This is the **complete** endpoint equation for `v'`. The integer branch
lemma makes `v'` the actual word of `y`, with endpoint `x`. Since `x>0`,
it also makes `y>0`. The rational formal predecessor
`(2^h n-t)/9` of `v` need not be an integer, and is not used as an
actual orbit.

The exact remaining height condition is

\[
 t>C_u-(2^r-2^h)n.                                         \tag{3}
\]

Two useful sufficient versions consume the **original** `n`:

- If `h=0`, `t>=0`, and `n>=2`, then `0<y<n`.
- If `r>h`, `t>=0`, and `n>=3`, then `0<y<n`.

To prove them, if the two odd positions in `u` are `b_0<b_1<r`, then

\[
 \frac{C_u}{2^r}
   =\frac{3\,2^{b_0}+2^{b_1}}{2^r}\leq\frac54.
\]

For the first version `r>=2`, so (2) gives
`y<=n/4+5/4<n` for `n>=2`. For the second it gives
`y<=n/2+5/4<n` for `n>=3`. Positivity comes from the actual integer
suffix, not from discarding a negative rational head.

Thus a same-time two-insertion word with an integral nonnegative carry
surplus is already a supplier of a smaller integer joining seed. The
extra congruence `t=n mod 9` is unnecessary for **this different word**.
The unsolved part is finding the integral nonnegative surplus on every
actual source in the residual. No count, time, or modulus of the original
word is silently reused for the shortened one.

The operation extends the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_exchange/replacement_calculus|endpoint
calculus and its head-shortening construction]]. It is the same inverse-word
method, not a separately verified or independent method family.

## A signed coupled family with the full original guard

Use the chronological words

```text
w = 110110110110110110110110101010110110101
v = 110100111111111111111111101011000100100
```

Both have length 39; their odd counts are 25 and 27. Exactly

\[
 \begin{split}
 C_w&=4340294014255,\\
 C_v&=24675220640887=C_w+24\,3^{25}.
 \end{split}                                               \tag{4}
\]

Take the two source zero gaps before retained indices `p=4,q=6`.
Their original zero times are 5 and 8. The inserted candidate times are
`c_1=7,c_2=10`, each immediately after the preceding retained candidate
odd. The shifts of the 25 retained odd times are

```text
0,0,0,2,2,2,2,2,1,1,0,0,-1,-1,-2,-2,-3,-4,-5,-6,-5,-5,-5,-3,-2.
```

They preserve the order and both insertion slots. In the recurrence of
`coupled_carry.md`, `R_0=24`, `R_6=-512`, and `R_25=0`. Retained
contributions at indices 12 through 24 are negative. This is a coupled
change outside both termwise-positive contributions and the `D=2` shift
menu; the terminal phase is not copied unchanged.

For every integer `a>=0`, a full-guard joining family is

\[
 \begin{split}
 n&=4363787436027+9\,2^{39}a,\\
 m&=484865270667+2^{39}a,\\
 x&=6725508480632+3^{27}a.
 \end{split}                                               \tag{5}
\]

The equations are `3^25 n+C_w=2^39 x`,
`3^27 m+C_v=2^39 x`, and `9m=n-24`. They prove both words actual,
positive, and strictly descending in the original-seed comparison.
The base source is divisible by three. No smaller positive integer is
a direct ancestor of a multiple of three: its odd inverse is nonintegral,
and each even inverse is another multiple of three.

The source has no `00`. The minimum of its 39 nonempty prefix multipliers
is

\[
 \min_{1\leq k\leq39}\frac{3^{O_k}}{2^k}
     =\frac{3^{24}}{2^{38}}
     =\frac{282429536481}{274877906944}>1.                  \tag{6}
\]

This finite exact comparison and nonnegative source prefix carries imply
`T^k(n)>n` for every displayed source time and every member of (5).
These are meaningful admissibility controls. They do not say that a
member is divergent, that its later values remain above `n`, or that it
realizes the full residual.

## The same construction works without the mod-nine phase

Delete the head `110` of `v`, leaving

```text
v' = 100111111111111111111101011000100100.
```

This has length 36 and count 25. Its carry is `2554847199209`, and

\[
 C_w-8C_{v'}=-19\,3^{25},\qquad y=(n-19)/8.                 \tag{7}
\]

Every positive integer realizing `w` belongs to the single binary cylinder

\[
 \begin{split}
 n&=515496738811+2^{39}b,\\
 y&=64437092349+2^{36}b,\\
 x&=794488214531+3^{25}b,
 \qquad b\in\mathbb Z_{\geq0}.
 \end{split}                                               \tag{8}
\]

The endpoint equations verify the whole shorter word, with its full
denominator `3^25`, for **every** member of (8). No congruence modulo
nine is imposed. Every displayed source state still exceeds `n` by (6).

At `b=1` the source is `1065252552699`, a multiple of three, and the
shorter seed is `133156569085`, joining at `1641776823974`. The original
two-extra-odd candidate `v` is nonintegral here: `n=3 mod 9`, whereas
`t=24=6 mod 9`. This is an exact control distinguishing the two tests.
The shortened word succeeds because its complete denominator is smaller,
not because the failed original denominator was omitted.

The family was constructed from the existing 30-step count-two carry
identity by short different prefix lifts; all words, constants, guards,
and gains in (4)--(8) are recomputed by the local evidence. Its proof uses
the displayed endpoint identities, not the search that selected it.

**Post-mortem of the full-phase approach.** An integral nonnegative `t`
was first treated as unfinished until `n=t mod 9` also held. That condition
really is necessary for `v`, but requiring it for every possible integer
join discards (2). The head deletion removes this particular source-phase
debt. It does not remove `3^O | C_v-2^h C_w`, and the signed joining
family does not force its own binary prefix on an H2 orbit. The next
supplier must construct such a surplus from the actual source, rather than
select a new source from (8).

## What a fresh positive lift can and cannot decide

There is a useful exact control for phase claims. Fix any finite binary
word `w` with `O>=1`, any `s>=1`, and any residue `z mod 3^s`.
There are infinitely many positive **convergent** realizers of `w` whose
starting integers are `z mod 3^s`.

For proof, `C_w` is a unit modulo three. The number
`C_w+3^O z` is therefore a unit modulo `3^(O+s)`. Two generates the unit
group of every power of three: cubing gives
`v_3(4^(3^j)-1)=j+1`, hence order `2*3^(k-1)` modulo `3^k`, equal
to the number of units. Choose arbitrarily large `B>=0` with

\[
 2^{N+B}=C_w+3^O z\pmod {3^{O+s}}.
\]

Then `n=(2^(N+B)-C_w)/3^O` is a positive integer of the desired ternary
phase and has actual word `w` ending at `2^B`. It subsequently reaches
one. Thus it has H2 with `V=1`, while failing Div, NT, and `(F)`.

This construction can retain any specified finite list of true pd flags
inside a prefix whose depth cones already hold up to its end: append a
long bank of zeros, then the `10` cycle. Choose `B` so that its first
depth-one point is at least two steps after every specified depth-zero
site. All intervening new depths are zero; all later depths are at most
one. The complete future inequalities then hold, not merely their one-hop
consequences. Depths of a terminal odd run are evaluated with the appended
zero included.

Consequently a fixed finite word rule selecting a single count-increased
candidate cannot infer its extra ternary seed phase from H2 alone. A
residue-dependent rule, a menu covering several phases, and a theorem
using Div+NT+`(F)` on **one fixed seed** are outside this observation.
Varying these convergent lifts is not a supplier for that fixed seed.
The integer-tail construction avoids the extra phase in its stated scope;
it does not turn these finite completions into an infinite realization.
