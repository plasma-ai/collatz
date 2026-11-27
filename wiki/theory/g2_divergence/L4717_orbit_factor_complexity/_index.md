---
name: theory/g2_divergence/L4717_orbit_factor_complexity
title: Divergent positive shortcut tapes have a linear factor-complexity floor
desc: Repeated parity factors force distinct positive integer states into one binary residue class and hence give an explicit linear complexity lower bound.
tags: []
sources: []
id: L4717
statement: >-
  Let n>=1 have a divergent positive shortcut 3x+1 orbit, and let p(l)
  count distinct length-l factors of its parity tape. For every l>=1,
  p(l)>(l-log_2(n+1))/log_2(3/2). If its tape is an infinite
  concatenation of blocks 110 and 1110, and p_b(k) counts distinct
  length-k factors of the block sequence, then for every k>=1,
  p_b(k)>(3k-log_2(n+5))/log_2(27/16).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:50:44Z
---

# Divergent positive shortcut tapes have a linear factor-complexity floor

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded proof, tier 0; no independent
examination is claimed.

A fixed parity word of length l determines a unique seed residue
modulo 2^l: induct through the steps, using invertibility of the odd
multiplier 3 and the specified parity at each division by two. Thus
equal length-l factors at positions t<s give x_t=x_s modulo 2^l.
Divergence makes these positive integer states distinct, so
2^l<=|x_s-x_t|.

Among the first p(l)+1 starting positions, two factors agree with
s<=p(l). The one-step bound x_(u+1)+1<=(3/2)(x_u+1) gives

$$2^l\le|x_s-x_t|<(3/2)^{p(l)}(n+1).$$

Taking logarithms proves the first strict inequality.

At block starts a repeated k-block factor has at least 3k identical
parity bits. The block maps are f_2(x)=(9x+5)/8 and
f_3(x)=(27x+19)/16. Both satisfy
f_d(x)+5<=(27/16)(x+5) for x>0. The same pigeonhole argument
at block starts gives the second strict inequality.

The proof uses distinct ordinary integers, not a formal tape's
complexity or density. Signed cycles fail distinctness. For 5x+1 the
parity estimate uses log_2(5/2), a weaker slope; it gives no quinary
divergence exclusion. The result excludes sufficiently low-complexity
tapes but does not force that complexity class on every positive orbit.

## Roadmap

The stated inequalities are complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integer_tapes|integer-tape analysis]]
explains why this declared-class exclusion does not close the infinite
source supplier for L528.
