---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/moving_centers
desc: Fresh source and endpoint convergents are fully priced on fixed finite integer histories, leaving their cofinal selection open.
tags: []
sources: []
created: 2026-10-28T17:03:10Z
updated: 2026-10-28T17:03:10Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/moving_centers

***

The definitions and exact formulas are in [[theory/g1_tower/L3812_terminal_removal_source_price/_index|L3812, which closes the fixed nonpositive-source class]]. References to (20)-(23) below use that proof's numbering.

Allowing q0 to vary bypasses L3812's fixed-source bound. The primitive formula and valuation bounds in L3812's proof remain exact. A
nondegenerate cofinal saving W<=2^((1-delta)N_j) in this class must, outside
the two saturated cases, supply the rate

    |M+q0-U_e|/U_e <= 2^(-delta N_j)/m_e.           (25)

This is a necessary condition, not an existence theorem. The uncollapsed
price is

    W=(M+1)H(q0)H(qj) *
      |b2^N_e m_e-3^S_e alpha|/(2^v3^w g_e),    (26)

with g_e exactly as in (21). Thus ordinary rational approximation alone
does not pay the source height or certify the required outside content.

First test: on each cut of the stated finite integer histories, take every
ordinary continued-fraction convergent of U_e-M, together with q0=0 and
q0=-3^(-zeta_0). Use the complete suffix in exact terminal removal, compute its actual B,
and evaluate the two-center price directly. Exclude exact zero residuals;
do not count their low apparent heights as savings.

`evidence/util/press_terminal.py` and `press_terminal.json` retain the
inputs and exact checks. The complete prefix from x0=33,554,431 has 32
edges, tested at j=4,8,32. The fixed-phase-four placed-burst controls at
K=6 and K=8 continue, respectively, through 10 and 3 floor-qualified
complete edges of their own ordinary integer orbits. They are tested at
j=4,8,10 and j=3. M differs between these histories; none is joined to
another. All new edges satisfy the exact normalized equation, unit
conditions and toll floor. Only the already established initial segments
have the finite pd-score checks; this computation does not assert new
pd times in the continued tails.

| History | Nondegenerate pairs | Checks of (21)-(22) | Saturated cases | W^100<2^(99N_j) |
| --- | ---: | ---: | ---: | ---: |
| x0=33,554,431 | 2441 | 2441 | 0 | 160 |
| Phase-four placed burst, K=6 | 2671 | 2668 | 3 | 0 |
| Phase-four placed burst, K=8 | 206 | 205 | 1 | 0 |

Every saturated case passes its separate exact bound above. The scans
exclude respectively 41,19,2 exact degeneracies. They cover ordinary
convergents only, not all rational centers or all possible cuts of an
infinite H1 orbit.

Finite savings must be retained honestly. For x0=33,554,431 the best ratio
in this scan is approximately .684119 at j=4, e=1, N_j=30, q0=0.
Here the prefix is (D,K,C)=(26,15,23), so the same cut and exact transport
give W=46*max(B,2^(N_j-15)). At this endpoint H(qj)=2^(N_j-15).
The discount is at most about 9.47644 bits, fixed by the prefix.
Its existence is consistent with L3812's fixed-source bound
and does not give a cofinal fractional discount. The listed best ratios
for the placed bursts round to 1.0; all exclusion comparisons use integers,
not that floating-point display.

**Standing:** the fixed nonpositive source-center repair is false as a
cofinal supplier, by L3812's fixed-source bound. The moving-source repair is open at (25)-(26).
The finite searches find no gain on the two fixed-phase burst controls
and do find the explicitly bounded prefix discount on the fixed small
source. Neither outcome is a counterexample to the open cofinal selector.

### 9.3 Further repair: refresh both centers, without terminal removal

The restriction exact terminal removal is substantial, so its obstruction is followed by a
second repair. At the final endpoint of each unchanged history, use all
source-center convergents from cuts {1,floor(j/2),j-1}, together with
0 and -3^(-zeta_0). For each such q0, put

    qj_star=3^S_j(M+q0)/2^N_j-m_j.

Take all ordinary convergents of qj_star as fresh endpoint centers. Remove
the exact zero evaluation and any nonpositive shifted endpoint. Evaluate
the remaining pairs with their actual common denominator, final gcd and
both reduced rational heights. No asserted estimate for continued
fractions is used. This search is not a cover of all rational centers,
semiconvergents or arbitrary proper-cofactor choices, and it is not
claimed to contain every terminal-removal pair from the terminal-removal test.

The same script writes the exact inputs and results to
`evidence/output/press_refresh.json`:

| History, final N | Source centers | Nondegenerate positive pairs | One-percent finite savings | Best log2(W)/N |
| --- | ---: | ---: | ---: | ---: |
| x0=33,554,431, N=249 | 214 | 26786 | 84 | .961100076 |
| Phase-four burst K=6, N=535 | 404 | 87234 | 0 | 1.247600355 |
| Phase-four burst K=8, N=604 | 206 | 25387 | 0 | 1.564821197 |

There is one excluded zero residual for each source center. The first
history also has 214 excluded nonpositive shifted endpoints. The first
row's best source center is zero and its endpoint price and outside
residual have log2 sizes approximately 67.341121 and 170.972797;
including M+1 adds one more bit. This is another finite saving, now
outside exact terminal removal, and L3812's fixed-source bound is not asserted for these refreshed endpoints.

The last row's best pair has Q=1 exactly. Its price decomposition, in
log2 units, is

    log2(M+1) = 583.660150,
    log2 H(q0) = 353,
    log2 H(qj) = 8.491853,
    log2 out(Q) = 0.

The total is about 945.152003 at clock 604. This directly tests the
primitive-grouping temptation: even Q=1 does not pay the source and
endpoint heights. All savings/exclusion tests are the integer comparison
W^100<2^(99N), so the printed approximations have no proof role.

**Standing:** fresh joint centers remain open. These tests neither supply
a cofinal saving on one infinite actual integer history nor refute its
existence. They specifically do not replace the required pointwise
approximation estimate with typical continued-fraction behavior.
