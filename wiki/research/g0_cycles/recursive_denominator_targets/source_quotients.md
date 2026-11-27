---
name: research/g0_cycles/recursive_denominator_targets/source_quotients
desc: "Complete-source run quotients, necessary ordinary bounds and the open size-conditioned selector."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:08:14Z
---

# research/g0_cycles/recursive_denominator_targets/source_quotients

***

[[theory/g0_cycles/L9045_complete_source_run_quotients/_index|The quotient theorem]] supplies the identities and their proof.


The precise pulse proposal is [[theory/g0_cycles/L9049_size_conditioned_pulse_supplier/_index|L9049]]:
a primitive positive binary source satisfying t_i,h_i>=1 at every valley
has a decreasing nonbinary zero/one-pulse target with exact gcd G at some
rotation. This rational strengthening is open and may be false.
Alternatively, use the quotient theorem's coupled integer equations directly
for an ordinary source, allowing complete-block targets. Those equations
do not presently supply an admitted target.
The exact missing implication is from these coupled source quotients to a
nonidentity strict terminal state of the full-divisor numerator recurrence.

The pulse counterexample 112111121212222222222 has G=200063, delta=33587 and, at the
boundary following its ten twos, C=400126 and T=1. Thus t=1/33587. It is
outside even the weak repaired domain. The double-one residual with two-run
lengths (1,2,3,3,4,3,4) also fails it: its minimum t is
104608404338017/267443361963083.

The 17-letter test source 11122222121212122 also fails the weak
quotient bound despite normalized minimum 6302521/71515>88. At its valley
after five twos, G=71, delta=71515, C=1820582 and T=12821, so
t=12821/71515<1. Its normalized H there is 1593509/71515. This demonstrates
why a large normalized minimum alone does not replace the source-tail
scale in the quotient theorem. Double and triple presentations retain the same quotient.

Among the 52 distinct source words in evidence/assets/selector_sources.json,
only 12111212221222122 passes the weak screen; none passes the strong one.
That survivor has G=355, delta=14303, minimum t=24625/14303 and minimum
h=81913/14303. A literal pulse target is

    (1,2,1,1,1,2,1,2,1,3,1,1,3,2,1,1,3),

with exact gcd 355 and smaller primitive rank. It is a complete-source
positive first test, not a residue-by-residue construction.

A finite test in the cell K=17,A=27 examines all 1144 primitive
binary necklaces. Exactly 293 with a cyclic 11 satisfy the weak bounds;
all have an exact-G strict pulse target at their minimum rotation. Sixty-one
have G>1. Of the first admitted targets, 231 preserve G exactly and 62
increase it; continuing the same profile search finds an exact-G target for
all 62 as well. Thirteen sources satisfy the stronger bounds, eleven with
G=1 and two with G=5; all thirteen pass. Every selected exact-G target is
checked at double and triple presentations using the original complete
source divisor and primitive rank.

All 206 chosen L2445 representatives, including their 38 repeated
presentations, are checked at the full transported divisor. None of those
chosen representatives passes the weak screen. This does not exclude other
words in their denominator classes. In particular the K=17 tests include
size-admissible words in classes already represented elsewhere.

In the cell K=29,A=46, exact split numerator transport enumerates all
binary presentations whose numerator is divisible by39409 or44110909.
The former has1276 presentations, giving44 primitive necklaces with
exact G=39409; the latter has none. Seventeen of the44 satisfy the
weak bounds, and one satisfies the strong bounds. All seventeen have
strict exact-G zero-pulse targets at their minimum rotations. The
evidence reconstructs the entire source set and independently checks
the retained target certificates; these are finite rational tests.

One specified source is11111222121222122122122211222, with
N=294134303872339, D=1738366812781, G=39409 and delta=44110909.
It satisfies weak but not strong size. Its target
11111222121221212212131212213 has N=225992130090323 and rank(17,15)
against source rank(17,17). The exact words in
evidence/assets/size_cell_29.json are replayed with the original
closing divisor, all rotations, and double and triple presentations.


## A large witness that the size screen keeps

The 1277-letter word in evidence/assets/bounded_word.json has 265 double-one
runs and A=2024. It passes even the strong size condition: its minimum
t lies between 2369 and 2370 and its minimum h between 15994 and 15995.
The double-one full identity supplies a target, reducing the block
count from747 to482. There is also a literal zero-pulse target:
in the stored presentation replace the third and fourth exponents22
by13, keeping all other letters. Both complete gcds equal one,
the target numerator decreases, and the primitive rank falls from
(747,747) to(747,746). The source, target and repeated presentations
are replayed exactly. Thus this large source passes the pulse test,
while still refuting the proposed deletion-size bound. Its strong
size does not supply a uniform pulse theorem.

## Current implication and missing link

For a complete ordinary source delta=1, positive odd coordinates satisfy

    2^r_i H_i-3^n_(i-1) T_i=1,
    3^r_i H_i-4^n_i T_(i+1)=1,
    T_i=5 mod6,
    H_i=1 mod6 (r_i even), or 5 mod6 (r_i odd).

The open link is to turn these coupled integer equations into a strict
terminal state of a numerator recurrence modulo the entire D. Separate
prime congruences, changed-forcing cycles, and abundance of residue states
do not prove that implication. Integrality of t at even one valley is
equivalent to D dividing N; the coordinates do not weaken that demand.
The pulse target language is optional: complete-block targets may replace
it if size alone is insufficient. The arbitrary nonbinary ordinary
supplier remains an independent gap in the least-rank argument.
