---
name: research/g0_cycles/nonone_returns/seeded_resets/face_radius
desc: "Cycle erasure repairs the false all-path depth shortcut; a uniform condensation bound remains open."
created: 2026-10-29T07:15:00Z
updated: 2026-10-29T07:15:00Z
---

# research/g0_cycles/nonone_returns/seeded_resets/face_radius

***

## First-exit window and an unbounded path

### Exact window

The first negative state after a seed satisfies

    0<M_1=(2^d-1-3L)/2^b < 2^(d-b) < 4^(d+a-b).

It is inside. From an inside state, a=2 cannot exit: for b=1 the new
height is below 4^(d+1), and for b=2 it is below 4^d. For a=1, writing
the new debt as e, both cases give

    4^e <= M < 3*4^e + 2^(e-1).                    (2.1)

The new left phase is O1 or O2. Therefore L8625 is equivalent to the
absence of a seed-to-face path with all earlier negative states inside.


### Ordinary counterfamily to an all-path bound

The face F=(1,-5,O2,O1) has this complete eight-state inverse component:

    (1,-5,O2,O1), (1,-3,O1,B),
    (2,-3,B,T), (2,-3,T,B),
    (2,-3,O1,T), (2,-3,O2,T),
    (2,-3,T,O1), (2,-3,T,O2).

Common 22 loops between (2,-3,B,T) and (2,-3,T,B). After any number
of full loops, rows (1,2),(1,1) reach the face. Every earlier negative
state lies inside the cone.

For every n>=0 these paths have actual ordinary lifts:

    X=1+6*16^n, Y=1+24*16^n=4X-3.

Both follow 2^(2n), reaching 1+6*9^n,1+24*9^n. Then left 11 and
right 21 give

    X'=(7+27*9^n)/2, Y'=2+27*9^n=2X'-5.

All valuations are exact. Path length 2n+2 is unbounded at fixed terminal
debt one. The component has no positive carry, so this refutes the
all-path-depth shortcut, NOT L8625 or the B-win.
`exact_checks.py` verifies the family, component, and examples through n=100.

Uniformly, the off-phase state (d,1-2^d,B,T) has exactly six inverse
states at the same debt and carry, for every d>=1. The loop phases force
preceding twos. If d is odd, ternary integrality allows only (2,2);
if d is even it allows equal exponents, and these phases still force
(2,2). The four additional unequal-phase states stop. Thus these off-phase
loops have no crossing-seed predecessor. This does not classify all
rational shadow loops.

Shortest breadth-first distances do not bound all path lengths.
The largest component through debt ten is 185 states at debt nine;
170 is the maximum at debt ten alone.

## Shortest witnesses and the exact suffix budget

### Cycle erasure and its consumer

A finite seed-to-face path can have repeated carry/phase states erased.
The result retains seed, face, grammar phases, positive debts and
inside-cone intermediates. It is a native finite graph path and has
ordinary lifts. It need not be the same pair or belong to the original
closed source; neither is needed for this sufficient open-pair exclusion.

For any such path from a positive seed carry, exact composition gives

    M_t=2^e sigma_s(alpha)-z_t,
    z_t=(3^t L_0+rho(beta))/2^B >0.

Consequently a face requires sigma_s(alpha)>2^e, including on a
cycle-erased path. This is the missing justification for a shortest-witness
bound. A BFS distance by itself remains no bound on all histories.

### Closed suffix budget

Every four-symbol window of a paired fragment contains at most two ones.
A shorter window contains at most two ones. A suffix of length j=4n+r,
0<=r<4, therefore has division sum at least

    6n+(0,1,2,4)[r].

The reversed word beginning 11221122... attains all these minima
simultaneously. Since every term of

    sigma_s=sum_(j=1)^m 3^(j-1)/2^(suffix division sum at j)

is positive, this gives the exact maximum G(m). In particular

    G(4e)=(143/17)*((81/64)^e-1).                  (3.1)

G(16)=220972895/16777216<16. The recurrence
G(4(e+1))=(81/64)G(4e)+143/64 proves G(4e)<2^e for all e>=4,
since its induction only needs 143<47*2^e.
The retained exact suffix DP agrees through length 210
(`suffix_budget.py`).

### Precise remaining radius premise

From a face, form the complete inverse graph through negative inside-cone
states, including each positive-carry predecessor as an absorbing vertex. Exclude
the face itself from the vertex count. Collapse strongly
connected components and weight each by its number of states.
The sum of weights along a condensation path bounds the number of
vertices on a simple path. Let H(F) be the resulting inverse-edge bound
from the face. A positive seed endpoint contributes one to this bound.

A precise sufficient premise, still OPEN, is

    H(F)<=4e for every first-exit face of debt e>=4.              (R)

It includes finiteness of the relevant graph and condensation bound.
Together with the exact finite treatment of e=1,2,3, it implies L8625:
a shortest seed witness of length <=4e contradicts (3.1).
No equivalence to the B-win or strict-weakness classification is asserted.

Finite first test: `face_radius.py` exhausts the already retained
face range e=1..10, now accounting for cycles. It visits 6720802
distinct inside states, with no positive-carry boundary.
The coefficient four was selected after inspecting the finite radius data;
this is an exploratory first test, not a prespecified prediction.

| e | faces | H bound | first m with G(m)>2^e |
|---|---:|---:|---:|
| 1 | 8 | 4 | 4 |
| 2 | 28 | 3 | 7 |
| 3 | 112 | 7 | 12 |
| 4 | 436 | 13 | 18 |
| 5 | 1728 | 11 | 27 |
| 6 | 6868 | 16 | 37 |
| 7 | 27392 | 19 | 47 |
| 8 | 109396 | 29 | 59 |
| 9 | 437248 | 29 | 70 |
| 10 | 1748308 | 31 | 82 |

Debt one needs the direct finite argument: the strict radius comparison
already fails there. The only nontrivial SCCs in this finite union are
the off-phase common-22 loop at debt two and the common-122 loop at debt
four with M=69,111,87 and phases (B,B),(O1,O1),(T,T).
This is finite coverage, NOT a universal shadow classification.

Exact failure point: no uniform bound on weighted condensation height
or on its mixed transitions is proved. The first test supports only its
finite range. The repair enables a concrete operation--remove repeated
states legitimately--and gives the explicit linear threshold 4e.
The remaining arithmetic is recorded in [[research/g0_cycles/nonone_returns/seeded_resets/calculus|the reset calculus]].

## High-precision faces

The native common-one path
(5,-553,B,B) to (5,-845,O1,O1) to (5,-1283,O2,O2)
is a first cone exit. At the face U=4*3^8, and at the preceding B
boundary U=16*3^6. Its inverse component excludes crossing seeds.
High precision therefore does not make every phase of a face impossible.
The general bound is U<51*4^e+(303/2)*2^e-73; the stronger
small-debt estimate 52*4^e is not used. The debt-six stage threshold
u>=26 still exceeds possible face precision at that debt.
