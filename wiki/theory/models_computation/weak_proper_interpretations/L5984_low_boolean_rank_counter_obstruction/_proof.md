---
name: theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_proof
desc: "Reset words control weighted group errors, scalar rates, and outer zero floors."
tags: []
sources: []
created: 2026-10-27T11:50:49Z
updated: 2026-10-27T11:50:49Z
---

# theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_proof

***

Standing: author proof, not independently examined. The local checks test finite
interfaces only. The conclusion uses the author arithmetic sandwich and closed
endpoint-support arguments L5347 Section 1 and L5348, not L5342.

## Statement

Let each digit map have nonempty finite supports and finite real weights:

    H_b(x)_i = op_bi {x_j+w_bij : j in S_bi},
    G_b(x)_i = max(0,H_b(x)_i),                 b in {0,1}.

There are no constant arguments except the outer zero floors. Let p(1)>=0,
p(2n+b)=G_b(p(n)), and W(n)=floor(log2 n)+p_0(n). First discard coordinates
outside the closure R of {0} under all supports of both maps. All statements
below concern this restricted coordinate set D=R.

Define Boolean maps on subsets T of D by

    i in F_b(T) iff
        S_bi meets T,             when row (b,i) is max;
        S_bi is contained in T,    when row (b,i) is min.

Write F_w for their composition in the same left-to-right input convention as
the counter maps. Define the Boolean rank of w to be the cardinality of
F_w(2^D), including the two fixed subsets empty and D.

**Theorem.** If some word has Boolean rank at most three, then W cannot be weak
on every positive-integer shortcut 3x+1 edge above the 1,2 tail. This assertion
holds in any finite dimension and for arbitrary row types. It is an obstruction
to the specified counter format, not a proof or refutation of boundedness.

## 1. Word estimates and floors

Take B>=1 bounding all absolute weights. All maps H_b are monotone, topical
(H_b(x+c1)=H_b(x)+c1), and nonexpansive in the sup norm. Both H_b and G_b
change by at most B when their weights are replaced by zero; composition over
r letters changes by at most Br. The maps G_b are nonexpansive on nonnegative
vectors and satisfy G_b(x+c1)<=G_b(x)+c1 for x,c>=0.

For any compatible sequence of domains, put h_k=H_(b_1...b_k)(0). Fix a>=0 and a
constant c with

    c >= max p(1),
    h_k+(ak+c)1 >= 0             for every k<=N.

Then z_k=h_k+(ak+c)1 is an upper comparison trajectory for the floored system:

    G_bk(z_(k-1))
      = max(0,h_k+(a(k-1)+c)1) <= z_k.

Induction gives G_(b_1...b_N)(p(1))<=z_N. In particular, if every coordinate of h_k
is gamma*k+o(N), uniformly in k<=N, choose a=max(-gamma,0) and c=o(N). The
floored trajectory then has rate max(gamma,0), since it also dominates h_N
and zero. No hypothesis about the spread of the floored trajectory is needed.
This comparison works on changing nonempty domains too.

Here and below an asymptotically uniformly fair family means finite binary
words w of length N tending to infinity such that, for every fixed block
length J and eta>0, all intervals of length at least eta*N have their sliding
J-block frequencies tending uniformly to 2^(-J). This convention makes every
fixed-word-free interval have length o(N).

If scalar envelopes f^- and f^+ are respectively superadditive and subadditive,
are bounded in magnitude by B times word length, and have the same expected
fair-word rate lambda, the sliding-block argument in L5347 Section 1 gives

    f^-(v) = lambda*|v|+o(N),
    f^+(v) = lambda*|v|+o(N),

uniformly over substrings v of a uniformly fair word w of length N. For long
substrings apply the sliding-block bounds; substrings shorter than eta*N cost
at most O(B*eta*N), then let eta tend to zero. These are deterministic bounds
on the selected words, not an almost-sure premise about their endpoints.

## 2. Rank two

If F_u has image {empty,D}, then the zero-weight real map H_u^0(x) has all
coordinates equal. To see this, its superlevel sets are F_u({j:x_j>t}); all
are empty or D. The weighted product therefore has spread at most 2B|u|,
uniformly in its input. The same assertion holds for G_u on nonnegative inputs.
After the last occurrence of u, spread increases by at most 2B per letter.
Thus the H spread is o(N) on every uniformly fair family.

The global envelopes min H_w(0) and max H_w(0) are super/subadditive. On random
fair words the expected spread is bounded uniformly in N: the age of the last
occurrence of the fixed word u has an exponentially decaying tail. Hence their
expected rates agree, say gamma. The preceding sliding bounds give a common
H rate gamma on uniformly fair families, also for every macroscopic prefix.
Section 1 gives the G rate max(gamma,0). L5347's arithmetic sandwich, or the
one-state instance of L5348's consumer, excludes W.

There is also an exact decision criterion for the existence of a rank-two
word. In the directed graph of proper nonempty subsets, repeatedly remove any
state whose 0- or 1-successor has already been removed or is empty or D. If
nothing remains, every state has a path to an absorbing boundary. Concatenate
words which kill each surviving image in turn. Previously killed images stay
at a boundary, so this finite concatenation has rank two. Conversely a
nonempty closed subset of proper subsets prevents every word from having rank
two. This proves the Boolean pruning criterion used by the census.

## 3. Rank three gives two ordered groups and a synchronizing phase

Assume rank two is impossible and choose u of rank three, with

    F_u(2^D)={empty,A,D},          empty != A != D.

Let C={F_v(A):v any word}. Every T in C is proper and nonempty: a boundary
image would make uv have rank two. Also F_u(T)=A for every T in C. Thus the
finite phase automaton T -> F_b(T) is synchronized by u.

The zero-weight real map H_u^0 sends every vector to two ordered levels,
with its upper level on A and its lower level on D\A. This follows again by
looking at superlevel sets. Equal levels are allowed. From either H or G,
at time k after the last u ending at r, the actual vector is within

    B*(|u|+k-r)

in sup norm of an ordered two-level vector whose upper group is
T_k=F_(b_(r+1)...b_k)(A). The zero-weight suffix preserves the two levels because it
never collapses A. Consequently, on uniformly fair words, both group spreads
are o(N), and every upper-group value is at least every lower-group value
minus o(N), uniformly in k after the first u. The first u occurs at time o(N).
The same phase T_k is obtained by starting the finite automaton at A and
reading the whole prefix, since u synchronizes it.

For each phase transition T -> T'=F_b(T), define two restricted maps:

- An upper-group output row i in T' retains only arguments j in T.
- A lower-group output row i outside T' retains only arguments j outside T.

All these retained supports are nonempty. In an upper min row every original
argument was upper; in a lower max row every original argument was lower.
Only upper max rows and lower min rows discard cross-group arguments. The
restricted maps are topical and nonexpansive on their changing domains.

The zero-weight restricted product u makes each group's output coordinates
equal, for every incoming phase and every vector on that group. Embed the
input in a full vector with the other group separated far enough to preserve
the order; apply the two-level property of H_u^0. Thus each weighted restricted
product u has within-group spread at most 2B|u|.

## 4. The two restricted rates are genuinely scalar

For either group q in {lo,hi}, take the maximum/minimum output of its
restricted H_w(0), over ALL incoming phases T in C and all final coordinates.
Call these a_q^+(w), a_q^-(w). They are subadditive and superadditive,
respectively: at a cut the actual intermediate domain is one of the domains
already included in the envelopes.

Let tau be the end of the first occurrence of u, truncated at N when absent,
and let age be the age of the last occurrence, N when absent. After the first
u every initial phase has become A. Before it all coordinates are between
-B*tau and B*tau, and nonexpansiveness preserves the resulting inter-run
bound. The last u bounds the within-run spread. Therefore

    0 <= a_q^+(w)-a_q^-(w) <= 2B*(tau+|u|+age).

For random fair words E(tau) and E(age) are bounded independently of N. Use
disjoint |u|-blocks if an explicit geometric tail is wanted. The two expected
envelope rates therefore agree; denote them lambda_q. Section 1 gives, on
uniformly fair words, for every phase and every substring v,

    H^q_v(0)_i = lambda_q*|v|+o(N).

The error is uniform over all the finite phase and coordinate choices. The
floor comparison gives the corresponding rate max(lambda_q,0) for restricted
floored runs and their prefixes. This is the per-domain transfer missing from
BSS in the general sparse setting: here it is supplied by an actual reset
word, rather than inferred from syntactic dependency sets alone.

## 5. Ordered restricted rates: lambda_hi >= lambda_lo

Run the full H process and the two restricted processes along the same phase
path. At every time, full upper coordinates dominate their restricted H run
from a sufficiently small common initial value; full lower coordinates are
bounded above by their restricted run from a sufficiently large common value.
This uses exactly the direction of deleting arguments in the rows described
in Section 3. It is valid even while the actual vector is not ordered.
Thus, uniformly over prefixes,

    full_hi >= lambda_hi*k-o(N),
    full_lo <= lambda_lo*k+o(N).

Here a fixed initial value changes a topical run only by a fixed constant.
Let h^hi_k be the restricted upper H run from zero. The vector h^hi_k+c_N,
with c_N=o(N), dominates the full upper run. Indeed choose c_N to dominate
the initial vector and all cross inputs

    max(full_lo_(k-1))+B - min(h^hi_k).

Their positive parts are o(N) because lambda_hi>=lambda_lo. Upper max rows
are then bounded by this comparison vector, and upper min rows have no cross
inputs. The symmetric lower comparison h^lo_k-d_N, d_N=o(N), stays below
the full lower run: it lies below every cross input to a lower min row, since

    max(h^lo_k)+B - min(full_hi_(k-1)) <= o(N).

Lower max rows have no cross inputs. We have proved the full H rates
lambda_hi and lambda_lo on the respective phase groups, including equality.

For G, full lower coordinates are at most their restricted floored run, of
rate r_lo=max(lambda_lo,0), and full upper coordinates are at least their
restricted floored run, of rate r_hi=max(lambda_hi,0). For the missing upper
bound use

    z_k = h^hi_k + (a*k+c_N)1,
    a=max(-lambda_hi,0).

Choose c_N=o(N) so that z_k is nonnegative, dominates the initial upper vector,
and dominates every full lower cross input plus B. This is possible since
r_hi>=r_lo and the prefix estimates are uniform. The comparison from Section
1 and the upper-row description give full_G_hi<=z. Finally full_G>=full_H
and full_G>=0 give the missing lower bound r_lo on the lower group.

Hence the full G readout has rate r_hi or r_lo according only to whether
0 belongs to the final finite phase T_N. This is precisely RSC for this class.

## 6. Reversed restricted rates: lambda_hi < lambda_lo

It suffices to prove that the full H spread is o(N). Section 3 already gives
within-group spread o(N) and order up to o(N). If the final separation
min(hi)-max(lo) is at most 2B, the whole spread is o(N).

Otherwise take the last time after the first u when that separation was at
most 2B. At that time the whole spread is o(N), and one step increases it by
at most 2B. Until the endpoint, every upper argument exceeds every lower
argument by more than 2B, so all cross-group comparisons choose exactly the
retained group; the full evolution is exactly the pair of restricted H runs.
Their uniform substring estimates bound the final spread by

    o(N)+(lambda_hi-lambda_lo)*(remaining length) <= o(N).

If there was no such time, use the end of the first u as the initial time.
Its whole state has size o(N), since that time is o(N) and the original
initial vector is fixed. The same inequality applies. This handles every case.

The global full H envelopes are again min H_w(0) and max H_w(0). Their expected
rate difference is zero. One way to see this without an implicit uniformity
assumption is to use the preceding deterministic argument: for each error
there are fixed fairness parameters making the normalized spread that small;
random fair words meet those parameters with probability tending to one, and
the normalized spread is bounded by 2B. Fekete's inequalities give a common
expected rate gamma. Sliding-block transfer gives a common H rate gamma on
all uniformly fair families. Section 1 then gives the common G rate
max(gamma,0). This is the one-state form of RSC.

## 7. Arithmetic consumer and quantifiers

The asymptotic-family formulation above implies the quantitative RSC used in
L5348. Otherwise, for some fixed error, choose successively longer words fair
at all block lengths <=j, relative error 1/j, on intervals >=N/j, yet violating
the stated rate approximation. This diagonal family is asymptotically uniformly
fair and contradicts the estimates just proved. The automaton and rates are
fixed by the counter maps, independently of these fairness parameters.

L5348 then supplies actual expanding shortcut segments whose odd endpoint
states have closed finite support. At a minimum-rate source state, weakness
would give

    1+rho_source+epsilon >= q*(1+rho_target-epsilon),

where q>1 and rho_target>=rho_source>=0. For sufficiently small epsilon this
is impossible. All values are evaluated on actual finite canonical numerals
with the actual fixed leading state. This proves the theorem conditional only
on the cited author arithmetic results, with no general sparse RSC premise.

The theorem allows bounded cycles. Its arithmetic consumer is for 3x+1; it
makes no claim of control-map divergence. The separate exact control-segment
checks test integrality and the distinction between finite growth and one
unbounded orbit.
