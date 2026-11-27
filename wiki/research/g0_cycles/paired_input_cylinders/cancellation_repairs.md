---
name: research/g0_cycles/paired_input_cylinders/cancellation_repairs
desc: "Polynomial rational-height repairs: uniform macro separation, localized rotation differences, and their unclosed arbitrary-word case."
tags: []
sources: []
created: 2026-10-30T11:30:00Z
updated: 2026-10-30T13:05:27Z
---

# research/g0_cycles/paired_input_cylinders/cancellation_repairs

[[research/g0_cycles/paired_input_cylinders/_index|..]]

The target remains the whole paired positive ordinary cycle branch.
The following estimates are author-recorded. They do not close that
branch. The exponential rational-height replacements are false by
[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061's
primitive guarded counterexamples]]; a weaker polynomial supplier is
still open.

## An open polynomial supplier and its consumer

Write a primitive rational paired cycle in the block coordinate
$z=(x-1)/18$, with block period $B$, common reduced odd denominator
$d$, and minimum $a_{\min}/d$. The proposed replacement is

$$B\ge2048,\quad a_{\min}/d\ge11
\quad\Longrightarrow\quad Y=17a_{\min}+5d\ge B^{20}.\tag{P}$$

This is unproved for arbitrary words. It is a sufficient whole-branch
supplier, not a claimed strictly weaker keystone. For an ordinary cycle,
$d=1$, $m=18a_{\min}+1$ and $Y\le m$. The qualified published input
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
$m<256K^{15}\le2^{38}B^{15}$. The author-recorded floor
[[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550]]
gives $B\ge2048$. Since $B^5>2^{38}$ there, (P) contradicts this
ordinary cycle. Neither dependency's standing is strengthened.

The ordinary return identity $dz-a=j2^A$ retains $j=0$ when $d=1$.
The polynomial proposal does not dispose of that endpoint by definition;
it needs a proof covering it.

## Macro separation and its limit

L13061 proves $d>B^{20}$ for every primitive concatenation of its
forty-one-block macros $U,V$, including arbitrary mixing with an
unbounded number of changes. No decomposition into short periodic
components is required. If $M$ equal-multiplier contracting macros have
modulus $P$ and their periodic states lie in an interval of width
$\Delta$, exact integer prefix separation yields

$$d\Delta\ge(n/M)^{\log P/\log M}$$

for a primitive $n$-macro cycle. The proof and small exceptional cases
are in [[theory/g0_cycles/L13061_paired_rational_period_superposition/_proof|L13061's
arbitrary-mixing argument]]. For the fixed binary alphabet the exponent
is 222, which suffices. For all seventeen independently swappable pairs
in the same macro template the alphabet has $2^{17}$ letters and the
exponent is $222/17<15$. Exact endpoint monotonicity preserves the
minimum-above-eleven guard for that whole larger alphabet.

This exposes the loss in the counting estimate; it does not refute (P).
Moreover the fixed macro intervals have bounded real height, so these
families already lie far below the known ordinary minimum floor. Their
rational denominator bounds are controlled tests of a proposed supplier,
not a new exclusion of the unrestricted ordinary branch.

## A localized rotation difference

For any paired block word $w$, write

$$F_w(z)=\frac{Q_wz+\tau_w}{P_w},\qquad
P_w=2^{A_w},\quad Q_w=3^{K_w},\quad D=P_w-Q_w>0.$$

Let $g=\gcd(\tau_w,D)$, so the common reduced cycle denominator is
$d=D/g$. Rotation transport

$$P_s\tau_{ts}=Q_s\tau_{st}+D\tau_s$$

shows that $g$ is unchanged by every cyclic rotation. Suppose a distinct
rotation, after a common cut, has the form $vb$ while $w=ub$, where
$|u|=|v|=\ell$ and the exterior $b$ agrees literally. Global equality
of label counts forces $P_u=P_v$ and $Q_u=Q_v$. Hence

$$\tau_{ub}-\tau_{vb}=Q_b(\tau_u-\tau_v),
\qquad g\mid\tau_u-\tau_v.\tag{1}$$

The difference is nonzero. Otherwise $u,v$ would have the same affine
map and thus the same ordinary input cylinder, impossible for distinct
native block words of equal length: their disjoint domains force one
itinerary from an admitted integer. All translations are nonnegative,
and the recurrence with $p_i\le64,q_i\le81,c_i\le5$ gives

$$0<|\tau_u-\tau_v|<\frac5{17}81^{\ell},
\qquad d>\frac{17D}{5\,81^{\ell}}.\tag{2}$$

This is an exact bound retaining the reduced rational denominator. It
also applies at $d=1$ and does not replace that case by a nonzero lift.

There is a useful uniform qualified corollary. If the real cycle minimum
is at least eleven, the factors of label 0 and label 2 are at most
$9/16$ and $14/11$, whose product is $63/88<1$; label 1 also strictly
contracts. The cycle therefore has more label-two than label-zero blocks.
Consequently $K>3B$ and $A=K+2B>5B$.
L328's published-input bound, weakened to
$\varepsilon=A\log2-K\log3>1/(720K^{14})$, gives

$$D=2^A(1-e^{-\varepsilon})>
\frac{32^B}{1440(4B)^{14}}.$$

Here $1-e^{-\varepsilon}$ exceeds half the displayed lower bound on
$\varepsilon$, whether $\varepsilon\le1$ or $\varepsilon>1$.
If $\ell\le3B/4$, (2) gives

$$d>\frac{17}{7200}\frac{(32/27)^B}{(4B)^{14}}>B^{20}
\qquad(B\ge2048).\tag{3}$$

The last comparison at 2048 is the exact integer inequality
$17\cdot32^{2048}>7200\cdot4^{14}\cdot27^{2048}\cdot2048^{34}$.
It persists because the ratio of $(32/27)^B/B^{34}$ at consecutive
integers is at least $(32/27)(1-34/(B+1))>1$ there.
Thus every guarded word with such a localized rotation pays (P).
This statement keeps L328's qualification; it is not an unconditional
linear-form estimate.

The localization is not automatic. The exact evidence constructs a
primitive 2050-block mixture of $U,V$, with every block state above
eleven, for which the longest common cyclic segment with any distinct
rotation has length 367. Its shortest disagreement arc has length 1683,
which exceeds $3B/4$. Its denominator has 11100 bits and it satisfies
(P); it is a counterexample to the proposed universal localization,
not to (P) or to ordinary exclusion. A single swapped pair inside
$U^{50}$ instead gives a primitive 2050-block cycle with disagreement
arc 43, illustrating the repaired class.

## The mechanical-word specialization

For two fixed block macros $u,v$, the difference between the translations
of $uv$ and $vu$ is

$$C(u,v)=(P_u-Q_u)\tau_v-(P_v-Q_v)\tau_u.$$

A primitive mechanical binary word of coprime counts has two cyclic
rotations differing only by one adjacent exchange of its two letters.
To see this directly, use the intercept words
$\lfloor((i+1)r+s)/n\rfloor-\lfloor(ir+s)/n\rfloor$ for
$\gcd(r,n)=1$. Consecutive intercepts change two adjacent positions;
every intercept is a rotation. Applying (1) proves $g\mid C(u,v)$.
This is the existing [[theory/g0_cycles/L368_locked_block_exclusion/_proof|intercept-shift
and adjacent-swap mechanism]], specialized to paired blocks; no general
classification of primitive words as mechanical is asserted.

For the single block labels the commutators have magnitudes 7, 35 and
42 for pairs $(0,1),(0,2),(1,2)$ respectively. This excludes ordinary
positive cycles with any of these primitive mechanical block words:

- Labels 0 and 1 map every $z\ge1$ strictly downward.
- For labels 0 and 2, both $A,K$ are even. A word containing both
  has $A\ge10,K\ge6$. If $D>0$, its factorization as a difference
  of squares gives $D\ge2^{A/2}+3^{K/2}\ge59>35$, whereas an
  ordinary cycle would require $D=g\mid35$.
- For labels 1 and 2, $g$ is odd and prime to three, so $g\mid7$.
  An ordinary cycle would have $D=1$ or 7. Modulo eight the first
  is impossible and the second forces $K$ even; $A-K=2B$ makes
  $A$ even too. Factoring $2^A-3^K=7$ then gives $(A,K)=(4,2)$,
  impossible for a word containing these labels.

Pure words supply only the base label-zero cycle at nonnegative integer
$z$; powers reduce to their primitive word. This is a restricted word
class, not the whole branch. The commutator calculation is algebraic,
but the positive-cycle conclusions use the native 3x+1 constants and
$D>0$. Changing sign or multiplier requires recomputing that endgame;
no exclusion of the native 3x-1 or 5x+1 control cycles follows.

## Remaining link

The open input is still a height or gcd bound for arbitrary primitive
paired words, including words with no long matching cyclic segment and
no fixed small macro alphabet. Prefix counting loses its required
exponent as the alphabet grows. Localized differences pay their
specified class but their localization hypothesis fails on guarded
native rational cycles. Mechanical coding cannot be imposed by
primitivity alone. None of these failures refutes the ordinary return
supplier or the weaker polynomial proposal (P).

A continuation must control cancellation after multiple separated
rotation disagreements, or construct a height-dependent ordinary return
certificate which keeps the zero-return endpoint. The exact signed
difference in (1) gives the first local operation to generalize; summing
several such differences does not itself bound their common divisor.
The existing full interval/cylinder return cover remains a live
alternative, with its finite first tests and uniform gap unchanged.

The [[theory/g0_cycles/L13061_paired_rational_period_superposition/evidence/_index|exact
repair evidence]] reconstructs every stated control from its public
recipe. No estimate here is inferred from a longer census.


## Separated differences and retained conductor content

The [[research/g0_cycles/paired_input_cylinders/window_lifts/separation_limits|multi-arc
composition identity and rotation-denominator formulas]] extend the
localized comparison algebra. Recutting one comparison gives a redundant
congruence, but the exact rotation differences still retain ordinary
admission: on a mixed paired word, integral adjacent differences at two
unequal block types force denominator one. A bound on prefix-spacing
counts is therefore not a barrier to all exact multi-arc arithmetic.
The arbitrary-word gcd estimate and ordinary zero return remain open.
