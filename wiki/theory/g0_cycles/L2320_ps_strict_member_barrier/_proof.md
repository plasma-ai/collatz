---
name: theory/g0_cycles/L2320_ps_strict_member_barrier/_proof
desc: "Author-level asymptotic barrier for strict original members; canonical norm-gap and integral-only suppliers are outside its scope."
tags: []
sources: []
created: 2026-10-27T16:52:22Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L2320_ps_strict_member_barrier/_proof

This is the argument for [[theory/g0_cycles/L2320_ps_strict_member_barrier/_index|L2320]]. Standing is author-recorded only.

## Statement and exact scope

For nonzero rational z, write N(z)=|z|/(2^v2(z)*3^v3(z)). All source
denominators are prime to six. At fixed dyadic phase, put h_i=floor(log2 x_i),
l_i=2^(H-h_i), and u_i=l_i*x_i with H at least every height. For distinct
labels i,j,k in increasing u order the canonical vector is the primitive
division of (l_j-l_k,l_k-l_i,l_i-l_j); if all weights agree it is (1,-2,1).
A bounded presentation combines q times this vector with p(e_s-e_t), where
t is any of its three presentation labels, s!=t and h_s=h_t, then removes
only the actual combined coefficient gcd. Multipliers are nonzero coprime
integers with |p|,|q|<=3. A zero vector or zero evaluated value is retained.

Let F(x) contain all ordinary pairs of distinct states, all original canonical
triangles at the fixed dyadic phase, and all original attached bounded
pair-plus-triangle members with nonzero coprime |p|,|q|<=3, after the actual
combined coefficient gcd. Attachment includes zero-coefficient presentation
labels. Zero values are retained and do not count as strict certificates.

Author conclusion: there are positive proper primitive rational 3x+1
cycles, of unbounded minimum, such that every nonzero member Z of F(x)
satisfies N(Z)>=1. More strongly, on the PS laws below the probability of
any strict member tends to zero along all sufficiently large upper
convergent denominators of log2(3), and the probability of integrality also
tends to zero. Hence a proper avoiding draw exists.

This refutes the universal strict original-bounded rational supplier at
author standing. It does not refute a selector that additionally permits
distinct canonical norms less than two apart, the complete common-phase
pencil alternative, unit or ideal alternatives, or a supplier restricted
to integral sources. It does
not assert avoidance of every fixed-complexity coefficient recipe, nor
simultaneous avoidance of all coefficient bounds.

## 1. The published input and the two exact uses

The imported published input is Matveev (2000), Corollary 2.3, printed
page 1219, in the real rational case, including its B-star clause and the
height floors of (2.4). The [[../library/matveev_2000_linear_forms/_index|source card]]
records the statement checked against the print; its proof is not rederived
here. The [primary publication](https://www.mathnet.ru/eng/im314),
DOI 10.1070/im2000v064n06ABEH000314, is the source of this premise.

Only the following weak consequences are needed. They follow by substituting
positive rationals 2,3, and, in the second case, R into that corollary over Q.

(LF2) There are c>0 and kappa>1 with

```text
|q log2(3)-s| >= c (q+1)^(-kappa)
```

for integer q>=1 and |s|<=6q+6. Nonvanishing follows from unique factorization.

(LF3) For positive rational R, let Hrat(R)=log max(num R,den R), reduced.
For q>=1, 0<=S<=6q, and R*3^q*2^(-S) != 1,

```text
|1-R*3^q*2^(-S)|
   >= exp[-C (1+Hrat(R)) log(q+2)].
```

To derive LF3, use the nonzero additive form
log R+q log 3-S log 2. Set A_2=log 3,A_3=log 2 and
A_1=max{Hrat(R),0.16}; Hrat(R)>=|log R|. If R=1 omit that logarithm.
Use B-star<=6q+1. If the real logarithmic form has magnitude <=1,
|exp L-1|>=|L|/e; outside that interval |exp L-1|>=1-e^(-1).
Enlarge the absolute constant C. No independence of three logarithms is
assumed, but their linear combination must be nonzero. Its nonvanishing
below is supplied separately by a three-adic valuation comparison.

## 2. A bounded closing word for every upper convergent

Put alpha=log2(3), and choose any sufficiently large upper convergent E/K.
Thus gcd(E,K)=1, 0<Lambda=E-K*alpha<1/K, and Lambda tends to zero.
For odd K use one closing row r=E mod 6, with 0 represented by 6.
For even K choose r in {2,3,4,5,6,7}, r=E mod 6, and closing rows (1,r-1).
Write l for the number of closing rows, s=(E-r)/6, and set

```text
Mc=(K-l)/2-s,    Md=s-Mc.
```

Then K=4Mc+2Md+l, E=6(Mc+Md)+r, and both block counts are positive
and linear in K for large K, since

```text
Mc/K -> (3-alpha)/6,    Md/K -> (2alpha-3)/6.
```

Choose independently Mc climb blocks, uniformly among the four orders of
(1,1,1,3), followed by Md descent blocks, uniformly from (2,4),(4,2).
Append the stated closing word. Every exponent is between one and six.
The closing word contains at most two rows and at most seven parity bits.
This removes the unproved odd-upper-convergent subsequence requirement.

The exact closed source is x0=S/D with D=2^E-3^K>0 and
S=sum_j 3^(K-1-j)2^(a0+...+a_(j-1)). Its rows and closure are literal.
All states are positive rationals integral at two and three, with D prime
to six and odd numerators. Reduction gives a common denominator d prime
to six. Since gcd(E,K)=1, the exponent word cannot be a proper repetition;
the rational odd cycle has primitive period K.

First test: (K,E)=(306,485) gives Mc=72,Md=8 and closing (1,4).
The first retained source is proper, with all 306 rows and closure checked,
minimum floor height 11 and maximum 38. Its word is retained separately.

## 3. Uniform height geometry and a local phase bound

The full-block multipliers and offsets are

```text
rc=81/64, beta_c in {65,89,125,179}/64,
rd=9/64,  beta_d in {7,19}/64.
```

Let rho=2^(-Lambda). The complete affine return is x0 -> rho*x0+T.
For all sufficiently large K, 1/4<=T<=16 is a convenient uniform bound.
Indeed the climb contribution is

```text
rho * sum_(j=0)^(Mc-1) beta_(c,j)*rc^(-j-1),
```

bounded above by 179/17 and below by rho*65/81. The descent contribution
is at most (9/4)*(19/55), and the closing offset at most 5/4. Thus

```text
x0 = T/(1-rho) = Theta(1/Lambda).
```

Moreover T_max/T_min<3 for fixed K,E: the weights of all offsets are fixed
and positive, and each random offset ranges by a factor less than three.
This bounds the range of x0 over all draws by a factor three.

The exact positive correction identity is

```text
log2 x_i = log2 x0+i*alpha-A_i+eps_i,
0<=eps_i<=Lambda,
Lambda=sum_i log2(1+1/(3*x_i)).
```

Consequently xmin>=1/[3*(2^Lambda-1)]=Omega(1/Lambda). By LF2,
c*K^(-kappa)<=Lambda<1/K, so every floor height is at least
log2 K-O(1), while log2 x0<=kappa*log2 K+O(1).

At successive climb endpoints the deterministic part rises by
sigma=4alpha-6>0; at descent endpoints it falls by tau=6-2alpha>0.
Within a block its deviation is bounded by an absolute constant. The
closing block has bounded length. It follows directly that:

* maximum floor height is O(K), and is at most K for all sufficiently
  large K;
* at most C(W+1) labels lie in any height interval of width W;
* labels in one such interval on one region occupy a temporal window of
  at most C(W+1) rows;
* every label of height at most H is within C(H+1) rows of the valley,
  on its side of the cyclic word; hence two such labels have a shorter
  cyclic separation q<=C(H+1);
* for any fixed label the possible heights over all draws lie in an
  interval of bounded length. Completed-block sums are fixed; the one
  partial-block prefix has bounded variation and x0 varies by a factor
  less than three. Thus finitely many height and annular-order recipes,
  bounded independently of K, suffice for each fixed support of size<=4.

For concreteness, a climb portion in a width-W band has span at most
16(W+10) rows, a descent portion at most 2(W+10), once Lambda<1.
The bounded closing portion can be included by enlarging the constant.

We need a phase separation depending on HEIGHT rather than K. Let q_prev
be the previous convergent denominator, with numerator E_prev. Elementary
best approximation for convergents gives

```text
delta_K=min_(1<=q<K)||q alpha||=q_prev*alpha-E_prev>Lambda.
```

Since E/K is an upper convergent, the preceding one is lower, and

```text
delta_K-Lambda=(K+q_prev)*alpha-(E+E_prev)>0.
```

LF2 therefore gives delta_K-Lambda>=c1*K^(-kappa), after changing c1.
For two labels of heights<=H take the shorter cyclic arc q<=C(H+1).
Set t=||q alpha||>=c2*(H+2)^(-kappa). If Lambda<=t/2, the phase
identity gives separation at least t/2. If Lambda>t/2, Lambda<1/K gives
K<2/t<=C2*(H+2)^kappa, and the global separation gives instead
c3*(H+2)^(-kappa^2). Thus there are fixed c4>0,kappa4 such that

```text
|log2(x_i/x_j)| >= c4*(H+2)^(-kappa4) > 2^(-r(H))  (i!=j),
r(H)=ceil(C4*log2(H+2)+C5)=O(log(H+2)).
```

This is uniform in K and in every draw. The constants are very large;
nothing substitutes the experimentally small r=15 or 18 for them.

## 4. Strengthening the wide-height real bound

Let H be maximum ACTIVE height, B=max |c_i| for the actual vector, and
r=r(H). For an ordinary pair the phase bound gives the required raw
separation directly. For a canonical or bounded member with active
height spread greater than r+7, the following strengthened form of the
coefficient-scaled inequality of L2319 holds:

```text
|Z| >= B*2^(H-r-6).                                  (W)
```

For distinct triangle heights h1<h2<h3, put a=h2-h1,b=h3-h2,
g=2^gcd(a,b)-1, and C3=2^b(2^a-1)/g. Up to sign the triangle is

```text
[(2^b-1)x1-(2^(a+b)-1)x2+(2^(a+b)-2^b)x3]/g.
```

Its middle coefficient has magnitude less than 2C3. If b>=4,
T>=(3/4)C3*x3 and C3>=16. The attached pair has magnitude <x3,
so |qT+pP|>=(1/2)|q|C3*x3. The combined coefficient supremum is
at most 3|q|C3. If b<=3 then a>=r+5. Set beta=2^(-r-2).
The phase bound gives x3-x2>beta*x3 and

```text
T>(2^b/g)(2^a*beta-1)*x3 >= (7/8)C3*beta*x3.
```

Here C3*beta>7, so after paying |pP|<3*x3, the result is still
at least (3/7)|q|C3*beta*x3; the weaker constant 1/4 suffices.
Together with B<=3|q|C3 this gives (W), with room in its constant.
For distinct heights the attached new label is external. The two untouched
triangle coefficients are coprime; a common divisor of the combined
coefficients divides both p and q. Thus the actual combined gcd is one.

If the triangle degenerates, either the active heights all agree or the
form is a sum of two same-height pairs at different heights. In the latter
case the high pair has the phase separation 2^(H-r-1), the lower pair is
too small to cancel half of it when the height gap exceeds r+7, and B<=3.
All-equal fallback triangles and their corrections have one active height.
Zeros and inactive labels are not discarded in making this classification.

Exact first test: all 23,935 wide members of the 24,000 tested canonical
and legal bounded presentations satisfy even the sharper exponent H-r-5
at the certified finite-source value r=15. This test does not supply the
asymptotic constants in r(H).

## 5. One partition with long gaps and controlled common content

Fix epsilon=10^(-4). For a fixed actual coefficient candidate and its
height recipe H, put T=floor(epsilon*H), and merge consecutive active
labels when their cyclic row gap is less than T. There are at most four
labels. Since H<=K for sufficiently large K, not all cyclic gaps can be
less than T. The partition is well-defined; each cluster has span at most
3T, and every unused gap has at least T rows. Conditioning includes whole
blocks intersecting cluster interiors; this costs only bounded pieces
of the adjacent unused arcs.

For a cluster of ell rows and exponent sum S<=6ell, let the forward
leading coefficient be a/2^S. The backward leading coefficient is a/3^ell.
If Gamma=2^s2*3^s3 is the whole-partition content of L2310 of the WHOLE partition, Gamma
divides each nonzero integer a. Also

```text
|a| <= 4*B*3^ell*2^S <= 4*B*2^(8ell).
```

If all cluster leading coefficients vanish, the value is a formal constant
in Z[1/2] and in Z[1/3], hence an integer. It is zero or nonstrict.
Otherwise Gamma is bounded using any one nonzero a.

For the wide class (W), this immediately gives

```text
|Z|/Gamma >= 2^(H-r(H)-8ell-8) >= 2^(H/2)
```

for all sufficiently large H. This retains the coefficient factor B on
BOTH sides. It does not suppose that the largest-gap coefficient is a
unit, nor that its content transfers to the whole value. It applies to
the actual witness that refuted those assertions.

Ordinary pairs may use their phase lower bound in the same calculation.
Their B is one, so no width restriction is needed.

## 6. The narrow class: a single short cluster or two regional windows

For the remaining canonical and bounded forms let W=r(H)+7=O(log H).
Their coefficient supremum is at most 12*2^W. In each region all support
lies within O(W+1) rows. For sufficiently large H this span is less than
T. Hence the partition above has at most two clusters. If both occur,
one lies on each region, and each has span O(log H). Closing-row labels
cannot create a third separated cluster: at those low heights the nearby
portions of the two regions are also within O(W+1) rows through the valley.

If there is one cluster, apply the elementary single-window argument.
Writing Z=(a/2^S)X+B0, we have

```text
B=max_i |c_i| <= 12*2^W,
|B0| <= 8B*(3/2)^ell <= 96*2^W*(3/2)^ell,
X>=2^(H-ell),    S<=6ell,    ell<=3T.
```

Indeed the offset of each partial row composition is less than (3/2)^ell,
and there are at most four active labels; the factor eight is conservative.
For large H,

```text
X >= 192*2^(S+W)*(3/2)^ell,
```

because W=O(log H), ell<=3epsilon*H and
S+W+ell*log2(3/2)+8 < H-ell eventually.
If a=0 the value is an integer constant. Otherwise Gamma divides a,
the leading term dominates by a factor at least two, and

```text
|Z|/Gamma >= X/2^(S+1) >= 2^(H-ell-S-1) >= 2^(H/2).
```

Suppose there are two clusters. Let X,Y be their left endpoint states,
and collapse exactly to

```text
Z=A*X+B*Y+C0.
```

Each cluster has O(log H) rows and original coefficients of size
exp(O(log H)). Thus the rational logarithmic heights of A,B,C0 are
O(log H); every nonzero A or B has size at least exp(-O(log H));
|C0|<=exp(O(log H)); and Gamma<=exp(O(log H)). The endpoint heights
are between H-W and H. If only one leading coefficient is nonzero,
or both have the same sign, the large real margin follows immediately.

For opposite signs compare the homogeneous transfer along either arc
between X and Y. Both arcs have row length q>=T. If its multiplier
3^q/2^S were exactly the positive ratio of -A/B (or -B/A in the reverse
direction), then q would equal the three-adic valuation of that ratio.
But the latter is O(log H) because its rational height is O(log H),
whereas q>=epsilon*H-1. Thus the logarithmic form is nonzero for
sufficiently large H, before LF3 is applied.

Set L=log K. There are two regimes, which avoid using a full-period
denominator bound at the bottom.

**Bottom and intermediate height, H<=L^2.** Use the directed valley arc,
from the descent window to the climb window. Its length is q<=C(H+1)
by the mountain geometry. LF3 gives homogeneous relative separation
at least exp(-C6*(log(H+2))^2). The exact positive correction on this
arc is at most Lambda<1/K, which is smaller than half that separation
uniformly for H<=L^2 as K tends to infinity. For ratios outside [1/2,2]
separation is already bounded below by a constant; for ratios in that
interval, changing by the correction changes the difference by O(Lambda).
The local C0 is only polynomial in H. Since H>=log2 K-O(1), both this
constant and the correction are negligible against the homogeneous term.
After paying the polynomial coefficient and Gamma factors,

```text
log2(|Z|/Gamma) >= H-O((log(H+2))^2) >= H/2.
```

**High height, H>L^2.** Use the peak arc, from the climb window to the
descent window, of length at most K. Its affine transfer has the special
form

```text
Y=R*X+b,  R=3^q/2^S,  0<=b<=512*(1+R).              (P)
```

To see the uniform bound, start with at most three partial climb rows.
Their multiplier is at least 3/8 and offset at most 19/8. Subsequent
climb blocks give beta_up/R_up<=19/3+(8/3)*(179/17)<35.
Full descent blocks contribute at most 19/55; a final partial row has
multiplier at most 3/4 and offset at most 1/4. Thus the complete offset
is at most 35R+1; (P) is a conservative bound. The closing block is not
on this peak arc. Both endpoints have comparable heights within W, so
R<=Y/X<=2^(W+1), and the affine error B*b+C0 is polynomial in H.

LF3 now gives separation exp[-C7*log(H+2)*log(K+2)]. It implies

```text
log2(|Z|/Gamma)
   >= H-O(log(H+2)*log(K+2)) >= H/2,
```

uniformly for (log K)^2<H<=K as K tends to infinity. Indeed the ratio of
the error to H is maximal near the lower endpoint and is
O(log log K/log K). The polynomial affine error is also absorbed.

Thus the SAME partition used for the cylinders has the post-content real
margin H/2, unless it is a harmless integer formal constant. No non-formal
evaluated zero is silently dropped: the displayed lower bounds exclude
such zeros in the nonconstant cases for sufficiently large K.

First tests: 168 mixed-region narrow forms were collapsed exactly; 107
opposite-sign cases passed the nonvanishing test via the three-adic
valuation. Every tested peak affine transfer satisfies (P); the largest
observed b/(1+R) was about 17.94531. These small tests do not verify the
astronomically large asymptotic cutoff supplied by LF2 and LF3.

## 7. Cylinder tails without conditioning on a realized height

Work first with a fixed support, fixed coefficient/height/order candidate,
and the partition just specified. Condition on its internal blocks, with
whole endpoint blocks included. The scalar Gamma and its unit choices
are now fixed. Take

```text
m=n=floor(T/4).
```

For each prime, either only the total constant is a unit, giving valuation
zero, or choose a unit variable coefficient. Its m-bit future or n-row
past lies in its unused gap. The corresponding cylinders at other
clusters lie in their own disjoint gaps. Condition on the other cylinders,
then apply the injective PS residue law to the selected one.

Every whole climb block costs a residue atom factor 1/4 and every descent
block a factor 1/2. Whole blocks have six parity bits and at most four
odd rows. Endpoint pieces and the closing word cost only absolute
constants. Therefore, uniformly in the internal conditioning,

```text
P(v2(Z/Gamma)>=m) <= C8*2^(-m/6),
P(v3(Z/Gamma)>=n) <= C8*2^(-n/4).
```

The primes may select different clusters. Their joint independence is
never used. Since m+alpha*n<H/2 for the fixed small epsilon, strictness
of a nonconstant member implies at least one of these two high-valuation
events. Its probability is at most C9*exp(-c9*H), with c9>0 independent
of K. Formal constants give no strict event.

To apply this to actual heights, union over the bounded list of height and
order recipes for each support; do not condition on a realized height and
then claim the free bits remain independent. The real inequality is used
only on the event that the recipe is actual; the unconditional tail bounds
can be applied to its fixed coefficient vector. The internal-block
conditioning may then be averaged away without any exponential charge.

The direct finite cylinder test enumerates 2048 PS words with four climb
blocks, three descent blocks, and closing (1,4). It uses the two-cluster
vector e0-2e4+3e12-2e16, fixes the two occupied climb blocks, and checks
all 16 internal contexts. At precisions m=12,n=4 the exact tails obey
the unit-selected atom bounds in every context. A further stress pass uses
five vectors on those endpoints: (1,-2,3,-2), (3,-2,1,-2), (1,-9,3,5),
(9,-8,-3,2), and (81,-64,-81,64). All 10,240 evaluations pass. There are
76 nonzero-form internal contexts and 512 formal-zero evaluations; the
actual valuation tails contain six two-adic and 128 three-adic events.
The last vector is a difference of block constants and explicitly tests
the formal-constant case. These test conditional lemmas for fixed vectors;
the original-family reduction is separate.

## 8. Counting actual members and obtaining a proper source

The number of labels that can have height at most H in any draw is O(H+1),
uniformly in K. This follows from the deterministic mountain profiles and
the bounded height range of each label. The number of fixed-support
coefficient candidates with at most four active labels and active maximum
height H is therefore at most C10*(H+1)^4, after harmless overcounting.
One may use a larger fixed polynomial power without changing the argument.

Inactive presentation labels need explicit treatment. In a canonical
triangle with two equal heights the third coefficient is zero; all its
arbitrarily high inactive presentations give the same ordinary pair and
are counted once. A bounded pair attached at that zero label makes it
active, so its height enters H. If a nonzero triangle coefficient is
cancelled by the attached pair, the replacing pair label has the same
height. In the distinct-height case every presentation label is thus
bounded in height by the active maximum, or is replaced by an active label
of exactly its height. Equal-height fallbacks have bounded coefficients
on one height. This is why no uncharged factor K from a high inactive
label enters the union bound.

All nonzero supports have H>=Hmin=log2 K-O(1). Hence

```text
P(some strict member in F)
   <= C11 * sum_(H>=Hmin) (H+1)^4 exp(-c9*H) -> 0.
```

This includes all active heights and labels, not merely a low window.
The constants can be enormous; their positivity and independence of K,
not a numerical finite search, are what make the tail tend to zero.

Finally, the product law contains M=4^Mc*2^Md equiprobable words.
At label zero the full E-bit future parity string is different for every
choice of blocks. The conjugacy of the shortcut map with parity prefixes
makes its 2-adic residue modulo 2^E injective in these choices. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) On the
other hand x0=O(1/Lambda)=O(K^kappa), and eventually that range is below
2^E. Thus at most O(K^kappa) draws have integer x0, and

```text
P(integral source) <= O(K^kappa)/M -> 0.
```

Choose K so both bad probabilities sum to less than one. Some draw is
proper and has no strict member in F. Its common reduced denominator
is greater than one, its period is primitive, and its minimum tends to
infinity along any such choices.

## 9. Exact limitations, controls, and review target

The source is a family of literal positive rational cycles, used to test
a stronger supplier. It is not an integral orbit, and does not turn a
rational annulus into an integer forest. Integrality enters the original
target implication only through N(integer)>=1 and integer norm spacing.

The q=3,c=1 dependence is explicit: the multipliers 81/64 and 9/64;
the positive correction Lambda; the two/three-prime cylinders; and LF2,
LF3 for 2 and 3. These inputs do not exclude the 3x-1 or 5x+1 integer
control cycles. The construction proves supplier insufficiency, not
cycle exclusion; those controls remain preserved.

This argument uses the original coefficient forms essentially in (W)
and in the O(log H) coefficient heights of the narrow class. It does not
cover the height-dependent arbitrary recipe in L2310's raw-tail
counterexample. Norm-gap forms have prime-normalization coefficients on
up to eight labels; neither their rational heights nor their recipe counts
are bounded here. The explicit close-gap witnesses at K=190537 remain.

The load-bearing links specific to this argument are the uniform local
phase bound, the two-regime narrow-class comparison, and the height-recipe
union including inactive labels. They have no independent verification.
The existing false largest-gap bound is not used. No external theorem
beyond the published Matveev corollary is imported, and no finite test
is substituted for a uniform argument.

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence/_index|exact replay]]
retains every named finite witness and the source words. The proof uses
[[theory/g0_cycles/L2317_parity_separated_block_sources/_index|the literal source and atom law]],
[[theory/g0_cycles/L2319_wide_height_scaled_margin/_index|the coefficient-scaled wide bound]],
and [[theory/g0_cycles/L2310_cluster_content_reduction/_index|algebraic cluster content]].
The finite tests do not establish a usable threshold or exhibit a completely
avoiding source. This is an author-level barrier candidate, not a verified
whole-target result. Canonical norm-gap selection remains open.
