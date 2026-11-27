---
name: research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/reset_transfer
desc: "An exact deferred-tail decoder refutes transfer through every reset head; a compatible ternary guard gives a scoped repair."
tags: []
sources: []
created: 2026-10-28T11:20:10Z
updated: 2026-10-28T11:20:10Z
---

# research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/reset_transfer

***

Use the literal S, P, U, V conventions and packet n=q8^t-3 of
[[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/_index|the shadow capture construction]].
The results here have author standing. The finite all-parameter decisions
use the unique affine decoder and the
[[theory/models_computation/recursive_capture/L5858_symbolic_run_decoder/_index|held symbolic compiler's exact finite fallback]].
The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/evidence/_index|executable evidence]] retains the actual
counterexample word and recomputes every required decision. The rejected
statement is a proposed uniform transfer rule, not the Collatz conjecture.

## Deferred stopping and the all-r decoder

An apparently promising general repair was to first use any available
o-packet reset of a suffix g, then consume only part of the long odd
run, retaining r steps for the outer ou packet. Here is its exact
scope and its failure.

Let g begin with u, with counts (a_g,b_g), and alpha=g(-1). Let A
be a guarded inverse head sending alpha to -1, with f divisions by
3 and binary cost e. The first-integer denominator lemma gives
e=b_g. (Once the first integer is reached, further admissible heads
to -1 only add its neutral cycle.) Set d=f-a_g and D=d+2.

After applying A to the shadow of p o^H g, followed by
V^(H-d-r), where H>=d+r and r>=0, the shadow and slope become

    zeta_(D,r) = -1 - 3^r/2^(D+r),
    rho_0 = 3^r/2^(D+r).

The combined head has consumed H+a_g-r trits, so the packet reserve
remaining is 2t+r. This calculation keeps the long-run offset;
replacing zeta by -1 would be false cancellation.

Normalize any subsequent inverse head F returning zeta to -3 by
stopping at the first integer on its {-3,-4} cycle, and append V
if that integer is -4. Remove initial forward ou cycles from its
reverse word. The first-integer bound gives

    e_F=D+r+E,  E in {0,1,2}.

Put k=f_F-r. The outer endpoint factor, after the maximal UV tail,
is

    R = 2^E 3^(-k) (9/8)^ceil(k/2).

A strict payment requires R<1, hence k>=1; word counts also require
k<=D+E. The inverse F is equivalent to a forward word from -3
with counts and shifted offset

    a=r+k, b=r+D+E, C=3^r(2*3^k-2^E).

Thus every r>=0 can be checked by finitely many symbolic count
decoders at a fixed D. This includes all deferred stopping choices,
not a cutoff in r. It allows more r than a fixed H permits, making
an all-r absence conclusive for that factorization.

For completeness, maintain C=3^r A, a=r+h, b=r+beta. Strip the
v2(A) initial o letters. For the resulting odd A, the mod-4 residue
uniquely selects p or u, and updates respectively

    p: A <- (A-3^h)/4,       beta <- beta-2;
    u: A <- (A-3^(h-1))/4,  h <- h-1, beta <- beta-2.

Each non-o step decreases beta-h by two or one. Negative A or
negative beta-h rejects; A=0 ends in a pure o run exactly when
h=beta. Track an explicit lower cutoff in r so each step has its
required nonnegative counts. Below that cutoff, run the ordinary
unique affine decoder at each integer r. This terminates and decides
the entire infinite r family for every listed D. No probabilistic
sampling or unknown positive-orbit convergence enters this decoder.

The value r=1 repairs D=10 and D=16, and r=2
repairs D=28; consuming the entire long run would have missed them.
But among 3<=D<=48 the complete decoder admits a payment only for

    D in {3,4,5,7,8,10,11,14,16,28,29,31,35}.

This is a finite list of individually completed all-r decisions,
not a classification for arbitrary D. There were 2240 comparisons
with the direct decoder for D<=16, including values beyond every
symbolic cutoff. These passed. In particular, D=6 is impossible
for every r, so a single-head transfer principle is already false.

## The complete reset spectrum does not force transfer

The complete first-integer -1 head spectrum need not be an interval.
For example g=upppppppu has spectrum {1,2,7,8} and a_g=2.
Its least productive head is five trits beyond the baseline; the
suggested small-surplus bound is false. Both D=7 and D=8 do pay,
so this example alone does not refute full-spectrum transfer.

The stronger counterexample uses the literal suffix

    B0 = uopppopouoppppooouppouuopopoppopouuopooouopuouoppouoouooupouuppopopopupopuuuppoupouopu.

Its shifted affine triple is

    a=55, b=139,
    C=445068164958830014120972626099772312356881.

The complete reset spectrum is {54,55,74,75,76,77}. It is obtained
by the unique affine decoder for every 0<=f<139; f=139 is a pure
o word and cannot have this nonzero offset. This is complete because
the first-integer binary cost is 139. The productive reset heads
give D in {21,22,23,24}. Every one of these four residual families
fails for every r>=0. The two other heads give D=1,2, and also fail
for every r. The sufficient symbolic cutoffs for these six D are
5,7,45,47,49,51 respectively; all lower r were checked exactly.

Consequently the following transfer implication is false: an
o-surplus can always be turned into an ou-packet payment by keeping
all first-integer -1 reset heads and choosing where to stop the
remaining V run. B0 has ample surplus, but no such residual return.
This failure is about the specified reset factorization and common
-3 companion. It says nothing against arbitrary recursive capture.

The complete direct compiler of L5858 for p o^H B0 finds
no eventual paying -3 head: its sufficient cutoff is H=259.
This rejects that fixed-exit common-companion mechanism for every
H>=259, not merely the displayed reset factorization. It does not
exclude other companions or capture at other exits. Earlier capture
is allowed throughout; no first-capture assertion is made.

The natural repair was to extend B0 before resetting. All suffixes
of lengths one through eight were tested: 3,9,27,81,243,729,2187,
6561 words respectively. None admits the factored transfer above.
This is bounded extension failure, not a theorem about all later
suffixes. The experiment tests factored heads, not all unfactored
heads at every extended exit.

## A compatible actual ternary guard escapes the obstruction

The next repair changes the companion and spends actual ternary
arithmetic, as in the already held L5865. For every t>=1 and every
H>=259, the binary cylinder of p o^H B0 is compatible with

    n=q8^t-3 = 70 (mod 81).

Indeed if w=p o^H B0 has shifted triple (a,b,C), its literal
binary guard is the single class

    q = (2-C*3^(-a))*9^(-t) (mod 2^b).

The ternary guard is q=73*8^(-t) (mod 81). The moduli are coprime,
so CRT produces positive integer q in their intersection. Final
integrality of the affine word enforces every earlier binary guard:
a wrong branch introduces a power-of-two denominator that later
odd slopes and integer offsets cannot cancel.

At the packet endpoint X, the literal inverse word

    (UV)^(t-1) PVVUVVV

then reaches m=(64n-25)/81<n. This capture occurs at X, before the
long obstructed exit is traversed. It demonstrates compatibility
of a productive actual-trit capture with the entire failing binary
pattern. It is not a new proof of L5865 and not a guarantee for an
already specified q. Six full literal tests, H in {260,1000} and
t in {1,8,16}, verified both the whole binary word and the ternary
capture, including the meeting equality at X and the original n.

This repair gives a tested infinite family in the same arithmetic grammar. The missing input is now exact: force the actual original,
without choosing a replacement q, into a productive companion or
later exit, while carrying all failed-exit cost in a well-founded
quantity. CRT compatibility supplies no such forcing theorem.



The guard used in the last construction is supplied by
[[theory/models_computation/recursive_capture/L5865_companion_changing_capture/_index|the companion-changing packet production]].
The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/finite_domains|domain record]] distinguishes the all-r
reductions from bounded extension tests and literal positive certificates.
