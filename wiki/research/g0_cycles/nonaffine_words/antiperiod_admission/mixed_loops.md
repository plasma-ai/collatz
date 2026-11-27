---
name: research/g0_cycles/nonaffine_words/antiperiod_admission/mixed_loops
desc: "Ordered loop concatenations escape the single-loop numerator bound while both proposed half-period seeds still merge."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:34:55Z
---

# research/g0_cycles/nonaffine_words/antiperiod_admission/mixed_loops

***

Use the arbitrary ordered list in
[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|the antiperiod construction]].
For a list beginning with u_1=0 set

    H=2^R-3^t,
    F_list=[27(C(U)+2^(R+1))-13H]/512.

This is an integer, q(S)=H/gcd(H,F_list), and at an admitting forcing
d the quotient J/d equals F_list/H. If the source is ordinary then
H|F_list. The entire ordered carry remains in F_list. The estimate used
in
[[theory/g0_cycles/L11669_conditional_single_loop_exclusion/_index|the single-loop exclusion]]
does not extend to these lists. A different
[[theory/g0_cycles/L11674_balanced_twisted_family_exclusion/_index|balanced Euclidean numerator]]
conditionally excludes coprime Christoffel lists of types (0,0,4) and
(0,0,8). That construction does not cover arbitrary orders or the
four-type control below.

## Exact controls

Take m loops, p of type (0,0,4) and the rest (0,0,8). Then
t=16m-4p+6 and R=25m-4p+11. For m=232,p=35 the half counts are
(3578,5671), the original period is 7156, and the conductor has 5663
bits. The following values are exact floors of rational quantities.

| Order | floor(min X_i/d) | floor(J/d) | floor(F_list/3^t) |
| --- | --- | --- | --- |
| Short loops first | 1800 | 6269081683273177765112756 | 18157060483095456705038 |
| Short loops last | 1732 | 8211 | 23 |
| Explicit shuffled order | 5502 | 25205226 | 73001 |

The shuffle is an explicit integer permutation in the replay, not a
probabilistic premise. Every order has full E cancellation, full
conductor checked, only cuts 0,t, and a primitive source. Its half
average follows 121 into source phase 3. Its quotient J has exactly
one transient step into source phase t+4. Both half decoders fail.
All these conductors exceed 1.

Those rows alone do not cross the retained ordinary minimum floor.
A further fully specified list does. For 0<=i<1013 let

    w_i=7+floor(396(i+1)/1013)-floor(396i/1013),
    v_i=0, u_506=4, and u_i=0 otherwise.

It has 396 values w_i=8 and 617 values w_i=7. The half counts are
(15601,24727), the primitive source period is 31202 and the conductor
has 24712 bits. Exact floors are

    floor(min X_i/d) =29408162,
    floor(max X_i/d) =11053964145,
    floor(J/d)       =218596459,
    floor(F_list/3^t)=3977.

The source crosses both retained numerical floors, while q>1, both
coalescence identities hold, and the half decoders fail. The small
numerator condition fails too: F_list>H and F_list>3^t. This does not
rule out a different ordinary exclusion of the class.

## Whole-word repair and the exact open input

A separate repair tests the original full counts at every source phase
and all eight signed-language states, decoding
(2^a C(rot_i S)-cD(S))/2^b. For single-loop triples (0,0,4), (1,0,5),
(2,1,6), (10,0,17), there are 21,24,29,57 accepted words respectively.
Every one is a rotation of the source, so none lowers original rank.
This is a finite eight-state assertion, not a claim about all signed
paths or changed counts.

The open arithmetic question for arbitrary lists is exactly H|F_list.
Full E cancellation and the two seed trajectories are already determined
before imposing it. The ordinary H condition cannot turn an explicitly
preperiodic seed into a periodic half target. Another closing construction
or a uniform exclusion using the whole ordered carry is needed.

These words do not supply a recognizer for arbitrary ordinary sources.
The
[[research/g0_cycles/nonaffine_words/antiperiod_admission/_index|complete least-source sketch]]
therefore retains both its actual-half supplier and its separate no-half
case. The
[[research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/_index|exact replay]]
checks all stated finite inputs. The infinite bounded-run and unbounded
minimum construction is proved in L11668; no unit member is inferred.
