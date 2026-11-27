---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/finite_selection
desc: "Complete bounded affine and lookahead tests, recurrent-dip checks, and the exact scope of a period-tripling repair."
tags: []
sources: []
created: 2026-10-29T09:52:27Z
updated: 2026-10-29T09:52:27Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/finite_selection

***

These are author-recorded finite tests of sufficient selection models.
Their complete parameter domains are in `evidence/assets/panels.json`;
the default evidence entry point re-enumerates them. No cached successful
output is a premise, and no finite empty box classifies arbitrary ordinary
source-dependent cyclic constructions.

## Affine slope classes cannot mix free and paid states

An edge $T_vH_s=H_tT_u$ forces

$$
\frac{\lambda_t}{\lambda_s}
=\frac{3^{|v|-|u|}}{2^{A_v-A_u}}.
$$

For every prime $p>3$, $v_p(\lambda)$ is constant along a path. A slope
with an unpaid denominator $p$ cannot reach a free slope. Moreover, an
integral-at-$p$ slope with a nonintegral-at-$p$ intercept cannot be paid
by any integer input. Thus the viable affine choice is between whole
slope classes, not switching a paid class into a free one mid-path.
For example, slopes $11/18$ and $22/45$ cannot be adjacent in either
direction. Pointwise and nonlinear operations are not classified by this
edge calculation.

## Complete online boxes and the 2-adic filter

For the alphabet $2^a1^t$ with $1\le a\le4$, $1\le t\le2$, consider a
finite state set which can read every block from every state. The constant
inputs 21 and 221 have fixed points $-7$ and $37/5$. Both images under
each affine state must be odd 2-adic integers: a negative valuation
strictly decreases under every nonempty target, while an even image
becomes negative in valuation after one target letter. Neither can remain
in the finite set of state values. Since $v_2(37/5+7)=3$, it follows that

$$
v_2(\lambda)\ge-2,\qquad H(1)\in1+2\mathbb Z_2.
$$

This is only a necessary local filter. Given a filtered state and proposed
target length, its target letters are uniquely decoded from
$H(C_u/D_u)$ in $\mathbb Q_2$. The program then checks the full affine
identity, clock charges and endpoint bounds. An independent enumeration
of all literal compositions cross-checks spaced samples in every panel.
All states satisfying the filter in the box are enumerated, not a capped
closure from selected seeds.

The online boxes use $\lambda=\lambda_0 3^i2^j$, $|i|\le2$, $|j|\le3$,
$\mu=M/(2^8 3^r p)$, $|\mu|\le8$, and length and exponent changes at
most one. Both affine coefficients must have denominator dividing the
common bound $2^8 3^r p$; slope choices outside that bound are not in the
box. The column headed $(a,t_{\max})$ specifies the alphabet.
For paid $p=5$ all five input roots are included; each root is determined
by the map and is checked to propagate under the actual source block.
The long-run panel uses the prefix 222 filter $v_2(\lambda)\ge-6$ instead.

| Panel | Base slope | $p$ | $(a,t_{\max})$ | $r$ | Elimination counts |
|---|---|---|---|---|---|
| free11 | 11/18 | 1 | 1..4, 2 | 4 | 16205, 556, 9, 0 |
| isolated11 | 11/18 | 1 | 1..4, 1 | 4 | 16205, 2247, 104, 24 |
| identity | 1 | 1 | 1..4, 2 | 4 | 19445, 777, 54 |
| long_runs73 | 73/216 | 1 | 3..5, 2 | 4 | 18148, 592, 0 |
| paid0 | 277/810 | 5 | 1..4, 2 | 6 | 729005, 27143, 0 |
| paid1 | 49/135 | 5 | 1..4, 2 | 6 | 874805, 47365, 0 |
| paid2 | 164/405 | 5 | 1..4, 2 | 6 | 1020605, 97093, 9, 0 |
| paid3 | 22/45 | 5 | 1..4, 2 | 6 | 1020605, 70468, 11, 0 |
| paid4 | 71/180 | 5 | 1..4, 2 | 6 | 583205, 13412, 0 |
| paid5 | 707/1620 | 5 | 1..4, 2 | 6 | 583205, 14610, 0 |
| paid6 | 281/540 | 5 | 1..4, 2 | 6 | 583205, 13551, 0 |
| paid7 | 809/1620 | 5 | 1..4, 2 | 6 | 583205, 14815, 0 |
| paid8 | 383/540 | 5 | 1..4, 2 | 6 | 583205, 12097, 0 |
| paid9 | 53/120 | 5 | 1..4, 2 | 6 | 437405, 4761, 0 |

The isolated-one and unit-class survivors are controls. Their counts
include transient states and do not certify a recurrent minimum dip.

## One and two known future blocks

Universal online choice is stronger than cyclic choice. A two-state
automaton whose first state reads only $a$, whose second reads only $b$,
and whose edges may end at either state accepts every periodic input with
lookahead. No state reads both symbols. Thus lack of a universal online
state is not equivalent to lack of a cyclic selector.

For a known source window $W$, preimages of the two constant suffixes
give the necessary conditions

$$
v_2(\lambda)\ge-A_W-2,\qquad
H((2^{A_W}-C_W)/3^{|W|})\in1+2\mathbb Z_2.
$$

For each possible following block $z$, decode at
$T_W^{-1}(C_z/D_z)$ and require an edge to the shifted window.
With $|i|\le2$, $|j|\le3$, $|\mu|\le8$, dyadic denominator bound
$2^{10}$ and unit local clock changes, the exact counts are:

Both affine coefficients obey the displayed common denominator bounds.

| Context | Alphabet | Base slope | Odd denominator bound | Elimination counts |
|---|---|---|---|---|
| one block | $a\le4,t\le2$ | $11/18$ | $3^4$ | 181480,70327,5944,118,0 |
| one block | $a\le4,t\le2$ | $22/45$ | $5\cdot3^4$ | 907240,456006,66482,1165,0 |
| one block | $a\le4,t\le2$ | 1 | $3^4$ | 181480,74738,13018,4604 |
| two blocks | $a\le3,t\le2$ | $11/18$ | $3^3$ | 217872,104397,47434,6551,0 |
| two blocks | $a\le3,t\le2$ | $22/45$ | $5\cdot3^3$ | 1088784,536976,319341,65800,163,0 |

In the unit-class one-block panel, imposing a dip at a designated minimum
type leaves 1633 states for 21, 1612 for 211, and none for any $a\ge2$
type. The two surviving types cannot contain the true source minimum:
the two letters immediately before such a phase are 12, and
$T_{12}(x)=(9x+5)/8>x$ for positive $x$. These counts do not supply a dip
at a possible minimum. The exact dip tests are retained with the parameters.

## Short excursions and the two-parameter family

The fixed-run commutation ansatz for $2^a1^t$ uses a base target $prq$
and prolongs it as $p2^{a-c}r1^{t-c'}q$. It requires the base identity,
$H(1)=T_p^{-1}(1)$ and
$H(T_2^{-c}(-1))=T_{pr}^{-1}(-1)$. Enumerating all base targets and cuts
for $c,c'\le4$ gives exactly nine distinct free maps: $T_2^k$ for
$0\le k\le4$ and $T_1^{-k}$ for $1\le k\le4$. This finite statement
does not identify all unit slope classes with rotations.

For two-one runs, swallowing short two-runs after a long run was tested
with $H=(73x-161)/216$ and $(115x-119)/324$. Sources start with
$2^a11$, $3\le a\le8$, followed by $k$ blocks $2^b11$, $b\in\{1,2\}$,
for $0\le k\le6$. Both maps accept all six $k=0$ sources; both accept
none when $k\ge1$. For the first map, source 22211211 demands carry
10305. The forced prefix 11115 leaves carry 9 at clocks $(3,3)$, where
the only literal suffix 111 has carry 19. For the second map the same
source demands nonintegral carry $29395/3$. More distant or changing-map
repairs are outside this finite test.

## A literal period-tripling construction

Let $Q=11114$ and
$V=(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5)$. Their fixed points are
$211/13$ and $131/13$. The free map $H(x)=(x+145)/16$ satisfies

$$
T_VH=HT_{Q^3},\qquad H(211/13)=131/13,\qquad
x-H(x)=(15x-145)/16.
$$

Scaling by 13 gives an accepted native $3x+13$ descent from a five-step
cycle to a primitive fifteen-step cycle. Its source is not ordinary.
For this frozen starting phase and map, all cuts into three nonempty
target blocks show a minimum maximum local clock charge of two. An
optimal split is $111311\mid111212\mid125$, with successive states

$$
\frac{x+145}{16},\quad\frac{3x+467}{16},\quad
\frac{9x+1369}{16},\quad\frac{x+145}{16}.
$$

Thus bounds $|j|\le3$, $|\mu|\le8$ and local charge one miss this
particular witness. This does not prove that every phase or representation
of its target requires charge two.

For mixed $P=11113,Q=11114$, the uniform input fixed points have difference
of 2-valuation 7. A complete unit-class box with $|i|\le2$, $|j|\le6$,
$\mu=M/(2^8 3^2)$, $|\mu|\le128$ and charge at most two gives
74885,40052,17593,5054,1361,860,854 survivors successively. Twenty final
states satisfy $H(x)<x$ for every $x\ge17$. None of them is recurrent
at the distinguished phase for $Q$, $P$, $PQ^r$ with $13\le r\le20$,
or $PQ^{13}PQ^{14}$, within the universal survivor graph. Strongly connected
components of the phase-expanded graph allow arbitrary repetition of each
source word. The special period-tripling state is removed at pass two,
but its $Q$-only cycle survives in the full unpruned box as a positive
control. No assertion is made about other cyclic paths outside the
universal survivor graph.

## An isolated expanding-block family is already excluded as ordinary

For $PQ^r$, put $\alpha=243/256$ and $q=211/13$. Its initial fixed point
is

$$
m_r=q\left(1+\frac{\alpha^r}{1-2\alpha^{r+1}}\right).
$$

It is negative for $r\le12$ and positive for $r\ge13$. In the latter
case P raises the boundary, then the Q blocks lower it monotonically back
to the start, which is the minimum. The expression decreases to $q$.
Exact arithmetic gives $m_{60}\ge17$, $m_{61}<17$ and no integral value
for $13\le r\le60$. For $r\ge61$ it lies strictly between 16 and 17.
Thus this whole cyclic family, including its repetitions, has no ordinary
positive integer source.

The map $(x+145)/16$ was also followed exactly for $13\le r\le100$,
up to six source periods each. All 88 images are positive and below the
source, but none returns within that bound. This last observation alone
does not prove nonperiodicity or exclude another map. The family exclusion
uses the fixed-point formula and integrality instead.

## Scope and continuation

The controls retain native $3x-1$ through 5 and 17, their negative $3x+1$
images, $5x+1$ through 13 and 17, and positive 1. Native $3x+53$ has
least nonfixed minimum 103, certified by all smaller starts, but
$103/53<3$; it does not obstruct a normalized floor of 3. The stronger
same-clock offset controls are explained in [nonlinear closure](nonlinear_closure.md).

All scripts use exact integer and Fraction arithmetic. These failures
block their specific online, finite-context or common-map models. The
remaining task is a recurrent literal path conditioned on one ordinary
integer cyclic source, with its actual congruences and endpoint matching.
No target support, original primitive rank or universal selection theorem
is obtained from the counts.
