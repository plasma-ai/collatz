---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/zero_lifts
title: "The fixed-exponent gap and failed local inductions"
desc: "A special-family time bound would exclude its infinite futures; strict lift growth, family closure and independent-cut multiplication fail."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-28T01:30:16Z
---

# The fixed-exponent gap and failed local inductions

***

The [[theory/g2_divergence/L4773_power_exponent_cylinders/_index|exponent-cylinder theorem]] supplies the exact
progressions and inverse maps used below. It proves no growth bound.
[[theory/g2_divergence/L4764_relaxed_envelope_bound/_index|General HG]]
quantifies over all ordinary sources and is not equivalent here to a
statement about Z_N alone. The fixed-centre alternative is limited by
[[theory/g2_divergence/L4772_switched_run_target_height/_index|the exact factor-nine target saving]].

## Special-family consumer

    T(w) <= lambda*N + C_lambda                       (EP)

for all departure-valid words from all admissible Z_N, with lambda>0 fixed.
It is equivalent to N_w >= (T(w)-C_lambda)/lambda for every finite departure
word. The forward direction applies EP to its least ordinary representative;
the reverse direction uses N>=N_w. An accepted-only formulation changes the
constant by at most four, since a departure-valid word has at most one final
exit block.

Any finite lambda and constant in (EP) exclude an infinite accepted future at
each Z_N: N is then one fixed ordinary integer while T tends to infinity.
For eventual full-boundary exclusion one needs lambda<log2 3, because
log2 Z_N=N log2 3+O(1), followed by treatment of the finitely many small
parameters. The all-epsilon version of (EP) is stronger still. A lower bound
N_w>=cT with a single c does not establish every epsilon version.

Even an EP proof would leave the other root families and unrestricted H2
coverage open. General HG is not being renamed or silently specialized here.

## Failed local inductions

### Integer-exponent family closure

Every Z_N is divisible by seven. At any first departure d,

    F_d(Z_N) = 4 mod 7.

Consequently it is never Z_M for an ordinary integer M in this family. The
new power coordinate is

    1+22 F_2(Z_N)/7 = (7*3^(N+2)+81)/(7*8),
    1+22 F_3(Z_N)/7 = (7*3^(N+3)+99)/(7*16).

Its reduced denominator contains seven, so it is not a nonnegative integral
power of three. At an accepted cut it has a two-adic logarithm, but that
logarithm is not an ordinary nonnegative integer. Integer-exponent induction
cannot be restarted there with the same small source parameter. The constant
centre-change recursion does not repair this loss.

### Retaining the original exponent tree

For an extension wd the least representatives satisfy

    N_(wd)=N_w+b_(w,d)*P_w,
    0<=b_(w,d)<2^(d+1),
    P_(wd)=2^(d+1)*P_w.                               (R1)

The least exponents are nondecreasing along a path. They need not increase.
The test finds N=1215047510 for the departure word 2223322223222, T=42.
Its least exponent is unchanged from the prefix of time 29, across thirteen
more departure bits. The prefixes through time 42 are accepted at this
same ordinary source and include both a 2-to-3 and a 3-to-2 switch, with no
increase of the least exponent. The next depth-two block departs at time
45 into depth one, as the fixed-source bank evidence checks. Thus strict growth at each block or switch
is false even on actual positive Z-family sources. A weaker amortized or
linear-time bound has no counterexample here, but is unproved.

For a fixed original N along its actual path, set

    a_w=(N-N_w)/P_w >= 0.

Then a_(wd)=(a_w-b_(w,d))/2^(d+1). Eventually P_w>N, so a continuing path
must have N_w=N and every later digit b=0. Conversely an infinite path whose
N_w stays bounded is eventually constant, and it is an infinite accepted
future of that one ordinary exponent. This proves the exact equivalence:

    no infinite Z-family P5 future
      <=> N_w tends to infinity on every infinite word path.             (R2)

Equivalently, the minimum N_w on the finite first-crossing frontier
T(w)>=L tends to infinity as L tends to infinity. Finite branching and the
nested congruences prove this equivalence; a bounded subsequence produces
one infinite bounded path. No rate is supplied. The linear lower bound in
EP requires additional quantitative information beyond this reformulation.

**Failure point:** (R1) gives nonnegative digits but no bound on the length
of a zero-digit path at one fixed N. The real-integer condition is exact;
it has not been weakened to changing sources or to mere two-adic existence.
The remaining zero-tail input is unknown, not false by the finite stall.

### Combining logarithmic cuts

For prefixes w_i of w_j, the exponent congruence at the later cut implies
every earlier one.
Their intersection is the last cylinder. For example, the departure words
3 and 32 give respectively N=20 mod 120 and N=500 mod 960; together they
still give just N=500 mod 960. Treating these as independent tests would
charge the same congruence twice.

The interval 0<N<2^ell, with N the fixed ordinary original exponent, is
additional information: if T-1>=ell then its least dyadic residue must be
N, and every later digit of that residue above ell is zero. But proving
that this cannot persist is exactly the missing zero-tail bound. Nested
cuts alone do not provide it. This failure does not rule out a nonlinear
instrument using their full geometry and the original exponent.

### Imported height bounds after taking logarithms

For a moving target alpha, v2(3^N-alpha) is an approximation to a two-adic
logarithm, but alpha has the same rational height as before. At the switched
run centres the reduced target is -Y/(7q*3^O), whose denominator retains
3^(O-2) and whose height is of order 3^O. The height parameter in
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent's theorem]]
therefore still grows linearly in O on a logarithmic scale. Merely observing
that the ordinary N has height log N does not remove the separate target
height from that theorem. Its independence hypothesis also remains required.

The exact S-unit Subspace premise in the retained two-coordinate argument is
unchanged. No use is made of the false near-S-unit generality recorded on
[[../library/corvaja_zannier_2005_ens/_index|the ENS paper's card]].
The moving-target cost remains an exact obstacle to this import; this does
not rule out every exponential-polynomial method.

## Tested cut instruments and the remaining link

Keep one original ordinary N throughout a zero-lift segment. The explicit
inverse maps give exact two-cut divided differences and higher Newton
products. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/cut_products|paid cut-product analysis]]
constructs and tests them at all actual cuts of N=122420,5334230,1215047510,
all available cuts of the seven guarded periodic fixtures, the two nonpowers,
and the distinct signed and quinary controls. The stress word is accepted
through time 42 and leaves the allowed depths at time 45.

Linear elimination recovers the return identity. Newton normalization retains
exactly the deepest cut precision; the raw primitive polynomial instead pays
its accumulated ternary denominator. This is a failure of those explicit
instruments, not a prohibition on every nonlinear arithmetic separator.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/_index|paid original-power bank]]
is a tested continuation that keeps the power separate while reducing its
switch coordinates. Its uniform arithmetic price remains open, including
later exceptional-space costs. A quantitative global zero-lift bound or that
price would supply the special-family boundary input. Neither would by itself
supply general HG or unrestricted H2.

## Controls

**Negative control.** For F_d^-(z)=(3^d z-2^d)/2^(d+1), the exact-power
family z_N=(3^N-1)/2 contains z_2=4. It has the literal depth-two fixed
point 4 -> 4, corresponding to the positive 3x-1 cycle 5,7,10. For w=2^r,
the discrete logarithm recovers the same ordinary N=2 at arbitrary time
T=3r. The test checks T=3,6,15,60; the identity proves all r. Thus power
order, nested residues, local contraction and a finite ordinary exponent,
without additional sign-specific information, cannot prove exclusion. This
control does not refute a Z_a-specific theorem or a divergence-only theorem.

**Literal quinary control.** In the coordinate z=3n+1, the actual 5x+1
prefix is z=14743768, word 332223, endpoint 214550063188; both endpoints
are 1 mod 3. Its exponent-coordinate argument n=(z-1)/3 lies in 1+4 Z_2,
the base-five power subgroup. Its log_5 residues at moduli 2^24,2^48,2^96
are respectively 54427,13709338530971,18795307518992848477128545435.
These are residues of one fixed original ordinary source, not changes of it.
The analogous literal power family z_N=3*5^N+1, n=5^N, was checked for
1<=N<=512; N=302 realizes departure word 2222, time 12, with the last
block exiting. This does not prove or refute an infinite-future statement.
It does show why the literal coordinate, power subgroup and dyadic shifts
must be specified instead of claiming the ternary formula transfers verbatim.

**Nonpower controls.** Both retained original integers have base-three
logarithms modulo 2^32,2^64,2^128,2^256. Their v3 values (zero and one,
respectively) rule out their being these large positive exact powers. Their
logarithms are two-adic parameters, not the required admissible ordinary
integer N. The construction never substitutes their residue for a new fixed
ordinary parameter. Thus they test the discarded power hypothesis but are
not counterexamples to EP.
