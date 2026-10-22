---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/canonical_tail
desc: Canonical entry fixes the last infinite radix remainder exactly; a deadline formula and a fully initialized twin cycle isolate the unpaid positive-integer barrier.
tags: []
sources: []
created: 2026-10-21T12:47:08Z
updated: 2026-10-21T12:47:08Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/canonical_tail

***

The target is the full bounded-climb theorem in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/_index|route sketch]],
uniformly in the original odd floor $n_0\geq3$ and climb cap $M$.
The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/greedy_radix_budget|canonical
greedy construction]] would prove it if its budget never exhausted
before descent or cap escape. That non-exhaustion statement is open.
The entry and deadline identities below are author-recorded mathematics
by Plasma AI; the twin control rejects only sign-independent suppliers.

## First entry has maximal remainder

Set $X=n+1$ at an actual selected endpoint. While the original-floor
test has not stopped, $X\geq n_0+1\geq4$. Write

$$
f(X)=\left\lfloor\frac{X-1}{2}\right\rfloor.
$$

For a fixed $X$, its available base-polynomial ordinals of the form
$\omega+r$ are precisely

$$
\omega+r,\qquad 0\leq r\leq f(X),
\tag{1}
$$

since $X=b+r$ with $0\leq r<b$. The largest is obtained at
$b=\lfloor X/2\rfloor+1$.

Consider the first entry into this layer since the last record reset.
Initialization and resets give $\Phi_2(X)\geq\omega^2$. Before first
entry the preceding ordinal is at least $\omega\cdot2$: a descending
sequence cannot arrive from below the layer. Every value in (1) is
therefore available, and greedy maximality forces

$$
\alpha_0=\omega+f(X_0).
\tag{2}
$$

In particular an actual odd endpoint $n$ enters with remainder
$(n-1)/2$ and base $(n+3)/2$. An arbitrarily depleted assignment such
as $\omega+1$ at a large endpoint is not a possible first entry.
This closes the first-entry relaxation, not the later lifetime estimate.

## Exact deadline after entry

Index subsequent selected endpoints by $j=0,1,\ldots$, starting at
the entry in (2), and consider only ordinary updates before a stop or
new record. Put

$$
D_j=\min_{0\leq i\leq j}\{i+f(X_i)\}.
\tag{3}
$$

As long as the preceding remainder is positive, the exact greedy rule
gives

$$
\alpha_j=\omega+r_j,\qquad r_j=D_j-j.
\tag{4}
$$

Indeed $r_j=\min(r_{j-1}-1,f(X_j))$, and induction gives (4).
If no interruption occurs, the first zero remainder is at the first
$\tau$ with $D_\tau=\tau$. It satisfies

$$
\frac{n_0-1}{2}\leq\tau\leq f(X_0).
\tag{5}
$$

For the lower bound every $f(X_i)$ is at least $(n_0-1)/2$; for the
upper bound use the $i=0$ term in (3). The assertions about $\tau$
are conditional on reaching it without a stop or reset.

From $\alpha_\tau=\omega$, the next ordinary update is the finite
integer $X_{\tau+1}$. Subsequent ordinary updates can be paid exactly
when their endpoint integers strictly decrease. The first endpoint at
least as large as the preceding one exhausts this finite budget.

Thus the exact failure test is a canonical entry, the deadline (3),
one transition into finite credit, and then a noncontracting selected
exit, all before the original-floor, cap and new-record tests succeed.
It retains every literal intermediate value and the complete next climb
at each endpoint. It neither replaces the original floor by the current
anchor nor resets the climb record at an arbitrary boundary.

**Remaining link.** Prove that an actual positive $3n+1$ trajectory
cannot realize that complete failure pattern. A bound on $r_0$ alone
does not bound the future number of exits. The same is true of a finite
successful screen. The missing argument must link the actual future
integer trajectory to its canonical entry history.

## A fully initialized twin exhaustion

Use $T_-(n)=(3n-1)/2$ on odd integers and $n/2$ on even integers.
Its positive cycle through 17 is

$$
17,25,37,55,82,41,61,91,136,68,34,17.
\tag{6}
$$

Use $X=n-1$, floor 17 and cap four. The initial climb record is already
four, and no later record occurs. The first complete raw-run boundary
at or beyond the binary height selects

$$
17\xrightarrow{11110}41,
\qquad41\xrightarrow{111000}17.
\tag{7}
$$

Each word has exactly one maximal copy. For the first, $(p,q,c)$ is
$(81,32,-65)$ and $(p-q)17+c=768$, of valuation eight. For the second
it is $(27,64,-19)$ and $(p-q)41+c=-1536$, of valuation nine.
The exact repetition counts are $(8-1)\mathbin{//}5=1$ and
$(9-1)\mathbin{//}6=1$. Neither selected coordinate vanishes.

Starting at base two, the complete greedy budget sequence is:

| Move | Endpoint | Base | Ordinal |
| --- | --- | --- | --- |
| 0 | 17 | 2 | $\omega^4$ |
| 1 | 41 | 3 | $\omega^3+\omega^2+\omega+1$ |
| 2 | 17 | 3 | $\omega^2+\omega\cdot2+1$ |
| 3 | 41 | 6 | $\omega^2+4$ |
| 4 | 17 | 4 | $\omega^2$ |
| 5 | 41 | 7 | $\omega\cdot5+5$ |
| 6 | 17 | 5 | $\omega\cdot3+1$ |
| 7 | 41 | 14 | $\omega\cdot2+12$ |
| 8 | 17 | 6 | $\omega\cdot2+4$ |
| 9 | 41 | 19 | $\omega\cdot2+2$ |
| 10 | 17 | 8 | $\omega\cdot2$ |
| 11 | 41 | 21 | $\omega+19$ |
| 12 | 17 | 9 | $\omega+7$ |
| 13 | 41 | 34 | $\omega+6$ |
| 14 | 17 | 11 | $\omega+5$ |
| 15 | 41 | 36 | $\omega+4$ |
| 16 | 17 | 13 | $\omega+3$ |
| 17 | 41 | 38 | $\omega+2$ |
| 18 | 17 | 15 | $\omega+1$ |
| 19 | 41 | 40 | $\omega$ |
| 20 | 17 | 17 | $16$ |
| 21 | 41 | none | exhaustion |

The first last-layer entry has $X_0=40$ and remainder 19 as in (2).
The following $X_1=16$ fixes $D_1=1+7=8$, and $\tau=8$ within this
layer. After the finite value 16, the rise to $X=40$ is unpayable.
Every literal value in (6) remains at least the original floor.

**Post-mortem.** This is a canonically initialized failure with nonzero
selected coordinates; it is stronger than assigning an arbitrary local
budget or using a selected zero exception. It is a twin control, not a
counterexample in the commissioned positive $3n+1$ domain. The local
growth bounds $X'=3X/2$ at odd steps and $X'\leq(X+1)/2$ at even
steps both hold here. Those bounds, bounded climbs, nonzero coordinates
and canonical initialization alone cannot prove the desired barrier
while discarding the sign. The literal positive offset and integer
history must supply additional information. The correct next test
remains the complete positive failure predicate above.

The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/carry_ancestry|absorption-packet
construction]] supplies a further proved coarsening. A persistent prefix
pays the intermediate selected exits; only the first selected endpoint
after its absorption is charged to the radix ordinal. Formulas (1)--(5)
then apply with $j$ counting charged packets, and with $X_j$ their
endpoint values. During uncharged exits the held ordinal need not be a
representation of the current integer. The original floor and record
schedule remain fixed. This larger budget has its own open positive
non-exhaustion obligation; the twin sequence displayed here concerns the
earlier per-selected-exit rule.

The [local evidence](evidence/main.py) reconstructs (1)--(4) on finite
grids, verifies every step and selected word in (6)--(7), and checks the
entire displayed budget sequence. These are author checks, not a proof
of the remaining positive barrier.
