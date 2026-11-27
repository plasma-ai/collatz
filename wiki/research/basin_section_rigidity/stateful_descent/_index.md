---
name: research/basin_section_rigidity/stateful_descent
desc: A stateful exact descent policy, reflection certificates, failed packet compensation, and the open global capture condition equivalent to convergence.
tags: []
sources: []
created: 2026-10-26T09:13:12Z
updated: 2026-10-28T01:47:14Z
---

# research/basin_section_rigidity/stateful_descent

[[research/basin_section_rigidity/_index|..]]

[[research/basin_section_rigidity/stateful_descent/capture|capture]]: An exact earliest-merge oracle distinguishes unrestricted guarded capture from a finite policy, and height tests isolate the missing global bound.

[[research/basin_section_rigidity/stateful_descent/evidence/_index|evidence/]]: Exact finite policy replay, packet counterexamples, complete height-window components, native basins, and unrestricted earliest-merge tests.

[[research/basin_section_rigidity/stateful_descent/recursive_capture/_index|recursive_capture/]]: Original-preserving recursive capture with complete inner searches and unresolved outer selection.

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|shadow_grammar/]]: Exact recursive inverse compression, capture families, and the still-open selection of forward meetings for one fixed original index.

***

## Target and complete sketch

The target is convergence of every positive integer under the $3x+1$
shortcut $T$. For its bad-set indicator $b$, put $g(n)=b(3n+2)$.
The faithful first-return map is

$$S(n)=\begin{cases}
(3n+1)/2&n\text{ odd},\\
3n/4&n\equiv0\pmod4,\\
(n-2)/4&n\equiv2\pmod4.
\end{cases}$$

The [[research/basin_section_rigidity/guarded_repair|first-return reduction]]
proves that every positive $T$ orbit enters this section and that
$g(0)=b(1)=0$. The complete inverse branches are
$P(y)=4y+2$, $U(y)=4y/3$ when $3\mid y$, and
$V(y)=(2y-1)/3$ when $y\equiv2\pmod3$.

A certificate for $n>0$ is a finite guarded path to some $0\leq m<n$.
Cancelling an inverse step followed by a forward step gives the normal
form $S^i(n)=S^j(m)$. If certificates exist for every positive $n$,
strong induction shows that every $S$ orbit reaches 0: the smaller
orbit reaches 0 by induction, and the common future puts $n$ in its
basin. Conversely convergence supplies a forward certificate. The
complete sketch is therefore:

1. **Held:** construct exact guarded paths with integer endpoints.
2. **Open:** prove that every positive index receives a smaller endpoint
   after finitely many forward excursions and inverse probes.
3. **Held:** apply the strong-induction consumer and faithful return map.

The hardest open link is equivalent to the target, not a strictly weaker
keystone. An excursion bound alone would leave a possible positive cycle
unexcluded; the required conclusion is capture of the component of 0.

## Stateful policy and local successes

The policy $\Pi$ scans $x=S^t(n)$, retaining $t$, the incoming branch,
and the prospective certificate. Its exact definition is in
[[theory/models_computation/L5057_delayed_packet_compensation_failure/_proof|L5057's
probe specification]]. It tries forward descent F, a non-retracing V
predecessor, the reflection R, and a maximal guarded block B of the form
$U^kV^r$. Failed probes do not change the forward state.

The [[theory/models_computation/L5054_odd_run_reflection/_index|odd-run
reflection]] handles every odd start whose first even peak is
$2\pmod4$, sending it to $(n-1)/2$. For other odd starts it pairs upwards
with $2n+1$. Put $\Psi(n)=(n+1)(3/2)^{v_2(n+1)}$. An odd step preserves
$\Psi$, and a descending reflection divides it by three. Even-to-odd
re-entry can increase it, but need not: $S(6)=1$ lowers it from 7 to 3.

| Start | Probe and spine time | Forward steps, then inverse word | Smaller endpoint |
| --- | --- | --- | --- |
| 6 | B at 0 | 0, $UV^2$ | 3 |
| 15 | B at 0 | 0, $UV$ | 13 |
| 24 | B at 0 | 0, $UV$ | 21 |
| 135 | R at 0 | 4, $UV^2$ | 67 |
| 1215 | R at 0 | 7, $UV^5$ | 607 |
| 3 | F at 4 | 4, empty word | 1 |
| 4 | F at 1 | 1, empty word | 3 |
| 27 | R at 0 | 3, $UV$ | 13 |
| 79743 | R at 51 | 53, $U$ | 44344 |

For every $n\equiv6\pmod9$, $UV$ ends at $(8n-3)/9<n$; a longer
maximal V block can do better. The increasing blocks $135\to213$ and
$1215\to2275$ are rejected, while reflection supplies the tabled
certificates. At 3, the policy moves along its forward spine and cannot
adopt the greedy $3\to4\to3$ inverse/forward detour.

Let $\tau(n)$ be the first accepting spine time, with infinity if none
exists. Forward descent is a probe, so $\tau(n)\leq\sigma(n)$ when
the ordinary stopping time is finite. Hence universal termination of
$\Pi$ is exactly equivalent to convergence, by the consumer above.
Path replay and cancellation memory prove correctness of an output;
they do not prove that an output appears.

## Compensation failures and a tested repair

[[theory/models_computation/L5057_delayed_packet_compensation_failure/_index|L5057]]
provides an infinite family with arbitrarily many consecutive upward
cases while $\Psi(n)/n<38/25$. For $n=8^r q-3$, with $q=12$ for odd
$r$ and 60 for even $r$, the repeated branch packet is
$Q(x)=(9x+3)/8$. There is no output before $2r$. The next reflection
fails numerical compensation from $r=6$, and potential compensation
from $r=10$:

| $r$ | $n$ | Next reflection endpoint |
| --- | ---: | ---: |
| 5 | 393213 | 354292 |
| 6 | 15728637 | 15943228 |
| 10 | 64424509437 | 104603532028 |

A substantive repair prices the whole repeated packet using
$\Xi(x)=(x+3)(9/8)^{\lfloor v_2(x+3)/3\rfloor}$ and
$\Rho=\max(\Psi,\Xi)$. The packet preserves $\Xi$ exactly.
The delayed-packet construction in L5057 nevertheless gives an $ooUU$
stem reaching a large packet, with the original valuations fixed at
$(v_2(n+1),v_3(n),v_2(n+3))=(2,0,1)$. Its packet charge divided by
$\Rho(n)$ exceeds $(9/16)(9/8)^r$ before any successful probe.
For $r=10$, $n=132348621859$ reaches packet entry $167503724541$;
the initial rank is $297784399185$ and the new packet charge is
$543938366556$.

The [[theory/models_computation/L5055_bounded_depth_rank_excursion/_index|walk-covering
lemma]] makes the scope precise. A rank $\Phi\geq\mathrm{id}$ with
uniformly bounded descent distance $D$ bounds every forward excursion by
$4^D(\Phi(n)+1)$. Thus no rank dominated by a fixed multiple of
$\Psi$ has that property. The delayed-packet family also excludes
$\Phi\leq G\Rho$ for fixed $G$: its later forward packet height
divided by $\Rho(n)$ is unbounded. These statements do not refute all
arithmetic ranks or unbounded-distance policies.

## Unrestricted repair and height budget

The [[research/basin_section_rigidity/stateful_descent/capture|complete
smaller-orbit search]] permits arbitrary inverse suffixes and computes
the exact earliest merge with any smaller index in a finite certified
range. Its open link is an arithmetic theorem forcing a new orbit into
the union of all smaller orbits. The packet family refutes a uniform
run bound for $\Pi$; it does not refute such a bound for this stronger
search.

An unbounded inverse-tail repair is supplied by
[[theory/models_computation/L5820_packet_shadow_reset/_index|the guarded
packet shadow reset]]. For x=953 mod 1024 it gives a literal co-orbit
endpoint H(x)=(3x+5)/4, with H(x)+1=3(x+3)/4. This transfers the
packet's growing ternary valuation to an inverse V tail. In particular,
every r=20 mod 32 in the family 60*8^r-3 captures 20*4^r-1 below its
unchanged original index. A compatible delayed-stem family has the same
property with fixed initial valuations. The guards leave a complement;
no terminating selector covering that complement is proved.

The [[theory/models_computation/L5823_dyadic_reset_spectrum/_index|complete
dyadic head recurrence]] removes the inverse-head cutoff for this optional
reset. The reduced binary denominator strictly decreases on each recursive
branch. Its attainable cost sets have genuine gaps at unbounded denominator
exponents, and a legal division branch can fail while the expanding $P$
branch succeeds. Extrema and greedy division alone therefore cannot replace
the full recurrence. This local termination result supplies no universal
paying-prefix theorem.

The [[theory/models_computation/L5821_center_reset_obstruction/_index|reset
count obstruction]] shows that reset-only coverage is false even with
unbounded heads. The terminal count $I=B-2A$ rules out every paying reset
to center $-1$ from any nonpositive dyadic reference at original index
$13$. At $135135$ it also excludes every fixed-reference $-3$ reset,
although the unrestricted certificate with owner $84717$ exists.

The [[theory/models_computation/L5822_ranked_inverse_budget/_index|ranked
inverse-budget query]] retains threshold acceptance before a prescribed
center is reached. At remaining $U/V$ budget $K$ and actual state $y$,
it prunes when $(y+1)2^K>n3^K$; otherwise the natural lexicographic rank
$(K,n3^K-(y+1)2^K)$ terminates the complete query with no separate
$P$-depth cutoff. Once all smaller starts are certified, a finite budget
from their complete trajectories makes this query exactly the complete
smaller-orbit union. The rank controls one inverse query, not the outer
forward orbit; universal capture remains open.

The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive shadow grammar]]
extends the local construction with the zero-charge -3,-4 inverse cycle,
exact within-reserve minima, and a complete boundary window for words
crossing that reserve. It supplies guarded infinite packet and delayed-stem
families. Full saturation and fixed packet-exit selection both fail; the
remaining obligation is to force a useful forward meeting while preserving
the original threshold. The boundary-window rank terminates the inner
query and supplies no decrease for that outer selection.

[[theory/models_computation/L5056_guarded_descent_height_barrier/_index|L5056]]
uses the inverse affine budget $\theta=(c+2/3)/a$ to control all inverse
words inside a height window. For odd $n$, every descent path has maximum
at least $\min((3/2)^h(n+1)-1,v_3(n)n/6)$, where $h=v_2(n+1)$.
Explicit CRT case-A families attain the first odd-run peak as their exact
minimum descent height, with unbounded height-to-start ratio. This is a
lower bound on certificates, not the missing upper capture bound.

## Analytic interface and controls

The [[research/basin_section_rigidity/section_span|analytic sketch]] still
requires finite dimension of the exact joint section span. With
$n=2^h(4a+q_A)-1$ in the descending reflection cylinder, the two
original-$b$ sections both forward-normalize to

$$\left(3^{h+1},\frac{3^{h+1}q_A-1}{4}\right),\qquad
q_A=1\ (h\text{ odd}),\quad q_A=3\ (h\text{ even}).$$

The reflection therefore provides no additional normalized section
relation and does not create a second Mahler equation. The finite-span
supplier remains open and target-equivalent with the retained consumers.

All four native controls remain nonzero and vanish at 1. In the original
coordinate, the plus reflection condition
$T_+^{v_2(x+1)}(x)\equiv2\pmod4$ would imply $b(2x+1)=b(x)$.
Complete native trajectories give the following failures:

| Native basin | $x$ and its cycle minimum | $2x+1$ and its cycle minimum |
| --- | --- | --- |
| $3x-1$, basin 5 | 2, 1 | 5, 5 |
| $3x-1$, basin 17 | 10, 5 | 21, 17 |
| $5x+1$, basin 13 | 2, 1 | 5, 13 |
| $5x+1$, basin 17 | 137, 1 | 275, 17 |

Their missing hypothesis is the literal plus-map coefficient and return
equation. Unknown trajectories are never labeled zero. Every operator,
CRT construction, inverse guard, and smaller-orbit certificate acts on an
individual positive integer; no smoothing or density quotient is used.

## Standing and post-mortem

The global termination/capture condition remains open. L5054--L5057 have
author-recorded proofs at tier 0. The local policy repairs the explicit
fixture failures, but successive packet growth defeats both tested
compensation ranks. The unrestricted search removes the finite probe
restriction, yet lacks an arithmetic capture theorem. The height budget
closes a lower-bound question without supplying that theorem.

No credible supplier of global capture is provided by these repairs.
A longer finite probe list, a larger census, or another fixed list of
packets has no demonstrated implication to the target. A successor needs
a new supplier of capture or a different mechanism using the structure
of the complete smaller-orbit union. That is an exact missing input, not
a claim that every possible rank or arithmetic construction is impossible.
