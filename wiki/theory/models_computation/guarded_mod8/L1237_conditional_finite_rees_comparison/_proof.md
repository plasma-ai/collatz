---
name: theory/models_computation/guarded_mod8/L1237_conditional_finite_rees_comparison/_proof
desc: "Nonnegative reduced kernels and support-preserving loops give the finite Rees comparison under explicit wall and boundary hypotheses."
tags: []
sources: []
created: 2026-10-25T02:32:00Z
updated: 2026-10-25T02:32:00Z
---

# theory/models_computation/guarded_mod8/L1237_conditional_finite_rees_comparison/_proof

The group-law input now extends beyond the abelian case. The following
conditional comparison is proved by the construction below, at the inherited
author standing of L1229 and L1221/L1222/L1226. It requires:

1. Finitely many strongly connected unkillable diagonal components whose
   ordinary matrix products all have entries in {0,1}, with natural forward
   crossings and markers. Permutation components are included, splitting
   separate orbits if necessary.
2. An actual guarded expanding wall of L1222. A power of its binary period
   enters the minimum ideal of EVERY component. This is a finite monoid
   check and is an additional wall requirement.
3. Common fixed boundary words containing sufficiently many simultaneous
   minimum-ideal words, and an actually relevant positive free coefficient
   after those boundaries on the computed endpoint support.
4. Strict brackets on the finite reduced decorations, with exact pooling
   allowed only for identical kernels and with the actual joint stationary
   rates, not separate marginal rates or a guessed uniform denominator.

Under these inputs, the same finite-upper and natural-upper conclusions as
L1233 hold for the specified class.

### G1: the correct finite joint state and rates

For every component L1229 supplies C_i g R_lambda with nonnegative factors,
R_lambda C=I, and sandwich products R_lambda C_i in the corner group.
Right multiplication yields a deterministic row action and cocycle.
A minimum-ideal word resets that row action, because the row of a product
with a right minimum-ideal factor is the latter's row. Products of the
component bases synchronize by a concatenation of their reset words.
Use the recurrent class of this JOINT base.

Apply L1234 to its product cocycle. In the gauged coordinates its finite
positional state consists of lambda in the joint recurrent class, an
enlarged ordinary-reader value y in Gtilde, and k in the compatible K-coset
with kN equal to y's quotient coordinate. Its stationary mass is

    mu(lambda,y,k)=pi(lambda)/(|Gtilde| |N|).

Original row phases are recovered from k and the boundary gauges. This
formula, pushed onto the actual decoration, handles all quotient/base
correlations. When N is trivial the entire phase is a letter reader and
boundary term; it must not be made artificially uniform over the original
group. When every nontrivial character mixes, it reduces to the product
rates used in L1233. The finite stationary system can also be
solved directly over the rationals as a check.

The backward column action on I_j is synchronizing as well: a left
minimum-ideal word fixes the resulting column, regardless of the incoming
column. Its stationary law pi_Ij is rational. The column of a fresh iid
future word stabilizes as soon as that product enters the ideal. Computing
it backwards in a long iid word shows that its eventual distribution is
pi_Ij. It is independent of the strictly earlier joint state and the
crossing letter. Thus the unpooled top rate for a one-crossing decoration is

    mu(past state) * (1/2) * pi_Ij(future column).

Separate base laws,
separate phase groups, or the number of syntactic states are insufficient.

### The exact general reduced kernel

Suppose a crossing at letter b enters component j. Write its later diagonal
wait product as W=C_i h R_mu in the minimum ideal. For the actual target
pre-crossing row lambda_j and group g_j, let

    gamma=R_(lambda_j) D_b C,
    lambda_j' = lambda_j . b,
    P=R_(lambda_j') C_i.

Then g_end=g_j gamma P h. If the synchronized source data are g_s,lambda_s,
the whole one-crossing reduced kernel is

    g_s R_(lambda_s) X_b C_i (g_j gamma P)^(-1).         (G-RED)

Indeed W C g_end^(-1)=C_i h g_end^(-1), using R_mu C=I, and h cancels
in the indicated order. All inverses are permutation matrices, so every
factor remains nonnegative. No commutation assumption is used. G-RED is
finite data: source state, target state, b, and the future column i. This
derives the kernel rather than assuming a deterministic action on the
original physical states.

### G2: loops in a non-deterministic component

Fix a physical state v occurring with positive weight between two crossings.
Choose a nonzero minimum-ideal word W in its component. Some entry of W is
positive. Strong connectivity supplies a path from v to that entry's row
and from its column back to v. Their concatenation V has (D_V)_(v,v)=1,
contains W, and returns the selected path state. Repeat V to a power whose
reading is identity in the enlarged ordinary group Gtilde. The selected
diagonal path still returns, and the loop still contains a reset word.

Inserting that loop separates the crossings without changing the ordinary
reader or its quotient coordinate. It may change the mixing N-coordinate,
which is allowed by the full compatible fiber. The fixed suffix resets the
terminal bases, so the boundary gauges are unchanged there. Therefore the
same maximum-degree argument as J(d) eliminates clustered leading macros.
This proof uses strong connectivity and a nonzero ideal word explicitly;
it does not assume every physical row survives every letter.

### G3: waits and boundaries

Concatenate one ideal word for each component to obtain Q. If a long
diagonal segment avoids ideal entry, it avoids Q. Disjoint copies of Q give
geometric iid avoidance; finitely many crossings give a polynomial factor,
and bounded diagonal products give the weighted summability required by
L1226. A leading word containing B copies of Q confines initial boundary
terms to a fixed finite word. A tail satisfying input 2 supplies the same
property for the fixed suffix and a uniform finite bound for periodic-tail
macro lengths. This proves the needed order of limits and boundary matching.

Input 2 cannot be dropped silently. On the three-state base
f0=(1,2,0), f1=(0,1,0), the word 1001 resets, but the period 01 acts as
(1,0,0), whose image {0,1} is swapped. Every positive power has rank two,
while the global minimum rank is one. Thus a synchronizing automaton need
not reach its minimum ideal on a given periodic input.

There is also an exact counterexample using an ACTUAL guarded wall. Let W
be K3's actual binary period, of length P=138. On the 276 states
0,...,2P-1, define the letter maps by

    d_b(i)=i+1 modulo 2P if b=W_(i modulo P), and 0 otherwise.

Matching edges form a directed cycle through every state, so the component
is strongly connected. Every digit matrix is deterministic, so it is
unkillable and all products are 0/1. The letter opposite W_0, repeated P
times, resets every state to 0: a mismatching letter is met within a period,
and state 0 is then fixed. Its minimum ideal therefore has rank one and
trivial corner group. But reading W sends 0 to P and P to 0, so every
positive power of the actual period has rank at least two. The checker
constructs all 276 transitions and verifies these statements. Thus ideal
entry does not follow even from an admissible guarded Collatz wall.

The same construction works for every nonconstant periodic binary word.
Consequently no fixed finite menu of walls can provide ideal entry for
every finite family of components: put the corresponding avoidance
component for each wall into that family. The wall must depend on the
reader. This refutes the omitted input, not the guarded comparison itself
when its bracket/entry hypotheses are actually met.

The proposed “three-state cycle plus rank-one reset has corner group C3”
test is also false. Its monoid has six elements and its minimum ideal is
the three constants, so its corner group is trivial. It exercises a
reset boundary, but cannot test a nontrivial abelian phase. The genuine
nine-state lifts and the nonabelian S3 example in L1234 test that issue.

### Conclusion and limits

The exact nonnegative expansion, geometric truncation, support-preserving
loop insertion, and finite joint rates reduce the leading comparison to
input 4. Positive brackets give the derivative increase; L1234 and L1221/
L1222 supply the actual endpoint atom; zero free degree is bounded exactly.
This proves the repaired conditional G, for finite nonabelian as well as
abelian corner groups.

It supplies neither input 2/4 for every automaton nor input 3 for arbitrary
markers. Those remain arithmetic wall supply and accepted support. It also
does not include unbounded or killed diagonal components merely by calling
them Rees components.
