---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/ordered_matching
desc: "Full suffix multiplicities and preceding ordinary-source slots yield exact ordered and height-compatible rank payments; their uniform window budgets remain open."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T04:29:02Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/ordered_matching

Use the [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/phase_formula|positive word phases]].
Write $N_{k,j}(x)$ for the number of positive $k$-step inverse words of
odd count $j$ ending at $x$. It is periodic modulo $3^j$.
If $c_{n,o}(r)$ is the multiplicity of phase $(r,3^o,o)$, splitting off
a suffix of length $k$ proves the necessary capacity

$$
c_{n,o}(r)\le\sum_jN_{k,j}(r){n-k\choose o-j}. \tag{MC}
$$

The remaining prefix can use at most the displayed binomial number of
words. These bounds decrease as $k$ increases, since allowing both
possible preceding branches can only enlarge the inverse-word set.
For $k=n-1$ the capacity becomes
$N_{n-1,o}(r)+N_{n-1,o-1}(r)$. It can be generated exactly from the
preceding literal word list: $(r,q,j)$ supplies one candidate $(r,q,j)$
and the three candidates $(r+\ell q,3q,j+1)$, $\ell=0,1,2$.
Copies at the same cell are counted with their multiplicities.

Keep the actual current layers $o\ge n-2$ fixed. Their bit bound is
[[theory/models_computation/pair_trace/L7783_few_even_bit_pressure/_index|L7783]].
On the remaining layers use only

$$
t_w=2^nr/3^o\ge\max(1,j_n(o)/2),\qquad
j_n(o)=\max(0,\lceil\log_2(3^o/2^n)\rceil). \tag{HB}
$$

The half-bit portion is conditional on S6 at depth $n$; the full bit
bound is not an inductive premise. Also discard $r\equiv0\pmod3$ when
$o>0$. Every literal phase remains eligible if S6 at $n$ holds.
For a child radius $R$, each copy has benefit

$$
a_w(R)=\sum_{\ell\ge0}6^{o+\epsilon(r+\ell3^o)}
 (R-T(r+\ell3^o))_+ . \tag{BEN}
$$

Both parities and every positive lift are retained. Let $B_{\rm fixed}$
be the exact benefit of the fixed layers.

## Scalar source order

Each current word has a unique least positive ordinary source in
$[1,2^n]$, and $t_w$ is at least that source. Therefore
$\#\{w:t_w\le t\}\le\lfloor t\rfloor$.
Subtract the fixed-family counts at every cut and take future minima.
The result is a nondecreasing list of residual prefix capacities $b_i$
on the ordered variable copies. For available copies $A$, write $P_i$
for the initial segment through cut $i$. Its exact feasible rank is

$$
\operatorname{rank}(A)=|A|-\max\left(0,\max_i(|A\cap P_i|-b_i)\right).
\tag{PR}
$$

The upper bound follows from each prefix constraint. Removing the
leftmost $d$ copies of $A$, where $d$ is the maximum displayed excess,
attains it: every retained prefix has size $\max(0,|A\cap P_i|-d)$.
For weighted optimality, suppose a feasible chosen set is smaller than
another feasible set and no new copy can be added. Every unchosen copy
then lies in a tight prefix. Their largest tight prefix contains all
such copies; feasibility bounds the larger set inside it, and outside
it that set is contained in the chosen set, a contradiction.
Thus decreasing-benefit greedy is maximal at each benefit level and
has maximum weight. If $A_u$ is the set of available copies of benefit
at least $u$, its value is

$$
M_n(R)=B_{\rm fixed}(R)+\int_0^\infty\operatorname{rank}(A_u)\,du.
\tag{PAY}
$$

This is an exact finite rational sum. The sufficient inequality
$M_n(R)<R6^h/2$ for every child window is open. Every child window at
$n=3,\ldots,10,13,16,18$ passes the exact first tests.

An improved scalar quota counts preceding realizers instead of integers:
$C_n(t)=\#\{1\le m\le2^n:\theta_{n-1}(m)\le t\}$.
Then $\#\{w:t_w\le t\}\le C_n(t)\le\lfloor t\rfloor$ by positive
carry. The same rank proof applies after subtracting fixed current jobs.
This passes all tested child windows at $n=7,8,10,13,16$, but supplies
no uniform estimate.

## Height-compatible source slots

For each ordinary $m\in[1,2^n]$, keep its preceding slot
$(j_m,s_m,m)=(o_{n-1}(m),\theta_{n-1}(m),m)$. Remove the actual sources
assigned to the fixed current layers. A candidate copy of height $o$
and realizer $t$ may use that slot only when

$$
(o=j_m\ \text{and}\ t\ge s_m)
\quad\text{or}\quad
(o=j_m+1\ \text{and}\ t\ge s_m+\delta_{j_m}),
\qquad \delta_j=2^{n-1}/3^{j+1}. \tag{ELIG}
$$

The true source satisfies the corresponding equality because the odd
carry is exactly $1/(3\lambda_{n-1})$. ELIG relaxes equality and actual
parity, while preserving the preceding height and source identity.
Choose copies admitting an injective assignment to these slots.
Their maximum benefit plus $B_{\rm fixed}$ is $H_n(R)$. Then

$$
\text{S6 at }n\ \Longrightarrow\
K_{n+1}(R)\le H_n(R)\le M_n^{\rm causal}(R)\le M_n(R). \tag{DOM}
$$

The first inclusion uses actual source labels, MC and HB. The second
uses $s_m\le t$ at every cut; fixed jobs and their source slots were
removed together, so none is spent twice.

For a collection $A$ of available copies, let $A_o(t)$ count those of
height $o$ with realizer at most $t$, and let $S_j(t)$ count the remaining
slots of height $j$ with preceding realizer at most $t$. The exact rank
formula, proved in
[[theory/models_computation/pair_trace/L7788_height_compatible_matching/_index|L7788]], is

$$
D(A)=\max_{t_0,\ldots,t_n}
\left[\sum_oA_o(t_o)-\sum_{j=0}^{n-1}
S_j\bigl(\max(t_j,t_{j+1}-\delta_j)\bigr)\right],
\qquad \operatorname{rank}(A)=|A|-D(A). \tag{HD}
$$

Each threshold is a job realizer of its height or empty. All empty
thresholds give deficit zero. The weighted payment is exactly

$$
H_n(R)=B_{\rm fixed}(R)+\int_0^\infty\bigl(|A_u|-D(A_u)\bigr)\,du.
\tag{HPAY}
$$

The adjacent-height recursion evaluating the maximum is

$$
F_0(t)=A_0(t),\qquad
F_{j+1}(t)=A_{j+1}(t)+\max_s
 [F_j(s)-S_j(\max(s,t-\delta_j))]. \tag{DP}
$$

Close with an empty final height. Splitting at $s=t-\delta_j$ uses a
prefix maximum of $F_j$ and a suffix maximum of $F_j-S_j$.
A returned threshold vector can be checked directly in HD, independently
of the recursion that discovered it. The subtraction in HPAY keeps
ordered multiplicities and source carry coupled.

## Finite tests and the missing inequality

The largest ratios $H_n(R)/(R6^h)$ over all child windows are

| $n$ | Largest tested ratio |
| --- | --- |
| 8 | $5996231/25509168$ |
| 10 | $1543860623/8264970432$ |
| 12 | $212749684029473/1012227458747904$ |

All are less than $0.24$. At $n=8$ an independent matching and vertex
cover certify every benefit-level rank. At $n=8,10$ direct evaluation of
HD through DP agrees with weighted augmenting-path greedy in every
window. These are exact finite tests, not an all-depth estimate.

A source-slot majorant prices each slot by its largest eligible benefit
and sums these prices. Dropping suffix availability too gives a simpler
explicit bound: at each of its two candidate heights and each endpoint
parity, use the smallest eligible $r$, skipping multiples of three when
$o>0$. BEN decreases as $r$ increases within a fixed parity, so those
four possibilities suffice. All child windows at $n=3,\ldots,8,10,12$
pass this larger bound, whose maximum ratio is
$52160297/153055008<1/2$ at $(n,h)=(7,7)$. Neither source majorant has a
proved all-depth budget.

The next cut estimate can use either HPAY or that explicit majorant.
The [[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_tail|cubic-head reduction]]
pays sources beyond $j^3$ uniformly and retains this construction on the
remaining original sources. This is a live sufficient repair; the
uniform head inequality remains the precise missing input.
