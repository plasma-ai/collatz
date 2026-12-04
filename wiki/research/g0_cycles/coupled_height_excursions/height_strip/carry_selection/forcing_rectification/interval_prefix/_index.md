---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix
desc: "Total interval collapse, attached-source obstruction and tested detached dyadic-prefix repairs."
tags: []
sources: []
created: 2026-10-28T12:45:56Z
updated: 2026-10-28T12:45:56Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/evidence/_index|evidence/]]: Exact interval, multiplier-schedule and dyadic-prefix checks.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/scheduled_controls|scheduled_controls]]: Matched conductors, exact schedule normalization and the limits of residue filters.

***

The target is a positive literal unit half-period reconstruction from one
primitive positive ordinary 3x+1 source avoiding 1, with odd half-period t,
exponent total 2a, and changing absolute half-height. Its full target conductor
is D=2^a-3^t. The two source rows exchange after t phases; both must arise
from the same closed ordinary integer source. Rational profiles and finite
paths do not supply that antecedent.

[[theory/g0_cycles/L7934_total_integer_interval_collapse/_index|L7934 proves the total-interval consumer]].
The construction below tests whether it can be supplied from the source and
then attempts a noninjective repair. All results are author-recorded; the
unit-source supplier remains open. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/scheduled_controls|Scheduled controls]]
retain their actual coefficients. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/evidence/_index|Executable evidence]]
reconstructs all declared finite tests and the known positive consumer control.

For source odd values x_i and physical exponents e_i, put
h_i=sum_(j=0)^(t-1)e_(i+j)-a, ell_i=max(-h_i,0), r_i=max(h_i,0),
P_i=2^ell_i x_i, Q_i=2^r_i x_(i+t), and
alpha_i=e_i+ell_i-ell_(i+1). Then P,Q exchange after t and follow
the same maps F_i(n)=(3n+low(n))/2^alpha_i, where low(n)=2^nu_2(n).
Both sum alpha_i=a and a<2t hold in the source domain. The latter
follows from multiplying 2^e_i=3+1/x_i<4. The conductors are
D=2^a-3^t and M=2^a+3^t, and t<a. For native controls the literal
forcing d is retained in F_i(n)=(3n+d low(n))/2^alpha_i.

## Source-cover obstruction


**Proved obstruction to the attempted construction.** Suppose such a
total interval chain contained both actual source coordinates P_i,Q_i
at every phase. Its composite would be nondecreasing and would send
P_0 to Q_0 and Q_0 to P_0. The source is primitive, so P_0!=Q_0: a tie
at positive height is impossible by parity, and a tie at height zero
would identify two ordinary values t steps apart. A nondecreasing map
cannot exchange two distinct ordered points. This is a contradiction.

Thus widening the source's phasewise convex hulls, while retaining both
boundary paths and requiring all intermediate integers to be ordinary,
cannot produce a cyclic total chain. A successful total-interval
construction must detach from the source; it cannot keep both exchanged
endpoints as trajectories inside the completed intervals. This does
not exclude arbitrary detached interval suppliers.

The failure already has a local unit illustration:

    F_2(13)=10, F_2(17)=13,
    F_2(15) is nonintegral, F_2(16)=16.

Both boundary paths are ordinary with nontrivial odd cores, but filling
the interval introduces both an undefined interior point and an image
outside the endpoint hull [10,13]. This is a finite-path test only.

Common phasewise injective changes of coordinates do not fix the
global problem. If they preserve positive literal unit edges and keep
the source exchange, the transformed two rows are still exchanged
trajectories, so the same total-interval contradiction applies. In
particular, a dyadic affine compression (n-c_i)/2^k_i can be integral
on both endpoints only if 2^k_i divides U_i. At every positive-height
phase, U_i is odd, forcing k_i=0. This identifies why a simple common
integer rescaling cannot generally shrink the source width.

### Repair: keep only phase-admissible integers

The ordinary domain of F_alpha is exactly alpha+1 residue classes
modulo 2^alpha. They are 0 and 2^(alpha-1), together with

    2^k * (-3^(-1) mod 2^(alpha-k)),  0<=k<=alpha-2.

This follows by writing n=2^k u with u odd. For k<alpha-1,
integrality requires 3u+1 divisible by 2^(alpha-k); for k>=alpha-1
it is automatic. The classes are distinct by their valuations.
The checker tests the formula for alpha=1..12 and n=1..8192.

Deleting the undefined points repairs the domain, but loses the
order theorem. The adjacent admissible inputs 112,113 at alpha=2
map to 88,85. All four numbers are coprime to three and have odd
cores greater than one. Thus the restricted domain still reverses
order, with output span three. The forbidden-width propagation in
the total-interval theorem cannot be used after interior points have been deleted.

**Standing:** the exact admissible-domain formula is proved; its
monotone-map repair is false. The resulting disconnected finite relation
still needs a source-conditioned cyclic compatibility argument. The
source itself supplies an exchanged pair, not a fixed target component.

## A genuinely noninjective correction: common dyadic prefixes

The next operation intentionally identifies the two source inputs at
each phase, so it is outside the injective/attached obstruction.
Let p_i=min(P_i,Q_i), z_i=max(P_i,Q_i). For B=2^k choose a common
rounding offset theta in [0,1) and set

    R_i = B floor(P_i/B+theta) = B floor(Q_i/B+theta).

This has an exact finite description:

    R_i is a positive multiple of B,
    z_i-B < R_i < p_i+B.

Indeed a common offset exists precisely when

    max(0,R_i-p_i) < min(B,R_i+B-z_i).

This characterization retains both source endpoints. It does not assume
that independently rounded phase choices form a literal row.

Three nested tests were run: common floors only; common floors and
ceilings; and every common offset. Keep only candidates whose odd core
exceeds one, which loses no possible target in the actual unit domain.
For the unshifted operation, R_i>=3B and R_i<p_i+B imply B<p_i/2,
so the local dyadic cut enumeration is complete for this declared family.

For each possible R_0, follow the actual deterministic map

    R_(i+1) = (3R_i+d low(R_i))/2^alpha_i

and reject an undefined edge, a value outside the next candidate set,
or failure to return to R_0 after t phases. This tests the complete
cyclic relation, not separate edge feasibility. The literal forcing is
the actual d of the native fixture; d=1 only at a genuine unit source.
For the scheduled control the actual multiplier m_i replaces 3.

Any accepted row is normalized by its common power of two and checked
for positive exact odd-core edges, full target D, canonical height
range, the complete inclusive envelope, both original endpoint charge
identities, nonzero signed charge, every binary carry through the upper
zero boundary, component detachment, and both primitive rank decreases.
The known native 5063 target  was passed through
this acceptance checker as a positive consumer control; it is not an
output of the prefix constructor.

### Exact failures of the unshifted construction

All three variants return zero on each of the eleven retained ordinary
native source fixtures and on the matched-conductor scheduled source
(9,1,3,3,3) in the matched-conductor test. In particular:

| Source forcing / schedule | Common-floor phase counts | All-common-offset phase counts |
| --- | --- | --- |
| 59 | (0,4,1) | (2,5,4) |
| 2741 | all nine zero | (0,0,0,0,0,2,0,0,0) |
| 5063 | (0,2,1,2,1,2,2) | (1,4,4,3,4,5,3) |
| 2617 | (0,0,1,0,1,0,0,1,0) | (0,1,3,4,2,1,3,2,2) |
| (9,1,3,3,3), d=1 | (0,1,2,3,2) | (4,4,4,4,3) |

The 5063 and 2617 native half cells and the scheduled half cell are
inhabited. Thus nonemptiness of a general native half cell does not make
this common-prefix family complete. Their exact forcing/multiplier
qualifications are retained; none is an actual ordinary unit 3x+1 source.

The local nonemptiness premise is refuted by
[[theory/g0_cycles/L7935_common_prefix_local_nonemptiness/_index|the unbounded pure-power family]].
The following shifted repair is tested on that exact obstruction.

## Repair the pure-power obstruction with shifted grids

Allow a grid shift c in {-3,-2,-1,0,1,2,3}:

    R_i = c+B floor((P_i-c)/B+theta)
        = c+B floor((Q_i-c)/B+theta).

The exact common-rounding interval is unchanged, but R_i lies in
c+B Z rather than B Z. The finite tested cut range is

    0<=k<=bit_length(max(P_i,Q_i))+(a-t)+3.

This is the declared tested constructor; no completeness theorem for
arbitrary shifts or unbounded cuts is asserted. The same literal
cyclic equations and acceptance checks are retained.

This repair DOES remove the local pure-power obstruction. For the
positive-height family above, R=2^K+3 is an available candidate,
is distinct from both source coordinates, is coprime to three and
has a nontrivial odd core. The symmetric even-K family also gains
the candidate 2^K+1. These facts are checked exactly.

It does not yet yield a global construction. The shifted test returns
zero accepted rows on all eleven native fixtures and on the scheduled
source. It has nonempty phase sets throughout, so the failure now is
cyclic compatibility rather than the preceding local empty-set defect.
For example, forcing 59 has candidate counts (57,75,71), forcing 2741
has (79,79,79,79,79,93,79,79,79), and forcing 5063 has
(68,89,89,82,89,96,82). No row closes. The scheduled source has
(68,77,64,64,70); at phase zero, 23 starts fail integrality, 42
leave the next candidate set, and three complete the traversal but
return to a different start. All 68 starts are accounted for.

The latter source has the original numerical window and both original
conductors, and its scheduled half cell is inhabited. Thus even with
those repairs, coefficient-uniform completeness of THIS shifted-grid
constructor is false. That is a statement about this explicit constructor,
not a refutation of the constant-3 joint ordinary unit implication.

**Exact remaining gap for this new construction:** prove that both full
closed ordinary UNIT 3x+1 source modes force a cyclic row in the stated
source-derived shifted-grid sets, or replace that restriction by a
constructible larger set while retaining full literal compatibility.
The current tests do not supply this implication. It is sufficient for
the win, with no claimed converse or strict-weakness classification.


## Remaining link and controls

The source-conditioned correlated graph, binary-product and detached-prefix
suppliers remain open. A full unit source must force compatible cyclic choices;
local nonemptiness, interval bounds and native success do not prove this.
The total-interval theorem uses multiplier3 and positive literal forcing1.
Negative 3x+1 and the specified 3x-1 and 5x+1 control cycles lack the source
antecedent; this is a scope check only. The scheduled reversing strip prevents
an indiscriminate extension of the interval theorem to variable multipliers.
Even half periods, constant height and omitted odd-gcd/coprime coverage are
separate. No whole-pillar or conjecture conclusion follows.
