---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/return_selection
title: Same-history recurrence and the nonzero-height gap
desc: |
  Finite affine recurrence, phase-free triples, shadow tests and the exact quantitative input still needed on an integer H2 history.
tags: []
sources: []
created: 2026-10-26T14:51:00Z
updated: 2026-10-26T14:51:00Z
---

# Same-history recurrence and the nonzero-height gap

***

The target is the same ordinary positive seed throughout. Write
$F_t(z)=P_tz+R_t$, $P_t=3^{O_t}/2^t$, $R_t=E_t/2^t$.
The [complete pair formula](content_bounds_and_exceptions.md) uses
$K(t,s)=|P_s-P_t|+|R_s-R_t|$ and
$S=v+c\log_2 3+\log_2g-\log_2K$.

## Qualitative content and contact recurrence

Let $(q,6)=1$, and let $h(q)$ be the order of the subgroup generated
by $2,3$ in $(\mathbb Z/q)^*$. The prefix affine maps modulo $q$
have at most $qh(q)$ states. Equality $F_t=F_s$ makes the intervening
map the identity modulo $q$, hence $q\mid g_{[t,s)}$.

Fix $r,j\ge0$. At cuts with $O_t\ge r$, record

\[
(P_t\bmod q,R_t\bmod q,R_t\bmod3^r,
 \text{the next }j\text{ bits}). \tag{1}
\]

There are at most $N=qh(q)3^r2^j$ states. Among $N+1$ cuts with
strictly increasing odd counts, a collision gives
$q\mid g$, $c\ge r$ and $v\ge j$. On a divergent integer H2
orbit, cofinal shallow pd cuts supply arbitrarily many eligible cuts:
its odd count must tend to infinity. Distinct endpoints give nonzero
evaluations. Thus these contacts are forced qualitatively, on one history.

Their score only satisfies

\[
S\ge\log_2(q3^r2^j)-\log_2K(t,s). \tag{2}
\]

To supply score $B$, this argument would need a selected collision with
$K<q3^r2^j/2^B$. H2 bounds neither its collision time nor this height.

For an actual source, state (1) is equivalent by CRT to

\[
(P_t\bmod q,z_t\bmod Q),\qquad Q=q3^r2^j.
\]

Indeed $z_t\equiv R_t\pmod{3^r}$ after $r$ odd steps, the
next $j$ bits encode $z_t\bmod2^j$, and the phase together with
$z_t\bmod q$ determines $R_t\bmod q$. The phase is not removed
by fixing the source: each phase admits all translations. Distinct
positive endpoints in one class have $|z_s-z_t|\ge Q$, and
$K\ge|z_s-z_t|/z_0\ge Q/z_0$. This is the consumer cost itself.

The exact test uses a de Bruijn macro tape encoded by $110,1110$,
six moduli and four $(r,j)$ pairs. All twenty-four selected collisions
are replayed on **one** common finite positive lift. The complete forms,
nonzero mismatch and (2) are checked. A finite lift is not asserted
to follow the formal completion or inherit its infinite pd property.

## Removing the phase with three actual returns

[[theory/g2_divergence/L4306_three_return_phase_elimination/_index|L4306]]
proves that three endpoints in one class modulo odd $q$ yield the exact
lattice projection

\[
L_q=\mathbb Z(U/d)+\mathbb Z(V/q),\qquad
[L_q:\mathbb ZX+\mathbb ZY]=qd,
\quad d=\gcd(q,\gcd(X_A,Y_A)).
\]

No multiplier phase must be matched. With $v=v_2(z_s-z_t)$, choosing
$u>s+v$ gives rank two and exact determinant valuation $u+v$.
Cofinal H2 supplies such triples qualitatively after every lower cutoff.

The remaining quantity is

\[
\mu(L,z_0)=\min\{|A|+|B|:(A,B)\in L,\ Az_0+B\ne0\}.
\tag{3}
\]

At triples whose endpoints also match modulo $2^j$, a supplier would
require $\mu(L,z_0)/2^{u+j}\to0$, after any further justified content
divisions. The fixed-integer consumer gives the lower bound $1/z_0$.
The unresolved implication is from divergence plus actual H2 to the
former behavior. It remains unknown, not refuted on that domain.

For any lattice basis, L4306 separates
$|\det L|=2^uem$, where $2^ue\mathbb Z$ is the evaluation ideal
and $m(1,-z_0)$ generates the zero direction. A determinant saving
can shorten that zero vector alone. Complete odd saturation with
the first pair fixed eventually has only zero evaluations among its
shortest vectors. Moving the first pair is outside this obstruction.

[[theory/g2_divergence/L4307_shallow_pd_lattice_anisotropy/_index|The actual global-depth-two family]]
also defeats a depth-only bound on lattice shape. Its complete return
content still yields the useful finite form $z+4$, so it supplies no
universal multiple-form obstruction. A usable repair has to exploit
divergence at one fixed source, beyond isolated pd triples.

## The real-shadow test

For the bounded-run alphabet $110,1110$, the block maps are
$z'=\lambda_i z+1/2$ with $\lambda_i=9/8$ or $27/16$.
Any formal future has the unique bounded shadow

\[
\epsilon_i=(1/2+\epsilon_{i+1})/\lambda_i,
\qquad 8/11\le\epsilon_i\le4.
\]

If starts $i,j$ share the next block word $w$, then
$\epsilon_i=(R_w+\epsilon_{i+|w|})/\lambda_w$, and therefore

\[
|\epsilon_i-\epsilon_j|\le\frac{36}{11\lambda_w}. \tag{4}
\]

On a compatible integer history at those cuts, $4\mid z_i$ and
$\Theta_i=P_i\Omega=z_i+\epsilon_i$. Thus
$\{\Theta_i/4\}=\epsilon_i/4$ modulo one (including the endpoint
$\epsilon_i=4$). The conditional width is at most $9/(11\lambda_w)$.
This clustering is automatic after conditioning on a future word.

The exact test replays a 128-block positive lift and computes shadows
using an all-$110$ formal completion. Every repeated group of lengths
$2,4,8,16,24,32$ satisfies (4). The infinite completion is used only
to define the shadows; literal integer realization is limited to the
finite prefix. No contradiction follows from its clustering.

A theorem for a full sequence of powers of one fixed multiplier does
not supply a spread bound for these adaptively selected occurrences.
The missing replacement would couple their occurrence frequency,
multiplier growth and actual integer lattice strongly enough to beat
(4). No such consequence of H2 is proved here.

Near-neutral returns present the same clock issue. The
[signed-height and dip bounds](height_and_failures.md), under reciprocal
summability, give only $1<\lambda\le1/(1-\eta_t)$ and
$Y_s/Y_t\le(1+\eta_t)/(1-\eta_t)$ with $\eta_t\to0$.
They do not control $s$ in terms of $t$ or force a useful return at
that height. This identifies a missing input, not a prohibition on
near-neutral suppliers.

## Continuing the actual-integer attack

The local algebra and qualitative occurrence links are proved at author
standing. The next link is a selection estimate for (3) on moving
triples, or an integer operation that replaces it. Its first tests must
retain the zero-direction scale, full numerical content and the actual
first mismatch. Frozen-pair saturation and depth-only shape are already
excluded; finite collision counts cannot substitute for a height bound.
The [integer-operation tests](integer_operations.md) give an alternative
first-failure formulation, with an explicit finite propagation failure.
