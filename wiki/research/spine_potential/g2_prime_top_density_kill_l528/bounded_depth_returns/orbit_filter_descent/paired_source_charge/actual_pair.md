---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/actual_pair
title: "Literal pair carries and complete return envelopes"
desc: "Exact half-source shadows, frozen ordinary continuations and a conditional recurrent-lag consumer keep the missing occurrence and timing hypotheses explicit."
tags: []
sources: []
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:40:00Z
---

# Literal pair carries and complete return envelopes

***

The input and output are one fixed positive integer pair, not a
sequence of changing congruence lifts. Let x_t=T^t n and y_t=T^t h,
where h=(n-1)/2. Then

    x_t+1=A_t(y_t+1)+C_t, A_t=2*3^(O_x(t)-O_y(t)), C_0=0.

The four exact updates, with input/output parities oo,ee,oe,eo, are
C'=3C/2; C'=(C+1-A)/2; (A',C')=(3A,3(C-A)/2);
and (A',C')=(A/3,(C+1)/2), respectively. At an initial depth d>=2,
(A,C)_d=(6,-3); the one-even case gives (A,C)_(d+1)=(6,-4).
For xi=C-1,

    d(y_t)=v2(x_t-xi_t)-1.

Throughout an output odd run xi follows the same rational shortcut
branches as x. A run of depth D therefore forces D+1 matching input
parities with this rational shadow. The first shadow is -5. This is
a constraint on a deep output burst, not a frequency or timing bound.

## Finite support and finite forced-burst records

The two retained binary fixtures A and B are finite prescribed input
tapes, of lengths 2501 and 4092, with 50 and 69 specified companion
bursts. Readout reconstructs their least nonnegative ordinary sources,
of 2499 and 4092 bits. Every input bit and every stated companion
burst is checked before these same sources are continued literally.

| fixture | both tracks enter the 1,2 cycle by output time | first input forward order violation | eventual lag labels |
|---|---:|---:|---|
| A | 16568 | 4402 | 137 |
| B | 26902 | 6288 | -140, -139 |

Lag uses X_t=T^(t+1)n, Y_t=T^t h, a_t=O_n(t+1)-O_h(t).
The early labels 0 and 1 last occur at 4062 and 4065 for A, and
1601 and 1509 for B; they are not cofinal. The full depth envelopes
are evaluated only after checking the final 1,2 tail, for which
D(1)=3 and D(2)=1. The largest selected return gaps for the
eventual labels are 1198 for A and 5166,5616 for B. The corresponding
first complete return envelopes below are 8384 and 32494,39168.

Freezing each tape at B0=96,192,384,768,1536 gives a second finite
test. In fixture A the first mismatches with its extended prescribed
tape occur at 96,193,385,769,1537, and the first forward order
violations at 118,337,725,1259,2945. In fixture B they occur at
99,193,388,771,1537 and 121,272,605,1343,2820. Each mismatch is
exactly the next nonzero source digit in the readout, not an arbitrary
failure of the continuation.

These data establish no infinite tape with all the proposed properties,
no global predecessor floor, and no H1 half-source. A greedy finite
extension procedure has no proved infinite continuation. Even an
infinite forward-floor tape would not give the whole backward floor.
Consequently the all-future charge with a source-dependent transient
remains unknown; it is not refuted by these fixtures. A merger
construction also remains a valid contradiction at a global minimum.

## Actual recurrent-lag consumer

Use the clocks X,Y above and Delta_t=Y_t-X_t. At equal-lag cuts
p<q, both actual words have length s+e and weight s. Their carries
lie between 3^s-2^s and 2^e(3^s-2^s), and

    2^(s+e) Delta_q=3^s Delta_p+C(v)-C(u).

For nonzero integer Delta_p, W(t)=(2/3)^t*abs(Delta_t) satisfies

    W(q)/W(p) <= 3^(-e)[1+(2^e-1)(1-(2/3)^s)/abs(Delta_p)]
               < (2/3)^e  when e>0.

When e=0 there is equality W(q)=W(p). One cofinal fixed lag allows
selecting the first later occurrence after an output-even step. The
selection is cofinal because a positive ordinary output cannot have an
all-odd tail. A merger already gives the desired common future; in the
nonmerging case the selected values are strict records of W.

Write the selected times t_i and gaps ell_i. Put

    E_i=sup_(j>=i)[7ell_j-2(t_j-t_i)].

Every output odd run spans at most two neighboring selected intervals,
since each interval contains an output even. If a run begins at u in
[t_j,t_(j+1)), its length D is at most ell_j+ell_(j+1). From finite E_i,
with a=t_j-t_i, we get ell_j<=(E_i+2a)/7 and
ell_(j+1)<=(E_i+2a+2ell_j)/7. Hence
D<=16(E_i+2a)/49, and
3D-2(u-t_i)<=48E_i/49-2a/49<=48E_i/49.
The same bound applies to a partial run already present at t_i, by
starting its residual run at t_i. Thus

    D_h(t_i)<=48E_i/49.

The envelope E_i is the COMPLETE future supremum. Its finite liminf
would supply H2, not just small observed gaps.

Fixed-lag recurrence also transfers divergence. If h is not divergent,
the positive integer orbit is eventually periodic: infinitely many
visits to a finite set force a repeat. A positive 3x+1 cycle of length
l and weight p has 2^l>3^p by its positive carry, hence
p/l<log_3 2. If the input tends to infinity, summing its logarithmic
one-step errors gives

    log X_t=O_n(t+1) log3-(t+1) log2+o(t).

At recurrent lag A, O_n(t+1)=O_h(t)+A=(p/l)t+O(1). The right side
then tends linearly to minus infinity, a contradiction. The native
signed cycle inequality reverses, so this whole implication is not
silently imported for 3x-1. The carry comparison alone survives both
native controls, as checked on actual positive pairs.

No fixed lag is proved recurrent for the hypothetical H2 minimum. If
none recurs, unit-size lag increments imply escape to positive or
negative infinity; neither case is excluded. A bounded companion
would give positive escape. The formal bounded-lag counterexample
also leaves the omitted affine half-source relation explicit.
