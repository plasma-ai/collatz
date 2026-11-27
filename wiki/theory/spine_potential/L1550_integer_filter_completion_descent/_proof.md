---
name: theory/spine_potential/L1550_integer_filter_completion_descent/_proof
desc: Complete author argument with exact integer guards and stated scope.
tags: []
sources: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:17:00Z
---

# theory/spine_potential/L1550_integer_filter_completion_descent/_proof

***

For a divergent positive integer source n, write

    A_t(n)=3^{O_t(n)}/2^t,
    L_t(n)=T^t(n)/A_t(n),   L(n)=lim_t L_t(n).

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's reciprocal bound]] gives 0<n<L(n)<infinity. If T^a(n)=T^b(m), the common future gives

    L(m)/L(n)=A_a(n)/A_b(m)=3^{O_a(n)-O_b(m)}2^{b-a}.       (1)

Thus a constructed positive divergent source whose completion ratio is
outside 2^Z 3^Z cannot meet the original orbit, even asynchronously.
This is a necessary condition for a meeting, not a converse.

The paired 32/23 macro words 1110110 and 1101110 have length seven,
five odd inputs, and carries 251 and 287. Put x_(7t)=36v_t-5 and
r=243/128. Their exact integer recurrence is

    128v_(t+1)=243v_t-9+epsilon_t,   epsilon_t in {0,1}.

The bounded real shadow is

    b_t=sum_(j>=0)(9-epsilon_(t+j))128^j/243^(j+1),
    8/115 <= b_t <= 9/115.

Hence v_t=C r^t+b_t, C=v_0-b_0>0, and L(x_0)=36C. For an integer
polynomial F with F(1)=1 and F(S)epsilon binary at EVERY index,
w_t=F(S)v_t is an integer chain of the same macro grammar. Its shadow
is the shadow of F(S)epsilon: the difference of the two bounded shadows
would multiply by r, so it is zero. Therefore

    w_t=C F(r) r^t+b'_t,
    L(36w_0-5)=F(r)L(x_0).                              (2)

For 0<F(r)<1, w_t is a positive integer for every t, since both terms
in this expression are positive. Thus 36w_t-5 is a positive divergent
actual orbit. In fact the original integer seed strictly decreases for
EVERY such factor, without the stronger real estimate F(r)<106/107:

    w_0-v_0=-(1-F(r))C+(b'_0-b_0)<1/115<1.

The integer difference is at most zero. Equality would give the same
initial integer and hence the same deterministic future, contradicting
the different positive completions in (2). Therefore w_0<v_0.
This argument needs infinite legal input and output chains; it is not
an unconditional assertion about arbitrary finite lifts.
No iteration of F is needed to obtain this one output.
If the input is a global minimum-completion divergent source, (2) is
already a contradiction. Coverage of such a minimum source remains open.

For the polynomial

    F(X)=-1-X^2+X^4+X^5+X^6+X^7-X^8,
    rho=F(r)=804341908383071/72057594037927936,

the numerator is greater than one and coprime to six; the denominator
is 2^56. Thus rho is outside 2^Z 3^Z. Conditional on a positive integer
input in the exact infinite domain, its output is in a different orbit
component by (1). This operation cannot be replaced by an inverse JOIN.

At a later paired entry y=T^j(n), the completion ratio relative to the
ORIGINAL source is rho A_j(n), not rho. A late-entry argument must supply
rho A_j(n)<1. A fixed factor does not automatically pay an unbounded
entry clock. The paired grammar does not cover arbitrary H2 profiles.


## Controls and the domain obligation

For completeness, the macro words 1110110 and 1101110 have length
seven, odd count five and carries 251 and 287. Substituting
x=36v-5 gives exactly the two displayed recurrences. Conversely, any
integer endpoint of one of these affine words enforces the word's unique
source congruence modulo 128. It therefore enforces all seven actual
parities. This applies to the transformed chain as well as the input.

The 3x-1 bounded cycles do not satisfy the positive divergent-completion
hypothesis; their normalized completion can be zero. For the 5x+1 paired
homogeneous multiplier 3125/128 the displayed polynomial is negative,
so its positive-source argument fails. These controls are checked in
the finite evidence. The conditional theorem never assumes that an
arbitrary formal binary tape is the orbit of a positive integer.

The [[theory/spine_potential/L1549_finite_uniform_filter_budget/_index|finite filter-budget theorem]]
blocks uniform amplification on the fixed independent block family; it
does not provide coverage of an actual minimum-completion source. An
arbitrary later entrance costs the full coefficient A_j, as above.
