---
name: theory/g2_divergence/pole_excursions/L4615_half_phase_future_obstructions/_proof
title: "A fixed half-phase palette does not bound the complete output future \u2014 argument"
desc: "Whole-cost half-phase failures and the precise later-exit escape."
tags: []
sources: []
created: 2026-10-27T02:59:36Z
updated: 2026-10-27T02:59:36Z
---

# A fixed half-phase palette does not bound the complete output future — argument

***

Let $T(x)=x/2$ on even ordinary integers and $T(x)=(3x+1)/2$
on odd ones. Write $P_n(t)=3^{O_n(t)}/2^t$,
$K_n(t)=(T^t(n)+1)/P_n(t)$, $d(x)=v_2(x+1)$, and
$D_n(t)=\max_{u\ge0}(3d(T^{t+u}(n))-2u)$. A bounded full-envelope
subsequence is the H2 condition. Negative rationals with odd denominator
are used only to specify finite binary cylinders; every claimed ordinary
history has fixed positive original sources.

## Half-phase identities and finite comparisons

Use the literal words and constants

    B = 111111111111010010101001001110111000,
    U = 11110111000, q = 36,
    P0 = 3^23/2^36, mu = 2187/2048.

The simpler map

    H(x) = (x-17)/2 = -17+(x+17)/2

intertwines the affine map of U with itself. Its division requires x to
be odd at a U boundary. For N literal paired blocks, the sufficient
binary guard is 2^(11N+1) dividing x+17. The input word U^N followed by
one supplies exactly that extra bit; all displayed departure families
have it. No odd-prime guard is required. For the same B entry and one original
m=H(T^q(n)),

    K_m(11k) = (P0/2) K_n(q+11k) - 8/mu^k,                 (H1)
    P0/2 = 94143178827/137438953472 < 9/10.

Both comparison shadows are repaired at the level of their negative
histories: H(-25/9)=-89/9 reaches the -17 cycle, and H(-1801/9)=-977/9
also reaches that cycle. On the original ordinary fixtures, without a new
103 lift, all forty full input and output envelopes of the second family
are twelve for each r=32,64,128. Their original residues modulo 103 are
19,19,39, so this is not another application of the 103 guard. The four
first-shadow fixtures also have full output D<=12 and the price (H1).

This repair is not a universal transfer theorem. H(-47)=-32, while -47 has
preperiod 101001100 and then the -7 cycle 101. The original input family

    B U^40 101001100 (101)^r 11111

has ordinary convergent completions, paid prefixes, and full input D=12 at
all forty pre-departure U cuts. The same original H companion satisfies

    D_m(11k) >= 9r-878+22k,        0<=k<40.                 (H2)

Indeed agreement of the tail input with -47 is exactly 3r+10 bits. H
loses one bit, five even steps reach -1, and the output burst has length
3r+4. Substituting its position into the envelope gives (H2). The original
price (H1) remains paid at every selected input cut.

For ordinary r=128,256,512 lifts the minimum full output depths across the
forty cuts are 274,1426,3730. Keeping the SAME m and the budget from the
last input cut gives later full-D=12 exits after delays 400,784,1552, at
outputs of 1097,1707,2924 bits. The exact original price ratios are below
9/10 (about 0.6849817788). Again all fixtures converge and no cofinal supply
is inferred.

## A first test of the finite phase-palette repair

Trying all eleven output phases of the -17 cycle does not repair every
bad shadow at the same cut. Let

    C = {-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34},
    H_c(x) = c+(x+17)/2.

Each H_c intertwines U with the eleven-letter cycle word beginning at c;
all those words have weight seven. The whole original price is

    K_(m_c)(11k) = (P0/2) K_n(q+11k) + (c+9)/mu^k,

so it is below 9/10 for every c in C, with positive original m_c at
sufficiently large n. Every division is binary.

The ONE input shadow R=-111415 reaches -37 in 48 steps and then follows
the cycle 11011100011. All eleven output shadows

    H_c(R)=c-55699

reach -1, in respectively 30,30,30,87,49,30,30,49,87,49,30 steps in the
displayed order of C. Every literal rational/integer history is retained
and rechecked by `phase_palette.py` in the shared evidence.

Use B U^129, then the 48-step input preperiod, r copies of its cycle, and
the five-one terminal guard. The exact minimum-prefix comparison pays
every input prefix. Ordinary positive convergent completions exist by the
completion lemma (a 103 guard is optional here). For one last pre-departure
U cut, all eleven companions have

    D_(m_c) >= 33r-316,

while the input's full depth is bounded independently of r. The bound
follows from at least 48+11r input shadow bits, one lost binary bit in H_c,
at most 87 steps to the output pole, and the eleven-step distance from the
selected cut to the tail. The maximum input odd run in the finite word is
uniform, and the terminal completion accounts for its full future.

Two ordinary finite lifts r=32,64 have full input D=12 at the selected
cut and minimum full output D=746,1802 over the entire eleven-source
palette. All sources are paid before that cut. This closes the specific
finite-palette same-cut repair; it does NOT close asynchronous selection,
unbounded slopes, varying original sources under a uniform cap, or the
actual divergent-source supplier.

## Controls

For H and the unchanged word U, the residual T_U H-H T_U is exactly
0 for 3x+1, -2363/2048 for 3x-1, and -633343/2048 for 5x+1.
Thus the guarded source-contraction identity is not map-generic.

These controls use exact residuals, without assuming a divergent quinary orbit.
The full ordinary depth cutoff uses 27<32 and does not extend unchanged
to 5x+1.

## Literal phase guards and the uniform input bound

For a cycle phase c,
the rotated word has affine map z -> c+mu(z-c), so composing H_c with
the input cycle proves the stated intertwining identity. At corresponding
cuts its multiplier is mu^k, while the input multiplier is P0*mu^k;
writing H_c(x)+1=(x+1)/2+c+9 gives the complete price formula.
Every c+9 is negative. The twelve initial ones ensure the original
input is large, and choosing a sufficiently large completion makes every
original m_c positive while its coefficient P0/2<9/10 keeps it below n.

For the palette family the fixed 48-step preperiod, its 11-cycle and
the terminal join have maximum odd run at most twelve; the complete
zero terminal envelope therefore gives D<=36 at every specified cut.
At the last U cut the output pole begins at distance at most11+87.
It has at least48+11r-1-87 odd digits remaining, yielding
3(48+11r-1-87)-2(11+87)=33r-316. This lower bound is deliberately
uniform over all eleven phases. The finite fixtures have input D12.
