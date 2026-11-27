---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/scope
title: Scope of translation barriers and pointwise consumers
desc: Translation-invariant data cannot certify subunit overlap uniformly, but actual phases can; the long-run implication from a full hit is only one way.
tags: []
sources: []
created: 2026-10-27T11:41:20Z
updated: 2026-10-27T11:41:20Z
---

# Scope of translation barriers and pointwise consumers

***

## What translation invariance really rules out

On a finite abelian group H, let mu be a nonzero nonnegative integer
weight and F a nonempty subset. For
N(x)=sum_y mu(y)1_F(y+x), choose p in the support of mu and f in F.
Then N(f-p)>=mu(p)>=1. Therefore an upper bound valid uniformly
over arbitrary relative translations cannot be less than one.

Both nonemptiness and invariance of the hypotheses under translation
are essential. A theorem using actual affine constants, the bottom
window or relative Fourier phases need not have this invariance.
For example on Z/8, mu=1_{0} and F={1} have N(0)=0; changing
F to {0} gives N(0)=1 with identical separate Fourier magnitudes.
The actual zero is certified by

```text
8N(0)=sum_(h=0)^7 exp(-2 pi i h/8)=0.
```

Thus a universal claim that all Fourier or block estimates fail is false.
The lemma covers moduli-only bounds, not a signed estimate for the actual
coupled operator. Likewise separate inequalities max_x N_b(x)>=1
do not give a linear lower bound on max_x sum_(b<=B)N_b(x): the
maximizing translates can differ. A coupled sublinear-total estimate is
not ruled out. Either cofinal empty bands or a sublinear total could
contradict the all-large-band consumer of
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016]].

## Pointwise reformulations retain their direction

Let tau(z) be accepted P5 time and m(n)=min{z>=4:tau(z)>=n}.
Finite parity-cylinder lifting, including a terminal D guard, makes
the defining sets nonempty. They decrease, so m is nondecreasing.
An infinite positive root bounds m. Conversely, bounded m leaves only
finitely many possible ordinary roots; one has arbitrarily long
deterministic futures and therefore an infinite future. Consequently
m(n) tends to infinity exactly when every positive P5 future terminates.
This qualitative equivalence provides no exponential rate.

For a full joint hit z in band b, let (T,O,E) be its first inverse
crossing and r=(2^T z-E)/3^O its literal root. With
K_b=min{k:3^k>2^(b+1)},

```text
K_b<=O<=K_b+2, T<=3O/2, r<2^T, tau(r)>=T+b+1.
```

Using (K_b-1)log_2 3<=b+1 yields

```text
tau(r)>[1+(2/3)log_2 3]log_2 r-3log_2 3.               (1)
```

A uniform upper bound of the opposite sense would be sufficient to
exclude full hits. Absence of selected-band hits does not imply such
an upper bound for every root by this argument. Arbitrarily long finite
histories can come from changing roots, even when no infinite ordinary
history has been exhibited.

The exact-power targets also remain distinct. The stronger comparison
fut(Z_a)<4a is equivalent to the slope-two root comparison for
R_a=(28*16^a-8)/11. The original endpoint target is
fut(Z_a)<=floor(log_2 Z_a). A theorem for fixed-period futures, finite
parameters or one of these quantitative reformulations is not silently
substituted for either complete target.
