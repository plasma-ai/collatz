---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/binary_exclusion_gap
title: "The positive binary macro case and its remaining source-height gap"
desc: "The binary exclusion target stays open; a long actual normal-order gap is priced against the same original source and its positive geometric component."
tags: []
sources: []
created: 2026-10-28T14:45:00Z
updated: 2026-10-28T16:48:20Z
---

# The positive binary macro case and its remaining source-height gap

***

**GE_bin:** exclude one positive ordinary integer whose entire shortcut
parity word is a concatenation of M0=1101110 and M1=1110110.
This exclusion is **not proved here**. It is retained as the binary
amplification target D, not identified with the occurrence estimate Q.

Here is its exact interface with the original seed. With z=x+1, the
two literal blocks act by

    128 z_(n+1)=243 z_n+172-36 s_n, s_n in {0,1}.

After one block, z is 5 modulo 9, since both deposits are 1 modulo 9.
At the next block start its first two odd steps imply z=0 modulo 4.
Thus z=32 modulo 36 and

    y=(115z+172)/36

is an ordinary integer with y>=107 and y=107 modulo 115. The block
map becomes

    128 y_(n+1)=243 y_n-115 s_n,
    y_n=128 a_n+s_n, y_(n+1)=243 a_n+s_n.          (BIN)

Conversely an infinite positive integral BIN path in this conductor class
gives integral original z=(36y-172)/115 and exactly those literal parity
blocks. Its states increase; y_(n+1)-1>=lambda(y_n-1), lambda=243/128.
The literal words have runs of ones of lengths two and three, so all
depths are at most three. Every depth-three start t is present-dominated:
for each u>=0, 3d_(t+u)-2u<=9=3d_t. Each macro has such a start.
The original lattice and converse are
[[theory/g2_divergence/L4396_binary_center_source_identity/_index|the binary center and source identities]]. Hence a GE_bin counterexample would
contradict L528. Binary exclusion alone still does not give the general-H2
extraction X needed by the binary-only route.

One exact remaining supplier, with an explicit price, is a long actual
normal-order gap at **every fixed source height**. Let

    D_n=det(s_(i+j))_(0<=i,j<n),
    D_h!=0, D_n=0 for h<n<=J+1, J>=h,
    A_h=(h+1)h^(h/2).

The normal-order identity gives an integral recurrence a of degree h,
valid on j=0,...,J-1, with nonzero leading coefficient and l1 mass
at most A_h. The full source and the positive geometric component can
both be paid if

    Q^J > A_h lambda^h y0,
    lambda^J > A_h Q^h,       P=243, Q=128.         (NG)

Indeed, if a(lambda)=0, divide a=(QX-P)b integrally. The mass of b
is at most A_h/(P-Q); integer propagation for J steps and NG force
b into the kernel of the invertible order-h matrix, a contradiction.
Thus |a(lambda)|>=Q^(-h). For N_j=sum_i a_i y_(j+i), integer
propagation and the first NG inequality give N_0=N_J=0. On the finite
prefix through T=J+h, write y_j=c lambda^j+e_j, 0<=e_j<1 and
c>y0-1>=1. Then N_J=0 implies c lambda^J Q^(-h)<=A_h,
contradicting the second NG inequality.

In bit prices NG reads

    7J > log2 A_h+h log2(lambda)+log2 y0,
    J log2(lambda) > log2 A_h+7h.

The retained h<=1000,J=15000 construction pays these inequalities for
y0<=2^2000. The conservative h=1000 prices are checked with exact integers. What is still missing is a theorem supplying suitably
long actual normal-order gaps for every fixed larger original source,
or a different fixed-source supplier that excludes all such sources.
The existing generic determinant-forcing bound B(w) has a finite maximum,
because its leading large-w term is -w log2(w)/2. Increasing its window
does not by itself produce arbitrary-source amplification. This is a
limit of that sufficient bound, not a theorem prohibiting better bounds
on the actual binary tape.

Equivalently define a_L as the least positive original-class integer
surviving L legal BIN steps. The surviving sets are nested, so a_L is
nondecreasing, and GE_bin is equivalent to a_L tending to infinity.
An infinite survivor bounds all a_L; conversely bounded minima eventually
stabilize at one integer surviving every depth. Finite CRT lifts with
sources growing with L do not disprove this possible supplier. No lower
growth estimate proving it is obtained here.

These are supplier requirements, not a claim that the normal-order or
minimum-source alternatives have been met. The consumer itself would
also apply to a denominator-two binary map if its gap existed; that
map's actual growing integer paths show why the gap must be supplied,
not assumed. The changed quinary system does not inherit the ternary
forcing band. The fixed-source, positive-growth and full-coefficient
requirements remain attached to the same row throughout.

**Standing and dependencies.** GE_bin remains open. The priced normal-gap
consumer specializes [[theory/g2_divergence/L9445_binary_finite_source_exclusion/_proof|the recurrence, rational-root and finite-prefix argument of L9445]].
The generic forcing cost is [[theory/g2_divergence/L9444_integral_kernel_forcing/_index|the variable-clock kernel bound]], not an arbitrary-height supplier.
[[theory/g2_divergence/L4579_binary_rational_power_equivalence/_index|The rational-power window equivalence]] is another description of the binary
class; it does not exclude it. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/auxiliary_methods|The compactness audit explains why finite positive lifts do not recover one fixed integer]].

The source replay and exact h=1000,J=15000 inequalities run in
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/coherent_occupancy/evidence/main.py`.
No binary exclusion, uniform all-height gap or general-H2 extraction follows
from that finite check.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/binary_scope_and_repetition|The binary scope and repetition account]] preserves the conductor restriction,
prices the complete primitive repetition pair, and explains why the ordinary
fractional-part spread bound does not constrain the circular error window.
