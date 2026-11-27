---
name: theory/models_computation/pair_trace/L10436_binary_block_energy_obstruction/_proof
desc: "Two expanding seven-bit blocks force exponential fixed-source diagonal growth, defeat uniformly comparable local corrections, and exclude periodic block tails."
tags: []
sources: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/models_computation/pair_trace/L10436_binary_block_energy_obstruction/_proof

***

Direct affine composition gives T_M0(x)=(243x+287)/128 and
T_M1(x)=(243x+251)/128. On block i the center increases by
B_i*128^i/243^(i+1), B_i in {251,287}. The geometric sum is
between (251/115)(1-A^(-k)) and (287/115)(1-A^(-k)). Since
lambda_(7k)=A^k, the h^2 bound follows.

An infinite such word starts odd. Its fixed canonical first output
y=(3m+1)/2 satisfies
h_(7k-1)(y)^2=(2/3)^(5/2)h_(7k)(m)^2. Once y belongs to the
canonical domain, L10432 retains this diagonal in E^[M] for every
fixed M>=y. It grows exponentially along the block times. This
contradicts both the bounded energy furnished by STP and the
time-average lower-limit consequence of STA in L10433. Thus GE_bin
is a required special case of the same unproved supplier, not an
independent premise assumed to be solved.

For a finite word of length 7k the affine map is (a x+b)/128^k
with a odd. Solving a m+b=0 modulo 128^k gives its unique parity
cylinder; the usual one-bit induction verifies the entire word,
not just terminal integrality. Exactly one of its three lifts in
[1,3*128^k) is 2 modulo 3. Its first bit is odd, so m>=5.
The upper center bound gives theta<=m+287/115<2m for m>=3,
proving the ratio bound.

If a nonnegative correction C to the single-source energy satisfies
c1 h^2<=C<=c2 h^2, with fixed c1,c2>0, then its amplification over
these blocks is at least (c1/c2)A^(k/2)/4. This exceeds every
source-independent polynomial bound. The witnesses are changing
positive integers. They do not refute source-dependent bounds on
the complete companion current.

Every odd run in these concatenations has length two or three and
ends at an even step. During j odd steps,
T^j(x)+1=3^j(x+1)/2^j; hence each input has v2(x+1)<=3.
Even inputs have valuation zero. This scopes the local obstruction
beyond the all-odd singleton family.

For an eventually periodic block tail take its repeating superblock
of d blocks, with affine map (A0 x+C)/Q, A0=243^d>Q=128^d, C>0.
Let z=(A0-Q)x+C at the integer beginning the tail. After j repeats,
(A0-Q)x_j+C=A0^j z/Q^j. Integrality and gcd(A0,Q)=1 imply
Q^j divides z for every j, so z=0. This forces x=-C/(A0-Q)<0,
a contradiction. This argument proves only the eventually periodic
subclass; the nonperiodic case is part of L10434's open obligation.

## Verification

Author-recorded; no independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] gives the checked clauses and finite domains. Computation does not prove the universal supplier.
