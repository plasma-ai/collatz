---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/padding_budget
desc: |
  On late NT prefixes, trailing even padding cannot lift an already
  satisfied first ternary guard while keeping a smaller original seed.
  A leading odd prelude cannot pay the period either. The theorem
  allows arbitrary internal candidate words and isolates the remaining
  residue/height conflict without a literal-copy assumption.
tags: []
sources: []
created: 2026-10-21T12:07:34Z
updated: 2026-10-21T12:07:34Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/padding_budget

This author-recorded theorem tests one way to finish the
[coupled inverse construction](coupled_carry.md): first satisfy its
`3^O` carry congruence, then adjust even time to get the full `3^(O+2)`
denominator. Its obstruction uses the **actual source equation and original
seed budget**, not a word census or a restriction to copied blocks.

## Trailing padding alone

Let a positive source `n` have actual prefix `w` of length `N`, count
`O>=2`, endpoint `x`, with `N<=2O`. Let `v` be **any** binary word of
length `M=N+h`, `h>=0`, count `P=O+2`. Assume

\[
 3^O\mid 2^M x-C_v.                                        \tag{1}
\]

For every integer `ell>=1`, the word `v0^ell` fails to give an integer
joining seed in `(0,n)` at endpoint `x`.

**Proof.** After the source's first odd step its values are units modulo
three, and halvings preserve that property. Thus `x` is a unit modulo
three. If the padded candidate is integral, subtracting (1) from its
endpoint congruence gives `2^ell=1 mod 3^O`. The exact order of two is

\[
 L_O=2\,3^{O-1},\qquad L_O\mid\ell.                        \tag{2}
\]

For any length-`M`, count-`P` word, the maximal carry occurs with all
ones in the last `P` positions. Hence

\[
 C_v\leq 2^{M-P}(3^P-2^P)<3^P2^{M-P}.                     \tag{3}
\]

If `m_ell=(2^(M+ell)x-C_v)/3^P<n`, the source equation
`2^M x=2^h(3^O n+C_w)>=2^h3^O n` and (3) give

\[
 2^\ell
 < 9\,2^{-h}+\frac9{4n}\,2^{N-O}
 \leq 9+\frac94\,2^O
 <2^{O+4}.                                                  \tag{4}
\]

Thus `ell<O+4`. But `L_O>=O+4` for every `O>=2`: equality holds
at `O=2`, and the left side triples when `O` increases by one. This
contradicts (2).

In particular, when the baseline first guard passes but the remaining
mod-nine phase fails, the least positive preserving shift is already too
large. The existence of a full residue-class solution at unbounded time
does not supply an admissible lift inside the original-seed interval.

## A leading odd prelude cannot fund the lift

Under the same assumptions, also suppose `n<=2^O`. For any `e>=0` and
`ell>=1`, the word

\[
 1^e v0^\ell
\]

cannot be the actual prefix of a positive integer `m<n` ending at `x`.

If it were, put `z=T^e(m)`, so `z` is an integer realizing `v0^ell`.
The actual leading odd run gives

\[
 2^e\mid m+1,\qquad 2^e\leq m+1\leq n,
 \qquad z+1=(3/2)^e(m+1)\leq n^2.
\]

Thus `0<z<n^2`. Integrality of `z` still forces (2); adding odd
denominators at the front does not cancel a missing denominator at the
intermediate integer cut. Repeating (4) with the upper bound `n^2` on
`z` gives

\[
 2^\ell
 <9n\,2^{-h}+\frac9{4n}\,2^{N-O}
 \leq 9n+\frac94\,2^O
 \leq\frac{45}{4}\,2^O
 <2^{O+4},                                                   \tag{5}
\]

again a contradiction. This uses one finite reserve from the original
`n`; it does not replace that reserve by a later source value.

If `ell=0` and the original full `3^P` guard fails, no leading odd
prelude repairs it either: its actual intermediate value `z` would be
an integer solution of precisely that failed equation. A prelude can
sometimes further reduce an already integral candidate, which is a
different operation.

## Application to the commissioned source and scope of failure

For a fixed NT source, the width-zero condition gives
`3^{O_N}>2^N` at every sufficiently late prefix. Since `3<4`, this
implies `N<2O_N`. Also `O_N` tends to infinity, so eventually
`O_N>=2` and `n<=2^{O_N}`. Both theorems therefore apply at all
sufficiently late endpoints of that **same** source. No use of H2 or
FLOOR is needed for this restriction, and no conclusion about existence
of the NT source follows.

The quantified change class is exact: an arbitrary internally edited
baseline word of count `O+2` and length at least `N`, already satisfying
(1), followed by extra zeros, optionally preceded by an odd run. The
conclusion does not cover a new internal carry `C_v`, shortening the
baseline, choosing a different endpoint with a newly constructed word,
or distributed additional odd letters. In particular it does not rule
out the [integer-tail extraction](integer_tail.md), which changes the
word and reduces its complete denominator.

**Post-mortem.** The proposed repair correctly uses the fact that powers
of two traverse the ternary unit group, but it asks for the wrong size
of representative. Once the first guard is fixed, its first positive
period is exponential in `O`; the allowed padding is less than `O+4`
in the displayed regimes. An odd prelude has only the original seed's
bounded binary reserve. Enlarging the residue scan or choosing a fresh
CRT source cannot repair this conflict. A successor must change the
internal signed carry or avoid the extra phase by extracting an integer
tail. Neither operation is proved to be supplied by full H2 here.
