---
name: theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/_proof
desc: "Suffix expansion, a Boolean reset filter, and weighted renewal and floor bounds."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L5982_constant_row_counter_obstruction/_proof

***

Write C(n)=n/2 for even n and (3n+1)/2 for odd n, L(n)=floor(log2 n), and
b(n) for the binary word below its actual leading 1. Let p(1) be a fixed
nonnegative finite vector, p(2m+b)=G_b(p(m)), and W(n)=L(n)+p_0(n).

The family has finitely many counters and

    G_bi(p)=max(0, op_bi(c_bi, p_0+w_bi0,...,p_(h-1)+w_bi,h-1)),

with every counter argument present. Each op is min or max. The constant
argument is present in every row except (b,i)=(1,0). The zero readout row is
max; the one readout row is min. The original positive zero self-weight
condition may be retained, but the exclusion below does not need it.

Choose B>=1 bounding the absolute values of every finite weight and constant.
The claim is that W cannot satisfy W(n)>=W(C(n)) for all n>=2. Properness
W>=L already holds by construction.

## 1. Every fixed binary suffix admits arbitrarily expanding comparisons

This elementary arithmetic lemma is more general than the inverse-period test.
Fix r>=1 and 0<=z<2^r. Iterate C on z for r steps, allowing C(0)=0 only for
this residue calculation. Write c=C^r(z), and let a be the number of odd steps
in that residue calculation. For every k>=0,

    C^r(z+2^r k)=c+3^a k.                         (1)

Indeed, at step i<r the two intermediate values differ by
3^(a_i) 2^(r-i) k, which is even. They have identical parity; induction gives
the displayed formula. This proves the formula without substituting a
2-adic state for a positive integer.

For an arbitrarily large K, choose 1<=A<=3^a satisfying

    A 2^K = c+1 (mod 3^a),

using A=3^a for the zero residue. Set

    k=(A 2^K-1-c)/3^a,
    n=z+2^r k,             y=A 3^K-1.

For K sufficiently large, k is a positive integer, n has the specified
suffix z modulo 2^r, all intermediate values exceed 1, and

    n --r steps--> A 2^K-1 --K odd steps--> y.     (2)

The last identity follows from
C^i(A 2^K-1)=A 3^i 2^(K-i)-1, 0<=i<=K.
Since A lies in a fixed finite set,

    L(y)-L(n)=(log2 3-1)K+O_r(1) -> infinity.     (3)

Consequently, any value W=L+p_0 with p_0>=0 and all the weak comparisons
must have p_0 unbounded on every fixed suffix cylinder. If p_0 were bounded
there by D, (2) would give L(n)+D>=W(n)>=W(y)>=L(y), contradicting (3).

## 2. A finite Boolean filter for general counter maps

This part applies to finite min/max-plus maps with nonnegative floors, including
sparse maps, not just the complete family above. Replace every translation
and fixed constant by zero to obtain the positively homogeneous recession maps
g_b on the nonnegative cone. They are monotone and 1-Lipschitz in sup norm,
and

    ||G_b(p)-g_b(p)||_infinity <= B.

For a word v of length r, nonexpansiveness gives

    ||G_v(p)-g_v(p)||_infinity <= rB.              (4)

Suppose (g_v(1,...,1))_0=0. For p>=0, put M=max_i p_i. Monotonicity and
positive homogeneity imply

    0 <= (g_v(p))_0 <= M(g_v(1,...,1))_0=0.

Hence (G_v(p))_0<=rB for every p>=0. Every canonical word ending in v has
p_0<=rB, contradicting section 1. Thus a necessary condition for a certificate
is

    (g_v(1,...,1))_0=1 for every finite word v.    (5)

Each g_b maps {0,1}^h into itself. Condition (5) is exactly a finite
reachability check on at most 2^h Boolean states, starting at the all-one
state, and forbidding a state with readout zero. It is necessary only; passing
it does not supply the odd inequalities or an invariant.

## 3. The complete family's auxiliary rows must all be max

If an auxiliary row i>=1 is a min row on digit b, its constant argument gives
(G_b(p))_i<=B for all p>=0. Completeness of the one readout row gives

    (G_1(G_b(p)))_0<=2B.

Thus b1 is a forbidden reset suffix from section 1 (or from the Boolean
test): 01 if b=0, and 11 if b=1. Every auxiliary row on both digits must
therefore be max in any hypothetical certificate from the stated family.

For B=8, explicit witnesses are

    536870911=2^29-1 -> 3^29-1=68630377364882,
    2863311529=(2^33-5)/3 -> 3^31-1=617673396283946.

The first segment has 29 steps and endpoints of lengths 28 and 45; its
start ends in 11. The second has 33 steps (one odd, one even, 31 odd) and
lengths 31 and 49; its start ends in 01. Both length gains exceed 2B=16.

## 4. A homogeneous reset lemma, with the rate proved on the right monoid

Remove all constants and all nonnegative floors from the remaining maps.
Denote the homogeneous topical maps by H_0,H_1. Each row is a min or max
of p_j+w_bij. H_0 has only complete max rows, so for every p,

    span(H_0(p)) <= 2B.                          (6)

Both maps are monotone, additively homogeneous and sup-norm nonexpansive;
||H_b(0)||<=B. Let

    F(w)=max_i(H_w(0))_i,             D=2B.

Then |F(w)|<=B|w|. If u ends in zero, write
H_u(0)=F(u)1+v with -D1<=v<=0. Monotonicity and homogeneity imply, for
every vword,

    F(u)+F(vword)-D <= F(uvword) <= F(u)+F(vword). (7)

Thus F has bounded concatenation defect on the monoid of words ending in
zero. There is no claim of bounded defect on all binary words. Deleting a
terminal run of t ones from a word ending earlier in zero changes F by at
most Bt+D, again by (6), homogeneity and ||H_1^t(0)||<=Bt.

Here are details turning (7) into a fair-word rate; this is the substantive
uniformity step. Use the countable alphabet z_k=1^k0, k>=0. For independent
K_i with P(K_i=k)=2^(-k-1), let

    a_J=E F(z_(K_1)...z_(K_J)).

These expectations are absolutely convergent because E|z_K|=2. Formula (7)
gives a_J+a_M-D<=a_(J+M)<=a_J+a_M. Subadditivity and the corresponding
superadditive bound show that a_J/J converges to a real number ell, and

    ell <= a_J/J <= ell+D/J.

Put lambda=ell/2.

For a long binary word w, number its successive zeros. Partition it into
blocks containing J successive zeros, at each of the J possible offsets in
this zero numbering, and average those J decompositions. Applying (7) at
each join gives

    F(w)=(1/J) sum_i F(z_(k_i)...z_(k_(i+J-1))) + error,

where the defect part of the error is at most D|w|/J. The boundary part is
at most a constant times BJ(R_max+1)+D, where R_max is the longest run
of ones (including initial and terminal runs).

The sum over blocks with all k_i<=R is determined by frequencies of the
finitely many binary patterns

    0 1^(k_1)0 ... 1^(k_J)0.

Their Bernoulli frequencies per input digit are
2^(-1-sum_i(k_i+1)). Therefore this truncated sum, divided by J|w|,
approaches its truncated contribution to a_J/(2J) whenever those block
frequencies approach the fair ones.

The omitted long blocks have a uniform quantitative bound. If a zero gap
has k>=R ones, then

    k+1 <= (R+1)(k-R+1).

The second factor counts the 1^R occurrences inside that gap. Each long gap
occurs in at most J blocks of J gaps. Short gaps included in a block flagged
by a long gap lie within J gaps of that long gap; their total contribution,
after division by J, is bounded by a constant times J(R+1) times the number
of 1^R occurrences. Thus the omitted contribution is

    O(B J(R+1) freq_w(1^R)) |w|.

The same bound holds in the geometric expectation. It tends to zero as R
grows, for fixed J, when the relevant frequencies are fair. This estimate
counts long-gap lengths; merely discarding their number would be invalid.

Given epsilon>0, first choose J large to control D/J, then R large to control
J(R+1)2^(-R), then finitely many block frequencies sufficiently accurate.
Choose the macroscopic-window tolerance eta small enough that R_max<=eta|w|+1
makes the boundary error small. The latter run bound follows already from
uniform fairness of 1-letter frequencies with tolerance less than 1.
The result is

    |F(w)-lambda|w|| <= epsilon|w|               (8)

for all sufficiently long uniformly fair words with the selected parameters.
It holds simultaneously on every suffix of length at least eta|w|, after
tightening the parameters. The choices are in this order and are independent
of the inverse depth used later.

## 5. Restoring constants and floors

Let p_j be the original nonnegative trajectory on a word w of length N, and
M_j=max_i p_ji. Its initial state is fixed. At a zero, its spread is at most
2B. Each one increases spread by at most 2B. Consequently, uniformly in j,

    span(p_j)<=span(p_0)+2B(1+R_max)=:S_N.        (9)

Every output is at most M_j+B, so M_(j+1)<=M_j+B. Also G_b>=H_b
componentwise. If min_i p_i>2B, all fixed constants and all floors are
inactive, and G_b(p)=H_b(p).

Set T_N=S_N+2B+M_0. If M_j>T_N, then min_i p_ji>2B. Let j be the last
time with M_j<=T_N, which exists since j=0 qualifies. If j=N the final
height is already small. Otherwise M_(j+1)<=T_N+B, and all following
transitions are exactly homogeneous. For the remaining suffix v,

    M_N <= T_N+B+F(v),

by nonexpansiveness, while monotonicity gives the independent lower bounds

    M_N>=0,             M_N>=F(w),

because p_0>=0 and G_b>=H_b. For a long suffix use (8); for a suffix shorter
than eta N use |F(v)|<=B eta N. Since S_N/N can be made arbitrarily small,

    M_N=max(lambda,0)N+o(N)

uniformly on uniformly fair words. Equation (9) gives the same rate for
the readout p_0. Thus the original scalar has the concentration law

    W(1w)=[1+max(lambda,0)]|w|+o(|w|),            (10)

with rate at least 1. This controls the floor by the last visit to a small
height, not by asserting that its effect is bounded for all time.

## 6. Actual fair source-to-target segments contradict (10)

The following construction avoids a suffix-dependent choice of inverse depth.
Fix t, let q=3^t, let M=3K, and choose a in [2^M,2^(M+1)) satisfying

    a 2^(K+1)=1 (mod q).

Put

    n=a 2^K-1,  c=(2n+1)/q,
    x=2^t c-1,  y=a 3^K-1.

These are positive integers, and x makes t odd steps to 2n, one even step
to n, then K odd steps to y. For fixed t,

    L(x)=4K+1-(log2 3-1)t+O(1),
    L(y)=(3+log2 3)K+O(1).

Their limiting length ratio is q_star=(3+log2 3)/4>1.

Write a=qQ+rho, 1<=rho<q. The congruence makes rho a unit and gives

    d=(rho 2^(K+1)-1)/q,         c=Q 2^(K+1)+d.

The integer d is odd. For large K, b(x) consists of b(Q), then the
fixed-width (K+1)-bit expansion of d-1, then 1^t. The middle is the first
K+1 digits of rho/q with its final 1 changed to 0; no long borrow is present.
The period of rho/q is a rotation of the period of 1/3^t. The residue cycle
of powers of 2 visits all units modulo 3^t: induction in the binomial
expansion of (1+3)^(3^j) gives v_3(4^(3^j)-1)=j+1, hence the order of
2 modulo 3^t is 2*3^(t-1), the number of units. Unit counting in dyadic intervals
gives h-block frequencies 2^(-h)+O(3^(-t)). Thus choose t large for the
finitely many fairness tests, and only then let K grow.

Both the high Q word and the y word can be made uniformly fair. The latter
requires a split; y itself does NOT have bounded density among all integers
of its full length. Here are the actual estimates. Uniform a in its interval,
conditioned on the fixed modulus q, gives bounded density for Q among
integers of its length. The low M bits of y are the image of a under the
permutation a -> a3^K-1 modulo 2^M, restricted to a fixed-density subset;
they too have bounded density. The high part floor(y/2^M) has fibers of
size at most ceil(2^M/3^K), before conditioning, and hence bounded density
after conditioning since M=3K>K log2 3. The constants can depend on t,
which has already been fixed. No independence between these two parts is used.

For each part, the elementary exponential block-count bound for uniform
binary words, at each of the finitely many offsets, and a union bound over
O(N^2) windows imply the required macroscopic-window fairness with probability
tending to one. Conditioning on a further fixed modulus or on a positive
fraction of a leading interval preserves this conclusion. Joining the fair
parts costs only the blocks crossing the joins: pieces shorter than a small
fraction of the window can be discarded, and the longer pieces have their
own fairness bounds. The fixed 1^t tail is negligible. Hence some actual
choices of a make both b(x) and b(y) uniformly fair to the same fixed tests.

Apply (10), with Lambda=1+max(lambda,0)>=1. Weakness along this one finite
orbit segment would give

    (Lambda+epsilon)L(x) >= W(x) >= W(y)
                              >= (Lambda-epsilon)L(y).

After K grows this implies epsilon>=Lambda(q_star-1)/(q_star+1). Choose
epsilon<(q_star-1)/(q_star+1) to obtain a contradiction. This proves the
stated complete-family exclusion at author standing.

## 7. Controls, exact coverage, and the surviving construction problem

All comparisons are finite trajectories of actual positive integers with their
actual leading digit. Different K give different starts. No family is called
a divergent orbit. Weak properness remains compatible with bounded 3x-1
cycles: for example 5->7->10->5 permits a constant weak value on its finite
cycle. The 5x+1 shortcut cycle 1->3->8->4->2->1 likewise has finite growing
segments and permits a constant value on the cycle. Neither observation
supplies a global proper weak value. The long odd stretches use the exact
3x+1 affine formula; a 5x+1
transport would require its different affine shift, and proves no divergence
merely by providing finite growing segments.

The conclusion is restricted to the specified constant placement.
Sparse maps and omitted constants in auxiliary minimum rows remain outside
it. The renewal-tail and floor arguments above are author derivations;
they have no independent whole-statement examination.
