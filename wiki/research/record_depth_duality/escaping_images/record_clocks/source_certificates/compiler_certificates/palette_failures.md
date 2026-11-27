---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/palette_failures
desc: "Exact source-preserving counterexamples to two finite ratio palettes, with grouped-output and broader-carry scopes stated."
tags: []
sources: []
created: 2026-10-28T20:20:39Z
updated: 2026-10-28T20:20:39Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/palette_failures

***

Put $p=243,q=128,R=115$. Inputs obey $qg'=pg+106+\epsilon$
with native guards and $x=36g+31$.

## Same-grammar rational palette

For a reduced completion ratio $0<u/v<1$ and delay $j$ with
$(u/v)(p/q)^j<1$, a same-grammar output has the exact bounded carry
and source congruence of
[[theory/models_computation/L9571_formal_rational_descent_domains/_index|the formal-domain theorem]].
The finite palette contains every reduced ratio with $v\le200$,
all $1/d$ with $2\le d\le4096$, the three inverse powers $(q/p)^m$,
$1/(q^m-1),1/q^m,1/(q^m+1)$ for $1\le m\le3$, and the additional
ratios

    115/128, 13/243, 115/243, 141/243, 13/256, 243/256,
    11561/16384, 14720/59049, 804341908383071/2^56.

There are 16143 ratios and 73011 admissible ratio/delay pairs. Every
pair fails on the native cylinder with code

    10011010110001000000000000

and the odd residues of the single positive source

    g = 4692828571431883609572863627400144137032993070818570839,
    x = 168941828571547809944623090586405188933187750549468550235.

Here $g\equiv147\pmod{243}$ has no formal predecessor.
For $2^a\Vert v$, a tested transition at index $i$ is used only if
$i+1+\lceil a/7\rceil$ is within the fixed input word. Its remaining
residue information is fixed by the original odd source class. Thus
the failure is a cylinder certificate, not an illicit continuation
chosen from a different CRT representative. The exact evidence checks
this witness directly, without searching for it.

This finite failure and the formal theorem do not prohibit an arithmetic
argument that places the actual possible integer sources inside a
meagre domain union.

## Grouped affine outputs

For n input blocks, let C_epsilon be their exact offset in the g recurrence.
A proposed affine image y=u g+c must have offset

    u C_epsilon - (p^n-q^n)c

among the native 7n-step/5n-odd words, simultaneously for all 2^n inputs.
The constant c has a finite interval forced by even the all-zero input.
For every integer 1<=u<=35, the complete tests at n=1,2,3 use respectively
21, 1001 and 54264 output words. At every scale the only maps are

    (u,c)=(17,12), (26,21), (32,27).

All inputs were concatenated and replayed at one original source for each
map. Thus this first grouping repair produces no new smaller affine image.
It does not exclude a grouped compiler at an untested scale, a polynomial
with a grouped output, or a rational/state-dependent compiler.

## Rational carries into the wider native grammar

For a reduced positive ratio u/v, put e_j=v w_j-u g_j. A bounded output
with completion (u/v)C must obey

    q e' = p e + v B - u(106+epsilon), B in B,
    (106u-844v)/115 <= e <= (107u-211v)/115,             (9.1)
    e = -u g (mod v).

The bounds use the input shadow [106/115,107/115] and the output shadow
[211/115,844/115]. For odd v, the integer-source congruence propagates;
distinct native offsets have distinct residues modulo q, so each current
carry and input digit has at most one next state. For even v with
v_2(v)<=7, the first input digit fixes g modulo the 2-part of v. Keeping
this guard at both ends, and reading the next input digit, again gives a
deterministic native output edge. The tests retain the odd part of the
original source at every index too.

An exact first test of 7679 odd-denominator graphs, 957461 states, includes
all reduced u/v<=36 with odd v<=31 and the ternary-denominator probes
k*128/v for k in {17,26,32,36}, v in {81,243,729}, reduced to lowest
terms. Some smaller ratios have full-future
domains on proper residue classes. For example 272/27 and 416/27 do.
The observed ratios are consistent with native inverse-prefix images of
the integer comparison maps; no classification of all such components or
every rational ratio is claimed.

The original source matters: a joint exact cover test includes every
reduced 0<u/v<17 with v<=32, including even denominators, and the probe
ratios just described when below 17. This is 5514 ratios. It fails on the
single prescribed native cylinder

    epsilon prefix = 01000,
    g = 0 (mod 121840497753975).

Its explicit positive native representative is

    g_0 = 1170106296699949726367250,
    x_0 = 42123826681198190149221031.

All 30739 initial integral carry candidates die during the first four
output blocks; the fifth input digit supplies the needed even-denominator
guard. The same original g is used for all candidates. The 35 input parity
steps were replayed directly. No infinite continuation or divergent integer
is asserted for this finite witness.

The proposed finite cover is false, with the displayed witness. The
unrestricted rational operation is open. Neither this finite failure nor
Theorem R proves disjointness for every actual integer, and increasing a
denominator census is not an original-source floor construction.

For reference, any actual positive output of (9.1) satisfies
C_out>=1+211/115=326/115. Since C<=g+107/115, a putative output with

    u(115g+107) < 326v                              (9.2)

would be impossible. Producing such an output from every hypothetical
infinite original source would prove GE_bin. The output-existence step,
with the same original g and (9.2) paid, remains open.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|retained evidence]] composes every relevant
native word, reconstructs the carry graphs, and directly replays the
displayed source and every initial output candidate. No infinite
continuation is claimed. These comparisons do not exclude the control
cycles or assert convergence for a different multiplier.
