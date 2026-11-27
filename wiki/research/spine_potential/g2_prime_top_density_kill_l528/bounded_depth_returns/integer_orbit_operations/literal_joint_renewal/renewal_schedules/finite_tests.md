---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/finite_tests
desc: "Exact literal schedules, the second-handoff bank, pointwise selection counterexamples, and the global failure of first-pair storage credit."
tags: []
sources: []
created: 2026-10-29T10:43:52Z
updated: 2026-10-29T11:58:38Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/finite_tests

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/_index|schedule sketch]]
uses one original source, every actual intermediate letter, and exact
mixed products. All facts on this page are author-recorded finite results.
The [evidence entry point](evidence/main.py) rebuilds their declared domains
and reconstructs the full $W$ weights, original contents, local contents,
nonzero evaluations and distinct primitive rays from the literal tuples.
No floating comparison supplies a certificate.

Write a tuple $(i,u;j,v;q)$ for original endpoints $i,j$, positive-cycle
donor offsets $u,v$, and common positive conductor $q$. The basis rules
and normalization are those of
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328]].

## A second replacement and the cost of resetting credit

For $n=109777992601182043$ the first descent below $n$ is at 92.
Four literal originals are

| Name | Tuple | Binary deadline |
| --- | --- | --- |
| $F$ | $(70,55;74,61;7)$ | 72 |
| $O$ | $(57,57;66,57;1)$ | 71 |
| $G$ | $(76,53;82,62;3)$ | 85 |
| $H$ | $(89,48;91,53;1)$ | 93 |

Their primitive originals are different. In particular,

$$H=(10768469815377788831553735,62415127427149964919593027),$$

$$Q(H)=\frac{4951760157141521099596496896}{36591798621263876875573381}.$$

Let $R_{60}=N_{60}(F)N_{60}(O)$ and
$R_{70}=N_{70}(G)N_{70}(O)$. The complete bank of endpoints 57 through
91, every donor offset $1$ through its endpoint, and every positive common
conductor with distinct endpoint odd counts has 11980555 occurrences and
912094 distinct nonzero original rays. Check all twelve later full-pd
cuts before 92. Its least pair ratio

$$\left(\frac{R_u}{R_{70}}\right)^2\frac{X_{70}}{X_u}$$

is between $3.076$ and $3.077$, attained at 71. Thus resetting the
budget to the best cut-70 pair fails on this complete declared domain.
Holding $G$ and requiring one genuinely new original gives its minimum
between $3.515$ and $3.516$ at 79, attained by $H$. Requiring both
originals to be outside $\{F,O,G\}$ gives a minimum between $550.899$
and $550.900$ at 90. These are finite pre-floor bank exclusions, not
exclusions of all future endpoints on a source with no descent.

The accumulated credit from 60 instead pays the chain
$FO$ at 60, $GO$ at 70, and $GH$ at 79. For
$\Phi=R/\sqrt X$, the squared ratios to the actual initial $FO$ value are

| Cut | Pair | Squared ratio |
| --- | --- | --- |
| 70 | $GO$ | $(0.007332,0.007333)$ |
| 79 | $GH$ | $(0.025773,0.025774)$ |
| 90 | $GH$ | $(0.878256,0.878257)$ |
| 91 | $GH$ | $(8.413192,8.413193)$ |

Both new original acquisition prices and every intervening pair price
are included. The peak over the displayed chain is between $303.482$
and $303.483$ times $R_{60}$. The first acquisition alone costs between
$84.887$ and $84.888$ times $R_{60}$. The second costs between
$2425.148$ and $2425.149$ times $R_{70}$. Neither maximum nor the
failed reset is silently discarded.

Keeping both $G,H$ at 91 is unnecessary for the one-original schedule.
Keeping only $H$ after a paid switch is the tested repair below.

## Pointwise cheapness does not select a schedule

At $\theta=1/2$, normalize by a squared budget $B$ and write
$j_r(t)=N_t(r)^4/(BX_t)$. A strict overlap switch requires both old
and new $j\leq1$; the correct mixed switch needs only
$j_{old}j_{new}\leq1$ and $j_{new}\leq1$.

On the same source, use just $O,G$ on 63 through 73 and set
$B=\max_t\min(N_t(O)^4/X_t,N_t(G)^4/X_t)$. At least one row is
cheap at every time. At 72 their normalized costs are
$(1,1.593304687\ldots)$; at 73 they are
$(2,0.199163085\ldots)$. The allowed full-pd cuts are
$63,64,65,69,70,71,73$. Exhausting all 128 assignments at these
cuts gives zero strict-overlap schedules but two mixed schedules.
Holding $O$ through 72 and switching to $G$ at 73 has exact squared
mixed charge

$$\frac{4355211278684909118724536414942791987564963828929}
 {6900646923041728134948744928767817447361006796800}<1.$$

Thus strict overlap is a false necessary rule. Paying the actual old
row after solo expiry repairs this example.

Even mixed reachability does not follow from pointwise affordability.
Use only $O,H$ on 69 through 79, with the analogous pointwise $B$.
The costs at 76 are $(1,1.610595686\ldots)$ and at 77 are
$(2,0.201324460\ldots)$. Cut 77 is not an allowed full-pd cut, so the
reachable set empties there despite a cheap row at every time. Raising
the normalized budget level to 4 repairs this finite example; that
level is tested, not claimed optimal. A better structural repair is to
admit the genuinely different literal $G$. The actual incoming $O$
pays its acquisition at 69 with squared charge below $0.000014038$,
and $G$ remains stored through 79 at the unchanged budget. This tests
new provenance as well as price, not merely an all-row minimum.

## Complete finite banks for one-original storage

For each row of the next table, take the endpoint/donor vertices of
the following tuples, pair all vertices with distinct endpoints, and
include every positive common conductor. Deduplicate primitive originals.
Use the first two listed tuples to define $R_{start}$ and
$B_0=R_{start}^2/X_{start}$. All intermediate storage tests use
$N^4\leq B_0X$ and all changes pay their exact common-cut product.

- $109777992601182043$: the four tuples $F,O,G,H$ above, in that order.
- $4194303$: $(28,28;32,23;1)$, $(26,21;33,21;4)$,
  $(47,16;48,18;1)$, $(46,27;48,16;2)$.
- $129999294555010143092735$: $(83,81;87,74;1)$,
  $(77,77;81,76;4)$, $(95,83;99,71;1)$, $(87,81;99,75;5)$.
- Native five, $13$: $(15,5;16,6;2)$ and $(9,9;14,4;2)$,
  with its positive donor cycle and native depth $v_2(3X+1)$.

| Source | Occurrences / rays | Tested storage times | First descent |
| --- | --- | --- | --- |
| $109777992601182043$ | 1077 / 1066 | 60 through 91 | 92 |
| $4194303$ | 506 / 504 | 22 through 53 | 54 |
| $129999294555010143092735$ | 1313 / 1307 | 77 through 99 | 100 |
| Native-five $13$ | 16 / 15 | 7 through 22; failure at 23 | bounded cycle |

The permitted three-map cuts have maximum full-pd depths $3,3,4$,
respectively. The first source has the mixed schedule $O\to G$ at
69, then $G\to H$ at 88, with squared switch charges relative to $B_0$
in $(0.022234,0.022235)$ and $(0.153233,0.153234)$. Storing $H$
alone then covers 91. Both originals of the initial pair have been
replaced by genuinely new ones.

For $4194303$, a mixed switch to $(47,16;48,18;2)$ at 32 covers
the declared horizon. A strict-overlap schedule also uses conductor 6
at 30; these are different originals, not aliases. Every letter through
53 is included, before first descent at 54. The exact least strict-cover
budget ratio is $435310037909127491822761/7986176262496869691703296$.
The bank, starting budget and endpoint descriptors are fixed throughout.

For the large source, store $(87,81;99,75;5)$ initially and switch to
$(95,83;99,71;1)$ at 78. Its endpoint 99 is later than the common cut;
the full reanchored cost at 78 is paid. This does not change the empty
good causal entry-bank facts at 77 and 78.

Exact reachable-set decisions and an independent strict interval-cover
decision give least strict-cover squared budget levels relative to
$B_0$ in $(0.380132,0.380133)$, $(0.054507,0.054508)$ and
$(0.000242237,0.000242238)$ for the three declared positive domains.
Each attains its all-time pointwise lower bound, so it is also the
mixed optimum on that particular domain. The counterexamples above
show that this equality is not a general selector law.

## First-pair credit fails even for one unrestricted row

For $n=31$ the actual first literal pair at 8 has $R_8=65/512$ and
$X_8=91$, giving $B_0=325/1835008$. At the later full-pd cut 12,
$X_{12}=155$ and depth is 2; the first descent is at 56. The global
minimum one-row $N$ is $225491/524288$, attained by local $(5,-7)$,
original $(32805,31621)$. Its normalized storage cost is

$$\frac{N^4}{B_0X_{12}}=
\frac{18097346032118947639927}{14519605198642479104000}>1.$$

The independent box contains all 231 nonzero primitive rows with
$1\leq a\leq13$, $|b|\leq13$. Outside it, $P\geq14$ gives
$N\geq14/31$ by $Q\leq31$, which is greater than the stated winner.
Thus this is a global absence certificate, including all future
literal representations. It refutes the first-credit choice of constant,
not a larger source-dependent constant, a delayed schedule, or the
hypothetical divergent-source supplier.
