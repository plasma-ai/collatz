---
name: research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion
desc: |
  Focused ruling on flat-cycle exclusion: the primitive-cycle form has
  unresolved strict weakness, the traversal form is equivalent to L526,
  and the conditional flat ceiling gives an explicit residual window.
tags: []
sources: []
created: 2026-10-26T19:44:28Z
updated: 2026-12-24T11:34:59Z
---

# research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion

[[research/g0_cycles/sdw_ceiling_anatomy_l116/_index|..]]

[[research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/dense_family|dense_family]]: An explicit primitive dense rational cycle family with bounded runs,
first-positive cells and spread exponential in the square root of the
odd period. A scope test for polynomial confinement, not an integer cycle.

[[research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/evidence/_index|evidence/]]: Exact finite checks of the flat-ceiling crossing, control cycle run
starts, and three dense bounded-run rational fixtures. No universal
integer cycle exclusion or published computation is certified.

***

For the shortcut map

$$
T(x)=\begin{cases}(3x+1)/2&x\text{ odd},\\x/2&x\text{ even},\end{cases}
$$

the target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's
assertion that every positive periodic point is 1 or 2]]. Let a
**primitive cycle** mean its least-period traversal. Write $K$ for its
number of odd steps, $n$ for its total length, $m$ for the number of
maximal odd runs, and $z_1,\ldots,z_m$ for their starting values. Thus
$m=\#\{i:e_i\ge2\}$ in the odd-map exponent word, and
$R=\max_i z_i/\min_i z_i$. These are run-start values, not the largest
and smallest values anywhere in the cycle.

Fix $c>0$. Define $\operatorname{FCE}_{\rm prim}(c)$ to say that no
nontrivial primitive positive integer cycle satisfies $R\le m^c$.
The specific question here is $c=1$.

**Ruling.** L526 implies $\operatorname{FCE}_{\rm prim}(1)$. The reverse
implication, and hence strict weakness versus equivalence, remains unresolved
in this assessment. No model satisfying the full positive-integer cycle
hypotheses separates them. If $m$ instead counts an arbitrary repeated
traversal, the corresponding FCE statement is equivalent to L526 by repetition.
The numerical exclusion below is conditional on L4's two computational inputs
and the published logarithm bound. The explicit consumer identities require
their complementary statements, which remain open. These findings do not
establish a strictly weaker keystone or change any claim's tier.

The [focused report](evidence/verify/ruling.md) records the examination scope,
source reading, controls and limits. The accompanying
[finite checks](evidence/_index.md) certify the numerical boundary and exact
control fixtures; they are not a computation of an unknown integer cycle.

## The period convention changes the problem

Every nontrivial positive integer cycle of $T$ contains both odd and even
steps, so its least-period $m_0$ is positive. Traversing it $d$ times changes
$(K,n,m)$ to $(dK,dn,dm_0)$ while leaving $R$ unchanged. Choose
$d$ with $(dm_0)^c\ge R$. It violates traversal-quantified FCE. Conversely,
L526 makes that exclusion vacuous. Thus, for each fixed $c>0$,

$$
\operatorname{FCE}_{\rm trav}(c)\quad\Longleftrightarrow\quad\mathrm{L526}.
$$

This proof uses no ceiling, verification floor, or other link of the proposed
sketch. In the primitive convention, repetition returns to the same cycle
with the same $m_0$; it gives no reverse implication. The convention must be
fixed before either a weakening claim or a numerical window is used.

## The conditional small-m exclusion and the exact window

Put $F=137500000000$, and retain both hypotheses of
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4's conditional
odd-length floor]]: convergence for all positive starts below $2^{71}$,
and the stated conclusion of Hercher's Corollary-29 computation. Its
published certifier has recorded defects; neither underlying computation is
reverified here. These inputs imply $K>F$ and $z_{\min}\ge2^{71}$ for a
nontrivial cycle. The latter is more than the $33000$ needed by
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116(B)'s flat ceiling]].

For completeness the consumed part of that derivation is short. Each odd
run of length $k_i$ has $2^{k_i}\mid z_i+1$, so positive integrality gives

$$
2^K\le\prod_i(z_i+1)\le(2Rz_{\min})^m.
$$

The cycle product gives

$$
0<\Lambda=n\ln2-K\ln3
=\sum_{y\text{ odd in the cycle}}\ln\left(1+\frac1{3y}\right)
<\frac K{3z_{\min}}.
$$

[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published
Proposition]] applies with $(u_0,u_1,u_2)=(0,n,-K)$ and height $H=n\ge2$,
giving $\Lambda\ge n^{-13.3}$. Since
$n/K=\log_2 3+\Lambda/(K\ln2)$ and $z_{\min}\ge33000$, the certified
rounding allowance gives $\ln(n/K)<0.46057$. Hence
$\Lambda>e^{-13.3\cdot0.46057}K^{-13.3}$. Combining these inequalities
proves the consumed ceiling directly:

$$
K<m\bigl(\log_2 R+14.3\log_2 K+c_*\bigr),\qquad
c_* = \frac{13.3\cdot0.46057}{\ln2}+1-\log_2 3,
\quad 8.25238<c_*<8.25239.
\tag{1}
$$

Rhin's published proposition is consumed at its recorded statement standing;
its original computation is not reconstructed. The proof above does not
assume the unrefereed revisions of the other source arguments.

For $R\le m$ define

$$
\Phi_m(K)=K-m\bigl(\log_2 m+14.3\log_2 K+c_*\bigr).
\tag{2}
$$

Let $K_+(m)>1$ be its unique root. Uniqueness follows because
$\Phi_m(1)<0$, $\Phi_m$ is strictly convex, and it tends to infinity.
The scalar inequality $\Phi_m(K)<0$ is equivalent to $K<K_+(m)$ for
$K\ge1$. The real crossing
of $K_+(m)$ with $F$ is the unique $m_*$ satisfying

$$
F=m_*\bigl(\log_2 m_*+14.3\log_2 F+c_*\bigr).
\tag{3}
$$

Independent rational logarithm enclosures certify

$$
243268315<m_*<243268316.
\tag{4}
$$

The same two neighboring integers enclose the crossing with $F+1$.
At either boundary $\partial_K\Phi_m(K)=1-14.3m/(K\ln2)>0$ for
$K\ge F$. Since the right side of (1) increases with $m$, this excludes
every integer $m\le243268315$, in particular every $m<230000000$.
At $m=243268316$, $K=F+1$ satisfies the scalar flat-ceiling inequality.
That is the opening of this numerical relaxation, not an integer cycle.

The residual window furnished by these inputs is therefore

$$
\begin{gathered}
m\in\mathbb Z,\quad m\ge243268316,\qquad 1\le R\le m,
\qquad z_{\min}\ge2^{71},\\
K\in\mathbb Z,\qquad
\max\{137500000000,\,1.7095m\}<K<K_+(m).
\end{gathered}
\tag{5}
$$

For the linear lower bound one need not extend a printed range improperly:
$n-K\ge m$ and the cycle product give
$m<(\log_2 3-1+1/(3\cdot2^{71}\ln2))K$, whose reciprocal is greater
than $1.7095$. This establishes the displayed bound throughout (5).
Closure, exact valuations, the integer value of $n$, and full conductor
divisibility still have to hold; (5) is a necessary region, not a
classification of realizable cycles. The bound $K>F$ cannot be dropped
merely because $m$ has passed $m_*$.

Replacing $c_*$ by $8.26$ gives a weaker enclosure. Replacing
$\log_2 m$ by $\log_2 K$ gives the different, weaker ceiling
$K<m(15.3\log_2 K+c_*)$; its crossing with $F$ lies between
$239395983$ and $239395984$. Both crossings fit the coarse bracket
$(2.3\cdot10^8,2.6\cdot10^8)$, but only (3) is the crossing for $R=m$.
Without L4's hypotheses, this particular cutoff and (5) are not supplied.

## Which consumers actually follow

Define $S(C)$ on primitive nontrivial positive integer cycles by
$K\le C m\log_2(2K)$. Define $G(C,c)$ as exclusion of such cycles
satisfying both $K\le C m\log_2(2K)$ and $R>m^c$. These definitions
give the exact identity

$$
\mathrm{L526}\quad\Longleftrightarrow\quad
S(C)\ \wedge\ \operatorname{FCE}_{\rm prim}(c)\ \wedge\ G(C,c).
\tag{6}
$$

Indeed $S(C)$ removes the sparse region, FCE removes the flat region,
and $G$ removes the remaining dense non-flat region. The forward direction
is vacuity. Equation (6) is a partition argument; none of its three
exclusions is obtained from that argument. For $C=16,c=1$, (1) already
places every prospective flat cycle above the stated floor in the dense
region, since $m\le K$ and
$15.3\log_2 K+c_*<16\log_2(2K)$.

The [[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/floor_growth/_index|floor-growth
door]] asks for the different assertion $K>C m\log_2 K$. For $C\ge16$
and $K>F$, it implies FCE(1): (1) would force
$(C-15.3)\log_2 K<c_*$, whereas $0.7\log_2 F>c_*$. This is a one-way
implication under the recorded inputs, not a proof of strict weakness.
The logarithms $\log_2 K$ and $\log_2(2K)$ must not be exchanged in an
exact complementary split: the door's statement is not the literal negation
of the inequality defining $S(C)$.

For a **specified fixed exponent** $c>0$, define $\operatorname{TK}(c)$
by $R\le m^c$ for every nontrivial primitive positive integer cycle.
Then, without any other mathematical link,

$$
\mathrm{L526}\quad\Longleftrightarrow\quad
\operatorname{FCE}_{\rm prim}(c)\ \wedge\ \operatorname{TK}(c).
\tag{7}
$$

In particular FCE(1) and TK(1) suffice. The
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/_index|retained
tower-kill door asks for some fixed polynomial confinement]], not specifically
exponent one. FCE(1) and TK(c) with $c>1$ leave $m<R\le m^c$ untouched
by this consumer. A bound with $0<c\le1$ would suffice. The exponent is
uniform over cycles; allowing a different exponent for each cycle is a
different assertion. The
[[research/g0_cycles/difference_lattice_autocorrelation_l135/doors/ascent_control/_index|ascent-control
door]] instead asks for a sublinear bound on the logarithm of the
all-element spread. It does not state TK(1). Its inequality implies (7)'s
needed confinement only if a further bound actually gives $R\le m$.

Neither (6) nor (7), with the complementary exclusions still open, closes
L526. Saying that no held implication closes the target is warranted;
saying that FCE(1) cannot possibly imply L526 would settle the presently
unresolved reverse implication and is not warranted.

## Controls and the strictness question

The following table uses least periods and the same maximal odd-run
definition, checked by replaying every shortcut edge.

| Map | Primitive cycle, or its start | $K$ | $m$ | Run starts | $R\le m$ |
| --- | --- | ---: | ---: | --- | --- |
| $3x-1$ | $5,7,10$ | 2 | 1 | $5$ | yes, $R=1$ |
| $3x-1$ | through $17$ | 7 | 2 | $17,41$ | no, $R=41/17>2$ |
| $5x+1$ | $1,3,8,4,2$ | 2 | 1 | $1$ | yes, $R=1$ |
| $5x+1$ | $13,33,83,208,104,52,26$ | 3 | 1 | $13$ | yes, $R=1$ |
| $5x+1$ | $17,43,108,54,27,68,34$ | 3 | 2 | $17,27$ | yes, $R=27/17<2$ |

For $3x-1$ the fixed point $1$ is an all-odd cycle: there is no cyclic
even-to-odd transition, $m=0$ and $R$ is undefined under this definition.
It is the designated trivial orbit for this control, not a further
$m=1$ fixture. Negative $3x+1$ cycles give the same two nondegenerate
control spreads when absolute values of their run starts are used; they
are not in the positive domain of FCE.

The $3x-1$ cycle through $17$ is a non-flat primitive integer cycle.
Thus an absolute spread bound near $2.41$ cannot be substituted for
$R\le m$; in fact $41/17>2.41$. But the full $3x-1$ system also has
the flat cycle through $5$, so it does **not** satisfy the universal FCE
analogue. For $5x+1$, even after designating its cycle through $1$ as
trivial, the other two displayed cycles falsify FCE. Believed divergence
of this map has no bearing on this cycle-only target.

Restricting the state space to the $17$ control orbit makes all its cycles
non-flat, but changes the full-domain hypotheses. The positive rational
fixtures in [the dense-family analysis](dense_family.md) likewise change
integrality. Neither supplies the required separation for FCE(1) on the
full positive integer domain. Large-size window restrictions also discard
these small controls without preserving the hypotheses behind (5).

The exact unresolved reverse implication can be written contrapositively:
does existence of any nontrivial primitive positive $3x+1$ cycle force
existence of a flat primitive positive $3x+1$ cycle? Repetition, the first
natural test, fails to change primitive $m$ or $R$. Both full control maps
tested above fail the proposed universal separator because they contain
flat cycles. A valid strictness witness would need a model
preserving the specified hypotheses and proving FCE for **all** its
nontrivial cycles while exhibiting a cycle. No such model is obtained here.

## Dense words and the scope of the structured results

TK(c) excludes every non-flat cycle beyond its polynomial bound, regardless
of the number or lengths of its runs. In particular, it is not limited to
sparse, long-run configurations. The explicit family in
[dense_family.md](dense_family.md) has primitive positive rational cycles
in first-positive cells, $m$ proportional to $K$, odd runs of length at
most two, even runs of length one, and $R=2^{\Theta(\sqrt K)}$.
It lies outside every fixed polynomial confinement eventually. This
settles the scope issue on an exact formal family. It does not establish
a probability law for a generic word ensemble, or produce a positive
integer cycle of $3x+1$. The random-bridge interpretation of generic
words remains a heuristic unless its ensemble and transfer are specified.

The structured exclusions have narrower hypotheses than FCE:
[[theory/g0_cycles/L375_c1_kernel/_index|L375 handles Christoffel words and
their powers with the stated loophole cells]];
[[theory/g0_cycles/L372_area1_shell/_index|L372 handles one height defect at
convergent levels]];
[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576 excludes two distinct signed unit changes at tier 0]];
[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717 handles one
distinct circuit among repeated circuits]]. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integral-entrance
bound]] covers each fixed defect count and excludes counts through seventeen
on its stated source inputs. No checked link bounds those defect counts
uniformly over every word with $R\le m$.
The flat $t=64$ fixture has more than seventeen circuits differing from
any single base and is outside every two-unit-seam balanced shell at its
own cell. It refutes these proposed implications on formal rational
words; the integer-specific implications remain unproved.

[[../library/knight_2026_high_cycles/theorem_5_4|Knight's extracted high-cycle
statement]] concerns the largest minimum at fixed total length and odd count;
its proof and its identification with the corpus's word conventions were
not verified in that extraction. Its literal theorem line also needs the
trivial-cycle exception. It is not imported here as a proved FCE premise.

The lower-window continued-fraction observation needs two qualifications.
The directly derived circuit inequality $\Lambda<m/z_{\min}$ gives

$$
0<\frac nK-\log_2 3<\frac m{K2^{71}\ln2}.
$$

If $mK<2^{70}\ln2$, Legendre's criterion makes the **reduced** fraction
$n/K$ a convergent. It does not imply $\gcd(n,K)=1$ merely because
the cycle is primitive; thus $(K,n)$ can be a multiple of a convergent
cell. Nor does being in a convergent cell force bounded height area or
bounded circuit-defect count. Even where this approximation condition
holds, L372 and L576 cannot be extended to all flat words by it.

Positive integrality enters (1) through $2^{k_i}\le z_i+1$ and enters
the actual target through one closed orbit with integral values at every
step. In exponent-word form it is the global divisibility
$\Delta\mid\rho(w)$ with $\Delta=2^{\sum e_i}-3^K>0$.
All finite words produce rational 2-adic cycles with odd denominator;
this weaker realization does not supply ordinary integer divisibility.
That is why neither a formal dense family nor a finite parity cylinder
settles the unresolved implication.
