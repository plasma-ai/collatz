---
name: theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_proof
desc: "Minimum-rank suffixes, common period phases, and positive source-state support."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-11-25T21:37:51Z
---

# theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_proof

***

## Statement and consumer

Let A be any deterministic finite automaton reading b(n), the binary word
below the leading 1. For an integer H>=1, fixed delta,eta>0 with eta<=1, and
epsilon>0 there is a nonempty finite set S of its states with this property:
for each s in S there are arbitrarily large actual odd integers x,y such
that

1. y is reached from x by t odd steps, one even step and K odd steps,
   all intermediate integers exceeding 1;
2. both words are uniformly (H,delta)-fair on every interval of at least
   eta times their respective lengths;
3. L(y)>=(q0-epsilon)L(x), q0=2 log2(3)/(1+log2(3));
4. A(b(x))=s and A(b(y)) belongs to S.

Here fairness counts each h-bit block, 1<=h<=H, among all fitting windows
in the interval, with relative error at most delta from 2^(-h). The value
of t and the set S may depend on the parameters but are fixed
before K tends to infinity. The statement asserts full source coverage
and closed target support; it does not assert that s equals the target.
A finite graph with an outgoing such edge at every vertex has a cycle.

**Conditional consumer.** Suppose finite nonnegative floored min/max
counters satisfy the following RSC assertion: there are a DFA A and
finitely many real rates rho_s such that, for every epsilon>0, suitable
uniform-fairness parameters ensure

    |p_0(w)-rho_(A(w)) |w|| <= epsilon |w|

for all sufficiently long words meeting those parameters. Then W=L+p_0
cannot be weak under Collatz. Apply the statement above with q=q0-epsilon'>1
and choose a state s of minimum rho_s in S. Nonnegativity of p_0 and
arbitrarily large source words implies rho_s>=-epsilon. Weakness on an
edge from s to z in S would require

    1+rho_s+epsilon >= q(1+rho_z-epsilon)
                        >= q(1+rho_s-epsilon).

This is impossible if epsilon<(q-1)/(2q). Thus RSC alone suffices for
the finite sparse barrier. Exact equality of endpoint states is unnecessary.

## 1. Finite automaton facts, including nonsynchronizing automata

Choose an accessible bottom strongly connected component Q and a word s0
which reaches it. All later input stays in Q. Let p be the period of the
directed graph on Q, so its vertices split into cyclic classes and every
letter advances the class by one.

Among the transformations of Q induced by finite words choose one of
minimum rank r, induced by a word u. For any word f containing u, the
image Qf has size r. For every word v,

    Qvf = Qf.                                                    (E)

Indeed Qvf is contained in Qf, while the rank of vf cannot be less than
r. Within any one cyclic class the same equality holds onto the
appropriate class of Qf: each target class has a unique possible source
class for the fixed word length.

Under independent fair bits the state process on Q is an irreducible
finite Markov chain of period p. Along sufficiently long free bit blocks,
each state in the allowed cyclic class has probability at least c_Q>0.
This is the ordinary finite irreducible-chain convergence on each period
class. It requires no independence of the eventual x and y states.

## 2. A fixed minimal-rank suffix in the integer construction

Choose t large enough for the desired block fairness and for the periodic
binary expansion of 1/3^t to contain u. This is possible explicitly:
2 has order P=2*3^(t-1) modulo q=3^t, so its powers traverse all units.
For any block of length h, its number of occurrences in the cyclic period
is (2/3)q2^(-h)+O(1), with an absolute error. Taking q sufficiently large
makes every h-block occur. The order formula follows inductively from
v3(2^(2*3^j)-1)=j+1.

In the construction

    n=a2^K-1,  c=(a2^(K+1)-1)/q,
    x=2^t c-1,                  y=a3^K-1,

choose even a with a2^(K+1)=1 modulo q. For K+1>=R,

    x = -1-2^t q^(-1) modulo 2^R.                              (F)

This low suffix is independent of a and K. The 2-adic expansion used
here specifies a residue of an actual integer; it is not an orbit input.
Since

    -1/q = D/(1-2^P),       D=(2^P-1)/q,

its binary digits repeat the P-digit block of 1/q. The subtraction of
1 in x changes one digit before the final 1^t. Choose R large enough
that the fixed R-bit suffix f contains an undisturbed occurrence of u.
For example two full periods beyond that changed digit suffice.
Then Qf has minimum rank r.

Require y to have the same R low bits. In addition to a modulo q impose

    a = -2^t q^(-1) 3^(-K) modulo 2^R.                         (G)

Take R>t. The residue in (G) is even and is compatible with the original
even-a condition. CRT gives one class modulo q2^R. Both x and y end in
the fixed minimal-rank word f.

## 3. Matching the leading component and the period phase

The same suffix alone need not put both endpoints into Q, or the same
period class. Both requirements can be enforced arithmetically.

Put theta=log2(3), d=K+t, choose a fixed integer c0>=R+3, and take

    M=floor(d theta)+c0.

Restrict K to a fixed arithmetic progression which fixes its residues
modulo p, ord_q(2) and ord_(2^R)(3). Since theta-1 is irrational, there
are arbitrarily large such K for which

    {d theta} is positive and arbitrarily small,
    floor(d theta)-d-1 = 0 modulo p.                           (P)

To see both at once, the dense rotation d(theta-1) modulo p can be
required to lie just above residue 1 (residue 0 when p=1). Irrationality
follows from 3^a != 2^b for positive integers a,b.

Write a=qQ0+rho and h=floor((a3^K-1)/2^M). Uniformly for a in its dyadic
interval,

    h/Q0 = 2^(-c0) 2^({d theta}) + o(1).                       (N)

Choose a small dyadic mantissa interval strictly inside the interval
specified by the leading binary digits 1s0. It can be chosen inside one
of the two length ranges covered by Q0 as a runs from 2^M to 2^(M+1).
Taking the fractional part in (P) small enough ensures that both Q0 and
h have prefix 1s0. Shrink to a fixed longer dyadic prefix of Q0, if
necessary, so that every allowed Q0 has this property. Endpoint x has
the leading digits of Q0 and y has those of h, so both enter Q through
s0. All these interval restrictions retain a positive proportion,
depending on the fixed parameters but not on K.

For this interval let e=L(Q0). Relation (N), with mantissas away from
their endpoints, gives L(h)=e-c0. The exact concatenation for x and y
then gives

    L(x)=e+K+1+t,       L(y)=e-c0+M,
    L(y)-L(x)=floor(d theta)-d-1 = 0 modulo p.

Thus their final states are in the same cyclic class. With the fixed
progression for K this class, call it j, can be fixed too; equivalently
pass to one of finitely many infinite phase subsequences.

## 4. Full source support and fairness simultaneously

Condition (G) fixes the low R bits of Q0, because q is odd. After the
fixed leading prefix of Q0 and before those fixed low bits, its remaining
bits can be taken uniformly and freely from a block whose length tends
to infinity. The resulting a form exactly the needed fixed congruence
class inside the selected interval.

The Markov-chain fact in section 1 gives every state of the allowed
cyclic class probability at least c_Q before the remaining fixed word
of x is read. That fixed continuation ends in f. By (E), every state
in

    S=(Qf) intersect cyclic_class_j

has an x-preimage with probability at least c_Q. This is uniform in K,
even though the long fixed middle word changes with K. The target y
starts in Q, ends in f, and has phase j, so its state always belongs to S.

The same restrictions preserve the fair-word argument. Q0 has fixed
prefix and suffix and a uniformly random middle. Its density relative
to unrestricted words is bounded by a constant. The low M bits of y
again have bounded density: the a are distinct modulo 2^M, multiplication
by 3^K is bijective there, and their count is a fixed positive fraction
of 2^M. For high h each fiber has at most

    2^M/(q2^R3^K)+O(1)

permitted a. This is a bounded multiple of the mean, since
2^M/3^K is comparable to 2^c0 q. Restricting the leading mantissa only
changes the constants. All unfair endpoint events have probability
tending to zero, including the uniform macroscopic-window tests, by
the random-block/periodic-block argument in [[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_proof|the arithmetic sandwich lemma]].

For large K that total probability is below c_Q. Consequently for every
s in S at least one permitted a has x-state s and both endpoints fair.
The y-state lies in S. Their length ratio tends to q0, unchanged by the
fixed c0, t and congruences. This proves the statement.

## 5. Exact scope

The evidence checks 250 pairs for each of three nonsynchronizing automata
with minimum ranks 3, 6, and 2. These are finite interface checks; they do
not prove the all-DFA theorem or uniform fairness at every tolerance.

Exact equality of endpoint states for every DFA is not proved here. The
source suffix cannot be freely prescribed: it is fixed by formula (F).
An occurrence of a minimum-rank word inside its long periodic portion
suffices instead. The rate approximation RSC in the conditional consumer
is not proved here; L8280 supplies it for finite floored min/max counters
at author standing. Erasing weights to obtain a finite semigroup does
not control translation errors accumulating at order word length.

Every comparison is a finite orbit segment of one positive integer. A family
of such segments is not a divergent orbit, and the argument does not forbid
bounded cycles of 3x-1 or infer 5x+1 divergence from finite growth.
