---
name: theory/g2_divergence/L4892_zero_defect_growth_ladder/_proof
title: "A tilted tail maximum and a last-exit selector"
desc: "Geometric tail bounds at cofinal clocks, with the phase premise and remaining slow branch explicit."
tags: []
sources: []
created: 2026-10-28T11:40:00Z
updated: 2026-10-28T11:40:00Z
---

# A tilted tail maximum and a last-exit selector

***

Use the conventions of the [statement](_index.md). For either track Z let
P_Z(t)=3^(number of its odd steps before t)/2^t and put

    tau_Z(t)=sum_(v>=0, Z_(t+v) even) P_Z(t)/P_Z(t+v).

A summand at an even step is taken before that step. Ordinary divergence
of h follows from bounded lag by L4873. The finite positive completions
of L4880 give G->infinity and the exact identity

    c_t=q_t G_t Delta+p_t tau_Y(t)-q_t tau_X(t),
    Delta=(3/2)(Lambda(n)-2Lambda(h)).                  (1)

The quantities Lambda are real limits. Their equality is not an integer
identity and is an independent hypothesis here. Ordinary integrality
enters in the completion and divergence-transfer inputs, and later in the
H2 consumer. A formally chosen word does not supply those ordinary inputs.

## Positive lower exponential rate

Set W(u)=u log2-s_n(u)log3. L4880 implies

    W(u)->-infinity, log T^u n=-W(u)+O_n(1).

Moreover P_n(t+1)=(3/2)G_t. If
0<delta<liminf log(G_t)/t, then V(u)=W(u)+delta*u tends to minus
infinity. For every N its maximum over u>=N is attained; choose the last
maximizer r. These r are cofinal and satisfy, for every v>=0,

    W(r+v)-W(r)<=-delta*v.

At t=r-1 the reciprocal X weight is therefore at most exp(-delta*v).
Summing even over all v rather than just the zero positions gives

    tau_X(t)<=1/(1-exp(-delta)).                       (2)

Choose r beyond the tail on which |a|<=K. The X and Y odd counts on
[t,t+v) differ by a_(t+v)-a_t, so their reciprocal weights satisfy

    P_Y(t)/P_Y(t+v)
      =3^(a_(t+v)-a_t)*P_X(t)/P_X(t+v)
      <=3^(2K)*exp(-delta*v).

This does not assume that their zero positions coincide. Thus

    tau_Y(t)<=3^(2K)/(1-exp(-delta)).                  (3)

Under Delta=0, equations(1)-(3) and p,q<=3^K give, cofinally,

    |c_t|<=(3^(3K)+3^K)/(1-exp(-delta)).               (4)

This proves the supplier independently of any H2 condition. If n is the
least divergent H2 ordinary source, L4884 turns(4) into H2 of the same
h<n, conditional on exactly its stated L4864 premise. Bounded lag already
gives divergence of h, contradicting minimality. Since G->infinity,
liminf log(G_t)/t>=0. That lower limit must therefore be zero under the
conditional least-source hypotheses. Shifting the odd-count clock by one
gives the equivalent liminf s_n(u)/u=log2/log3.

## Actual last exits on the slow branch

For large integer j let r_j=max{t:G_t<=2^j}. The set is nonempty and
finite because G->infinity. At its final exit the multiplier is3/2,
because the only other step multiplier is1/2. Hence

    (2/3)*2^j<G_(r_j)<=2^j.

Also G_(r_j+1)<=3*2^j/2<2^(j+1), so r_(j+1)>r_j. Applying the
two bounds at j and j+1 yields

    4/3<G_(r_(j+1))/G_(r_j)<3.                        (5)

Take slow times t_i with log(G_(t_i))/t_i->0 and let
j_i=ceil(log2 G_(t_i)). Then j_i->infinity, j_i/t_i->0 and
r_(j_i)>=t_i. Thus r_j/j is unbounded. If all sufficiently late
differences r_(j+1)-r_j were bounded, r_j would be O(j), a
contradiction. The differences are therefore unbounded.

These are complete-future last exits of the actual original source.
A finite horizon cannot in general certify that no later return occurs.
Neither same-lag recurrence nor complete quietness of their endpoints
has been proved. The selector makes their multiplier bounded but
supplies no upper bound on a signed return numerator.

## Controls and remaining scope

The L4887 feedback path has |c_t| and log G_t of order sqrt(t),
Delta=0 and potentials tending to infinity. Both its words are formal
H2, and it has no asserted ordinary infinite realization. It meets the
slow branch and defeats a rate-only potential bound in that enlarged
class. It does not refute an estimate using the actual H1 companion.

A fast formal example has companion word01 followed by(110)^infinity;
the forced input is00 followed by the same tail. After two steps the
state is(0,0). The period multiplier is9/8 and its three positive
potentials are4,6,9. The first value is (4/9)/(1-8/9)=4; the other
phases follow by shifting. This agrees with(2)-(4).

For the actual3x-1 cycle5,7,10 the native homogeneous coordinate is
x-1, and its positive potential is4,6,9=x-1. The even kick is negative,
so the completed coordinate is zero. The cycle is not divergent. Repeated
odd inverses are1+(2/3)^j(y-1)>0 for y>=1, whereas for3x+1 they
are-1+(2/3)^j(y+1), eventually negative. A sign-free transplant would
discard this difference.

The maximum-selection argument also applies to multiplier five. It
supplies no quinary H2 consumer: the arithmetic discount3^33<2^53
used by the ternary consumer reverses for five. No convergence conclusion
for5x+1 follows from a multiplier selection alone.
