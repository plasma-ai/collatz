---
name: theory/models_computation/pair_trace/L6044_conditioned_rung_hazard/_refutation
desc: "A common all-odd survivor set inside a ternary cylinder is released by a complete unequal-count head, disproving even history-conditioned inverse-square hazards."
tags: []
sources: []
created: 2026-10-27T19:01:16Z
updated: 2026-10-27T19:01:16Z
---

# theory/models_computation/pair_trace/L6044_conditioned_rung_hazard/_refutation

## All-odd boundaries

Expose $j$ inverse odd operations at a prefix $1^j$, synchronizing
with the original word. With $D=2^\delta$, write the candidate state
as $Dn+h$. Each further original gap is zero, so the discrepancy rule is

\[
 \delta'=\delta+f,\qquad
 h'=(2^{f+1}h+2^{\delta'}-1)/3,\qquad f\geq0.
\]

Retain a transition only when its numerator is divisible by three.
Starting from $(0,0)$, induction gives $\delta\geq0$, $0\leq h<D$,
and odd $h$ when $\delta>0$. At zero discrepancy the state is the
original one. A higher-count gain therefore requires
$K(Dn+h)>D$ at some reachable state. A low-count gain is excluded by
L6038, or directly by the all-odd slope comparison. Leading candidate
zeros belong to the unexposed head, so none are omitted.

Because $\delta$ never decreases, closure of this recurrence with
$\delta\leq b$ is a complete finite computation, not a truncation in
word length. At $b=6$ its states are exactly

\[
 (0,0),(2,1),(4,5),(5,17),(6,21),(6,35).
\]

At the positive integer coordinate $n=60$, a boundary gain would have
positive source $m<(Dn+h)/D<61$. The complete orbits of $1,\ldots,60$
have maximum 4616 and end in the attenuating cycle $1,2$. The evidence
checks no clock greater than $D$ at the five noninitial boundaries
above. For $\delta\geq7$, $Dn+h\geq7680>4616$. At $n=60$ itself,
no inverse odd is legal, so $K(60)=1$. Thus 60 survives every all-odd
prefix, at all incoming counts and lengths.

## Conditional first-crossing bound

Let $H=\{n:n=60\pmod{81}\}$. Conditional on $H$, each $Dn+h$
is Haar on its residue $q=D60+h\pmod{81}$. No guarded head with
at most four odd steps has clock greater than $D$ on that cylinder:
otherwise it would also give a gain at the positive integer $D60+h$,
contradicting the preceding finite-source proof.

For a fixed residue $q\pmod{3^k}$ define $B_k(q)$ as the sum of
squared clocks over all inverse prefixes ending at their $k$-th odd
operation and obeying that residue. Then $B_0=1$ and

\[
 B_k(q)=\sum_{f\geq0,\ 3\mid 2^{f+1}q-1}
       \frac9{4^{f+1}}\,
       B_{k-1}\left(\frac{2^{f+1}q-1}{3}\bmod3^{k-1}\right).
\]

The residue pattern has period $2\cdot3^{k-1}$ in $f$, so a finite
sum and its geometric factor compute this rational number exactly.
Also $B_k(q)\leq3^k$, by summing over all gap choices without guards.
After the fourth odd inverse operation the remaining coordinate is
Haar. Since a first gain cannot have occurred earlier, the
[[theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/_index|unconditional tail bound applied to that remaining coordinate]]
and a union bound give

\[
 \mu(K(Dn+h)>D\mid H)\leq B_4(D60+h)/D^2.
\]

This is a bound after the complete conditioned conductor has been
consumed. Applying the unconditional tail directly at $Dn+h$ would
not be justified.

The complete closure through $\delta=16$ has 331 states, including
the initial one. The evidence sums their bounds exactly. At larger
$\delta$, allowing every positive odd $h<D$ and using $B_4\leq81$
gives the tail bound $81/2^{17}$. The exact finite sum plus this tail
is strictly less than $3/256$. Hence there is one measurable set
$H_*\subset H$ such that

\[
 \mu(H_*\mid H)>253/256
\]

and every point in $H_*$ survives every all-odd prefix. This is a
common countable union bound over all words $1^j$, with no independence
claim. The computable finite closure and rational inequality are the
only finite certification in this measure argument.

## Delayed release and the full guard

Put $y=F_{1^d0}(n)$ and $u=4y+1$. Then

\[
 y=((3/2)^d(n+1)-1)/2,\qquad
 u+1=2(3/2)^d(n+1).
\]

The $d$ all-odd inverse operations from $u$ reach $z=2n+1$.
The five-symbol head $a=11110$ has count four and carry 65. It is
fully guarded at $z$ when $n=60\pmod{81}$, and its source is

\[
 m=\frac{32z-65}{81}=\frac{64n-33}{81}.
\]

The whole incoming word into $F_{1^d01}(n)$ is
$v=11110\,1^{d+1}00$. Its relative clock is $81/64>1$.
This is the complete $3^{d+5}$ endpoint guard, not merely the local
$3^4$ condition: the exposed $d$ inverse odd operations and the last
rung-to-orbit odd operation are integral identities, and the only
remaining divisor is exactly 81 above.

For $d\geq2$, appending zero to $1^d$ creates no gain on $H_*$.
Indeed $y=1\pmod3$ has no odd inverse; thus
$K(y)=\max(1,K(2y)/2)$, and its original clock $(3/2)^d/2$ is
at least one. The next symbol one releases the displayed head. Every
point of $H_*$ belongs to $E_d$, so

\[
 \mu(E_d\mid S_d)\geq\mu(H_*)>\frac{253}{81\cdot256}.
\]

At this rung $A_{d+1}=(3/2)^d/2$, giving
$\theta_d=4A_{d+1}=2(3/2)^d\to\infty$. The proposed uniform
inverse-square estimate is therefore impossible, even conditional on
all prior survival. The exact coordinate 60 also survives the appended
zero and releases at the next one.

For an actual integer example, solve the full binary parity cylinder
of $1^d01$ together with $n=60\pmod{81}$ by CRT. Its source
$(64n-33)/81$ is a smaller positive integer. The evidence replays both
actual paths for several $d$, including $d=32$. It does not assert
that those CRT lifts lie in $H_*$ or that their first gain is at the
release time.

## Scope and controls

The event measures concern an independent ternary coordinate and prescribed
formal binary words. They do not decide the actual binary word of any
fixed positive integer. In particular, the fixed coordinate 60 is even.
The squared-clock tail used after the conductor uses the three-map
probability flow; multiplier five does not have that flow. The explicit
$2n+1$ head identity fails for five already modulo five. Reflection
transports the three-map identities to the minus map but gives no
convergence conclusion. Neither the original annular starts and weights
nor their stopped cutoff are changed by this counterexample.
