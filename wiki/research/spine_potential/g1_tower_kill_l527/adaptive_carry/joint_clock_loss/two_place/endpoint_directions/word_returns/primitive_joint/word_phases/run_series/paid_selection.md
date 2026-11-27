---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/paid_selection
desc: "Full-rank single defects, completely priced sparse-index covers and complete original-word controls separate proved nonvanishing from the unresolved source-height saving."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/paid_selection

***

The polynomial, exact fixed divisor and paid margin mu_I are defined in
[primitive polynomials](primitive_polynomials.md). The tests here keep
the same source through every index, clear all denominators, and divide
the complete coefficient gcd once.

## A single defect is not a bounded-rank perturbation

[[theory/g1_tower/L12062_one_run_full_rank_defect/_index|L12062]]
changes r_(n-1) by one in the regular word r_j=d+j. The difference of
the two size-n normalized Hankel matrices has determinant

    (-1)^[n(n-1)/2](E(3/2)^sigma_(n-1))^n !=0, E>0.

It has rank n despite only one changed run. This refutes a uniform
rank bound depending only on the number of changes. It does not refute
every coefficient estimate or a paid construction that passes the defect.
The exact formula is checked at M=7 for n=2,4,6,8,12,16,24.

The source-class prices at d=3 show the finite damage:

| n | Regular | One changed run at n-1 |
|---|---:|---:|
| 4 | 10.723 | 2.388 |
| 8 | 35.950 | -6.873 |
| 12 | 73.040 | -28.764 |
| 16 | 121.181 | -63.728 |
| 24 | 251.992 | -171.139 |

These rounded values are not an asymptotic lower bound on the damage.
The changed index depends on n. One fixed defect leaves an eventually
arithmetic word, so it does not evade the published eventual-ladder
coverage. The exact rank conclusion concerns the displayed whole matrix.

A stronger finite comparison takes r_j=3+j+e_j, e_j in {0,1}. At
n=24 the margins are 108.598 for periodic e_j=j mod 2, -179.879 for
the retained random binary error, -179.689 for Thue–Morse error, and
-174.444 for mechanical irrational error. The latter is
e_j=floor((j+1)sqrt(2))-floor(j sqrt(2))-1, computed by integer square
roots. Bounded depth error alone therefore does not transfer the
regular certificate's tested margin. No general asymptotic exclusion
of better approximants on these words follows.

## Exhaustive paid index selection in a bounded domain

For each J=8,12,16,24,32, examine every set I={0,a,b,J} with 0<a<b<J.
The original source prefix ends at 2J, including all skipped indices.
Every candidate's primitive polynomial, exact class divisor and full
positive-class nonvanishing certificate are computed. The winner is
chosen exactly by comparing (2^nu/H) raised to the opposing degree;
rounded logarithms play no role in ranking.

All 3,596 candidates on the four schedules pass the nonvanishing test.
The endpoint is fixed in each cover, preventing an early small
certificate from being presented as a cofinal gain.

| Schedule | Best mu at J=8 | Best mu at J=16 | Best mu at J=32 |
|---|---:|---:|---:|
| ladder | -4.606 | -60.251 | -282.560 |
| random {0,1,2} increments | -11.075 | -56.028 | -254.417 |
| random {0,2} increments | -7.356 | -59.042 | -273.889 |
| square root | -12.054 | -45.266 | -139.158 |

Even the regular word fails in this fixed-degree cover, while its
growing-degree certificates succeed. The cover therefore does not
justify a general impossibility claim. It completes the finite test of
choosing indices by price rather than only by positivity.

## Complete raw-word controls

The retained original integers in the adjacent packet-tree word assets
are replayed through every climb and shallow letter. The general
S_j,N_j,T_j arrays, rather than toll-one replacements, enter the
polynomials. Consecutive-index margins are:

| Complete word | n=2 | n=3 | n=4 | n=5 |
|---|---:|---:|---:|---:|
| regular_ramp | -1.265 | 5.061 | 13.615 | 20.633 |
| shallow_burst | 0.901 | 4.660 | -5.873 | -12.808 |
| phase_four_K6 | -78.500 | -119.643 | -106.288 | -96.972 |
| phase_four_K8 | -171.000 | -250.221 | -213.454 | -195.175 |
| source_2^25_minus_1 | -27.728 | -34.743 | -35.465 | -36.900 |

There are 31 tests over nine original words. Every nonzero evaluation
satisfies the integer divisor and norm inequalities exactly. The regular
ramp at n=6 gives 28.466. These finite trajectories are controls only.
The simultaneous coefficient-positivity theorem is not extended to
general shallow-burst words; only its separate scalar nonvanishing
application covers hypothetical complete positive H1 histories.

## Map controls and decisive hypotheses

For odd multiplier p and sign s in {1,-1}, use y=(p-2)x+s. At an
odd letter y -> p y/2, and at an even letter y -> (y+s)/2. Thus

    2^(r_(j+1)+1)m_(j+1)=p^r_j m_j+s.

For p=5, using x+1 would give the wrong control; y=3x+1 is required.
Starting from actual integers also checks this additional integrality.

Seed seven has r_0=3, M=1 and first edge 28=27+1. At n=2,3,4,6 its
nonzero normalized certificates have margins about -2.605, -2.052,
-1.124 and -0.000085; they admit log2 M=0.

The 3x-1 cycle from x=5 has r_j=2, M=1 and 8=9-1. Its normalized
values are v_j(1)=2^(j+1), so every size-at-least-two Hankel determinant
vanishes. The size-two primitive polynomial is proportional to M-1;
its apparent positive margin 9 is unusable at M=1. Larger tested
polynomials are identically zero. A sign test on P(r+t) must therefore
check the constant term is nonzero, not just that all nonzero
coefficients have one sign.

The actual 5x+1 cycle from x=1 is admitted too: its size-four and
size-six polynomials have positive margins but vanish at the source.
On the formal regular depth word at n=12, the five-map margin is
10.868 versus 73.040 for three. A positive finite margin alone is
neither ternary-specific nor an exclusion of every five-map history.

Positive tolls give F_j(M)>=3^S_j M, the decisive growth bound for
the sparse nonvanishing lemma. Negative tolls allow cancellation of
that leading positive quantity. The original whole-pillar surplus
separately uses (3/5)log2 3<1, reversed for five because
3^3<2^5<5^3. The elementary polynomial identity is not itself that
closing inequality. The source norm bound needs one nonzero ordinary
integer P_I(M), not a 2-adic realizer, a family of words or a density.
