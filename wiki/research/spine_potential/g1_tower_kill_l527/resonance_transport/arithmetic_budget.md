---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/arithmetic_budget
desc: |
  The actual-chain arithmetic budget, its conditional H1 closure, the
  precise tallness implication, and the limits of canonical-record and
  extra-prime arguments.
tags: []
sources: []
created: 2026-10-26T18:11:00Z
updated: 2026-10-26T20:44:35Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/arithmetic_budget

These are author-recorded deductions supporting the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/_index|whole-target
transport sketch]]. The arithmetic supplier remains open. The published
external premise is Evertse (1984), Theorem 2, in the specialization
recorded by
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452's
fixed-term inequality]]. Its dependence on the number of terms is retained.

## The pd mass and the missing uniformity

For shortcut T, an odd anchor x has x+1=2^d M with M positive odd.
Its exit after d odd steps is 3^d M-1. Consecutive anchors obey

```
2^(g+d') M' = 3^d M + 2^g-1,
```

where g is the number of intervening even steps. Across a selected
stretch of G steps after the exit, with o odd steps and affine constant
C_word, the exact identity is

```
2^(G+d') M' = 3^(d+o) M + A,
A = 2^G-3^o+C_word > 0.
```

The selected late-pd stretch bounds, including A>=2^(G-1), are the
ones used in L1452. The
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|pd exit-mass
lemma L1453]] gives G_i<3*d_(i+1)/2 for the next sufficiently late pd
anchor. It retains shallow bursts inside G_i. If N is the elapsed time
between selected exits and F the sum of the selected later anchor
depths, then N=F+sum G_i and F>2N/5. No all-times depth density is
asserted.

Keeping r stretch tolls as separate positive coordinates gives

```
2^K M_r = 3^D M_0 + sum_i 3^alpha_i 2^beta_i A_i,
K <= log2 M_0 + sum_i log2 A_i
                 + epsilon*log2(2^K M_r) + C(r,epsilon).
```

Fix alpha=log2 3, epsilon=1/100 and
delta=1-(3/5+epsilon)*alpha>0. The stretch and height estimates in
L1452 give

```
delta*N < (1+epsilon)log2 M_0 + epsilon*alpha*d_0
                                                    + C(r,epsilon).   (1)
```

If an actual-chain estimate supplies C(r,epsilon)<=r*phi(r), then F<=N
implies

```
F/r < phi(r)/delta
      + ((1+epsilon)log2 M_0+epsilon*alpha*d_0)/(delta*r).             (2)
```

A bounded phi would contradict H1, because the selected depths tend
to infinity and hence F/r does too. An unbounded phi excludes only
growth outrunning (2); H1 supplies no prescribed rate. Fixed-dimensional
Evertse supplies some sequence C(r,epsilon), so the missing assertion
is a useful growth bound, not the existence of any such sequence.

The full supplier restricted to hypothetical integer H1 orbits is
equivalent to L527 by contradiction and vacuity. The relative strength
of a universal linear bound on all actual chains is undecided here.
The
[[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|unrestricted
positive S-unit obstruction L1457]] does not discard the additional
clock and toll identities of actual reset chains.

## What rebasing proves

Rebase (1) at a pd anchor c_j and keep r fixed. Since
log2 x_(c_j)>=d_j+log2 M_j-1, one gets

```
log2 x_(c_j) >= delta/(1+epsilon)*F_j(r)
               +(1-epsilon*alpha/(1+epsilon))*d_j-C_r.              (3)
```

If the pd depths are nondecreasing, F_j(r)>=r*d_j. First choose
arbitrarily large fixed r, then let j grow; (3) gives
log2 x_(c_j)/d_j tending to infinity. H1 alone allows a large depth
followed by much smaller depths that still tend to infinity. It supplies
no estimate F_j(r)>=r*d_j. Thus the same all-H1 tallness conclusion,
and a blanket prohibition on every fixed-dimensional restart, are
unproved by this argument. This is a gap in the implication, not an
integer H1 counterexample.

The separate bank-uniform upper bound on rebased height by a fixed
window's depth mass is false on the actual chain
M_j=9^j*8^(r-j)*2^H-1: all depths are two, all gaps one, and H is
arbitrarily large. The
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/toll_accounting|exact
toll and window calculations]] retain this counterfamily and the
identity K-sum log2(A_i)=F-sum log2(A_i/2^G_i). The latter sum cannot
be dropped as a uniform O(r) error on arbitrary finite stretches.
Neither correction decides an H1-specific estimate at one fixed bank.

## Keeping tolls and keeping signs

For a single positive pullback C=3^a A+2^k c, the quality gained by
keeping A and c as separate coordinates rather than charging log2 C is

```
log2(C/(A*c)) = log2(3^a/c+2^k/A).
```

For a consecutive reset A=2^g-1, k=g+d', this exceeds d'. The saving
is real and costs one coordinate. Iterating gives the same growing-term
budget (1), without a bound uniform in dimension. Fixed dimension alone
does not bound K-sum log2 A_i: at bank 5, the offset-one forms of
[[theory/g1_tower/L3530_logarithmic_record_price_failure/_index|L3530]]
have arbitrarily large valuations. The height term or an exponent price
remains necessary.

For positive 3x-1 orbits the actual tolls are negative. The largest
absolute coordinate may be 3^D M_0 rather than the sum 2^K M_r; repeated
laps of the cycle through 5 give 9^r and 8^r, respectively. One must keep
the signs in the sum and check nonzero subsums before Evertse. Replacing
negative tolls by their absolute values inside the exact identity changes
the problem.

Adding the place 3 directly gives no precision on the pure gap-one face:

```
2^(d_(j+1)+1) M_(j+1)=3^d_j M_j+1
```

makes every later bank prime to 3. The last toll coordinate and the
whole sum both have 3-adic norm one. Adding 3 to Evertse's set T therefore
multiplies both relevant factors by one. With general gaps a possible
gain v3(M_r) needs a separate estimate; the pure-face calculation is no
barrier to every use of 3-adic information.

## Canonical records and the fixed-bank quantifier

For a positive original-bank prefix
2^K_j M_j=3^D_j M_0+A_j, positivity gives
A_j/3^D_j>=A_1/3^d_1. A raw positive pullback C at exponent a+D_j
and valuation L therefore has

```
L-log2 C-kappa*(a+D_j)
 <= log2(1+3^d_1 M_0/A_1)-kappa*(a+D_j).
```

Thus every raw positive full-prefix record eventually dies at a fixed
positive linear price. Reducing C modulo 2^(L+1) removes the lower
bound on C used here, so this is not a canonical-survival obstruction.
The actual wrapped survivor M=329 to M'=93 in the main sketch is a
counterexample to the converse implication from canonical strength to
no wrap; the
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/evidence/_index|exact
research checker]] reconstructs it.

Canonical pullback of all local queries is precisely the original table
restricted to a>=D_j and L>=K_j+1. Local strength adds a filter. If a
strong original entry occurs cofinally, D_j tending to infinity makes
the entries distinct automatically. Fixed-bank finiteness says that this
cannot happen. It does not refute an H1-specific supplier forcing it;
that contradiction would prove L527.

For an unwrapped junction toll E<2^K, its last positive toll yields
log2 E>=K-d_last-1 and hence quality at most
d_last+1-kappa*D. This estimate likewise supplies no bound after a wrap.
Carry propagation is not controlled by calling it accidental.

At a=0, positive canonical quality above one has a useful exact binary
test. Write z=-M in Z_2. The offset is below 2^(K-1) exactly when bit K
of z is 1 and bit K-1 is 0. Finitely many such transitions mean that z
is eventually all zeros or all ones, precisely the ordinary integers.
Every noninteger 2-adic bank therefore has infinitely many strong a=0
queries. For example, M=1/3 has c=(2^K-1)/3 at every positive even K,
with quality greater than log2 3. These rational or 2-adic controls do
not replace a fixed positive integer orbit. Exponent truncation gives
no global arithmetic cutoff.
