---
name: theory/g2_divergence/L4893_signed_lag_mass_decomposition/controls
title: "Burst signs, preparation normalization and original prices"
desc: "Exact controls refute local sign and terminal-carry shortcuts while leaving an ordinary-source signed-mass supplier open."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:30:00Z
---

# Burst signs, preparation normalization and original prices

***

All results here are author-recorded. Literal words, exact integers and
complete finite searches are retained in [evidence](evidence/_index.md).
Finite convergent ordinary histories test the finite boundary identity;
they are not counterexamples to a statement assuming an infinite H1/H2
ordinary pair.

## Sign tests retaining the original prefix

Both fixed large ordinary controls from L4890 contain these zero-lag
excursions on the same original:

| Clocks | Carries | Reciprocal multiplier | Signed mass |
| --- | --- | --- | --- |
| 24 to27 | -9 to-3 | 8/3 | -4 |
| 27 to36 | -3 to-4 | 512/81 | 7220/81 |

Thus negative carry need not make each excursion mass negative. The
complete 895-bit control has 37 negative and 41 positive nontrivial
excursions; the 963-bit control has 31 and35. The ordinary n=17023
control has four and six. These counts are finite diagnostics.

The L4887 feedback path has, after a60-letter entry,
a in[-5,-3], c<0, |c_t|=Theta(sqrt(t)), log G_t=Theta(sqrt(t)) and
Delta=0. Its lag mass therefore tends to minus infinity at late clocks,
although L(0)=4. At the entry endpoint,

    D_60=-276964/81,  G_60=3^43/2^60.

The prefix mass is 4-D_60/G_60>4. The infinite remainder measured at
the original clock is D_60/G_60<0. Their sum is exactly four. Discarding
the prefix would give a false contradiction. This control has two formal
H2 words, without an H1 companion or one infinite ordinary source.
The finite replay checks4096 controller blocks. The fast formal control
e=01 followed by (110)^infinity merges at(a,c)=(0,0) after two steps
and has zero lag mass thereafter.

An interrupted Y-odd burst need not reach negative lag: at clock7 in
the ordinary n=27 pair an X-even step changes lag5 to4. Even a burst
ending at negative lag can have positive total mass. In the963-bit
control the30-letter burst at clock929 starts at lag3, has X-even
offsets5,10,12,24,27, ends at lag-2, and has

    B_30=388736357799292/7625597484987 > 50.

All24 scheduled bursts of the895-bit control and all25 of the963-bit
control have positive mass. The independent geometric formula agrees
on all49. Longer bursts alone do not force negative signed mass.
An estimate using the full infinite H1 future remains unknown.

## Finite preparations without forced carry growth

Retain the L4890 constraints |a|<=3, c<0, a leading X-even step,
local X-run scores at most12, preparation length p<=floor(5d/4),
lag3 at entry to d Y-odd steps, and an available next X-even step.
The last condition excludes terminal(a=-3,c odd). Remove the forced
carry-growth clause. Starting with the retained d=6 block ending
at(a,c)=(0,-9), select a least ending C=-c/q among all permitted
preparations at each chosen start.

The exact searches complete every allowed depth for d=7,...,28.
They deduplicate by(clock,a,c,current X-run length,its start), retaining
all future carry and quietness obligations. Every earlier run score
has already passed. Reported minima concern these fixed starts,
not all choices of previous blocks. Some terminal magnitudes are:

| Burst lengths | Terminal C |
| --- | --- |
| 7,8,9,10,11,12,13,14 | 4,6,9,4,6,4,4,6 |
| 20,21,22 | 1750,1750,2334 |
| 25,26 | 24910,24910 |
| 27 | 2364624 |
| 28 | 1514790558 |

The last start is(-3,-63844848). Its complete search uses306253
retained states through p=35 and selects p=34, ending at
(-3,-40899345066). The evidence fails explicitly if a search ceiling
prevents completion; a resource stop is not an exclusion.

The selected bare word has787 letters. Adding57 common initial odd
steps pays all homogeneous input prefixes. One suitable lift gives the
fixed847-bit positive ordinary n retained in assets/repair_checks.json,
with h=(n-1)/2. Direct replay verifies all844 pair letters, the whole
input floor X>=n, both complete ordinary futures, and full input depth
at most12 at all23 block cuts. The pair table has5183 entries and ends
at(a,c)=(0,0). Both futures converge.

Every one of the22 incremental least half-source extensions has a
strictly positive lift h_new-h_old=k*2^L, k>0. Thus none of those
extensions stabilizes the original. This finite fact proves no infinite
nonstabilization theorem. An infinite extension of the same local quiet
and timing conditions would give formal H2/H1 by L4890's block proof;
infinite extension, zero-defect selection and positive ordinary
realization remain separate unknowns.

## The full multiplier changes the preferred preparation

At a fixed entry with C=-E>0, a candidate window of length L and X
odd count S has lambda=3^S/2^L. The ending magnitude measured against
the original multiplier is

    |E_end|/G_end=J/G_entry,  J=C_end/lambda.

Its ratio to the entering magnitude is J/C_entry. Minimizing C_end
alone need not minimize J. At identical search states
(clock,a,c,current X-run length,its start), retaining the largest S
is valid dominance for J: any common accepted suffix has the same
ending C and adds the same odd count, while the larger prefix S makes
lambda larger. This dominance is not valid for a joint original-price
objective, since different words can have different original residues.

Two complete fixed-start tests give:

| d | Entry(a,c) | Search states | Selected p | Selected C_end | Selected lambda |
| --- | --- | --- | --- | --- | --- |
| 28 | (-3,-63844848) | 306253 | 34 | 1514790558 | 2954312706550833698643/4611686018427387904 |
| 20 | (-3,-2430) | 32063 | 25 | 3501 | 1853020188851841/35184372088832 |

At d=28 this is the same word as the terminal-carry selector, with
S=45. Its least-original extension still has positive lift
224970167860397299. At d=20 the entry magnitude is90. The terminal-carry
selector used p=17 and C_end=1750, giving

    J_old=240518168576000/2541865828329 > 90.

The normalized selector uses S=32, ends at(-2,-31509), and gives

    J_new=13686720742555648/205891132094649,
    66<J_new<67<90,
    J_old/J_new=70875/49792>1.

Thus a larger terminal carry gives an inward change in the original
normalized magnitude where the smaller terminal carry does not. All
the stated quietness, lag and next-zero conditions remain satisfied.
This finite decrease does not prove Delta=0.

The preceding bare prefix has338 letters. The new word requires

    h_new-h_prefix=6262606308098*2^338,

and its least half-source has381 binary digits. The fixed847-bit
ordinary control disagrees with this alternative word at offset4 from
the window entry, after four matching parity bits. Therefore the
improved finite selector is not an operation on that fixed continuation.
No common future, descent or preserved badness between these different
originals is claimed.

The remaining repair is to retain the original representative in the
selection state, or prove a source-conditioned estimate on the actual
continuation. Even an infinite formal sequence of decreases needs a
quantitative product tending to zero, the complete H1/H2 future, and
one ordinary source. The nonzero-defect and unbounded-lag branches
remain outside this finite test.

## Finite binary truncation and its terminal obstruction

For y_m=floor(n/2^m) and r_m=n mod2^m, affine composition on the
shared m-letter parity prefix gives

    T^m n=3^s_n(m)y_m+T^m r_m.                        (1)

The evidence checks39 prefixes of7,11,27,31,103,23547, including final
zero quotients. This identity always retains the whole original prefix.

For n=3 mod4, write h=(n-1)/2 and h'=(h-1)/2. Compare T^(t+2)n
with T^t h' using a_2=s_n(t+2)-s_h'(t),
E_2=(T^(t+2)n+1)-3^a_2(T^t h'+1), and
G_2=3^(s_n(t+2)-2)/2^t. The one-step comparisons have finite identities

    a_2(t)=a_n(t+1)+a_h(t),
    E_2(t)=E_n(t+1)+3^a_n(t+1)E_h(t).

Where all three ordinary members diverge, their finite completions give

    Lambda(n)-4Lambda(h')
      =[Lambda(n)-2Lambda(h)]+2[Lambda(h)-2Lambda(h')],
    Delta_2=(3/2)Delta_n+3Delta_h.

These formulas do not select zero defect. They cannot pass unchanged
through a bounded member: already n=3,h=1 have individually infinite
Lambda limits, so their difference is not a finite completed defect.

A finite binary truncation chain from a divergent ordinary n to1 has
a first divergent-to-bounded link. Ordinary determinism makes the
bounded member eventually periodic. Every positive3x+1 cycle has
multiplier3^S/2^L<1 because its additive numerator is positive.
The divergent member's multiplier tends to infinity, so the lag at
this terminal comparison tends to positive infinity. The bounded
companion's all-step potential is nonsummable. The finite identity
remains valid but the two-divergent-track infinite identity is not a
consumer at this link.

Two missing inputs remain: transfer of H2 to a smaller divergent
truncation, and a forcing or paid-source argument at the terminal
divergent/periodic pair. Finiteness of the chain supplies neither.
