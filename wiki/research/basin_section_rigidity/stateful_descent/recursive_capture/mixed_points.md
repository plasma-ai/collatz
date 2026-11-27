---
name: research/basin_section_rigidity/stateful_descent/recursive_capture/mixed_points
desc: "Exact mixed-point certificate guards and the remaining no-adjacent-u induction."
tags: []
sources: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# research/basin_section_rigidity/stateful_descent/recursive_capture/mixed_points

***

A mixed point consists of a binary itinerary xi and a ternary coordinate
zeta. At a forward prefix f, a word W supplies an inverse certificate
when f(zeta)=W(0) mod 3^a_W. Its affine endpoint is E(n)=A*n+B,
with A=sigma_f/sigma_W. It pays asymptotically when A<1 or A=1,B<0.
Literal positive-integer capture additionally needs a nonnegative integer
endpoint below the particular original; a mixed point is not such an orbit.

The set M avoiding every paying certificate is closed because paying
cylinders are open. Its itinerary must start o, and its ternary coordinate
cannot be2 mod 3: u/p prefixes already contract, and initial V pays on
that residue. The image of M lies in the residue 2 mod 3, disjoint from M.
Universal reflection on a prefix o^k p, k>=1, is the literal identity
o^k p(n)=o^(k-1)u((n-1)/2); its owner is smaller than n. Thus an
avoided itinerary is o forever or begins o^k u.

Cancel common final letters of f and W. For a nonempty reduced f over
o/u, an unmatched o/u pair has incompatible ternary output residues;
hence a reduced paying W must end p. The empty f case requires its
own initial query. For W=W'p the exact test is

    e=(4*f(zeta)+2-W'(0))/sigma_W',
    A=4*sigma_f/sigma_W',
    pay iff A<1 or (A=1 and e<zeta).

In w=x+1 coordinates, f has the form sigma_f*(w+delta_f), where
delta_f is the sum of 1/(4*sigma_prefix) over u/p letters. Inverse
P/U subtract nonnegative offsets and V scales, so a paying endpoint
must be below zeta+delta_f. This condition prunes; it does not replace
the affine test on the equality-slope boundary. [[theory/models_computation/recursive_capture/L5851_relative_guard_mass/_index|Relative guard masses]]
prevent an unconditioned probability argument from closing the tail.

The remaining tested syntax starts o, contains no p and no adjacent u.
After its j-th u the slope is at least(9/8)^j, so delta_f<2.
At zeta=1 the only potentially useful integer endpoints lie below 3,
whose complete forward union is exactly {0,1,2}. Before integrality,
inverse letters reduce the dyadic denominator exponent. Within that
finite integer union only U(0)=0 loops; removing it leaves a finite
search. Exact slope and least-descendant bounds prune the side branches.
The positive reserve bounds the remaining inverse length only after the
first integer is known to be nonnegative. Before integrality, slope
pruning therefore requires that the all-V lower bound stay nonnegative
through the remaining dyadic depth. Otherwise the query continues to
the first integer and treats an unresolved negative branch as a failed
query, never as an avoidance certificate. The stated finite census
completes with this condition enforced.
Every earlier prefix and the initial query must be retained before
discarding a retracing first inverse letter.

The complete check through length 20 covers 28655 prefix words with no
paying certificate. This finite statement does not prove membership in
M at all depths. The all-depth question needs a derivative/offset
induction preserving the exact word structure. If lambda(y) is the
infimum derivative of guarded inverse words from y, a sufficient
strict-slope induction would require, at z=f(1), F=sigma_f,

    lambda(6z+4)>=1/(6F) after appending o,
    lambda(3z+2)>=1/(3F) after appending u.

Equality still needs the endpoint-offset test. The first expressions
are the new P side branches; retracing belongs to the earlier prefix.
The scalar slope, companion cone and Dyck relaxations of this proposed
induction are false by [[theory/models_computation/recursive_capture/L5849_dyck_packet_capture/_index|the guarded Dyck family]].
No all-depth bound is proved here. Even an aperiodic point in M would
not restore the false general packet-closure claim L5847 contradicts.
