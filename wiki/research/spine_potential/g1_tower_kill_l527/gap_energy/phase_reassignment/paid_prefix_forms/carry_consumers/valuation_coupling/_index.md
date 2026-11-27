---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling
desc: Valuation-corrected source ledgers and fully priced coupled-bank constructions isolate the open H1 consumer.
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:03:09Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling/evidence/_index|evidence/]]: Exact source-ledger, phase-split and coupled-circuit checks on explicitly bounded domains.

***

The target is L527. The desired supplier on cofinal prefixes of ONE positive H1 source is epsilon*S+D <= (delta-c)K+o(K), with delta=1-3log2(3)/5, fixed compatible epsilon,c>0, and sublinear comparison count. Here D=Phi_original-sum_selected Phi, and S is the sum of the selected primitive logarithmic heights. The fixed-three-coordinate upper premise is inherited through L1452; no new external result is used. The supplier remains open and target-equivalent when restricted exactly to hypothetical H1 paths. A lower bound for D cannot replace the needed upper bound.

The mathematical changes are the explicit multiplier-valuation correction, a complete signed split/carry/merge price, and an all-phase bound for one selected-output family. Literal phases remain within L3613's obstruction. None of these norm constructions establishes disjoint supports or ranked spatial capacity.

[[theory/g1_tower/L3870_complete_path_valuation_ledger/_index|L3870]] supplies the following exact result: Complete same-sign source paths retain multiplier-valuation refunds in their exact norm defect.

[[theory/g1_tower/L3871_paid_two_bank_circuit/_index|L3871]] supplies the following exact result: A signed two-bank circuit has an exact residual-factor and height price, with integer source ancestry.

[[theory/g1_tower/L3872_pure_phase_reward_bound/_index|L3872]] supplies the following exact result: Pure multiplier-power splits have bounded weighted reward at every fixed positive height price.

All finite decimal displays below are approximate diagnostic values; integer and rational comparisons decide the checks.


## The missing phase charge: a real integer counterexample

The complete rows

    9*5455 + 1  = 8*6137,
    9*6137 + 63 = 2048*27

come from the shortcut orbit starting at 21819. Their depths are 2,2,5;
the intervening even gaps are 1,6. The orbit reaches 1 in 40 shortcut
steps. The three anchors at times 0,3,11 are globally pd, checked against
the entire terminating tail. The pd score is 3d_t-2t, not 5d_t-2t.

The two original toll columns are t_1=9 and t_2=8*63=504. They have the
same normalized ternary phase, although their raw row phases decrease.
For their union,

    out(t_1+t_2)=out(513)=19,
    2^(b_2-b_1)*out(A_2)=8*7=56.

Thus the proposed complete-row application of the uncharged phase bound would require 19>=56.
The first error is the assertion that the last term has the unique least
ternary phase after replacing A_i by out(A_i). Stripping a coefficient
also changes its phase. L3869 itself assumes the strict normalized phase
ordering; this is not a counterexample to that retained claim.

The phenomenon is not limited to bounded prescribed depths. For even
h>=2, take two gaps 1 and g=2*3^(h-1), and depths

    h, h, H=2g/3+h.

The normalized phases of the two tolls coincide because
v3(2^g-1)=h. Write C=(2^g-1)/3^h. Then C=1 modulo 3 and
1+2^(h+1)C=0 modulo 3. The grouped cofactor is
(1+2^(h+1)C)/3^e, e>=1, smaller than 2^(h+1)C. Its clearance is
3H-2g=3h. The samples h=2,4,6,8 are exact integer realizations.
For h=2,4 the full terminating tails were followed and all three
anchors are globally pd. In particular h=4 has seed
16902008003043057280835171399407 and terminates in 435 steps.

There is also a positional H1 word containing infinitely many such
collisions. Concatenate the blocks (h,h,H), for h=2,4,6,..., with gaps
(1,g,1), where the last gap leads to the next h. Anchor scores decrease:
the first two changes are -2h-2 and -2h, and the transition from H to
h+2 also decreases the score. Exit clearances are 3h-2, 3h and
3(h+2)-2. The minimum pd depth in each run is the ceiling of its
clearance divided by five, and tends to infinity. This is a formal word,
not one infinite positive-integer realizer. It shows that positional H1
does not itself supply the omitted phase hypothesis.

## The consumer direction and the bank error

the uncorrected proposal's HOL+ substitutes a lower bound for D_path into an inequality
which needs an upper bound for epsilon*S+D_path. Even when the lower
bound is small, the actual cost can be arbitrarily larger. Thus HOL+
is necessary in its valid class; it is not the claimed sufficient
supplier. The listed small-bank, refund and final-row scenarios are
not proved to be exhaustive or sufficient. A linear final-row fraction
alone does not bound the positive-group slack or the height product.

For the strict positive sequential path, there is a useful exact
sufficient criterion. With U_j=out(u_j),

    epsilon*S_seq+D_seq
      = epsilon*K +(1+epsilon)*sum_(j=1..n-1)log2 U_j
        +epsilon*log2 U_n -(2+epsilon)*sum_j log2 g_j.   (D)

Controlling this expression from above by (delta-c)K+o(K) is sufficient
for this particular consumer. In the unrestricted chart use (A) and
the full height formula, including the q corrections. Equation (D)
retains the endpoint bank which the uncorrected proposal's small-bank test omitted.
On the strict H1 chart, the phase budget and the pointwise error estimate
below give log2 u_n <= (alpha-1)K+o(K)+O(1). Hence, for example,

    sum_(j=1..n-1)log2 U_j <= theta*K,
    (1+epsilon)*theta + epsilon*alpha < delta-c

is a genuine sufficient small-bank condition there. It is not proved
for an H1 orbit, and no finite fixture substitutes for it.

For the word identity, put z_j=A_j/(2^k_j*u_(j+1)). Then exactly

    rho_n=sum_(j<n) -log2(1-z_j),
    log2 u_n=log2 u_0 +(alpha-1)K
              +alpha*(d_0-d_n-E_n)+rho_n.

Since 0<z_j<=2^(-lambda_j), on a tail with lambda_j>=1,

    0<rho_n-rho_initial < 3*sum_tail 2^(-lambda_j).

H1 gives lambda_j -> infinity, so this proves rho_n=o(n), and hence
rho_n=o(K). It does NOT prove O(1) by the displayed estimate: a sequence
lambda_j tending to infinity can have a divergent sum of 2^-lambda_j.
This is a defect in the supplied proof of O(1), not a counterexample
to O(1) on an unknown actual H1 orbit. Moreover,

    sum_(c=1..n) rho_c
       =sum_(j=0..n-1) (n-j)*[-log2(1-z_j)]

must be retained when summing bank costs. Pointwise o(K_c) does not
justify deleting that weighted sum.

## Exact first tests of the positive path bound and its controls

The corrected code checks every nonempty toll group in deep12, stair14,
CRT and the two eight-row stair controls. A group inequality composes
over every ordered partition; it is not necessary to list every full
ordered path. The retained subset optimizer independently visits all
edges and finds the exact optimum on these domains. The two larger
deep19/stair16 rows below only rerun direct/sequential and all contiguous
block diagnostics; their larger all-partition optima are not asserted.

| Fixture | K | Selected D | Charged lower bound | S |
| --- | ---: | ---: | ---: | ---: |
| deep12, all partitions | 6164 | 8923.485006 | 5636.466427 | 20029.535275 |
| stair14, all partitions | 287 | 396.245020 | 263.000000 | 705.693128 |
| CRT, all partitions | 417 | 204.460163 | 129.584963 | 1109.124800 |
| negative stair8, all partitions | 152 | 196.539745 | 131.000000 | 374.682392 |
| multiplier-five stair8, all partitions | 152 | 287.919085 | 131.000000 | 479.315792 |
| deep19, direct only | 9771 | 14640.298619 | 9255.000000 | 25740.082102 |
| stair16, direct only | 336 | 469.153295 | 311.000000 | 829.772216 |

The direct group wins the stated all-partition domains. Deep12 has
direct g=77; the claim that every relevant refund is one was false.
The largest contiguous block gcds are 145 for deep12/deep19, 137 for
stair14, and 29 for stair16. None is remotely large enough on these
finite fixtures. Their interior-bank sums divided by K are respectively
21.556609, 24.180702, 15.700678 and 18.224694; CRT gives 1.478812.

The final-row fractions are 0.083550 (deep12), 0.083624 (stair14),
0.309353 (CRT), 0.052809 (deep19), and 0.074405 (stair16). These do not
decide a cofinal H1 condition. Taking the maximum over *all* prefixes
always includes the first prefix with fraction one. Also the proposed
threshold depends on c and epsilon, which the uncorrected proposal did not fix. No
three-route or positive-class closure follows from these data.

For the negative seed-5 cycle, the x-1 chart has depth 2, bank u=1,
row 9-1=8. Eight rows have D_seq=0, g=1 and
S_seq=8*log2(9). There is no positive outside refund to report: the
bank cost is already zero. For the multiplier-five seed-1 cycle,
25+7=32 gives D_seq=0 and S_seq=40 over eight rows. Its modulo-three
chart constraint is checked. These cycles fail H1 and have a comparison
count proportional to K. The multiplier-five forcing coefficient is
negative. Thus no cycle contradiction is inferred from a cheap cost.

The generic q-valuation repair is also checked against direct complete
norms on every one of the 13 ordered partitions of three-toll positive,
negative and multiplier-five collision fixtures. All complete gcds,
signs, state factors and heights are retained.

## Smooth phase matching: the asserted obstruction is false

The order of 3 modulo 2^m is a period. It is not a lower bound on the
smallest exponent hitting an arbitrary target residue.

For any m>=1 take u=207^(-1) modulo 2^(m+3), with 0<u<2^(m+3),
and put v=(9u+1)/8. Then u,v are positive odd, 9u+1=8v is an actual
two-odd/one-even row, and

    v-27u=(1-207u)/8=0 modulo 2^m.

Writing x=9u and z=8v, the fixed smooth multiplier sigma=24 has

    v2(z-24x)-v2(z)>=m,

even though u'=v is not u and the bank ratio is not smooth. The cost
log2(24) is fixed. For m=12 the explicit values are

    u=1583, v=1781, x=14247, z=14248,
    z-24x=-327680,

and the binary gain is 13. Tests m=4,12,40,100 reproduce the family.
This refutes the universal claim made in the uncorrected proposal; the source varies
between family members, so it is not a cofinal construction for one u_0.

The fully retained relabel is

    24x + 1 - 23x - z = 0.

Its original Phi is -7.6284455401; the four-term Phi is
-18.1955917951. The outside factor 23 and the repeated bank cofactor
pay for the misleading isolated valuation gain. Thus the cheap raw
gain is real, and its claimed usefulness is false on this exact witness.

## A different, fully retained four-term source split

The next repair avoids duplicating the outside bank. Start from the
primitive direct relation

    X+Y-Z=0, X=q^p*U, U coprime to 2q.

For an integer s, replace it by

    q^p*s + q^p*(U-s) + Y - Z = 0.                     (E)

This is the integer addition of an atom and its opposite, not an
uncharged division of the source. Both outputs remain. The source is
the same U and the original q phase p is recorded. Since gcd(Y,Z)=1,
the new global gcd is one. Reject s=0, s=U and the two choices giving
a zero proper subsum. The full gain is exactly

    R_new/R_old = (H_new/H_old)*U/[out(s)*out(U-s)].      (F)

Thus the atom's nonsmooth part, the entire complementary residual,
its sign and the possibly larger maximum height are all charged. This
is an arithmetic norm construction. It does not yet supply binary
intervals or their ranks, and is not claimed as that missing transport.

The finite domain is s=w*2^a*q^b, a,b>=0,
2^a*q^b<=2^40. First w=+/-1, then every nonzero |w|<=4096 on the
stair checkpoint and its controls. There are 538 smooth bases for q=3,
375 for q=5, and respectively 4,407,296 and 3,072,000 visits in the
wide boxes before any invalid coordinate/subsum exclusions. All
comparisons selecting an optimum use exact rational arithmetic.

| One-row checkpoint | Best smooth gain | Best wide gain | Wide (a,b,w) |
| --- | ---: | ---: | --- |
| deep | 7.339850 | not searched | -- |
| CRT | 17.434588 | not searched | -- |
| stair | 7.924813 | 10.937401 | (22,0,2168) |
| negative stair | 7.924813 | 9.440234 | (27,0,-2720) |
| multiplier-five stair | 7.000000 | 11.520142 | (3,0,-2128) |

The gains are improvements in the full norm, not just binary
divisibility. The wider signed domain therefore survives as an
operation. Its whole-prefix consumer test nevertheless fails:

| Whole prefix | Gain over direct triple | D after split | delta*K |
| --- | ---: | ---: | ---: |
| deep12, smooth box | 7.924813 | 8915.560193 | 302.174687 |
| CRT, smooth box | 17.434588 | 187.025575 | 20.442382 |
| stair14, full wide box | 9.260662 | 386.984359 | 14.069457 |

These failures are exact: if Q=R_original/R_new, the checker proves
Q^20>2^K, while 3^12>2^19 implies delta<1/20. Thus even dropping the
positive height penalty does not save these selected optima.

A bounded box is not an all-order obstruction. For one fixed original
source and bounded atom parameters, however, only finitely many outside
source divisors U and atom values occur, and H_new/H_old is uniformly
bounded by max(1,|s|/U,|U-s|/U). Its gain is therefore uniformly bounded
over prefixes. A genuinely cofinal supplier needs growing atom
parameters, coupled banks, or another construction, with their full
costs controlled. No such estimate is proved here.

## Initial tests and two repairs: completed finite optima

The evidence helper `coupled_checks.py` maximizes R_product^64/H_product by
integer comparisons, with exact full gcds. It checks both all vertices
and every nonempty selected subset. The latter optimization is exact:
keep every vertex whose R^64/H exceeds one; if none does, keep the
best single vertex. Omitted comparisons remain accounted for in D.
The empty selection is excluded.

Initial candidates include bounded integer forms h=cx+dt; signed
smooth atoms at 0,x,z; atoms carrying both endpoint outside factors;
and CRT choices prescribing binary divisibility of x-h and q
divisibility of z-h. The first repair changes the phases of the actual
source, toll and endpoint cofactors, rather than using only small
absolute atoms. It also forces ALL THREE vertex outside gcds by CRT:
h is divisible by out(x)out(z), and h=x modulo out(t), with optional
binary and q conditions. The resulting coefficient sizes and heights
are retained. The ordinary phase offsets range from -16 through 16;
the deep test uses -4 through 4. Exact domains and witnesses are in the
driver and JSON, rather than being extrapolated to all integers h.

With epsilon=1/64, the best FULL weighted prices after those two
searches are:

| Prefix / arc | Direct grouped path | Best full coupled price |
| --- | ---: | ---: |
| stair14, whole | 407.271475 | 1390.827938 |
| same stair14, first seven rows | 727.420270 | 1321.418277 |
| same stair14, last seven rows | 727.420270 | 1444.181180 |
| CRT, whole | 221.790237 | 1307.869912 |
| deep12, whole | 9236.446495 | 38503.085323 |
| negative-toll stair8 | 202.394157 | 721.170129 |
| multiplier-five stair8 | 295.408394 | 914.614083 |

The three stair14 arc tests use the SAME fourteen-row source. An
interior arc never receives a replacement bank. Different fixture
families and the controls are separate finite sources, not prefixes of
one asserted infinite orbit.

The second repair lets the phase range grow with the actual prefix:
for the whole stair14 arc, test

    h = +/-out(x)*2^a*3^b or +/-out(z)*2^a*3^b,
    0<=a<=287, 0<=b<=266.                                   (P6)

After excluding zero coordinates and duplicate h, this is 307582
candidates. The exact best full price is 1381.232847, with
D=1359.319032 and S=1402.484191. Its h uses the source outside
factor and (a,b)=(84,213). The four-coordinate source split (E) from
the source-split calculation has D=386.984359 and S=705.693128, giving 398.010813 at
the SAME epsilon. Thus the tested coupled repair is worse, even
though its phases span the whole retained clock range.

For each full-domain optimum the stored exact ratio Q=R_original /
R_product satisfies Q^20>2^K. Since delta<1/20, its D alone exceeds
delta*K. Exact optimality for the weighted objective then certifies
failure of the whole DECLARED domain for the stronger consumer target.
The relevant H1 sufficient choice could be c=1/32, since
0<epsilon=1/64<c/log2(3) and c<delta. No claim about h outside the
searched domains follows.

Negative tolls use their x-1 chart; multiplier five uses 3x+1 and
checks its modulo-three source and endpoint conditions. Both are
subjected to the original and first-repair operations with all costs.
Every execution preserves Delta(7)=9*(7-7)/4096=0. The algebraic
operation is valid in the controls as well, so it cannot alone imply
the positive 3x+1 H1 assertion.

## Selected comparisons: apparent finite success and its limit

The selected optima of the initial box are the bank-independent small
relations (-8,9,-1), or (-3,4,-1) in the compact deep box, and
(-15,16,-1) for multiplier five. The first repair selects
(3^16,-1,1-3^16), and its five counterpart (5^16,-1,1-5^16).
These cancel their original bank in the full gcd. Their good finite
D is genuine arithmetic but cannot be interpreted without the
constant in the three-coordinate upper premise.

The larger phase box selects a mixed-phase relation

    (3^53, -2^84, -(3^53-2^84)).                              (P7)

Its Phi is 8.905077, S=84.003013, and weighted reward
Phi-S/64=7.592530. Its selected price on stair14 is -4.685633.
The entire same h circuit costs 1381.232847: the connector and the
second residual have not disappeared. Selection legitimately leaves
them in the exact D, but a fixed small normalized output cannot
supply a gain proportional to the clock on one H1 source.

In particular, negative finite prices here do not prove an H1 consumer.
The original Phi is only 2.906897 on stair14, and is negative on the
deep and CRT prefixes. The fixed-source constant in the original
lower bound is material. Increasing a fixture's length by choosing a
new source cannot be substituted for cofinal prefixes of one integer.

## Remaining link

The exact consumer remains open on one positive H1 source. The finite positive and signed optima do not establish a general no-go theorem. A useful next construction must bound both residual outside factors and the complete primitive height product using actual depth and carry ancestry. The mixed-phase output (3^53,-2^84,-(3^53-2^84)) survives the pure-phase bound, but its paid connector and second residual are too costly on the retained source. The full natural phase window has been tested; cofinal H1-dependent selection is unproved. The bank-error estimate gives o(n), not a proved summable error, and sums over prefixes retain their multiplicities. Positive record-join bounds do not apply to signed decoder sums or remove banks, holes, gcd or toll costs.

**Verification.** All results are author-recorded. The evidence entry point reruns the searches and then replays their winners from the original rows. It preserves the negative-toll and multiplier-five charts and Delta(7)=0. No independent review, Lean construction, or solution of L527 is claimed.
