---
name: research/spine_potential/pointwise_slack/spans
desc: |
  Complete geometric boundary charges, an open small-source supplier,
  and exact failures of depletion and linear clock-bank potentials.
tags: []
sources: []
created: 2026-10-28T13:12:21Z
updated: 2026-10-28T13:12:21Z
---

# research/spine_potential/pointwise_slack/spans

***

Use the [[research/spine_potential/pointwise_slack/_index|positive integer
path model]]. All logarithms are base two. Write a=log 3, theta=a-1,
rho=.049, delta=.01, B_j=sum_(i<j)K_i and E_j=sum_(i<j)D_i. For a
finite path put N=B_n, X=2^N m_n, Lambda=N-log M-sum log C_i and
H=sum(1+log(D_i+K_i)). The positive affine expansion and the envelope give

```text
E_n<=N+c/a,
Lambda-delta log X>=(rho-delta*a)N-(1+delta)log M-delta*c.
```

The positive coefficient exceeds .033. If K_i tends to infinity,
Jensen's inequality gives H=o(N). All arguments here are author-recorded;
no independent standing, whole-path exclusion or Collatz proof is held.

## The exact source-uniform input and its direct consumer

The [[theory/g1_tower/pointwise_slack/L8859_finite_small_source_supplier/_index|open
finite small-source supplier FSS]] asks for h,A,B0,lambda0 and a fixed
0<=epsilon<rho-delta*a, independent of source and length, such that

```text
Lambda<=delta log X+A H+epsilon N+B0
```

on every finite floor path with N>=lambda0 max(1,log M). It imposes
neither an envelope nor individual clock growth on those finite paths.

The [[theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_index|conditional
consumer]] applies directly to whole prefixes of a hypothetical excluded
path: M is fixed, so the span condition eventually holds; H/N tends to
zero. Thus geometric blocking is unnecessary for FSS to imply the target.
Its additional source uniformity is an open arithmetic demand, not a
consequence of paying boundary banks. No easier replacement of the
profile-dependent supplier is established by this reformulation.

A stronger version SS replaces epsilon by eta(lambda), tending to zero
with the span/source ratio, with h and A fixed. The form with epsilon=0,
fixed lambda0 and B0 is stronger still. A constant B0 can be absorbed
into A because H>=1, or into eta(lambda)=B0/lambda with the same A.
The reverse implication is not established: an abstract residual sqrt(N)
with H=O(log N) illustrates why vanishing linear error need not be a
bounded or logarithmic error. That is a quantifier comparison, not an
actual positive-three counterpath.

The source-size restriction can also be expressed as source-linear payment.
FSS gives a global bound with the extra allowance lambda0 log M+lambda0:
when its span condition fails, Lambda<=N<lambda0 max(1,log M).
Conversely a uniform kappa log M+B allowance can be absorbed into any
additional positive multiple of N by increasing lambda0. The arithmetic
uniformity has not disappeared.

## Complete geometric payment

The [[theory/g1_tower/pointwise_slack/L8858_shifted_geometric_bank_ledger/_index|shifted
geometric ledger]] is exact. Choose b>=2 with

```text
theta*b>=max(1,log M+c).
```

At each current boundary t, stop at the first j>t with
B_j+b>=R(B_t+b). For a completed endpoint N=B_(t_q), every block has
span at least (R-1)max(1,log m_t)/theta, and the interior-bank charge L
satisfies

```text
L=sum_(1<=k<q)log m_(t_k)<=theta(N+b)/(R-1),
q<=log_R((N+b)/b),
Lambda=sum Lambda_k+L,
sum log X_k=log X+L.
```

The entire price is (1+delta)L when a local delta log X_k inequality
is summed. A fixed B0 per block costs q B0=O(log N). Arbitrary clock
overshoots are permitted; an appended incomplete remainder is not.

If FSS were available on all these blocks, its complete consumer would be

```text
Lambda<=delta log X+A H+epsilon N
        +(1+delta)theta(N+b)/(R-1)+q B0.
```

One may choose R with (R-1)/theta>=lambda0 and

```text
epsilon+(1+delta)theta/(R-1)<rho-delta*a.
```

For example lambda0=100, epsilon=.02, R=64 meet the bookkeeping
inequalities, using 1/2<theta<3/5. This does not supply FSS inside a block.
The original source costs a fixed term through b, and every internal
boundary bank remains in the ledger.

On the retained 256-edge path with c=20, the exact safe shift b=42 gives
completed R=8 boundaries 0,11,77 and N=2859. The boundary charge is about
94.6753 bits, below the rational bound 248.6572. At R=19 there is only one
completed block, ending at edge 24 with N=773. Neither statement silently
adds the remaining suffix. Both ledger identities are tested as exact
multiplicative identities, independently of displayed logarithms.

## Repetition consequences and the unpaid cycle target

For a floor cycle through bank b, write N0=sum K_i, E0=sum D_i,
Q0=N0-sum log C_i and H0=sum(1+log(D_i+K_i)). After r repetitions,
Lambda=r Q0-log b, log X=r N0+log b, and H=r H0. FSS would give

```text
Q0<=(delta+epsilon)N0+A H0.
```

The one-period Lambda is Q0-log b; conflating these loses the source
term before taking the repetition limit. Positivity gives aE0<N0, and
concavity yields the conditional uniform mean bound

```text
(.039-epsilon)kbar<=A[1+log((1+1/a)kbar)],
kbar=N0/(number of edges).
```

This is uniform over every bank at the supplier's h. It is stronger than
merely bounding minimum K separately at each bank. The required
[[theory/g1_tower/pointwise_slack/L8851_fixed_bank_cycle_ladder/_index|fixed-bank
minimum-clock obligation]] remains unpaid as well. No single repeated
cycle tests growing individual clocks; a fixed-bank ladder with unbounded
minimum K would. Equal-clock paths cannot discharge this obligation,
because their positive banks strictly increase.

The three complete ceiling cycles through one have
(length,minD,minK) equal to (7,99,183), (94,5,235), (91,4,241).
Their necessary A values at epsilon=0 are about 1.0191, 1.1953, 1.2238.
They permit A=2. Their minimum D must be retained when comparing cutoffs.
For orientation only, if A=2 were valid, the mean-bound upper root would
be approximately 554.97 at epsilon=0 and 1264.18 at epsilon=.02.
No such universal constants or cycle bounds are asserted.

## Exact finite supplier controls

On every eligible contiguous segment of the retained slow_256 path,
A=2 and B0=0 satisfy the tested inequality for epsilon=0 and .02.
There are 5071 eligible segments for lambda0=15 and 1913 for lambda0=100.
Eligibility uses m_source^lambda0<=2^s together with s>=lambda0.
For r edges the supplier comparison is exactly

```text
2^((99-100epsilon)s)
 <=m_source^100 (product C)^100 m_end
   2^(200r) (product(D+K))^200.
```

Thus no floating logarithm decides these tests. All banks, divisibilities,
units and pointwise floors are replayed. Passing finitely many segments
neither establishes an all-length inequality nor determines admissible
universal constants.

## Depletion requires actual ternary clocks

The correct floor predicate is a small residue of -3^D m modulo 2^K,
not of +3^D m. Exact oddness of the child and its unit-three condition
are also required. The [[theory/g1_tower/pointwise_slack/L8860_unbounded_ternary_floor_edges/_index|toll-seven
construction]] proves that source one has a floor edge at every K>=3
when D is unrestricted. The exact congruence is

```text
3^D=2^K-7 modulo 2^(K+1),
n=(3^D+7)/2^K.
```

The terminal bank is a finite ordinary integer even when too large to
write explicitly. The modular expression certifies the exact dyadic
valuation and reduction modulo three certifies its unit status. These
edges do not refute the supplier: log X>D log 3 pays for the huge D.
They do refute eventual extinction of outgoing high-K edges without a
ternary-clock restriction.

A bounded-window zero count at one source is also insufficient. At the
single joint clock D=K=300, the exact scan of all positive sources at
most 2^20 finds precisely three unit floor edges, from 74237, 375473 and
980089. Their exact tolls and terminal banks are reconstructed in the
shared evidence. All three tested supplier margins are negative. They
refute source-uniform zero branching in this window, not FSS. A naive
all-residue expectation is about 39.40 before unit restrictions and 4.38
after the source-unit, child-odd and child-unit factors; neither is an
upper bound on the deterministic count.

For an actual target path, the only supplied local ternary restriction is

```text
D_i<=K_i+(B_i-E_i)+c/a.
```

The accumulated clock debt B_i-E_i need not be bounded. A counterexample
to FSS has delta log X<Lambda<=N and log X>aE+log M, so E<N/(a delta).
This is a total-clock budget, not a bound D_i<=K_i+constant on each edge.
An all-length bound on accumulated thin-residue gains under that budget
remains open. Source-space counts cannot replace the pointwise bound;
the [[research/spine_potential/pointwise_slack/places|changed-multiplier
control]] preserves the relevant fibre counts but admits fixed-source
increasing-clock paths.

## Local clock and bank potentials fail

Set w_i=.99K_i-log C_i-.01(log m_(i+1)-log m_i). Then
Lambda-.01log X=sum w_i-1.01log M. A sufficient local bound would be

```text
w_i<=A[1+log(D_i+K_i)]+beta(D_i-K_i)
     +kappa(log m_i-log m_(i+1)),
A,beta,kappa>=0.
```

Summing retains beta(E-N)<=beta*c/a and a nonpositive terminal term,
so this would provide the required source payment. But
[[theory/g1_tower/pointwise_slack/L8861_linear_clock_bank_potential/_index|L8861
refutes every fixed choice of these coefficients]]: take D=K,C=1 and an
ordinary unit source satisfying 3^K m+1=2^K modulo 2^(K+1).
Then n>m, the debt change D-K is zero, and w>.984K-.01, while the
right side is at most A[1+log(2K)]. The whole stated local premise fails.

The retained examples at K=40,100,300,1000 keep all integer banks and
satisfy the c=1 envelope. They use changing large sources and do not meet
the tested span/source ratio 100. This is not a fixed-source infinite
counterpath or a refutation of FSS. It identifies what a successful
source budget must capture beyond cumulative clocks and log bank.
A history budget defined by subtracting accumulated w merely restates the
supplier unless it has an independently proved arithmetic lower bound.

## Short-block refinement repays all cut banks

A second partition into at most r edges per block cannot use the geometric
boundary estimate for free. On slow_256 the exact cut banks give the
following displayed (1+delta)L prices before any local arithmetic constant:

| Maximum edges per block | Complete boundary price in bits |
| --- | ---: |
| 4 | 182910.5761 |
| 8 | 89643.2908 |
| 16 | 43458.9334 |
| 32 | 20325.6006 |
| 64 | 8656.1785 |

The available Lambda-delta log X is 2468.7326. Thus the literal
short-block refinement does not supply the estimate even with its local
constants set to zero. A fixed-dimensional inequality
Lambda<=delta log X+c_r pays the additive c_r, not log c_r. Counts of
exceptional subspaces do not themselves bound that Diophantine constant.
No needed uniform growth estimate in r is available here.

On a hypothetical slowly growing equal-clock path,
log m_j>=log M+theta B_j. A fine regular partition therefore pays the
sum of its prefix clocks. A repair would need a paid bank-cancellation
operation or arithmetic within the long block. The
[[theory/g1_tower/pointwise_slack/L8857_slow_clock_full_tree_price/_index|complete-tree
limitation]] and the polynomial controls apply only at their stated scopes;
entry-floor failures in those controls do not refute FSS.

## Controls, standing and remaining input

Native minus permits 2^3*1=3^2*1-1 at h=2. Native five, with units
relative to two and five, permits 2^7*1=5^3*1+3 at h=3. Both floors
are checked exactly. At epsilon=0 their repetition bounds require A
about .8941 and 1.2367; A=2 permits both. No proved result excludes a
native cycle. Positive affine expansions do not transport to negative
tolls without rederivation. The positive-three reduction's coefficient
.99-.6log 3 changes sign when three is replaced by five; generalized
D-step blocks cannot be compared with one-step mean clocks.

The remaining obligation is a source-specific arithmetic bound on the
entire history. The geometric bank lemma proves a bookkeeping link, not
this bound. The depletion and local-potential repairs fail as stated;
a history-sensitive arithmetic estimate is still open and is not known
to be a weaker target. The separate profile, real-tail and signed-index
interfaces retain their own explicit gaps. Every retained generalized
finite path remains distinct from a single Collatz orbit.
