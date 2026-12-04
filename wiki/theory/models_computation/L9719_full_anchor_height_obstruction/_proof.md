---
name: theory/models_computation/L9719_full_anchor_height_obstruction/_proof
title: "A distinct recurring anchor and a full-pass height obstruction"
desc: "An explicit fifteen-phase anchor refutes five-phase rigidity; indefinite Q continuation prevents its complete use after a greatest P/Q cut."
tags: []
sources: []
created: 2026-10-29T07:50:00Z
updated: 2026-10-29T07:50:00Z
---

# A distinct recurring anchor and a full-pass height obstruction

***

Use exponent words in application order. Set P=12122,Q=1212122,
c=319/13,cQ=-3767/139 and T(x)=(16x-4)/3. A state row means
F_target H_in=H_out F_source. Only the explicit anchor below is used;
no exhaustive classification of anchors is assumed.


The formal source P fixed point is c=319/13. A finite recurring
P-state loop with coefficients in Z[1/6], and total target type
(5r,8r), sends c to a positive rational target cycle with denominator
dividing13. Scaling its labels by13 gives a positive cycle of
u ->(3u+13)/2^e with mean exponent8/5.

Such an anchor need not be a repeated five-letter word. The exact cycle

    131,203,311,473,179,275,419,635,959,1445,1087,1637,1231,1853,1393

has exponent word

    w=111311111212125,

of type(15,24). Each displayed label maps to the next under3u+13
with the corresponding exact division, including the last returning to
131. Thus the assertion that every recurring P-state anchor is a
five-phase repetition is false. Only this explicit cycle, and not an
exhaustive classification of possible anchors, is needed below.

There is nevertheless an all-parameter obstruction to using a complete
pass of this anchor after a source maximum. Assume a finite affine
state system admits indefinite Q continuation from a state H, preserves
both counts on every closed state path, and uses positive target
exponent words. Put cQ=-3767/139. Then H(cQ)<0. Indeed, the source
Q fixes cQ. If H(cQ)>=0, every ensuing target word stays nonnegative.
A repeated state along Q continuation would yield a nonnegative target
cycle of type(7r,11r), whose return has slope>1 and positive translation,
so its fixed point is negative. This contradiction concerns formal
state admissibility; it is not an exclusion of an ordinary source.

If H(x)=lambda*(x-c)+t has positive slope and t is a displayed cycle label divided by13,
then H(cQ)<0 implies

    lambda > t/(c-cQ).

For each rotation v of w, let t=fix(v), and let p_v*y+q_v be the
production at its phase1853/13. Its value at t is5572/13. Direct
evaluation from the displayed fifteen exponents gives

    min_v p_v*t/(c-cQ)=3811160241/536870912 >16/3.

This finite identity can be checked by starting p=1,q=0, recording
3p,3q+1 at each production and dividing by its2^e; fix(v) is the
corresponding displayed label divided by13. Thus for X>c the full
anchor pass contains a production strictly larger than

    (3811160241/536870912)*(X-c)+5572/13
      > (16/3)*(X-c)+1684/13 = T(X).

The last difference is positive already at c, by3888/13, and has
positive slope. Any constructor meeting these precise hypotheses
increases the whole height when that complete pass is charged after
the maximum. It cannot supply the least-maximum contradiction there.

The obstruction leaves source-restricted Q continuation, transient
states, and routes that do not complete this anchor pass at the maximum
outside its hypotheses. A negative formal fixed point has only been
used to delimit a proposed constructor. L526 and the ordinary-coverage
gap remain open.


## Evidence and scope

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/evidence/_index|The executable certificate]] checks the fixed
affine identities, every displayed production comparison and the named
fixtures. The claim is author-recorded. Universal ordinary coverage and
L526 remain open.
