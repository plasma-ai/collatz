---
name: theory/models_computation/L9574_vanishing_compiler_source_floor/_proof
desc: "A uniform family of native affine compilers with maximal slope tending to zero excludes one fixed positive binary source."
tags: []
sources: []
created: 2026-10-28T20:18:16Z
updated: 2026-10-28T20:18:16Z
---

# theory/models_computation/L9574_vanishing_compiler_source_floor/_proof

***

Write p=3^h, q=2^b and R=p-q. For a state s choose any directed
cycle of m edges returning to it. The full binary de Bruijn graph is
strongly connected, so every state has such a cycle. Comparing slopes
on the edges shows that all U_s=q^t u_s are positive integers sharing
their prime-to-six part, and that their 2- and 3-valuations telescope.
The output cycle therefore has bm steps and hm odd inputs.

The input cycle has affine map (p^m g+C)/q^m, with

    d/R <= C/(p^m-q^m) <= (d+1)/R.

For a native shortcut word with H odd inputs, moving an odd step left
across an even one decreases the affine offset. More explicitly, the
two-letter maps 01 and 10 have the same slope 3/4 and offsets 2 and 1.
A prefix changes both in the same way, and a suffix multiplies their
positive difference by its odd multiplier. Sorting all odd inputs
before all even inputs therefore gives the least offset 3^H-2^H.
For the output cycle this is p^m-2^(hm). Since h<b,

    B/(p^m-q^m) >= (p^m-2^(hm))/(p^m-q^m) > 1.

Affine conjugacy sends the input negative fixed point to the output
negative fixed point. Consequently

    c_s = [u_s C-B]/(p^m-q^m) < (d+1)u_s/R-1.             (1)

Now take one fixed positive infinite integer input g. Its values tend
to infinity because p>q and d>=0. The compiler has finitely many
positive slopes, so its integer output is eventually positive and tends
to infinity. Its elapsed native time tends to infinity: each edge is
nonempty (in fact the total after j edges is bj plus a bounded
potential difference). The shortcut map sends every nonpositive integer
to a nonpositive integer, so the compiled initial integer is positive.
Using (1) at the actual initial state,

    1 <= u_s g+c_s < u_s(g+(d+1)/R)-1,
    g > 2/u_s-(d+1)/R >= 2/delta-(d+1)/R.                (2)

Every compiler is applied to this same original integer, without
substituting a new source or residue lift. If a sequence of compilers
has maximal slopes delta tending to zero, (2) is impossible for fixed g.
This proves the conditional source exclusion.

For the binary macro take (p,q,d)=(243,128,106), giving
g>2/delta-107/115. For the two negative-anchor grammars use
(9,8,0) and (2187,2048,0), giving g>2/delta-1/(p-q).
The first one- and two-symbol certificates have positive maximal slope;
they do not provide the hypothesis delta tending to zero.

This argument uses positivity of the actual integer output and of the
3x+1 word offsets, as well as 0<h<b and p>q. It does not assert
existence of these compilers for any control map. On a cycle the input
growth premise fails. Formal tapes and separate finite CRT realizers
cannot supply the one fixed positive infinite input used in (2).
