---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/scope_tests
desc: The correct one-sided supplier, exact counterexamples, strictification tests and open two-place inputs.
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/scope_tests

***

## Target implication and the correct upper statement

Write out_q for removal of factors 2 and q, with q=3 unless specified. For
nonzero coordinates x_i with nonzero sum z, divide the whole zero relation
(x_i,-z) by its full gcd. Put R=H/W and Phi=log2 R, where H is the largest
absolute primitive coordinate and W the product of all primitive outside
parts, including that of z. No subtotal is free.

The inherited links give, along the same hypothetical H1 orbit, primitive
positive strict rows

    z=2^N u=t_0+...+t_m,
    t_0=3^p0 C_0,  t_i=2^bi 3^pi C_i,
    0=b_1<b_2<...<b_m<N,  p_0>p_1>...>p_m=0,
    gcd(C_i,6)=1,

with bounded original-source price, m=o(N), log H=O(N), and

    Phi >= delta_0 N-O_source(1)-m log 9,
    delta_0=1-(3/5)log2 3>0.

The one-bank construction, paid normalization and bounded absorption are in
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/grouping_interface|the fixed-bank grouping argument]]. The selector in
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/short_reset_interface|the short-reset interface]] retains its author standing and its stated
fixed-constant-before-N limit order. No growing-dimension uniformity is added.

The upper statement needed for contradiction is

    MSV+: limsup Phi/N <= 0,

equivalently Phi_+/N -> 0. A lower bound is unnecessary.

**False as written:** MSV_o's conclusion Phi/N -> 0 on *all* primitive strict
rows. For even N>=2 put U=2^N+1 and take

    2^N U=3+(2^N U-3).

This has C_0=1, m=1, p_0=1, p_1=0, b_1=0, and v2(z)=N. Its second
coefficient is odd and prime to three. Exactly

    R=2^N/(2^N(2^N+1)-3),
    2^(-N-1)<R<2^(-N),
    log H/N -> 2,  Phi/N -> -1.

It is an integer-row counterexample, not an actual H1 orbit. MSV+ survives.

**LE, repaired, proved conditionally on L3838:** if a joint comparison has
log T+log H_c<=kappa N and Phi_old-Phi_joint<=A m+B, then

    Phi_old <= epsilon kappa N+C_q(epsilon)+A m+B.

For m=o(N), take the N limit with epsilon fixed, then let epsilon decrease
to zero. This gives MSV+, not a two-sided limit. Any explicitly paid o(N)
loss suffices; O(m) is not required by the target implication.

## Other named tests and their failure points

### B1: strictification of the binary-complement row

The following finite strictification test retains its full residual. For source 3^n and endpoint 2^N,
N=bit_length(3^n), repeatedly subtract a positive unit-coefficient monomial
at the remaining sum's dyadic valuation. Its positive phase is below the
previous phase. Among admissible powers smaller than the remaining odd
part, maximize the next dyadic valuation, breaking ties toward the larger
phase. Charge the whole final residual as the last phase-zero coefficient.
This gives a strict positive row with its correction paid.

Forty tests use n=5,10,20,40,80,160,320,640,1280,3000 and toll-count
caps 4,8,16,Z(n)+1. With the Z+1 cap, representative results are:

| n | N | toll count | final outside bits | Phi |
| --- | ---: | ---: | ---: | ---: |
| 40 | 64 | 8 | 36.5050 | 27.4950 |
| 160 | 254 | 14 | 190.7980 | 63.2020 |
| 640 | 1015 | 14 | 949.7179 | 65.2821 |
| 3000 | 4755 | 18 | 4667.3832 | 87.6168 |

The tested strictifier does not preserve the tied row's linear margin;
the last residual pays nearly the full clock in the larger examples.
This does not prove failure of every strictifier or embed a known open
digit problem in the strict class. The general embedding remains open.
Also, L3831's factor-nine payment is for actual complete toll words. An
arbitrary sparse tied binary-complement row is not such a word, and use
of the tie-merging algorithm alone does not inherit its payment.

### B2: retained-witness replay and its repair

Reconstructed all 78 retained L3839 witnesses and all three two-coordinate
subtotals, giving 234 comparisons. The source-column equations and complete
norms were rechecked. Four early deep subtotals are short and improve the
original *negative* margin. Four completed-early subtotals are short with
loss under eight bits; none in the retained list both remains short and
preserves the completed positive margin. [[theory/g1_tower/L3844_short_signed_subtotal/_index|The variable relative-phase construction]] supplies such an instance.

### B3: selector plus the local node inequality

The proposed phase-only guard 3^e>u_next C for positive node gain is false:
8=3+5 has R=8/5>1 although 3<=5. The exact guard is

    Phi_node>0 iff 2^Delta g^2>u C.

Its archimedean equivalent retains both 1+C/(3^e u) and the gcd refund.
On a suitable actual large-state scale the correction may be small, but
it is not identically one. The selector supplies a phase drop and short
local row, not the bank-outside estimate or their required intersection.
That input is **unknown**, not refuted by the selector or finite samples.

### Two-place and counting detours

Real convergence in the two-place proposal is another unproved input. Exactly

    2^N y_N/3^O_N=y_0 product_(even t<N)(1+1/y_t).

A finite real limit is equivalent to summability of the even-letter
reciprocals. Divergence y_t->infinity alone does not prove summability;
distinct integer states give a logarithmic finite-prefix bound, not
convergence. No actual divergent-orbit counterexample is claimed. Even
granting a finite limit, the proposed real form still requires its unproved
algebraicity, and a single-depth bound does not exclude diffuse H1.
These inputs remain open and are not consumed here.

The uniform counting proposal still lacks many solutions of *one*
fixed-coefficient equation. The original row alone supplies no such
multiplicity. No new external premise is imported.

## Controls and link-by-link standing

The relative-phase operation was repeated on the actual 3x-1 cycle from
x=5 in y=x-1, the 5x+1 cycle from x=1 in y=3x+1, and positive seed seven.
The complete source and endpoint identities, both correction coefficients,
full gcd and full norm are checked. Generic short-subtotal tests cover
thirty finite rows from nine source/map choices and four lengths, excluding
cases without two distinct even columns. The five-map original lattice
y=3x+1 is checked. A signed group is never called an orbit state.

The negative-cycle example in the packet-tree proof is an actual transported source.
The q-generic algebra never invokes a positive H1 lower margin for five;
that coefficient is negative in the control. Every finite orbit sample
keeps its own initial integer. No varying finite realizer is substituted
for an infinite ordinary-integer orbit.

Delta(u)=9(u-7)/4096 remains zero at u=7. Neither that diagnostic nor the
source lattice changes when its exact row is decomposed. No step excludes
the admissible seed-seven root.
