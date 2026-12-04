---
name: theory/models_computation/L9650_two_path_boundary_completion/_proof
desc: "Exact argument, hypotheses, costs and limits."
tags: []
sources: []
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T10:43:46Z
---

# theory/models_computation/L9650_two_path_boundary_completion/_proof

***

## Algebraic completion

Put p=ab, q=cd, s=a+b, t=c+d, delta=s-t and R=p-q. Equal total
sums and products force

    g+h=e+f+delta, gh=(p/q)ef.                                (1)

For Q01, also put p_1=(a+1)(b+1), q_1=(c+1)(d+1). Expanding the
shifted product equality using (1) gives

    Fef+G(e+f)=B,
    F=q p_1-p q_1,
    G=q(p_1-q_1),
    B=q(q_1 delta-(p_1-q_1)).                                 (2)

For Q2, use a^2+b^2=s^2-2p and (1). The same form holds with

    F=R, G=-q delta, B=q(R-t delta).                          (3)

In either case this equation is equivalent to

    (Fe+G)(Ff+G)=C=G^2+FB                                   (4)

when F is nonzero. The constants factor over the four fixed endpoints:

    Q01: C=q q_1 (a-c)(b-c)(a-d)(b-d),
    Q2:  C=q     (a-c)(b-c)(a-d)(b-d).                        (5)

To check (5), the common nontrivial factor is

    R^2-t R delta+q delta^2
      =(R-c delta)(R-d delta)
      =(a-c)(b-c)(a-d)(b-d).

Substitution of (2) and (3) in G^2+FB gives the two factors in (5).
Every factor is nonzero by the four-distinct-endpoint assumption.

## Complete finite enumeration and height cost

For F!=0 enumerate the signed ordered divisor pairs U,V with UV=C.
There are 2*tau(|C|) such pairs. Require

    e=(U-G)/F, f=(V-G)/F

to be distinct positive odd integers. Discard repetitions by ordering e<f.
Require q|p ef and the discriminant

    (e+f+delta)^2-4p ef/q                                    (6)

to be a nonnegative square yielding distinct positive odd roots g<h.
Finally reject overlap among all eight endpoints. Equations (1)--(6)
prove both necessity and sufficiency for the stated algebraic balances.
All primes needed to factor C occur in the displayed endpoints and their
differences; no unrelated integer needs to be factored. Dividing F,G,B by
their common gcd divides C by its square and preserves the exact equation.

If F=0 in Q2, then R=0 and delta!=0, and (3) forces e+f=t. If F=0
in Q01, then q delta=R(t+1) and G=R q_1. Here R cannot be zero:
R=delta=0 would imply {a,b}={c,d}, contrary to distinct endpoints.
Substitution in (2) again gives e+f=t. In both cases (1) gives g+h=s.
Enumerate the finitely many positive odd e<f with e+f=t and test (1),
(6), and distinctness. One must retain the linear equation in this case;
(4) alone becomes an identity.

For F!=0 every integer factor has absolute value at most |C|, so with
M=(|C|+|G|)/|F|, all positive e,f are at most M. Equation (1) bounds
g,h by 2M+|delta|. If a,b,c,d<=H, (5) gives

    Q01: |C|<(H+1)^8, |G|<(H+1)^4,
    Q2:  |C|<=H^6,    |G|<=2H^3.

For F=0, each missing endpoint is less than 2H. These are finite
endpoint-height costs, not bounds on the length of a native joining path.

## The exact zero fibre and the joining condition

If overlap is allowed, {e,f}={c,d} and {g,h}={a,b} always solves
all balances. It is the unique identical-boundary-multiset solution:
because a,b,c,d are distinct, equality of the two four-element multisets
forces these two assignments. For Q01 its factors are explicitly

    Fc+G=-c(c+1)(a-d)(b-d),
    Fd+G=-d(d+1)(a-c)(b-c).                                  (7)

If a cycle is cut into four consecutive paths, endpoints repeat between
adjacent pieces. Its aggregate boundary is exactly this zero fibre.
Discarding it is legitimate in a search for four disjoint nonclosed paths;
discarding it as an argument against an ordinary cycle is not legitimate.
Neither (5) nor the factor count shows there is a nonzero small residual.

For a native completion, trace from e and f to their prescribed end set,
before hitting another start or an end already used by a fixed path, and
check that the four vertex sets are disjoint. Algebraic compatibility does
not force this. For example,

    A=(29,23,1007,1241), B=(17,53,551,1679)

satisfies Q01 and keeps the native paths 29->11->17 and 23->35->53.
The trajectory from 1007 first meets this boundary at 17 after 29 odd
steps, and the one from 1241 also meets 17, after eight steps. Both collide
with the first fixed end. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/_index|exact replay]] checks these trajectories and compares
the divisor enumeration to direct bounded enumeration in 110 cases,
including signed factors, F=0, and positive odd endpoints divisible by three.

The identity (4) itself does not require paths. Its native interpretation
uses integer endpoints from one actual trajectory on each edge; a complete
ordinary source imposes the additional cyclic joining which remains open
in the [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/native_flows|Q01 whole-source sketch]]. All four native
control cycles satisfy the zero-fibre equalities. This theorem is neither
an exclusion of them nor a nonterminal 3x+1 cycle exclusion.
