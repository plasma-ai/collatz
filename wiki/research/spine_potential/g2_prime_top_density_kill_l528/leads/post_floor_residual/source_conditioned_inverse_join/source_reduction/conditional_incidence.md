---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/conditional_incidence
desc: "Exact conditioned ternary head laws and disjoint first arrivals retain the physical CRT source; they supply no cumulative signed bound."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/conditional_incidence

## Exact conditional measure

Fix an original word (j,O,C), so x=(3^O n+C)/2^j. An incoming word
(M,P,C_u) satisfies its ternary guard exactly when

~~~text
2^M*3^O*n+D=0 modulo 3^P,
D=2^M*C-2^j*C_u.
~~~

If P<=O, every ternary source satisfies the condition when 3^P divides D,
and none does otherwise. If P>O, it is impossible unless 3^O divides D;
when that divisibility holds, it is one source class modulo 3^(P-O).
Its normalized ternary Haar measure is 3^(O-P), not 3^(-P).
The original binary cylinder does not remove this ternary conditioning.
Positivity and membership of a fixed physical annulus are additional guards.

For a counterexample to an O(1/A_j) cover bound, let u be the original word
with an initial odd symbol prepended. Then M=j+1, P=O+1,
C_u=3^O+2C, and m=(2n-1)/3. This is a positive actual source whenever
n=2 modulo 3 and n>1, with relative clock 3/2. Every finite GE binary
cylinder has such positive realizers by CRT. This same head persists to
every endpoint, giving conditional measure at least 1/3 at every depth.
A sum over endpoints counts the same gain repeatedly. Even a finite expected
number of events, by itself, would not imply a positive probability of zero
events.

## First arrivals

For a surplus cap S let H_j(S) be the ternary source classes modulo 3^S
admitting an integral strict head with P<=O_j+S. Appending the next
original symbol preserves its relative clock and surplus, so H_j is
increasing. Retain H_0 separately and use disjoint differences
D_j=H_j minus H_(j-1). The finite algebraic set is a catalog of guards;
physical positive sources still have to satisfy the original binary cylinder
and the full head equation.

A first strict meeting cannot have the same last symbol on both heads:
deleting that common injective branch would give an earlier strict meeting.
For GE an original even arrival has endpoint 1 modulo 3, so it has no odd
predecessor. Thus a new meeting after time zero has original odd arrival
z -> x=(3z+1)/2 and incoming even arrival. The last zero run of that
incoming head has even length 2h>=2, since x=2 modulo 3. Its last odd
source is

~~~text
r_h=4^h*z+(4^h-1)/3.
~~~

With E the maximum actual incoming clock, the alternative branch has a
strict gain exactly when E(r_h)>4^h*A_(j-1). This is an exact existence
test, not a lower bound on E. If a head from m to r_h has clock V,
the shifted inequality V(m+1)<=r_h+1 gives, after the suffix 10^(2h),

~~~text
W(m+1)<=x+4^(-h).
~~~

This improves the upper source bound. It does not force any arrival, and
its saving after division by A_j decays on an expanding GE path.

## Finite test and physical height

The [exact evidence](evidence/_index.md) tests all lengths allowed by strict
gain with surplus S=7 and gives the following disjoint covers of 2187
ternary source classes:

| Original three-block word | Nonzero new classes by time | Uncovered at time 21 |
| --- | --- | ---: |
| M0 M0 M0 | 1013 at 0; 15 at 1; 49 at 4; 1 at 8; 1 at 11 | 1108 |
| M1 M0 M0 | 1013 at 0; 15 at 1; 49 at 5 | 1110 |

No later time in those finite tests adds a new class. The row does not
exclude larger surplus or source-dependent waiting times.

At the original odd-count cap, all 1024 ten-block words have no strict
head forced by the endpoint's ternary data. The complete endpoint search
visits 31149984 states; propagation of any earlier gain would give an
endpoint gain with the same count surplus. This is a finite check only.
No universal original-count exclusion is proved, and the separate
39-symbol shorter-word witness prevents replacing the exact search by a
greedy policy on arbitrary words.

For example the new class at time 11 of M0 M0 M0 is 1092 modulo 2187.
The least positive CRT source combining that class with the original
11-symbol binary cylinder is 3441243. Its donor 3222527 has word
1111111111010101001100, length 22 and count 15, reaching 11024417.
The complete endpoint guard and both actual paths are replayed. This
positive Haar mass has no representative below one million in that cylinder.

For original binary residue r modulo 2^j and ternary residue a modulo 3^S,
let R be their least positive CRT residue modulo 2^j*3^S. Its contribution
to an annular statistic is the sum of the original weights over the actual
integers of that annulus congruent to R. Replacing that sum by ternary Haar
measure discards the physical source-height price. No new-arrival bound or
signed cumulative estimate of this original weighted sum is proved here.

The remaining input is a physical first-intersection supplier, or a forced
exit theorem for the same positive integer. A complete eligible-source atlas
restricts the search; it does not force an intersection.
