---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/branch_projection
desc: "Exact cyclic projection repairs failed source cuts and integer interpolation, but source-free unit rounding graphs can close without an ordinary target."
tags: []
sources: []
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:40:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/branch_projection

***

Use the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/_index|source and target conventions]] and write P*,Q*,S*,U*
for actual ordinary forcing-d source rows. Thus P*=dP when P is
computed from the rational unit profile of the source exponent word.
Set D=2^a-3^t, M=2^a+3^t and c_j=3^(t-1-j)2^A_j.

## A source cut does not select a target

[[theory/g0_cycles/L7911_positive_equal_total_half_words/_index|An available cut]]
has $0\leq h_i<e_{i+t-1}$. Adjusting the last letters of its two
halves gives positive words of total a with unit numerators A and B.
With L=2^h, the exact source identities are
$$DS^*=d(A+LB),\qquad MU^*=d(LB-A).$$
Since $M\equiv2\cdot3^t\pmod D$ and D is odd, these imply
$$dA\equiv-3^tU^*\pmod D,\qquad dLB\equiv3^tU^*\pmod D.$$
The two own-half words are native targets exactly when D divides U*.
Availability of a cut does not imply that divisibility.

| Forcing d | All available phases | Successful native cuts |
|---:|---|---:|
| 59 | 3 | 0 |
| 2741 | 2,3,9,11 | 0 |
| 5063 | 3,7,13 | 0 |
| 2617 | 0,1,8,17 | 0 |

For 5063, D=1909, the U* values are 3071,1743,415 and the dA
residues are 1494,332,1079. For 2617, D=13085 and the residues
are 2617,5234,2617,10468. Yet those native half cells contain
14 and 504 words, respectively. This refutes the proposed universal
success of own-cut selection on the inhabited controls.

The elementary identity
$$D\mid d\rho(v)\quad\Longleftrightarrow\quad
D/\gcd(d,D)\mid\rho(v)$$
already belongs to
[[theory/g0_cycles/L7913_half_cell_minimum_and_gcd_floor/_index|the cell occupancy analysis]].
It distinguishes native success from unit success, but supplies neither
a constructor nor an obstruction to a source-dependent existence proof.

## Project the actual finite branch

For positive dyadic z with ordinary odd core, define
$$F_i(z)=\frac{3z+d2^{\nu_2(z)}}{2^{\alpha_i}}.$$
The odd core follows an ordinary 3x+d step. The actual source gives
$G(P_0^*)=Q_0^*$ and $G(Q_0^*)=P_0^*$ for
$G=F_{t-1}\cdots F_0$. An integer probe z_0 generates a finite dyadic
path z_i, raw heights r_i=nu_2(z_i), b=min_(i<t) r_i, and
q_i=r_i-b. Close q by q_t=q_0. Reject the branch if any
$v_i=\alpha_i+q_{i+1}-q_i$ is nonpositive.

For a legal branch, solve all equations
$$2^{\alpha_i}R_{i+1}=3R_i+d2^{q_i},\qquad R_t=R_0.$$
Put W_i=2^b R_i. The finite path and W use the same forcing,
so subtraction gives the exact identities
$$W_0-z_0=\frac{2^a(z_t-z_0)}D,\qquad
W_j-z_j=\frac{3^j}{2^{A_j}}(W_0-z_0).$$
These formulas change the full itinerary and cyclic endpoint; they
do not assert that the rational projection is ordinary. Accept it
only if D divides dN(q). Then exact odd valuations, positivity,
all literal edges and the complete canonical envelope follow and are
checked. For comparison with the source, retain
$$E_i=R_{i\bmod t}-P_i^*,\qquad E_t-E_0=U_0^*,$$
$$DE_0=\sum_{i<t}c_i(d2^{q_i}-d2^{\ell_i})-2^aU_0^*.$$
The seam term is not discarded. Accepted corrections have nonzero
source charge, and every binary adder column is checked through its
upper zero boundary.

Integer interpolation does not replace this projection. For
alpha=(1,1,2,1,1,3,3), the complete unit envelope is
C=(22,34,67,58,96,152,59). The literal paths
$$7\to11\to17\to13\to20\to32\to16\to8,$$
$$9\to14\to22\to17\to26\to40\to16\to8$$
have an interpolated fixed point 8. Its actual path has value
64>C_6 at phase 6 and returns to 32. On the unit profile of the
2741 source, the return values G(16)=32 and G(17)=16 instead give
the nonintegral chord root 288/17.

Rounding S_i/2 at every phase also fails. At the 59 unit profile
S=(21,17,27), the first literal edge forces 10 to 8 while the
second needs 9 to 14. Even finite ordinary unit paths avoid this
repair: the pair (457,167), initial height 1, returns its sum after
17 steps and normalized total 27, but U goes from 123 to 141.
Its initial midpoint forcing is 3 or 0 instead of the required
lowest bit. The pair (459,243) has U from -27 to -13. These are
finite unit failures with the missing antiperiodic seam visible,
not closed ordinary unit sources.

## Source-generated root graphs

Bisect the exchanged source interval, or use the floored secant
crossing, recomputing the actual dyadic branch at each probe. Stop
at an accepted branch, exact return or adjacent integers. Both rules
miss every native 5063 target. The next operation starts with the
two source endpoints, their integer midpoint and all probes from
both searches, then repeatedly adds floor(R_0) and ceil(R_0) within
[1,C_0] for every legal branch. Its states are finite. Repeat at
every source rotation. No target endpoint or target word is supplied.

| d | Source ranks (2t,2a) | Phases where the root graph finds a target |
|---:|---|---|
| 59 | (6,10) | none |
| 2741 | (18,34) | none |
| 5063 | (14,24) | 0,2,3,6,7,9,10,13 |
| 2617 | (18,30) | all eighteen |
| 4371895 | (18,34) | 0,1,3,7,9,10,12,16 |

Every graph in this table closes below the 10000-state guard.
Every accepted 4371895 target leaves the source-sum box somewhere.
The phase-zero ordinary-U mirror graphs at forcing/start 125/899
and 251/1445 close at 16 and 15 states without a target. Those
are complete component tests, not assertions about their whole cells.

A source-generated 5063 chain is
$$12920\to14972\to11535\to12425\to15589,$$
whose successive projected roots are
344345/23, 265289/23, 285785/23, 358558/23, 27877. It gives
q=(0,0,2,2,2,4,2), v=(1,3,2,1,3,1,1),
R=(27877,44347,69052,56852,95404,153232,67588),
N=10511 and signed source charge 29786127. Its primitive ranks
are (7,12), and its unit residual is 966 modulo 1909.

A 2617 chain is
$$38165\to18504\to129915\to41247\to138773.$$
It gives q=(1,1,1,1,1,3,2,2,0), v=(3,1,1,2,3,1,1,1,2),
R_0=48170, N=240850, source charge 130915425 and ranks (9,15).
Its unit residual is 5320 modulo 13085. Exact full rows are
retained with the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/evidence/_index|executable witnesses]].

## Dyadic quotient and the unit countertest

For every integer k, $F_i(2^kz)=2^kF_i(z)$. Raw heights and their
minimum both increase by k, so canonical q, v and R are unchanged.
Represent a probe by (phase,ordinary odd core). From each legal
projected row, at every phase j take the two adjacent odd integers
about R_j/2^q_j, retaining n only when 2^q_j n<=C_j. These become
new probes at phase j. An optional additional edge follows the actual
ordinary odd map when its next phase bound permits it.

| d | Root edges: states / words / closed | With orbit edges: states / words / closed |
|---:|---|---|
| 59 | 58 / 0 / yes | 182 / 0 / yes |
| 2741 | 20000 / 0 / no | 20000 / 0 / no |
| 5063 | 6393 / 14 / yes | 20000 / 14 / no |
| 2617 | 20000 / 418 / no | 20000 / 417 / no |
| 4371895 | 20000 / 6 / no | 20000 / 6 / no |

Here no means the explicit 20000-state guard was reached. These
entries are finite first tests, not exhaustive negative conclusions.

Source-free convergence is false. For alpha=(2,1,2), d=1,
C=(12,9,15), the original phase-zero probes 7 and 8 have respective
canonical projections
$$q=(1,0,0),\quad R=(38/5,31/5,49/5),$$
$$q=(0,0,1),\quad R=(37/5,29/5,46/5).$$
Both root-rounding edges stay in {7,8}. Under the repaired all-phase
rule that pair is not asserted to be closed. Starting instead with
odd cores 7 and 1 at phase zero, the complete repaired graph has
15 states and 9 legal branches, none ordinary. Adding orbit edges
gives 17 states and 11 legal branches, still none ordinary.

These are literal unit counterexamples to generic lattice or
rounding convergence. They lack an eligible closed ordinary unit
source. The remaining [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/_index|source-initiated reachability link]]
must use the joint source's full closure to exclude such behavior;
the retained source-charge identity alone has not done so.
