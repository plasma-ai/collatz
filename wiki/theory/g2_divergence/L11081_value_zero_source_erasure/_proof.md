---
name: theory/g2_divergence/L11081_value_zero_source_erasure/_proof
title: "Value-zero charges are already determined by finite words \u2014 argument"
desc: "The complete author argument and its exact limits."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Value-zero charges are already determined by finite words — argument

***

Complete author argument, tier 0. This limits the use of the exact Abel construction; it
does not refute a bound restricted to an ordinary divergent H2 source.

Fix any finite parity word e_0,...,e_(N-1), any odd g and a fixed sign,
where N>=h+K+1. Force the affine recurrence on a variable starting value z,
without claiming its branches are parities of real/rational states. Then

```text
y_t(z)=(g^O(t) z+C_t)/2^t,
C_0=0,
C_(t+1)=(g if e_t else 1) C_t + sign*e_t*2^t.
```

Use exactly the full-tape contacts and weights of L11076. For every integer
beta annihilating all K contacts,

```text
u(z)=S_0(z)/2^K
    =[q z+c_beta]/2^(h+K+1),
q=sum beta_i 2^i g^O(h+1-i),
c_beta=sum beta_i 2^i C_(h+1-i).
```

Every finite word has an ordinary positive realizer: take
z congruent to -C_N g^(-O(N)) modulo 2^N and add a positive multiple
of 2^N if needed. Every intermediate denominator divides a power of
two. Working backwards from the integral endpoint, a predecessor has a denominator dividing the odd branch coefficient. Its forced affine formula also has denominator a power of two. These denominators are coprime, so that predecessor is integral. Modulo two,
an e_t=0 branch has even predecessor
and an e_t=1 branch has odd predecessor. The affine maps preserve
positivity for positive three; sufficiently large z also handles the
finite signed control. This is only a finite cylinder realization.

If q=0, u(z)=c_beta/2^(h+K+1) is independent of z. At a finite ordinary
realizer L11076 makes it an integer, so it is the SAME integer even
on a nonintegral rational shadow. No infinite ordinary source has been
used. In particular the additional source row is already determined by
the word modulo the q row. All q=0 contact kernels, complete primitive
divisors, nonzero normal orders, charges and Abel prices are word-only.

Consequently, for every finite word and every q=0 beta,

```text
u != 0  ==>  P_Abel >= |u| >= 1.
```

At a nonzero Delta-X normal determinant, the primitive cofactor has
u!=0, so its strict-price inequality is unavailable on that word. This
is a universal arithmetic identity, stronger than an empirical control.
It does NOT prove that no contradictory supplier can ever be derived
from the hypothesis of one infinite ordinary source: that hypothesis
could restrict the possible infinite words. It does prove that the
supplier needs such a restriction, beyond the q=0 integrality already
supplied by every finite word. A bound deduced only from bounded runs,
nonperiodicity and positive real growth would prove too much.

## An infinite formal control with the relevant combinatorial features

Let t_n be the parity of the number of ones in the binary expansion of n.
Replace t_n=0 by 110 and t_n=1 by 101. The resulting infinite tape has:

* exactly two odd symbols per three-symbol block, hence cumulative
  multiplier (9/8)^j after j full blocks;
* odd runs of length at most three and even runs of length at most two;
* a positive divergent forced real orbit from every positive starting value;
* nonperiodicity, hence nonrational X and Delta X, and unbounded nonzero
  Delta-X normal determinants.

For nonperiodicity, if t_n had an eventual period p, compare n=2^k-p
with n+p=2^k for large k. The first has digit parity
(k mod 2) XOR t_(p-1), while the second has parity one. Alternating k
contradicts periodicity. Eventual periodicity of the coded tape would
give eventual periodicity of its length-three blocks (take three times
the alleged tape period), and hence of t_n. The finite-ratio proof in
L11077 makes nonperiodicity equivalent to nonrational X without needing
ordinary integrality for this direction.

Define formal depth as the number of consecutive ones starting at a
position. It is at most three. The discounted depth maximum
max_(j>=0)(3*d_(t+j)-2*j) is attained, and choosing a maximizing future
position gives a present-dominated position. Thus this word has cofinal
formal pd positions of bounded depth. This is the combinatorial H2
condition, not a positive integer orbit satisfying L528's hypotheses.

All its nonzero q=0 normal classes still have P_Abel>=1, by the finite
word theorem. This refutes the proposed repair that shallow pd returns,
aperiodicity and positive real expansion alone force the q=0 price below
one. The construction is not a positive integer counterexample. In fact
L11067 already excludes this specified Thue-Morse macro code at the
(9,8) parameters, since 8^3>9^2; its periodic-prefix criterion applies. It
therefore supplies a clean formal control, not a new individual-code
exclusion. The whole {110,101} language duty remains separately open.

## First test

word_charge.py checks 24 normal-order cuts and three wider cuts
of this ONE fixed infinite word. For each finite cut it computes the
complete integer q=0/contact kernel, all primitive charges and prices,
and verifies that a finite CRT realizer, its unoptimized translate by
2^N, and the nonintegral forced shadow from one give exactly the same
charges. No CRT seed is substituted into any claimed infinite estimate.

At (h,K)=(40,30) eight basis rows have nonzero prices below one and zero
charge. A nonzero row has charge -1 and price 28094429825/3486784401.
At (60,40), the cheap rows again have zero charge, and the returned
nonzero row has charge -1 and price 96489662274559/7625597484987.
The source-independent integer charge is the missing distinction, not
an omitted primitive divisor.

## Credible repair and its exact cost

Retain q!=0 and the affine image of the SAME original source instead.
Then u(z+2^N)=u(z)+2^(N-h-K-1)*q. The source has returned, with its
full coefficient. The q=0 subgroup can reduce a lift, but its nonzero
charges and weighted costs remain paid; it cannot grant a free refund.
The full affine image and an anchored Abel price are tested separately
in affine_abel.py. A determinant or index calculation alone will
not bound the cost of that nonzero affine class.

The [[theory/g2_divergence/L11067_periodic_prefix_source_bound/_index|periodic-prefix criterion L11067 already excludes the specified ordinary Thue-Morse macro source]]; that contextual fact is not an input to the finite-word charge theorem.


**Verification record.** Complete author argument, not independently reviewed. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|finite executable checks]] reconstruct the stated fixtures and full contents. They do not certify the source-selection estimate.
