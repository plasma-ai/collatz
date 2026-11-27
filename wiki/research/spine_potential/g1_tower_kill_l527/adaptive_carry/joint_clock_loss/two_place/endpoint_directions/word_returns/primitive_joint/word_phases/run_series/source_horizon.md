---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/source_horizon
desc: "A complete bounded-source toll-one census passes a finite loss inequality; positive-cone certificates retain the unchanged-source root-location obstruction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/source_horizon

***

## Exhaustive finite source horizon

Fix d_0 in {4,8,16,32}, M odd with 0<M<2^28, and single-zero gaps.
All later depths are at least 4 and satisfy 3d'<5d+2. For a prefix
2^N m_j=3^S M+T, extending current depth d to d' gives

    N'=N+d'+1, S'=S+d, T'=3^d T+2^N,
    M=(2^N'-T')3^(-S') mod 2^(N'+1).

Enumerate d'=4,...,floor((5d+1)/3), retaining a branch exactly when
its least positive odd source residue is below 2^28. Each branch
represents every integer in that source class inside the box. All branches
terminate without reaching the defensive path cap. The least source
maximizes N-log2 M for its fixed prefix, so testing it suffices for every
represented source in the following finite inequality:

    2^N <= M product_(i<j)(3+d_i+d_(i+1))^2.

The factor is precisely 2+K_i+D_i for these toll-one stretches.

| d_0 | Retained prefixes | Longest stretches | Maximum N | Maximum rounded loss ratio |
|---|---:|---:|---:|---:|
| 4 | 584 | 6 | 41 | 0.738244 |
| 8 | 926 | 8 | 45 | 0.794264 |
| 16 | 1015 | 6 | 38 | 0.930090 |
| 32 | 1005 | 6 | 41 | 0.723021 |

The last column is (N-log2 M)/sum log2(3+d_i+d_(i+1)); exact
integer comparisons certify the inequality. The extremal and longest
representatives were separately iterated to 1 and their anchors checked
against the whole remaining orbit; they are globally pd. The exhaustive
census itself imposes only local pd inequalities, a superset of globally
pd words. No global-pd assertion is made for every represented integer.
The first extremum has M=48,333,903, depths (4,7,8,11,8), and N=38.

This is a finite source box with four initial depths. It neither supplies
universal constants in L12059 nor omits their epsilon*a*S term. In the
toll-one subclass S=N+d_0-d_j-j; unbounded d_0 cannot be absorbed into
an orbit-independent constant without proof.

## Positive-cone certificate and the unchanged-source wall

Let r=T3^(-S) mod 2^N, so the original M satisfies M=-r mod 2^N.
Choose nonzero A,B>=0 with A-rB=0 mod 2^N. For a positive ordinary M,

    0<A+BM=0 mod 2^N,
    2^N <= A+BM <= max(A,B)(M+1).

If g=gcd(A,B), clear the full gcd and retain the clock N-v2(g).
The odd content gain is credited once. This construction has automatic
positive-source nonvanishing, but its margin can never exceed
log2(M+1) on an unchanged integer source.

The evidence constructs candidates from Euclidean semiconvergents and
compares them against every possible B in the corresponding small box
for all 511 odd residues through modulus 512. The selected heights are
optimal in that finite check; no general optimality theorem is claimed.
At J=32, formal-word margins are approximately 330.260 on the ladder,
456.215 on the two-phase word, 266.957 and 302.838 on the two retained
random-increment words, and 229.581 on the square-root word. At J=96
they are 2519.945, 3674.115, 2320.262, 2298.038 and 1061.017.

These large finite lower bounds do not prove infinite integrality
impossible. For the unchanged classes r=-M mod 2^N with M=1 and 7,
the tested margins are exactly 1 and 3 for N=8,...,256 in the retained
sample. The two larger actual-source controls likewise remain bounded
by log2(M+1). The L1457 positive smooth representation of 2^N-1 has
the same residue -1, so its margin is at most 1.

This is the existing L1455 root-location gap in positive-cone form.
The Euclidean algorithm supplies candidates but no H1-specific cofinal
height bound. Formal-word success or changing finite positive realizers
does not move the unchanged-source problem. A theorem that H1 forces
such cheap positive directions would be a legitimate contradiction
proof; the consumer's incompatibility with fixed M does not forbid
seeking that supplier.
