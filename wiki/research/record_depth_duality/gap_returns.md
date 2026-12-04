---
name: research/record_depth_duality/gap_returns
desc: |
  Bounded gap survival, exact phase-fibre obstructions, and a conditional
  visit-count bridge with complete finite return and no-AA graph tests.
tags: []
sources: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T21:14:19Z
---

# research/record_depth_duality/gap_returns

***

The maps are $G_A(d)=2d/3$ on $3\mathbb Z$ and
$G_B(d)=\lfloor(4d+1)/3\rfloor$. A critical driver codes rotation
by $\alpha=\log_2 3-1$, with $A$ on $[0,1-\alpha)$ and $B$ on
$[1-\alpha,1)$. Every phase and both limiting boundary codings are retained.
The target supplier remains the open logarithmic survival bound
[[theory/models_computation/L7957_mechanical_gap_survival/_index|L7957]].

## Bounded survival is excluded; its rate is not supplied

[[theory/models_computation/L7959_bounded_ordered_sturmian_cocycles/_index|L7959]]
proves that an infinite trajectory in a finite ordered set under two
strictly increasing partial maps and an irrational Sturmian driver requires
a common fixed point. The positive gap maps have none. Thus no infinite
positive critical gap trajectory is bounded.

The proof constructs the compact two-sided survivor set. Minimality makes
its finite fibres have constant cardinality; their ordered ranks give
continuous invariant graphs. Each graph becomes a circle step function
with finitely many jumps. Injectivity propagates every jump except across
the two letter endpoints, and the circle condition eliminates the last
possible jump. The graph is constant at a common fixed point.

This is an author-recorded argument. Its finite-fibre cardinality,
continuous-rank and circle-jump steps remain provisional pending
independent scrutiny before wider reliance. The finite tests below do
not certify those infinite-cocycle steps. The finite annular reduction
described below has its own order proof and does not consume L7959.

This uses the phase-resolved survivor space. State moments alone do not
replace it. With $\beta=1-\alpha$, the fluxes $3\xrightarrow{A}2$
and $2\xrightarrow{B}3$, each of mass $\beta$, together with
$1\xrightarrow{B}1$ of mass $1-2\beta$, balance every state moment
and give the right letter frequencies. They do not provide an invariant
phase-resolved trajectory.

Let $T(M)$ be the maximum number of consecutive critical gap steps whose
states all lie in $\{1,\ldots,M\}$. Compactness gives $T(M)<\infty$.
The [[research/record_depth_duality/evidence/_index|complete finite test]] gives

| $M$ | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $T(M)$ | 8 | 8 | 9 | 12 | 14 | 14 | 14 | 14 | 16 | 21 | 21 |

All length-100 phase cells and all starts through each $M$ are included;
none survives 100 steps while confined. These finite values do not give
an asymptotic rate. The normalized identity

$$
\Phi_j=d_jt_j,\quad t_j=t_0 3^j/2^{s_j}\in[1,2),\quad
\Phi_j-\Phi_{j-1}=\delta_jt_j/3
$$

implies $d_j<2d_0+2j/3$. Hence $T(M)=o(M)$ would imply termination
of every positive gap, and $T(M)=O(\log M)$ would give L7957.
Neither rate is proved. Order alone permits linear confined paths for
partial translations on a finite chain.

A wider pure-height strip is also insufficient:
[[theory/models_computation/L7961_wide_strip_gap_survivor/_index|L7961]]
balances two native return loops at 24 forever in a fixed wider strip.
It is a gap trajectory, not one fixed-endpoint Collatz inverse orbit.

## Exact phase intersections and the quantifier obstruction

Write $\mathcal W_k$ for all critical length-$k$ factors. On signed
integers one has

$$
\bigcap_{w\in\mathcal W_k}\operatorname{Dom}(G_w)=3^k\mathbb Z.
$$

Inductively a common input is divisible by $3^{k-1}$ because every
length-$(k-1)$ prefix occurs. Its first $k-1$ corrections vanish. Some
factor ends with $A$, forcing one further factor of three. The converse
holds because $3^k$ divisibility makes all corrections zero.

The exact inverse maps are

$$
H_A(g)=3g/2\quad(2\mid g),\qquad
H_B(g)=\lfloor(3g+2)/4\rfloor\quad(g\not\equiv2\pmod4).
$$

For reversed factors their common domain is

$$
\bigcap_{w\in\mathcal W_k}\operatorname{Dom}(H_{\operatorname{rev}w})
=2^{\lceil k\log_2 3\rceil}\mathbb Z.
$$

To retain the guards in the induction, put $S=\lceil(k-1)\log_2 3\rceil$.
A common input is divisible by $2^S$ and every suffix of length $k-1$
runs backwards with zero corrections. There is a factor $Av$ with
$\sum v=S$: after $A$ the rotation phase ranges in $[\alpha,1)$,
which meets the high-count cylinder for $v$. Its final $H_A$ guard
forces $2^{S+1}$ divisibility. If $\lceil k\log_2 3\rceil=S+2$,
there is also $Bv$ with $\sum v=S$. Indeed the high-count cylinder
then meets the phase interval $[0,\alpha)$ after $B$. An odd remaining
quotient would give input $2\pmod4$ to the final $H_B$, so another
factor of two is forced. Conversely the displayed divisibility makes
every inverse step exact with its native guard.

Thus one central integer common to every radius-$r$ two-sided phase
fibre must be divisible by $3^r2^{\lceil r\log_2 3\rceil}$.
This does not show that any one fibre is empty. In $\{1,2,3\}$,
radius one gives

| Two-letter cell | Central fibre |
| --- | --- |
| $AB$ | $\{2\}$ |
| $BA$ | $\{3\}$ |
| $BB$ | $\{1\}$ |

Every fibre has rank one and there is no common state. At $M=4096$,
$r=5$, all eleven fibres have at least thirteen states while a common
state would be a multiple of $62208$. Constant rank of truncated fibres
is not invariance under the longer constraints. The bounded-cocycle proof
uses the full invariant survivor space. The forward and inverse domain
identities are checked over complete residue periods through $k=8$.
An empty-fibre bound at radius $O(\log M)$ remains open.

## Visit multiplicity as a quantitative supplier

[[theory/models_computation/L7960_gap_residues_and_visit_bound/_index|L7960]]
proves the exact signed-digit survivor formula and the conditional bound

$$
T(M)\le k-1+V(M)(k+1)3^{\alpha k+1},
\qquad k=\lceil\log_3(M+1)\rceil.
$$

Here $V(M)$ bounds visits to any one integer along any one confined
critical gap path. It is an unproved hypothesis. The proof counts actual
states with a length-$k$ future and uses their native residue classes;
it does not compare unrelated phases. A polylogarithmic $V(M)$ would
give $T(M)=O(M^\alpha\operatorname{polylog}M)=o(M)$ and qualitative
termination. It would not give logarithmic survival or the exponential
restricted minimum. A polylogarithmic bound on the distance between any
two equal states would also suffice, since it bounds multiplicity.

## Return equation and a complete finite test

For a length-$q$ return word put $s_i=\sum_{j\le i}e_j$, $s=s_q$.
The signed native corrections obey

$$
(3^q-2^s)d=\sum_{i:e_i=2}\delta_i3^{i-1}2^{s-s_i}.
$$

The denominator is nonzero. Every positive integer fixed point is therefore
in the complete interval

$$
1\le d\le\left\lfloor\frac{C_w}{|3^q-2^s|}\right\rfloor,
\qquad C_w=\sum_{i:e_i=2}3^{i-1}2^{s-s_i}.
$$

Native forward replay tests each possible input; it does not accept formal
rational poles in place of integer paths. Over all critical factors through
$q=64$, the complete test examines 366091 inputs; the largest individual
bound is 6062. Its only returns are $B,BB$ at 1, $(AB)^j$ at 3 and
$(BA)^j$ at 2 for $j=1,2,3$. In particular there is no return of
length 7 through 64, including from any unsearched large start. Independent
enumeration of all signed poles agrees through length ten. These are finite
results only.

Pure drift does not control native displacement: the critical factor
$ABABABB$ follows $3,2,3,2,3,2,3,4$ although its pure multiplier is
$2048/2187<1$. Moreover the native residue extension to rationals with
denominator prime to three admits

$$
21/5\xrightarrow{A}14/5\xrightarrow{B,\delta=-1}17/5
\xrightarrow{B,\delta=-1}21/5.
$$

This is a rational residue extension, not the real-floor map on rationals.
The missing ordinary-integer divisibility step cannot be replaced by real
positivity or ternary guards alone.

The published-premise estimate
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
$|\log_2 3-s/q|>1/(360q^{143/10})$. Its existing source and verification
qualifications are retained. For a critical factor,
$\lambda=2^s/3^q\in(1/2,2)$ and the coefficient bound gives
$d<2q\lambda/(3|1-\lambda|)$. Since
$|1-2^{-x}|\ge(\ln2)|x|/2$ for $|x|<1$, a sufficient ceiling is

$$
d<720q^{143/10}.
$$

This is an upper bound on a possible input at period $q$, not a bound on
$q$. Excluding the integer native correction solutions throughout this
growing interval remains open.

The [[research/record_depth_duality/return_spacing|return-spacing analysis]]
extends these complete exclusions: L7964 rules out every critical fixed
return above three with period below 14936, and every integer periodic
point above three for a primitive word whose square is critical with
period below 190537. The latter restriction yields the all-period open
supplier [[theory/models_computation/L7967_critical_square_gap_cycles/_index|L7967]].
For primitive nonconstant circularly balanced words of period greater
than one, L7965 reduces the cycle to a finite native annular map and
two exact induced maps. The $B$ fixed point at 1 remains separate.
All-annulus acyclicity would suffice for L7967; the annular equivalence
is not an equivalence with L7967 or with boundedness. See the
[[research/record_depth_duality/annular_cycles/_index|native annular continuation]]
for the residue masks, failed relaxations and the remaining arithmetic
induction.

## Native reset arithmetic

Let $j_h$ be consecutive $B$ steps with nonzero correction, and put
$\ell_h=j_{h+1}-j_h$. Between these resets every correction is zero,
so the ternary valuation drops by exactly one each step and
$d_{j_h}=3^{\ell_h-1}u_h$ with $3\nmid u_h$. Writing
$c_h=s_{j_{h+1}}-s_{j_h}$, the next unit recursion is

$$
u_{h+1}=\frac{2^{c_h}u_h+\delta}{3^{\ell_{h+1}}},\qquad
\ell_{h+1}=v_3(2^{c_h}u_h+\delta),\qquad \delta\in\{-1,1\}.
$$

A unit-valued input at an $A$ position dies instead of resetting. These
formulas describe the trajectory while the indicated resets exist; they
supply no bound on their number or separation. They keep the original
ordinary integer and the phase-dependent landing positions. A global
stopping estimate cannot be inferred from the acceleration itself.

## A tested local-language strengthening

The precise open supplier
[[theory/models_computation/L7963_no_aa_gap_cycles/_index|L7963]]
excludes native cycles above three whose cyclic word avoids $AA$.
A critical driver avoids $AA$ because $\alpha>1/2$.
The set $d\ge4$ is forward invariant whenever the gap maps are defined.
If the supplier holds, a critical path cannot repeat an augmented state
$(d,\text{previous letter})$ there: the resulting cycle would have
an admissible wrap. Thus each such integer is visited at most twice,
not necessarily once. The small graph has only the $B$ fixed point at 1
and the $BA$ cycle on $\{2,3\}$; leaving it reaches 4 permanently.
Critical factors have no $BBB$ and no four repetitions of $AB$ or $BA$.
Consequently every small state is visited at most four times. L7963 would
therefore imply $V(M)\le4$ and qualitative gap termination.

The complete augmented no-$AA$ graphs have the following maximum confined
lengths, verified by a rank decreasing on every native edge:

| Maximum state $M$ | 64 | 256 | 1024 | 4096 | 16384 | 65536 |
| --- | --- | --- | --- | --- | --- | --- |
| Maximum steps above three | 27 | 39 | 73 | 128 | 140 | 174 |

The largest graph has 131066 states. Graphs for the stronger local critical
languages of window lengths $3,5,7,8,12,16$ are also acyclic through
$M=2048$. All-$B$ paths can grow unboundedly, so the open claim is a
cycle exclusion for the larger language, not its termination theorem.

A finite residue affine ranking cannot prove this by monotonicity on every
edge. Take $d$ divisible by $9N$, with previous letter $B$. The
zero-correction $B$ edge stays in class $(0\bmod N,B)$ and multiplies
$d$ by $4/3$, forcing a positive slope for a strictly increasing affine
rank. The zero-correction $AB$ path returns to the same class and
multiplies $d$ by $8/9$, forcing a negative slope. Zero slope is not
strict, and reversing the rank direction gives the same contradiction.
The same obstruction holds for a fixed multiple of $\log d$ plus a
class constant. It does not rule out a valuation-sensitive or return-specific
arithmetic argument. A $B$ reset can create arbitrarily many factors of
three, so a charge must keep its full native correction rather than discard
those states.

## One hard factor and limits of phase-blind estimates

Let $R(k)$ denote any length such that every critical factor of that length
contains every factor of length $k$. Such a finite length exists by
minimality. If one length-$k$ factor has least positive gap survivor at
least $y$, a literal mechanical path below $y$ has fewer than $2R(k)$
blocks. Otherwise two disjoint length-$R(k)$ windows contain that factor;
their distinct native entrances give a positive gap below $y$ surviving it,
contradicting the assumed minimum by L7956.

Thus a hard factor with minimum at least $2^{k/C}$ and a recurrence estimate
$R(k)=O(k^\kappa)$ would imply restricted depth
$O((\log(y+1))^\kappa)$. This conditional statement does not silently
replace the exponent by one. Using a larger cutoff in the complete record
split would require its matching FAST exclusion. The classical published recurrence input is
[[../library/morse_hedlund_1940_sturmian_trajectories/theorem_10_1|Morse–Hedlund's theorem]],
in the mechanical-slope convention also restated in
[[../library/berthe_cesaratto_rotondo_vallee_viola_2015_recurrence/proposition_2|Proposition 2 of Berthé et al.]]:
$R(k)=k+Q_n+Q_{n+1}-1$ for $Q_n\le k<Q_{n+1}$. The held source
records check the statement and conventions, not its proof. This paragraph
imports that published theorem; it does not claim to rederive it.
The denominators for $\alpha=\log_2 3-1$ equal those for $\log_2 3$,
so L328 gives $Q_{n+1}<360Q_n^{133/10}$. Under the hard-factor
hypothesis the resulting exponent is therefore $\kappa=133/10$, giving
only a stretched exponential restricted minimum
$y\ge\exp(cq^{10/133})$. It does not close the exponential-minimum gap.
The evidence checks the exact recurrence formula over every phase cell
through $k=30$; those finite checks are not the warrant for its all-order
use.

A palindrome need not be the hardest factor. At length five, the least and
greatest positive survivor minima across the six factors are 2 and 15,
whereas the palindromic minima are 2 and 3. An eventual selected-factor
lower bound remains open; this small counterexample only removes the
blanket extremizer rule.

Nor is there a general Fourier obstruction to exact emptiness: for
$S=\{0\}$ and $I=\{1\}$ modulo three, the exact Fourier expression
$(1+\omega+\omega^2)/3$ is zero. What fails is the translation-independent
triangle upper bound for nonempty $S,I$:

$$
\frac{|S||I|}{Q}+\frac1Q\sum_{h\ne0}|\widehat S(h)\widehat I(h)|.
$$

It bounds every translate intersection, one of which is nonempty, so it
cannot fall below one. Targeted phase cancellation is outside this
obstruction. Density or a 3-adic survivor set still does not select a
positive ordinary integer at the prescribed endpoint.

## Standing and next input

The bounded-cocycle theorem, exact residues, conditional visit bound and
wider-strip control are author-recorded proofs. L7963, logarithmic gap
survival, all-wide coverage, logarithmic depth and FAST are open. The
continuation is an integer return exclusion or a quantitative visit bound
for the native correction equation, retaining the critical phase and every
reset. The finite no-$AA$ graph is an unrefuted first test of this route;
its ranking obstruction identifies why a finite residue potential alone
cannot complete it.
