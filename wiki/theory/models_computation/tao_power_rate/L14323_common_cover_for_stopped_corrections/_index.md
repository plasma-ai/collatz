---
name: theory/models_computation/tao_power_rate/L14323_common_cover_for_stopped_corrections
desc: |
  For 3<=R<=B the corrections at first exits and internal cycles
  together occupy O(R/sqrt(ln R)) cells of width 1/R. Each group
  of reciprocal mass comparable to ln B needs this order at
  every such resolution. The estimate allows such groups
  outside the ordinary cycle.
tags: []
sources: []
id: L14323
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2. For integer
  B>=3 and 1<=x<=B label x by its first site y above B, or if
  none by the least site y on its eventual cycle, including 1.
  Let t be the first visit to y, possibly zero, J the number
  of odd departures before t and D(x)=x 3^J/(2^t y). A group
  is the entire set of starts in [1,B] with one label.
  Put w(A)=sum_(x in A) 1/x and C_R(A)=#{floor(R D(x)): x in A}.
  For real 3<=R<=B put N_R=R/sqrt(ln R). Then uniformly
  C_R([1,B])=O(N_R). For every epsilon>0 each group G with
  w(G)>=epsilon ln B has C_R(G)>>_epsilon N_R throughout this
  range. At R=ceil(ln B) as B tends to infinity the Shannon
  entropy in nats of floor(R D(x)) for x in any such G with
  probabilities 1/(x w(G)) is ln N_R+O_epsilon(1).
  For some absolute delta>0, any subset A of [1,B] and any
  union I of L>=1 intervals of length 1/R satisfy
  w({x in A: D(x) in I})/ln B << (L/N_R)^delta + ln R/ln B.
  If an unbounded orbit exists, then for all large B the starts
  exiting above B occupy >> N_B cells at R=B. The same holds
  for starts stopping on cycles other than the ordinary one
  if any such cycle exists. The last two lower constants can
  depend on the witnessing orbit. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14031, L14150, L14158, L14169]
created: 2026-12-23T00:37:33Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14323_common_cover_for_stopped_corrections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14323_common_cover_for_stopped_corrections/_proof|_proof]]: Cut at a tilted minimum and count strict arrivals on each
starting octave. Join intervals around the remaining large
minima along their stopped paths. Visitors to a bounded
site supply a full octave estimate even at the finest mesh.

***

**One stopped group carrying a fixed positive share of the
reciprocal mass needs, up to a constant, as many cells as
all the groups together.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. At integer
$B\ge3$ label each $1\le x\le B$ by the first site $y>B$ on
its orbit. If the orbit stays inside, label it by the least
site $y$ of its eventual cycle. This includes $y=1$ for the
ordinary cycle. Stop at the first visit $t\ge0$ to the label,
even when determining that label requires following the path
farther. Let $J_t(x)$ count odd $T^i x$ for $0\le i<t$. Put
$$
 D(x)=\frac{x3^{J_t(x)}}{2^t y},\qquad
 w(A)=\sum_{x\in A}\frac1x,\qquad
 C_R(A)=\#\{\lfloor R D(x)\rfloor:x\in A\}.
$$
A group $G$ consists of **all** starts in $[1,B]$ with one
label. All sets of starts are sets of integers.

For real $3\le R\le B$ let $N_R=R/\sqrt{\ln R}$. Uniformly
in $B,R$ we have
$$
 C_R([1,B])\ll N_R,\qquad
 C_R(G)\gg_\epsilon N_R
       \quad\text{if }w(G)\ge\epsilon\ln B .
$$
The second bound holds simultaneously at all these resolutions
for each such group and any fixed $\epsilon>0$.

For some absolute $\delta>0$, every $A\subseteq[1,B]$ and
every union $I$ of $L\ge1$ intervals of length $1/R$ satisfy
$$
 \frac{1}{\ln B}\sum_{\substack{x\in A\\D(x)\in I}}\frac1x
       \ll (L/N_R)^\delta+\frac{\ln R}{\ln B}.                 \tag{1}
$$
At $R=\lceil\ln B\rceil$ as $B\to\infty$, sample $x$ in
any $G$ with $w(G)\ge\epsilon\ln B$, giving it probability
$1/(x w(G))$. Then
$$
 H(\lfloor R D(x)\rfloor)
    =\ln R-\tfrac12\ln\ln R+O_\epsilon(1),
$$
where $H$ is Shannon entropy in nats.

Let $E_B$ denote the starts with label above $B$, and $P_B$
those with a cycle label other than $1$. For all sufficiently
large $B$, an unbounded orbit implies $C_B(E_B)\gg N_B$,
and an additional cycle implies $C_B(P_B)\gg N_B$.
The lower constants may depend on the witnessing orbit.

## What it says

At the finest resolution, an occupied cell is one integer
$\lfloor B D(x)\rfloor$. Proving $C_B(E_B\cup P_B)=o(N_B)$
along any unbounded sequence of cutoffs would prove convergence
to the ordinary cycle. The ordinary group itself needs order
$N_B$ cells.

## What it does not give

There is no such saving here. A first exit can belong to an
orbit that later visits one. The error $\ln R/\ln B$ in (1)
prevents inferring the lower bound at $R=B$ from mass alone.
For example, the starts through $\lfloor\sqrt B\rfloor$ have
mass at least $(\ln B)/2$ and occupy at most $\sqrt B$ cells.

## Comparison

Among results on inverse sections and corrections, L13826 (2)
gives a null closure for products continued to a cycle minimum
or forever on escape. L14197 gives a Hausdorff gauge at one
ternary address. L14158 and L14169 study visitors at a fixed
target. L13825 measures the entropy of the group label, L14187
counts groups by mass and L14192 transports filtered masses
between cutoffs. Here the grid records a correction within a
group. The common cover includes temporary exits and uses a
single resolution across all labels.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and
argument come from working notes on stopped corrections.
Two separate Astra readers checked the notes independently
of the writer and the card's author. One reconstructed the
bounds and one tested their hypotheses and endpoint cases.
The [proof](_proof.md) derives the estimates and the two
implications from the inputs below, taken at tier 0 without
rederiving their proofs. No independent verification record
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031]]
bounds neighborhoods of unrestricted strict sections in
Section 2, (3) of its proof.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the reciprocal sum on distinct segments by its elementary
occupation estimate.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives positive visitor density at each fixed target prime to three.
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
supplies the uniform strict arrival estimate in (2) of its proof
at tilt $1/16$, including even starts and targets.

## How to verify

Check the centered first moment after the binomial shift, then
the second minimum taken before the first entry through $R$.
In the cover follow one step from a head and check the exit
endpoint separately. For the lower bound keep both finite lists
of sites fixed before bounding the heights between them. The
estimates require no numerical search.

## Roadmap

The cover, lower bounds and entropy estimate are proved.
A smaller order for the grid count on exits or additional
cycles remains open.
