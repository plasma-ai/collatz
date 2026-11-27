---
name: theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/_proof
desc: "All-ones growth, a re-derived positional cycle argument, and the leading-state obstruction."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/_proof

***

Let p(1)>=0, p(2m+b)=G_b(p(m)), and W(n)=L(n)+p_0(n), with
L(n)=floor(log_2 n). Each coordinate map is

    (G_b(z))_i=max(0, op_(j in S_bi)(z_j+w_bij)),

where the nonempty S_bi is finite and op is either min or max. The growth
conclusion needs no structural zero-digit guard. The useful
weak guard is a max readout on zero containing its own coordinate with
weight at least -1.

## 1. An actual integer orbit forces positive one-digit growth

For every N>=1, the integer n=2^(N+1)-1 has canonical tail 1^N and takes
N+1 successive odd shortcut steps to y=3^(N+1)-1. Algebraically the
intermediate values are 3^t 2^(N+1-t)-1. All steps are above the 1,2 tail.
If W is weak on every actual edge, then

    N+(G_1^N(p(1)))_0 >= L(3^(N+1)-1).

Consequently

    liminf_(N->infinity) (G_1^N(p(1)))_0/N >= log_2(3)-1 > 1/2.    (1)

This condition is uniform over all initial counter sizes. Large initial
coordinates can fit a finite list of odd comparisons but cannot replace
the required asymptotic growth.

## 2. Finite games supply a necessary cycle certificate

For one fixed digit map G, there is a finite deterministic zero-sum
game representation. At a max row the maximizing player chooses an
enabled edge i->j of reward w_ij, or the zero absorbing state. At a min
row the maximizing player chooses between that zero absorbing state
and continuing; if continuing, the minimizing player chooses the enabled
edge i->j of reward w_ij. One such move is one counter step. The value of
the N-move game with terminal payoff p(1), extended by 0 at the absorbing
state, is exactly G^N(p(1)). This follows by induction on N.

Here is a self-contained positional argument for the rate information
needed below. Replace continuation values by beta times those values,
0<beta<1. The discounted Bellman map is a beta-contraction in the sup
norm, so it has a unique fixed vector u_beta. Choosing optimizing row
actions at this vector supplies stationary optimal policies for both
players. The usual verification follows directly by iterating their
Bellman inequalities and letting the bounded discounted terminal error
tend to zero.

There are finitely many stationary policy pairs. For each fixed pair the
discounted payoff is (I-beta P)^(-1)r, a vector of rational functions of
beta, where P is the deterministic transition matrix. Choose an optimal
pair on a sequence beta->1 on which the pair is fixed. Its finite Bellman
optimality inequalities are inequalities between rational functions.
Each has an eventually constant sign near 1 unless it is identically
zero, so this pair is optimal for every beta sufficiently close to 1.
Call it (sigma,tau).

Put g_i=lim_(beta->1)(1-beta)(u_beta)_i. The limit exists: for the fixed
pair, a path is ultimately periodic and the limit is its eventual mean
cycle reward. With sigma fixed, every cycle reachable from i has mean
at least g_i. Indeed, a simple path to any such cycle followed by that
cycle can be implemented by a stationary minimizing policy (use the
first intersection of the path with the cycle). Its discounted payoff
is at least u_beta at i. Multiplying by 1-beta and taking the limit gives
the stated bound. With tau fixed, the symmetric argument says that every
reachable cycle has mean at most g_i.

Any finite path decomposes into cycles and a residual simple path of
bounded length. Thus sigma ensures total N-move reward >=Ng_i-O(1),
and tau ensures total reward <=Ng_i+O(1). The finite terminal payoff
changes either bound by a constant. We have proved, for every state i,

    (G^N(p(1)))_i = Ng_i+O(1).                              (2)

The constants may depend on the map and initial vector. This is a theorem
about repeated application of ONE map. It does not prove RSC or any
uniform statement about mixed fair binary words.

Apply this to G=G_1. By (1), g_0>1/2. Fix sigma from the argument and let
S be the set reachable from readout state 0 when sigma is fixed. The zero
absorbing state is not in S, because it would supply a reachable cycle
of mean 0. Hence sigma continues at every min row in S and chooses a
genuine enabled edge at every max row in S. Every enabled successor of
a min row lies in S; each max row has its selected successor in S. Every
cycle of this selected graph has mean at least g_0>1/2.

Subtract 1/2 from every selected edge weight. There are no negative
cycles. Add an auxiliary terminal vertex and an edge of cost 0 to it
from each vertex. Shortest path costs v_i to that terminal are finite
and obey v_i<=w_ij-1/2+v_j on every selected edge. Therefore a necessary
condition for a weak proper counter certificate is:

    0 belongs to S;
    at each min row i in S, every enabled j belongs to S and
        w_1ij+v_j >= v_i+1/2;
    at each max row i in S, at least one enabled j belongs to S and
        w_1ij+v_j >= v_i+1/2.                              (3)

This is a finite Boolean/rational-linear formula with unbounded real
potentials and original weights. The readout's positive cycle condition
is necessary; it is not being imposed merely as an attractive sufficient
condition for a narrowed class. Replacing 1/2 by the full irrational
threshold is unnecessary for this rational necessary condition.

## 3. The leading state must lose a coordinate under zero

The actual edge 3->5 is also informative. If G_0(p(1))>=p(1)
coordinatewise, monotonicity gives

    p(5)=G_1(G_0(p(1)))>=G_1(p(1))=p(3),

whereas L(5)=L(3)+1. Thus W(5)>W(3), a contradiction. Some coordinate
must decrease under G_0 at the actual leading state. Under the structural
zero-readout self drift >=1, that coordinate must be auxiliary.

In particular p(1)=0 is impossible in ANY finite dimension for this
nonnegative monotone counter format. The zero-initialization solver
failure has this elementary explanation and does not justify narrowing
the unconstrained initial state to zero. Subtracting p(1) from each
coordinate changes the floor locations, so it is not a normalization
within the stated format.

## 4. The weak zero guard and controls

A zero readout self weight at least -1 gives (G_0(p))_0>=p_0-1, hence
W(2m)>=W(m). The coordinate that decreases at the leading state may
then be the readout itself. Requiring an auxiliary decrease would be an
unjustified restriction. The stronger self weight at least 1 forces
W(2m)>=W(m)+2 and excludes the native 3x-1 cycle 5->7->10->5.

By contrast, W=max(3,L), realized by p(1)=3 and both digit maps
p->max(0,p-1), is proper and constant on that cycle and on the native
5x+1 cycle 1->3->8->4->2->1. It is not a global certificate for either
map, and fails the 3x+1 edge 15->23. Its one-digit growth is zero, so
condition (1) correctly rejects it for 3x+1. The all-ones identity uses
the actual +1 term; it is not transported to other maps unchanged.

The one-digit game result does not imply a finite-state rate law for
mixed binary words. The construction still needs all actual carry
inequalities and the four invariant sets. Finite tests of these necessary
conditions are described in the counter construction page.
