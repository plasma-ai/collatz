---
name: research/basin_section_rigidity/stateful_descent/shadow_grammar
desc: Exact recursive inverse compression, capture families, and the still-open selection of forward meetings for one fixed original index.
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T19:45:13Z
---

# research/basin_section_rigidity/stateful_descent/shadow_grammar

[[research/basin_section_rigidity/stateful_descent/_index|..]]

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/evidence/_index|evidence/]]: Exact revival identities, complete dyadic reset-head tests through 48 bits, and literal descents for 4000 packet members.

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/_index|exact_cofactors/]]: Exact cofactor precision, nonzero-defect captures and an open rough-unit excursion rank.

***

## Target and full argument

The target is convergence of every positive integer under the literal
$3x+1$ shortcut. The
[[research/basin_section_rigidity/stateful_descent/_index|faithful index map]]
is $S(n)=(3n+1)/2$ for odd n, $3n/4$ for $4\mid n$, and $(n-2)/4$
for $n=2\pmod4$. Write these branches o,u,p. Its inverse letters are
$P(y)=4y+2$, $U(y)=4y/3$ when $3\mid y$, and $V(y)=(2y-1)/3$ when
$y=2\pmod3$. Words act from left to right.

A derivation preserves one original positive integer n. Its forward state
is $x=S^t(n)$; an inverse probe has its own state and all of its exact guards.
Acceptance means a literal nonnegative integer $m<n$ with
$S^j(m)=x$. Failed probes do not replace the forward state or the threshold.
The whole argument has the following standing.

1. **Proved, conditional consumer:** if every positive n has such a
   certificate, strong induction makes every S orbit reach 0. The faithful
   section then makes every positive shortcut orbit reach 1. Conversely,
   convergence supplies certificates. The universal capture assertion is
   equivalent to the target; no strictly weaker keystone is claimed.
2. **Proved, exact local query:**
   [[theory/models_computation/L5822_ranked_inverse_budget/_index|L5822]]
   decides all inverse words with at most K U/V letters and unrestricted
   P depth. Acceptance is tested first; otherwise it prunes at
   $(y+1)2^K>n3^K$ and uses the natural lexicographic rank
   $(K,n3^K-(y+1)2^K)$. Both legal division and P branches are retained.
3. **Proved, conditional calibration:** once every start below n is known
   to converge, their complete trajectories form a finite union. Taking
   K to be the largest o/u count of those trajectories makes the query
   decide membership in that whole union. This uses no convergence
   assumption about n.
4. **Proved, recursive compression:** the negative reserve theorem and
   boundary window below preserve the complete inverse minimum. They
   shorten arbitrarily long cycle prefixes and retain the competitive
   branches that cross the shadow reserve.
5. **Open [GAP 1]:** force some forward meeting of each original into the
   complete smaller-orbit union. The query can reject a meeting completely;
   that does not bound the number of successive rejected meetings.
6. **Open [GAP 2]:** give a well-founded measure for selected outer
   productions that implement step 5. The inverse query rank and negative
   potential terminate local computations only.

This distinguishes a complete, terminating inner grammar from a theorem
that its outer recursion covers every original.

## Exact negative tails and the repaired production

The
[[theory/models_computation/L5825_cycle_shadow_capture/_proof|general reset transfer]]
also retains the optional -1 production. With an actual forward word F,
shadow F(0), a valid head G to -1, and beta=v3(n), consuming the remaining
reserve gives $m+1=n(2/3)^\beta2^{c_G-c_F}$, where c=b-a.
For a packet shadow f(-3), the corresponding formula is
$m+1=(q/3^{v_3(q)})2^{2r+v_3(q)+c_G-c_f}$.
These are exact guarded identities, conditional on the head existing;
they supply neither global head coverage nor outer termination.

For an inverse word put $a=\#U+\#V$, $b=2\#P+2\#U+\#V$ and
$s=2b-3a$. Its multiplier is $2^b/3^a$. For a negative integer shadow
$c\leq-3$, let $v=-(c+1)\geq2$. The potential
$W=v(2/3)^s$ is nonincreasing on every inverse step. Every P, and every
U away from v=2, reduces it by a fixed factor at most 14/15. The
exception is the zero-charge cycle $-3\xrightarrow{U}-4\xrightarrow{V}-3$.

[[theory/models_computation/L5824_negative_reserve_minima/_index|L5824]]
therefore bounds every reduced negative tail with a bounded final charge,
without an a priori bound on intermediate charge. It also proves exact
within-reserve minima. If $3^K\mid Y+3$, the complete minimum at budget K
is attained by $(UV)^{\lfloor K/2\rfloor}$. The analogous -4 formula is
attained by $V(UV)^{\lfloor(K-1)/2\rfloor}$ when K>=1.
These are comparisons on a negative inverse tree, not assumptions of native
negative convergence.

For a packet $n=q8^r-3$ with $q=4\pmod8$,
$x=q9^r-3=S^{2r}(n)$. Let f be its actual post-packet prefix and G a
guarded head taking the propagated shadow $f(-3)$ to -3. Write their
counts $(a_f,b_f)$ and $(a_G,b_G)$, and put

$$d=\left\lfloor\frac{v_3(q)+a_f-a_G}{2}\right\rfloor,
\qquad k=r+d.$$

When the available reserve permits G and k>=0, appending $(UV)^k$ gives

$$\frac{m+3}{n+3}
=2^{b_G-b_f+3d}3^{a_f-a_G-2d}.$$

If this ratio is less than one, the word is a literal capture of the same
original. The proof and exact guards are in
[[theory/models_computation/L5825_cycle_shadow_capture/_index|L5825]].
They give, among other families:

| Original and exponent class | Forward head f | Inverse head G | Smaller endpoint |
| --- | --- | --- | --- |
| $60\cdot8^r-3$, $r=4\pmod{32}$ | opoupp | VPPVU | $15\cdot8^r-3$ |
| $12\cdot8^r-3$, $r=1\pmod8$ | opooop | UVVP | $8^{r+1}-3$ |
| $12\cdot8^r-3$, $r=0\pmod{128}$, r>=128 | opooupop | $U^5$ | $3\cdot8^r-3$ |

The same first production handles the delayed originals
$a=(64q8^r-237)/81$ at q=199740 and $r=4\pmod{288}$, with
$S^4(a)=q8^r-3$ and fixed initial valuations $(2,0,1)$.
The threshold remains a throughout that construction.

For each fixed q and fixed post-packet prefix, the negative-tail theorem
also classifies possible long within-reserve captures: a first integer
shadow at -1 or on the -3,-4 cycle is necessary for success at unbounded
r. The
[[theory/models_computation/L5824_negative_reserve_minima/_proof|fixed-prefix consequence]]
retains the argument including arbitrarily many P letters and the case of
stopping before the first integer shadow. Its constants depend on the
prefix. It provides no uniform conclusion when that prefix grows with r.

## Boundary windows retain the missing actual branches

For $F_L(Y)$ the complete minimum at U/V budget L,
[[theory/models_computation/L5827_reserve_boundary_window/_index|L5827]]
proves a computable window. Given e>=1 and K>=e+3 with $3^K\mid Y+3$,
there is an explicitly computed parity-compatible H depending only on e
and K mod2 such that, when K>H,

$$F_{K+e}(Y)=F_{H+e}\big((UV)^{(K-H)/2}(Y)\big).$$

The proof bounds the final charge of every improving word and cuts it at
the K-th division. A finite complete enumeration of negative endpoints
then bounds its noncycle head. The remainder uses actual integer guards;
the post-reserve unit is retained. No negative-orbit convergence premise
enters the enumeration. The local recursion decreases K to this finite
frontier, after which L5822 terminates the literal query.

For e=1,...,12 the pairs (H for even K, H for odd K) are

```text
(0,1), (2,1), (2,1), (2,1), (2,1), (2,3),
(4,3), (4,5), (10,11), (12,11), (12,11), (12,11).
```

Replacing the retained window by full saturation is false.
[[theory/models_computation/L5828_reserve_crossing_packets/_index|L5828]]
gives actual packet captures on the progressions r=816 mod1458 for q=12
and r=147 mod13122 for q=60. They use respectively eight and ten divisions
beyond the initial reserve. Their endpoints are

$$m=\frac{16384n-1251}{19683},\qquad
m=\frac{131072n+34821}{177147}.$$

The first extra division is valid for the actual integer while invalid for
its integer shadow. A complete slope exclusion proves that full saturation
loses these captures throughout the progressions. Four exact minimum
comparisons also show that the odd windows H=5 at e=8 and H=11 at e=10
cannot be shortened by two in a generally valid rule. Those sharpness
examples are finite; absolute minimality throughout either progression is
not asserted.

## Which proposed suppliers fail

An arbitrarily long odd run can be kept symbolically.
[[theory/models_computation/L5833_symbolic_odd_run_capture/_index|L5833]]
starts from an actual prefix f=op o^t g and a guarded dyadic head H
from g(0) to 0 in the coordinate v=-(z+1). With
$d=(b_H-a_H)-(b_g-a_g)$ and $T=t+a_g-a_H\geq0$, the head
$H V^T$ leaves the fixed dyadic value $2^{d-1}$. A valid finish J
to 2 pays whenever $2d+\operatorname{ch}(J)<3$ and its remaining
reserve is available. The finite query depends on g, not on the
unbounded length t. Its finishes must be tested: more trits in H
need not leave a dyadic value that has any finishing head.

For q=12, put h=v2(r+1) and u=(r+1)/2^h. Every exponent with
$(-1)^h u=3\pmod4$ is captured at $8^{r+1}-3$. For q=60 every
odd r is captured at $40\,8^r-3$. An infinite u-ending repair is
$r=2^h-1$, $h=42\pmod{128}$, with endpoint $4\,8^r-3$.
The q=60 rule also pays the original delayed stems
$(64\cdot60\,8^r-237)/81$ for $r=5\pmod{18}$.

Actual unit guards can coexist with arbitrarily long prescribed binary
prefixes. The
[[theory/models_computation/L5832_binary_dense_packet_captures/_index|binary-dense capture families]]
give the fixed inverse word PVPV^6 at every q=12, r=13 mod162, and
forward (ou)^3 followed by inverse PVPPPVVVVUUV^11 at every q=60,
r=33404 mod39366. Their exponent classes meet every binary cylinder
of odd and even exponents respectively. Thus a restriction on the
post-packet binary itinerary alone cannot exclude these actual captures.
The ternary complement is still open; binary density is not coverage.

The same distinction persists after the first long run.
[[theory/models_computation/L5834_nested_run_crossing_capture/_index|L5834]]
gives the direct inverse word PVPVVUVVVVV for q=12,
$r=249\pmod{1458}$, and a second crossing after five packets for
$r=2302755\pmod{28697814}$. Their endpoints are

$$m=\frac{16384n-9795}{19683},\qquad
m=\frac{268435456n+61238967}{387420489}.$$

On $r=2^h-1$ these include respectively $h=70\pmod{486}$ and
$h=1257892\pmod{9565938}$. Each class meets every binary congruence
class of even h. In particular either actual capture can coexist with
an arbitrarily long first and second odd run. The first word requires
U and P in its post-reserve tail; restricting those tails to V runs
would lose it.

| Proposed link | Exact failure | Required repair |
| --- | --- | --- |
| Only -1 heads can pay a long packet | False: the cycle-head families above pay uniformly | Retain the -3,-4 cycle |
| These two maximal reset types cover every original | False at every forward depth for $n=393213=12\cdot8^5-3$, by [[theory/models_computation/L5826_two_center_capture_obstruction/_index|L5826]] | Accept ordinary smaller endpoints; its explicit certificate uses op then U after the packet |
| Force the within-reserve minimum before every later query | False even with unlimited later depth: UV sends 717 to 637, whose least ancestor is 637; another branch of 717 reaches 223 | Keep a sufficient branch frontier; the finite-budget window does this |
| Increase only inverse budget at the packet exit | False: no inverse word from the exit 105 of original 93 reaches a value below 93 | Advance the forward spine; the first smaller-union meeting is at 39 |
| A finite list of fixed mixed binary/ternary words covers all large integers | False at the mixed point (-1,1), with arbitrarily large CRT representatives | Allow productions whose lengths grow; nearby reflection certificates do |
| A finite cover by the specific -1-reset cylinders covers each packet family | False at explicit points of the two packet closures | Change the production type; this does not exclude every recursive grammar |
| The inverse potential supplies an outer forward rank | False: a forward ou sends $v>2$ to $(9v-2)/8>v$ with zero doubled charge | Prove a different rank for selected forward transitions |

The unlimited-depth selector exclusions are
[[theory/models_computation/L5831_inverse_selector_failures/_index|L5831]].
The fixed-word obstruction and its nearby integer witnesses are
[[theory/models_computation/L5829_mixed_guard_cover_barrier/_index|L5829]].
The scoped reset-cylinder obstruction is
[[theory/models_computation/L5830_reset_cylinder_cover_obstruction/_index|L5830]].
None refutes the unrestricted capture target or licenses a divergent-orbit
label for an unresolved query.

## Revival identity and finite first tests

If $\alpha_t$ is the multiplier of a post-packet forward prefix and
$w_t=f_t(-3)+1$, direct iteration gives

$$\frac{w_t}{\alpha_t}=-2+
\sum_{\substack{s\leq t\\\text{letter }s\text{ is }u\text{ or }p}}
\frac1{4\alpha_s}.$$

At any u/p step, $\alpha_s\leq1/8$ suffices for revival $w_s\geq0$.
An unspecified constant-factor contraction does not: the actual op cylinder
has $f(x)=(3x-3)/8$ but $f(-3)+1=-1/2$.

The retained diagnostic scans at most 48 post-packet binary bits for each
q=12,60 and r=1,...,2000. It computes the minimum reset-head cost at every
scanned dyadic shadow, then checks the actual budget and literal endpoint.
Every observed collision in this domain yields a paying certificate.

| q | Members | Revived by the bit limit | Reset collision and payment by the limit | Largest depth to ordinary descent after the packet |
| --- | ---: | ---: | ---: | ---: |
| 12 | 2000 | 1977 | 1163 | 1303 |
| 60 | 2000 | 2000 | 1223 | 1320 |

All 4000 originals separately reach a value below themselves in the stated
forward diagnostic. This is finite evidence only. A window miss is not an
all-depth obstruction; the latter at 393213 has its separate count proof.

The head recurrence uses $w=0$, or, at reduced denominator $2^d$,
$1/4\leq w\leq(3/2)^{d-2}/4$. These bounds follow because the first
nonzero formal forward image of w=0 is 1/4, all later images remain at
least 1/4, and two o steps dominate either two-bit branch there. Outside
that cloud there is no reset head. Within it, denominator descent considers
every legal U,V and P choice. The test retains the exact failure domain;
no average or density supplies missing coverage.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/shadow_grammar/evidence/main.py
```

## Remaining link and next attack

The complete smaller-orbit consumer and inverse query remain conditional on a
meeting. Exact analytic closure and valuation-only run control fail; the
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/_index|exact-cofactor argument]]
retains their quantified failures, the one-sixth production, and the
same-class owner 61 capture missed by equal-potential tests.

The live rank candidate uses actual factorization x+3=w2^L3^K and the weight
W=2L+3K. The faithful boundary grammar compresses complete packets and retains
the whole rough unit w. Direct equal-unit transitions are classified, and
retained offsets constrain two boundary rows with arbitrarily many intervening
packets. The missing inputs are return from larger rough units and strict
weight decrease upon a same-unit return. Both remain open. Their finite tests
do not supply an oracle or an arithmetic proof of outer termination.

The full inverse frontier and actual-unit alternatives remain available;
the new grammar does not justify deleting them. Every move still carries the
unchanged original threshold. The related
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/even_budget_grammar|even-budget predecessor grammar]]
also requires global strict improvement beyond its exact local minimum.

## Integrality, controls and standing

Every accepted word acts on one unchanged positive original and ends at a
real smaller nonnegative integer. Formal shadows and mixed-adic points are
used for exact guards or obstructions, never as capture endpoints. Smaller
trajectories enter an oracle only after their convergence is independently
available at that induction stage or explicitly verified in a finite test.

The production UV sends index 6 to 5, identifying plus-section values 20
and 17. Their completed native trajectories instead have cycle minima 5
and 17 for $3x-1$, and 13 and 17 for $5x+1$. Thus the literal plus-map
section identity fails in both native controls. Neither generic search nor
the induction consumer alone distinguishes those maps.

All listed proofs are author-recorded at tier 0. No proof of the whole
target, independent acceptance, or strictly weaker keystone is claimed.
The exact reserve theorem and boundary-window theorem are the load-bearing
local statements for any continuation using this construction.
