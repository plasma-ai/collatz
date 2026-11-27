---
name: research/g0_cycles/source_context_carries/profile_selection/coupled_tables/construction
desc: "An integer mean and signed difference explicitly construct descent on a modular source grammar."
tags: []
sources: []
created: 2026-10-30T14:20:00Z
updated: 2026-10-30T14:20:00Z
---

# research/g0_cycles/source_context_carries/profile_selection/coupled_tables/construction

This research derivation supports the [least-minimum consumer](../_index.md). It is author-recorded and has no independent verification standing.

Let c>0 be odd and let X be a positive odd integer cycle of 3x+c. Its source
word is a nonempty cyclic concatenation of blocks

    1^a 2 1 1 (3 2)^b 3 5,  a,b>=0.

At a chosen block entry require X+c=0 mod65. Label that entry r=64 and
propagate the following graph. All its labels mean X_i=c r_i mod65; no
division by c is needed in the theorem. The graph returns to64 at every
block boundary.

| r | e | next r | sign multiplier eps | low height l | high height h |
|---|---:|---|---:|---:|---:|
|64|1|64|1|1|3|
|64|2|32|1|1|3|
|32|1|16|1|0|6|
|16|1|57|1|0|7|
|57|3|54|1|3|7|
|54|2|57|1|1|8|
|54|5|64|-1|1|5|

Use the two state tables

| r | b_r | t_r |
|---|---:|---:|
|64|358|6|
|32|179|3|
|16|1877|-27|
|57|6504|-104|
|54|3418|-54|

Every edge (r,e)->(r',eps,l,h), with p=2^e, satisfies exactly

    3r+1 = p r' mod65,
    878r+b_r = 0 mod65,
    b_r = t_r mod2,
    878+p b_r'-3b_r = 65(2^l+2^h-2),
    p eps t_r'-3t_r = 2^l-2^h.

These are seven finite arithmetic identities. All20 possible adjacent-edge
and orientation cases satisfy literal height legality. For example the final
5-edge interchanges orientations and gives exponents1 and7 at its boundary;
it is not an illegal splice of unmodified source values.

Start a sign sigma in {+1,-1} and propagate sigma'=eps sigma. Choose H=h
when sigma=+1 and H=l when sigma=-1. If the number of source blocks is even,
one source lap closes the sign; if odd, two laps close it. Put

    s_i=(878X_i+c b_(r_i))/65,
    v_i=sigma_i t_(r_i),
    u_i=(s_i-c v_i)/2.

The source congruence makes s integral. Its parity and b=t mod2 make u
integral. Subtracting the two displayed edge identities gives

    2^e_i u_(i+1)-3u_i = c(2^H_i-1).

Thus full cyclic admission is paid by an explicit integer potential, including
the new plus factor when two laps are used. It is not inferred from separate
residue densities. Positive inversion makes u>=0. Height legality and the
cyclic dyadic argument give positive odd integer target states

    Y_i=(X_i+u_i)/2^H_i

at unchanged forcing c and unchanged average exponent.

Assume min X>19c/5. Its minimum cannot have e>=2. At label32 the next word
is113, whose endpoint is (27X+19c)/32<X; at label16 the next word13 gives
(9X+5c)/16<X. Hence a global minimum has label64 and exponent1. Choose the
initial orientation so this occurrence has the high height3. Its target value
is exactly

    Y=(63X-2c)/65 < X.

This proves strict native minimum descent on the declared grammar and source
congruence, uniformly in the number and sizes of its blocks. For c1 a
nontrivial ordinary cycle has m>19/5: 1 is base and the odd state3 reaches1
through5. Its A<2K keeps the constructed target nonbase. Therefore a globally
least-minimum ordinary countercycle cannot lie in this source class.

This last conclusion does NOT exclude an arbitrary cycle in the class by
itself: the new smaller cycle may leave the class. Nor is arbitrary-source
coverage established. This is a proved supplier on a specified source class,
not a whole-target proof.

The source-only constructor gives

    c14303, 385057 -> 372769, two laps, counts34,54.

Its input is the source word/states, not a target orbit. Beyond that initial
fixture, all5700 one/two-block parameter tuples with a in0..14 and b in0..4
were checked. There are448 nonpositive determinants,5152 below the minimum
guard,12 failed source congruences, and88 constructed strict targets. Two
use two laps and86 one lap. The uniform proof is the finite row identities,
not extrapolation from this box.

**[GAP24-S]** For an arbitrary globally least-minimum ordinary source, select
an applicable finite coupled table (possibly with source-dependent modulus,
contexts, heights, and signs), or an alternative useful profile. The table
above shows how to pay both conductors with integer potentials, rather than
repeating the native existence census. It gives no rule supplying such a table
for every source. The whole-source formulation remains target-equivalent.
