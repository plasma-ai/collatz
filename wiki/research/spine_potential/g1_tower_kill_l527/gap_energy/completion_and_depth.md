---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/completion_and_depth
desc: Exact reset boundaries, saturated suffix transport, finite fragment repairs, and scoped depth-collapse controls for the open whole-H1 packing supplier.
tags: []
sources: []
created: 2026-10-27T03:07:55Z
updated: 2026-10-27T03:47:12Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/completion_and_depth

***

The whole target remains L527. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/packing_capacity|ranked
packing route]] has a finite source and a paid reset. Its missing link
is an arithmetic upper bound for the accumulated signed remainder on
one actual positive-integer H1 orbit. The deductions below have author
standing. Neither necessary lower bounds nor finite controls refute
that H1-only upper-bound route.

## The complete implication and its exact remainder

Use consecutive late pd anchors c_i, depths d_i, exits e_i=c_i+d_i,
and exit banks B_i=x_(e_i)+1. Put G_i=c_(i+1)-e_i, let o_i count
all odd letters in that stretch, and set k_i=G_i+d_(i+1). The held
inputs are the full positive toll identity and estimate from
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]],
with the mass and checkpoint estimates from
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453]]:

```text
2^k_i*m_(i+1)=3^o_i*B_i+A_i,
0<A_i<2^k_i,
TD_i=G_i+(alpha-1)*o_i-log2(A_i)>=0,
alpha=log2(3),
N=e_j-e_0, F=sum_(i<j)d_(i+1)>2N/5, j=o(N).
```

Every shallow run in a selected stretch remains in G_i,o_i,A_i.
Let P be the globally ranked packing with weights 2^(1-r), fixed
threshold s, and price p=1/100. Finiteness and attainment are
[[theory/g1_tower/L3606_ranked_spatial_packing/_index|L3606's fixed-integer
source result]]. Use the exact common-cut profile J_i of
[[theory/g1_tower/L3609_common_cut_packing_reset/_index|L3609]], rather
than its larger constant-price charge. Set

```text
X_i=P(B_i), v_i=bit_length(A_i),
rho_i=(k_i-v_i-s)_+, g_i=rho_i-p*o_i,
sigma_i=X_i-g_i-J_i>=0,
R_i=X_(i+1)-p*d_(i+1)-J_i.
```

All quantities are finite and J_i>=0. The consumption restriction
on phases and endpoints is retained in R_i. The paid reset gives

```text
0<=X_j<=X_0-delta*N+(s+1)*j+sum_(i<j)R_i,
delta=1-3alpha/5-p>199/5100.
```

The single remaining sufficient input is
liminf sum_(i<j)R_i/N<delta on every actual H1 orbit, for fixed s.
It would contradict this inequality, since the same X_0 is finite
and j=o(N). This complete H1-restricted supplier is sufficient for
L527 and vacuous if L527 holds; no strict weakening is claimed.

For an exact identity with no shifted endpoint, define

```text
theta_i=v_i-log2(A_i),        0<theta_i<=1,
zeta_i=(v_i+s-k_i)_+,
E=sum_(i<j)(G_i-o_i),
Xi=alpha*(F-2N/5)+(alpha-1+p)*E+sum_(i<j)TD_i.
```

Then

```text
sum_(i<j)R_i
 = X_j-X_0+delta*N+Xi+sum_(i<j)(sigma_i+zeta_i)
   -s*j-sum_(i<j)theta_i.                              (1)
```

Indeed rho_i=k_i-v_i-s+zeta_i, and substitution gives
R_i=X_(i+1)-X_i+g_i-p*d_(i+1)+sigma_i. Summing and using
N=F+sum o_i+E proves (1). The nonnegative clipping term zeta_i is
included even on short finite stretches. On an H1 tail it eventually
vanishes: alpha<8/5 and o_i<3d_(i+1)/2 give
k_i-v_i-s>d_(i+1)/10-s-1.

The alternative shifted identity from
[[theory/g1_tower/L3607_reset_remainder_lower_bound/_index|L3607]] is

```text
sum_(i<j)R_i
 = sum_(i=1..j)sigma_i
   +sum_(i<j)(g_(i+1)-p*d_(i+1))+J_j-J_0.              (2)
```

Expanding its birth sum uses the shifted window
N'=e_(j+1)-e_1, F'=sum_(i=1..j)d_(i+1). In addition to the primed
analogue of Xi, clipping and theta terms, it contains
p*(d_(j+1)-d_1). Also N'-N=k_j-k_0. Neither boundary can be discarded
as O(j) without an additional bound. Formula (1) avoids that issue.
The exact finite two-rank controls check both (1)'s algebraic precursor
and (2) using matched phase caps. Their remainder sums are 93461/10
on the nineteen-stretch deep fixture and 668 on the two-stretch CRT
fixture. These are finite restricted resources, not the infinite P.

Equation (1) supplies a necessary lower bound under hypothetical H1.
It does not show that an independently proved subcritical upper bound
is impossible, nor that H1 must have F/N tending to 2/5, E/N tending
to zero or mean toll deficit tending to zero. Any such conclusion would
need the missing upper bound. Larger positive excesses in Xi would make
a contradictory upper estimate stronger evidence against H1, not a
reason to discard its proof route.

## Maximal completion is exhausted by the phase-specific suffix rule

The proposed completion starts with the actual bottom maximal run,
transports surviving upper suffixes, and extends each inside its true
source run. It is a legitimate construction, but
[[theory/g1_tower/L3611_maximal_subtraction_suffix/_index|L3611 proves
that it cannot extend any nonempty guaranteed suffix]]. Positive
subtraction leaves a zero immediately below that suffix and preserves
the zero above it. Recursion starts with maximal births, so the same
property holds at every stage.

This statement uses the cut belonging to each interval's own phase.
Replacing that cut by an unnecessarily higher common endpoint cut may
lose more bits; recovering those bits is not ruled out. Nor does L3611
control one-fragments below the phase-specific cut.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/completion/_index|exact
finite evidence]] performs the completion test, retaining short nonempty
suffixes, compatibility and the full original phase price. At s=12 the
deep fixture retains original lengths 512 and 214 at phases 0 and 512,
with value 14897/25. At s=8 the CRT fixture retains lengths 128 and 54
at phases 0 and 128, with value 3543/25. Completion increases neither
value at any reset. The forty-five complete mixed pd stretches also
leave every retained suffix already maximal.

Two stronger finite constructions keep all source one-fragments inside
each shifted target interval. The second additionally fills the source
one-runs in disjoint spatial regions assigned to the already selected
phases, permitting same-phase pieces to merge. It retains the original
phase order and charges the largest chosen phase once. Over this
compatible collection, checking each phase prefix and taking all its
intervals computes the exact best value for that collection.

Neither repair increases the two original values just displayed, for
geometric or harmonic weights. The filled construction retains 6285
intervals at the original deep source and 193 at the CRT source, but
its best priced prefix in each case still has only the same two
intervals above threshold. The counts are properties of these stated
constructions, not optima over every possible spatial partition.
The full finite two-rank CRT source optimum is 12236/25, larger than
3543/25: birth ancestry still misses available source capacity.

The terminal inventory is a distinct input. Initializing the last bank
with its actual phase-zero maximal runs, instead of the empty packing,
recovers the third original CRT interval [872,1312) at phase 256.
Together with [160,288) at phase zero and [363,417) at phase 128,
the geometric value is 25047/50 and the harmonic value is 37858/75.
The single endpoint price is 256/100. Plain guaranteed-suffix transport
already preserves this inventory; the fragment and filling variants give
the same best values. On the deep fixture, all three terminal-inventory
constructions still give 14897/25. Thus the CRT source capacity missed
by birth-only ancestry can be real terminal capacity, rather than a new
birth. A test initialized with an empty terminal bank cannot rule out
transport of terminal optimizers.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/terminal_inventory|terminal
optimizer analysis]] retains exact finite maximizing target witnesses,
all intervening births, original endpoints and rank changes. It also
tests direct recovery from the original source and source-aware
selection. The longer deep controls still give 14897/25. A finite
all-rank upper certificate includes arbitrary source completion at the
charged terminal phases. L3613 excludes every sufficiently late terminal
piece from any nonnegative packing at one fixed original source; its
cutoff is ineffective. No successful cofinal remainder comparison for
terminal inventory is proved.

Thus maximal completion fails for a proved structural reason, and the
tested discarded-region repairs with an empty terminal bank fail to
improve these finite controls.
No universal barrier to all source-capacity assignments follows. The
missing implication is still that enough actual original capacity is
created or preserved, after ranks and the endpoint price, to yield the
cofinal signed upper bound.

## A sharper structural storage bound

Fix an actual exit e_r with B=x_(e_r)+1, and a later anchor c with
x_c+1=2^d*m. Put K=c+d-e_r and let a count odd letters in [e_r,c).
For an intermediate t let a_t count the preceding odd letters. In
y=x+1 coordinates define

```text
epsilon_t=sum_(even u in [e_r,t)) 2^(u-e_r)/3^a_u.
```

The positive-toll identity is
2^(t-e_r)y_t=3^a_t*(B+epsilon_t). Thus at an even time u its next
summand equals (B+epsilon_u)/y_u. For epsilon=epsilon_c,

```text
2^K*m=3^a*(B+epsilon),
epsilon>=B/y_u for every even u in [e_r,c),
epsilon>=B*sum_(even u in [e_r,c))1/y_u.                 (3)
```

Let y_min be the minimum over those even times; the set includes e_r.
If D=3^a*epsilon<2^K, its unreduced structural run has
ell=K-bit_length(D), and

```text
2^ell*m < (B+epsilon)/epsilon <= 1+y_min,
ell < log2(1+y_min)-log2(m)
    = d-log2(y_c/(1+y_min)).                            (4)
```

This sharpens the fixed-source height bound of
[[theory/g1_tower/L3608_toll_record_dictionary/_index|L3608]]. The
stronger reciprocal sum in (3) can be retained in place of 1/y_min.
Equivalently, direct multiplication at even letters gives

```text
1+epsilon/B=product_(even u in [e_r,c))(1+1/y_u).
```

These are positive real identities along the same integer orbit.
For D>=2^K the structural conclusion is unavailable; maximal records
then depend on D modulo 2^(K+1), as L3608 states. The new evidence
checks (3)-(4) with exact integer comparisons on all 190 selected
bank-to-birth pairs in the deep fixture and all three in the CRT
fixture; respectively 37 and three have D<2^K. No logarithm rounding
is used. The bound alone supplies no accumulation estimate for the
coincidental residues.

## Depth collapse and the limitation of height bounds

A fixed-count L1452 block after a concentrated anchor can bound its
following depth mass in terms of that anchor's depth. To turn this into
a contradiction, one proposed step would require a uniform lower bound
on each of the next fixed number of depths relative to the initial one.
Neither H1 nor the pd score order gives that lower bound.

For a formal infinite example, concatenate stages n=16,17,..., with
depths n,n+1,...,n^2 and one even letter between every run. Consecutive
anchor scores decrease because
3*d_next<=5*d+2. Every next-exit clearance is Q=3*d_next-2>0.
At a position of remaining depth u inside a run, the exact pd criterion
is 5u>=Q. The future anchor scores decrease to minus infinity, so
these comparisons include every future position. All pd depths tend
to infinity, while the stage-end depth ratio (n+1)/n^2 tends to zero.
This refutes relative depth persistence from positional H1 and pd
geometry alone. It is not an integer H1 orbit.

There are also four actual, globally pd finite controls. For
(D,n)=(256,16),(1024,24),(4096,32),(16384,40), take the least positive
parity-cylinder realizer of

```text
1^D 0 (1^n 0)^6.
```

The evidence constructs it by the exact affine congruence, follows its
orbit to 1, and checks all future pd scores. All seven displayed
anchors are globally pd. In the last case the initial odd bank has
245 bits, so d_0/log2(y_0)>16384/16629>49/50. The next pd depth is
40, the ratio is 5/2048, and every pd position through the penultimate
displayed exit has depth at least 24. The orbit terminates. These
witnesses show that severe collapse is compatible with actual integral
states and deep finite pd windows; they do not refute every possible
eventual persistence constant on a hypothetical H1 orbit.

A separate logical issue concerns re-anchoring costs. The source estimate
P(M)<=C*log2(M)+D is an upper bound. It cannot be read as a lower
bound on the actual cost P(M). For example, for every fixed vanishing
rank sequence, fixed s and positive p,

```text
P_(w,s,p)(1+2^L)=o(L) as L tends to infinity.             (5)
```

The proof of
[[theory/g1_tower/L3612_sparse_bank_packing_sublinearity/_index|L3612,
which establishes (5)]], takes a maximal run in 3^a*(1+2^L)-1 with canonical
positive odd offset c and endpoint K. Apply
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's fixed-dimensional
Theorem 2, display (14)]] to the three positive coordinates 3^a,3^a*2^L,c. No subsum
vanishes, their outside-{2,3} product is at most c, and their height is
less than 3^a*(1+2^L). The run length is therefore at most
eta*(alpha*a+L+1)+C_eta for every fixed eta>0, uniformly in a,L.
This is the same fixed-dimensional input consumed by L3606; its
dimension does not grow with L or the packing size.

For an endpoint A, bound the first R ranked lengths by that estimate,
and the remaining weighted length by
w_(R+1)*(alpha*A+L+2). First choose fixed R so that w_(R+1) is
arbitrarily small, then eta so that eta*sum_(r<=R)w_r is arbitrarily
small and the combined coefficient of A is less than p. Subtract
p*A and take the supremum. This gives P(1+2^L)<=epsilon*L+C_epsilon
for every epsilon>0, proving (5). Nonnegativity gives the other limit
bound. Thus a universal positive linear height cost is false for these
resources. Using actual inexpensive banks is not itself a block law;
the cofinal creation estimate still needs an independent argument.

## Remaining gap and controls

All held links of the whole-L527 implication are stated above, and its
single sufficient signed upper bound remains open. The maximal-suffix
completion is exhausted, the two specified fragment repairs do not
improve the deep controls, and depth persistence has only the scoped
formal and finite failures just given. Retaining terminal inventory is
a concrete source construction that recovers additional CRT capacity;
its cofinal reward comparison remains open. These facts do not establish that
all binary constructions fail or that another frame is necessary.
An actual-capacity argument cannot be dismissed using a height upper
bound as a compulsory charge, or using a necessary H1 lower bound as
an impossibility theorem for its contradictory upper bound.

Positive tolls are essential in (3), the structural estimate and the
subtraction reset; negative tolls for 3x-1 do not satisfy them. The
multiplier-five closing mass coefficient is negative, with its actual
state congruence retained. No step excludes the admissible seed-seven
root. Every infinite-source assertion fixes one positive integer;
formal words and varying finite realizers serve only as the stated
controls. A new source-capacity estimate, not additional finite coverage,
is required to settle the target.
