---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/absolute_fold
desc: "Absolute folding creates a positive integer D-trace, but literalization still needs a full cyclic correction whose existence is open."
tags: []
sources: []
created: 2026-10-27T14:42:49Z
updated: 2026-10-27T14:42:49Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/absolute_fold

***

The
[[theory/g0_cycles/L7908_literal_absolute_fold_obstruction/_index|absolute-fold theorem]]
proves the conductor change and the uncorrected literal obstruction.
The repairs below retain the full cyclic equations. They leave the
[[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|unit-source supplier]]
open.

## Positive periodic folding

For every nonzero antiperiodic U put W_i=|U_i|. W is positive and
t-periodic. Define its exact forcing

    f_i=2^alpha_i W_(i+1)-3W_i.

At unit scale, write eta_i=sign(U_i) and s_i=sign(h_i), with the
sign immaterial at H_i=0. Directly from the signed recurrence,

    no crossing: f_i=-eta_i s_i(2^H_i-1),
    crossing:    f_i=(2^H_i-1)-6W_i.

Consequently

    D W_0=sum_(i<t)c_i f_i.

This is a real nonlinear change from an M-integral antiperiodic trace
to a D-integral periodic trace. If U is ordinary, W and every f are
ordinary, with positive finite rows. It is not the unchanged -3
conjugation. It also uses no ordinary S: the mirror controls already
have such integer D-traces. Changing the conductor is insufficient
without literalizing the forcing.

**Uncorrected literal fold: excluded by an exact argument.** Suppose
this W were a normalized literal unit target, with q_i=nu_2(W_i),

    2^alpha_i W_(i+1)=3W_i+2^q_i.

At a source crossing H>0, U is odd, so W=u is odd and q=0. Combine
the target equation with the crossing equation:

    2^alpha W'=3u+1,
    2^H-1=3u+2^alpha W'.

They imply

    u=(2^(H-1)-1)/3,
    2^alpha W'=2^(H-1).

Thus W' is a power of two. The odd target has value 1 at that phase.
Determinism and periodicity make the entire odd target the fixed cycle
through 1, so its t-word has total 2t. This contradicts a<2t.
Dyadic rescaling of W changes neither this conclusion nor its odd cores.
The local integer test H<=14 finds 42 literal-fold crossing cases and
checks that each has a power-of-two successor; the displayed algebra
proves the assertion without that bound.

There is also a finite ordinary unit local failure, independent of any
unknown source cycle:

    (P,Q)=(7,24) -> (11,40), alpha=1,
    W=17 ->29, 2*29-3*17=7 != low(17)=1.

The global no-fold proof is stronger than this local counterexample.
Neither excludes corrections depending on the whole source.

## Common integer translation

Take R_i=W_i+b. For target forcing d_* its exact test is

    f_i+(2^alpha_i-3)b = d_* low(W_i+b) at every phase.

Because a<2t, some alpha_i=1. Positivity and these phases give the
complete finite range

    1-min_i W_i <= b <= min_(alpha_i=1)(f_i-d_*).

Every b in this interval was tested; an empty interval is decisive.
For the actual ordinary forcing-d folds:

| source d | b range for target forcing 1 | b range for target forcing d | accepted shifts |
|---:|---|---|---:|
| 59 | [-8,58] | [-8,0] | 0 |
| 2741 | [-1724,-8224] | [-1724,-10964] | 0 |
| 125 | [-124,-7876] | [-124,-8000] | 0 |
| 251 | [-752,-754] | [-752,-1004] | 0 |
| 5063 | [-82,-5064] | [-82,-10126] | 0 |
| 2617 | [-2616,-2618] | [-2616,-5234] | 0 |

An interval with lower endpoint above its upper endpoint is empty.
The ordinary unit-scaled U folds of the 125, 251 and 2617 controls
have respective unit-shift ranges [0,-64], [-2,-4] and [0,-2].
These are empty too. The other rationalized folds are nonordinary
and are not mislabeled ordinary inputs.

The 5063 and 2617 cells do have same-forcing half targets. Therefore
constant translation is not a complete repair even where rectification
at the control's forcing is possible. No claim about all constant
translations of a hypothetical ordinary unit source follows merely
from these relaxed controls.

## Simultaneous phase-dependent corrections

Allow R_i=W_i+E_i, with E_t=E_0. For each legal periodic q solve
all equations, not just a boundary congruence:

    2^alpha_i E_(i+1)=3E_i+d_*2^q_i-f_i,
    D E_0=d_*N(q)-D W_0.

All solutions are exactly R_i=d_* times the rational target of q.
With W ordinary, an ordinary correction is equivalent to
D|d_*N(q). At d_*=1 this is the full required D|N(q).
The fold has made the correction seam periodic, but the supplier
is still precisely the original legal-word selection.

For the source's positive box the signed ranges are

    1-W_i <= E_i <= S_i-1-W_i.

The all-word check also retains targets outside this box, using
q_i<=a-t and the universal finite bound

    R_i <= d_* 2^(2(a-t)) (3^t-2^t)/D.

For every accepted ordinary target, every binary column of
R_i+2R_i+d_*2^q_i is checked through a final zero carry. The source
P,Q columns are likewise checked at every phase of the full 2t
word. Corrections are signed differences of finite positive rows.
At the source forcing the original twist is rechecked after putting
E^P=R-P, as is the nonzero charge D(Q_0-R_0). If q is a boundary
choice, the switch check includes both endpoints of every internal
interval. Original primitive ranks and no shared source odd value
are checked on every accepted target. No Phi=0 is sought.

| actual source forcing | all positive target words | ordinary literal unit targets | ordinary targets at source forcing | canonical targets at source forcing in R<S |
|---:|---:|---:|---:|---:|
| 59 | 6 | 0 | 0 | 0 |
| 2741 | 12870 | 0 | 0 | 0 |
| 5063 | 462 | 0 | 14 | 7 |
| 2617 | 3003 | 0 | 504 | 337 |

This repairs the constant-translation failure on the two inhabited
control cells. It does not produce a unit target. All six forcing-59
unit target solutions have denominator 5. For forcing 2741 the exact
denominator counts are

    29:9, 167:18, 667:90, 3841:405, 4843:576, 111389:11772.

For a concrete forcing-59 unit correction, the closest canonical
solution in the tested norm is

    alpha=(2,1,2), W=(47,9,43), f=(-105,59,59),
    v=(1,3,1), q=(1,0,2),
    R=(62/5,49/5,76/5),
    E=(-173/5,4/5,-139/5), D=5, N=62.

It solves every cyclic equation but fails integrality. At forcing
2741, W=(10835,12923,5874,8811,9105,1725,12181,27865,51391) and

    f=(19187,8223,0,-8223,-13515,19187,19187,19187,19187).

The complete rational correction list is specified by the enumeration
in the retained replay, including exact numerator, denominator, sign
and full D checks. No cached output is required to reconstruct it.

**Failure point and post-mortem.** Absolute folding solves positivity,
periodicity and integer D-closure for a variable-forcing loop. It fails
literalization. A common translation is genuinely too restrictive,
as the inhabited controls show. Varying the correction succeeds on
those controls but its existence test is algebraically the same as
the finite target problem. No bound on the number or size of
these corrections follows from the fold. Its integer D-trace alone
cannot be the missing joint input, since the mirror controls have it.
The primary gap remains a source-specific construction using S as well
as U, not another change of variables in the correction equation.


The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact evidence]]
retains the source words and recomputes every listed correction, sign,
denominator, carry boundary and finite count. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/carry_rounding|carry-edit construction]]
permits simultaneous changes beyond common translation.
