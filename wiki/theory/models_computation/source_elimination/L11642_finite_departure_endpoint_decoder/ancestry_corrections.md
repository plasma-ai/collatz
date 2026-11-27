---
name: theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/ancestry_corrections
title: "Static and prefix-dependent ancestry corrections"
desc: "Distinctness of transient ordinary ancestors charges each low-state loss at most once and yields necessary prefix bounds."
tags: []
sources: []
created: 2026-10-29T03:55:00Z
updated: 2026-10-29T03:55:00Z
---

# Static and prefix-dependent ancestry corrections

***

Let the U endpoint be a0=14 or20, with proved minimum positive ancestor
m=9 or20 respectively. Its ordinary forward orbit enters5->7->10->5
without returning to a0. Therefore every finite positive U path ending
at a0 has distinct states: a repetition would trap the orbit on a cycle
containing a0, a contradiction.

For any integer M>=m put

    rho_M=(M-1)/(2M-1),
    kappa_M=product over m<=b<M of [(b-1)/(2b-1)]/rho_M,
    C_M=(a0-1)/((m-1)*kappa_M).

With z=a-1, each odd forward U step multiplies z by3/2. Every even
ancestor is2b with b>=m, and its multiplier is(b-1)/(2b-1).
For b>=M that multiplier is at least rho_M. Each lower even ancestor
2b can occur at most once. Including every such possible loss, even
when it does not occur, gives for every p-odd,q-even path to a0

    (3/2)^p*rho_M^q*kappa_M <=(a0-1)/(a_start-1)
                                      <=(a0-1)/(m-1).

Equivalently (3/2)^p*rho_M^q<=C_M. This is an all-length estimate
with no assumption about other U orbits. Ordinary positivity and the
fact that one orbit cannot repeat a transient state are essential.

At the f-th O after either first departure, every native inverse
continuation must therefore have at least the least integer q satisfying

    3^f*rho_num^q*C_den <=2^f*rho_den^q*C_num.

Taking the maximum of these lower bounds over a finite chosen set of M
is valid. It can replace the weaker single-minimum bound in D3 without
changing the full3-adic unit, native-word grammar, original price or
both clocks. This estimate is applied only through the ordinary-shadow
boundary; no distinctness claim is made for its subsequent rational
shadow.


## Prefix-dependent refinement

Let U be the positive 3x-1 shortcut. The endpoints a0=14,20 are transient:
their explicit ordinary orbits reach the 5,7,10 cycle without returning to
a0. Their positive ancestor minima are m0=9,20. Hence every finite U path
ending at a0 has distinct states.

Fix M>=m0. For every integer b<M, compute its complete U path until a0 or
a repetition. If it does not close in the first test, label it unresolved
and conservatively retain it in every set below. No unresolved orbit is
assumed to converge. For an actual inverse prefix ending at a, let

    S_M(a) = {b: m0<=b<M and b's retained path contains a}
             together with any unresolved b in that interval,
    m_M(a) = min(S_M(a) union {M}),
    rho = (M-1)/(2M-1),
    kappa_M(a) = product over b in S_M(a) of
                    ((b-1)/(2b-1))/rho.

Every future ancestor of a is at least m_M(a): a smaller one is excluded
by its complete retained path. Every future even ancestor 2b with b<M has
b in S_M(a), since its next forward state is b and its path then reaches a.
Each such even state can occur only once. In the physical coordinate z=a-1,
an odd forward U step multiplies z by 3/2; an even step from 2b multiplies
it by (b-1)/(2b-1). All b>=M have multiplier at least rho. Consequently
every ordinary continuation with r odd and t even letters satisfies

    (3/2)^r rho^t kappa_M(a) <= (a-1)/(m_M(a)-1).       (D1)

The earlier visited states do not need to be carried separately: no such
state can precede a again, because that would put the transient endpoint
on a cycle. The complete small-orbit table already excludes those states.
Keeping a visited-state mask can only remove factors that were already
unavailable in this table. The implementation's explicit history checks
also test the equivalent prefix formulation.

For an actual first-departure root H=2^d 3^f-z, an inverse prefix with
coefficients (u,b,3^p), p<=f, has ordinary shadow

    a = 1+(u*z+b)/3^p.

If the original-price leading coefficient permits at most Q even letters
in the full residual word, a prefix with q even letters must satisfy (D1)
with r=f-p and t=Q-q in order to reach its shadow boundary. The full
positive rank and all native divisors are still used after that boundary.
A failed inequality is a sound branch exclusion. A successful inequality
does not supply a legal word, its next ternary unit, or a payer.

The finite check at M=128 resolves every small orbit used in the two tables,
and checks (D1) at every split of 650 native paths of length at most15:
8,573 exact prefix/continuation checks. The conditional remaining E bound
can strengthen the previous root-only estimate; many strict examples are
already dead modulo3 and must not be counted as new carry constructions.
No all-input or unbounded-excess progress follows from that refinement.

The three control cycles of U are allowed. They cannot be used as the
transient endpoint a0: repetition would then be legal and the once-only
low-state loss would be false. The +5 map has a different affine identity.
Integrality enters through one actual native ordinary shadow and its
fully resolved finite ancestor paths. After reserve, that shadow need not
be an ordinary integer, so D1 is not continued there.

These bounds can prune a full carry decoder but do not select a payer.
The direct endpoint compiler does not depend on this finite low-state table.
The standalone checks are retained in the shared evidence; no independent
tier follows from agreement between these finite implementations.
