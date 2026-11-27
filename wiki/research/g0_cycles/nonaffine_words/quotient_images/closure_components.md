---
name: research/g0_cycles/nonaffine_words/quotient_images/closure_components
desc: "Full ordinary closure gives a strict component on an explicit word language; arbitrary-source recognition remains open."
tags: []
sources: []
created: 2026-10-27T19:33:11Z
updated: 2026-10-27T19:33:11Z
---

# research/g0_cycles/nonaffine_words/quotient_images/closure_components

***

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of nontrivial positive shortcut cycles]].
Fix a hypothetical least ordinary source by its original primitive odd
period and maximum (K,M). Its full equation is D X_0=C_w with
D=2^A-3^K>0. One integer source gives D|C_w. Multiplying literal rows
gives 2^A=product_i(3+1/X_i)<4^K, hence A<2K.

The [[theory/g0_cycles/L2798_changed_count_quotient_images/_index|quotient transport]]
is a conditional consumer, and
[[theory/g0_cycles/L2799_quotient_window_threshold/_index|finite all-scale completeness]]
does not create a target. The missing step is to construct a positive
nontrivial ordinary target of smaller original rank from this one source.

[[theory/g0_cycles/L2801_four_state_closure_component/_index|L2801 supplies that step on cyclic concatenations of U_r=(1^r,2,3,7), r>=3]].
It emits V_r=(3,1^(r-1),3,4,3), with unchanged presented K,A and
M'<=M-2. Its denominator-six states make full unit closure force
integrality; contextual comparisons allow a phase to grow while keeping
every target phase below the source maximum. The theorem includes mixed r
and the final seam. The [[theory/g0_cycles/L2801_four_state_closure_component/_proof|proof]]
contains the explicit quotient parameters and inverse.

**[GAP: source recognition.]** No argument places every least ordinary
countercycle in this language or in the larger finite context graph below.
No claim that this gap is strictly weaker than L526 is made. The source
equation D|C_w has supplied integrality after a state walk is found; it
has not supplied that walk. Rational rejection does not refute ordinary-only
coverage, and increasing a finite parameter box alone does not prove it.

## Exact controls


`evidence/util/long_run_component.py` checks the five polynomial identities,
the stated unbounded formulas on its finite primitive samples, literal
target valuations, context maximum comparisons, full residue congruences
and every inverse. The two exact long-source rows are retained in
`evidence/assets/four_state_rows.json`; the entry point recomputes them.
The finite context graph and its additional witnesses are reconstructed by
`evidence/util/context_states.py`.

On the retained source U_12=(1^12,2,3,7), the constructed target is

    (3,1^11,3,4,3).

Both actual primitive periods are 15 and both exponent totals are 24.
The full reduced denominator remains 2428309=13*186793. The maximum
drops from 2188171493/2428309 to 1701371537/2428309. Canonical quotient
parameters are p=7,q=9,R=14. Thus this certificate proves maximum
descent, not cancellation of 186793 or a shorter period. The separate
p=186793 certificate retained in L2798 still supplies the actual full
cancellation to denominator 13; the two certificates are not conflated.

Scaling this one rational source and its forcing by 2428309 gives an
actual integer 3x+2428309 source and an integer target. The script checks
all their rows directly, avoiding enumeration of the large residue
window. This is a changed-forcing control, not a positive ordinary
3x+1 example.

The native control maps do not inherit the unit identities. At the first
edge F_3 A=B F_1, replacing the multiplier by five gives defect 1/36,
at both native source starts 13 and 17. Replacing forcing +1 by -1
while retaining the unit states gives defect 19/36 at starts 5 and 17.
The known control words also lie outside the U_r language. Negative
unit sources fail X>=3; the U_13 unit word itself has negative fixed
points and is rejected. None of these controls is excluded.

The constructed U_12 target leaves the U_r language. It also has no
accepted path in either of the two finite context graphs tested below.
The unbounded-family theorem therefore cannot be iterated on it merely
because the first move worked.


## Repairs and the remaining input

The [repair analysis](component_repairs.md) retains the seven-normalizer
obstruction, the exact product obstruction to pointwise contraction, and
the tested context-state repair. All these statements are author-recorded.
The [terminal and anchoring analysis](terminal_anchors.md) rejects an
independent route from terminality to a one-block source.

The credible continuation is to use full unit divisibility to recognize
a closed context-state walk, or exclude an ordinary source that has none.
Its tested baseline is explicit: denominator-six states and contextual
peak comparisons do construct accepted components, whereas four named
rational words fail both tested graph sizes even with a full-lap context.
Those failures keep arithmetic recognition, rather than positivity alone,
as the exact missing input. No further construction is asserted here.
