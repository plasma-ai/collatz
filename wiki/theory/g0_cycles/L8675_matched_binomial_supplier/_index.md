---
name: theory/g0_cycles/L8675_matched_binomial_supplier
desc: "L8675: Open coverage of the canonical norm-divisibility branch by exact binomial divisions that are units at the matched root, restricted to minimum five."
id: L8675
statement: >-
  Let e_i>=1 have length K>=2 and total E with gcd(K,E)=1,
  K<E<2K, D=2^E-3^K>0 and KS_j<=jE. Suppose the unique positive
  rational unit cycle 3x_j+1=2^e_j x_(j+1) has min x_j>=5.
  Put alpha=2^(1/K), d_j=jE-KS_j, dmax=max d_j,
  F=(alpha-1)sum_j alpha^(dmax-d_j). Let n6 be the absolute
  nonzero norm with factors two and three removed. Choose uK+vE=1
  and tau=2^u 3^v mod D. Either D does not divide n6(F), or there
  is a finite sequence of exact divisions in Z[alpha] by factors
  alpha^a+epsilon, 1<=a<K and epsilon in {-1,1}, each with
  gcd(tau^a+epsilon,D)=1 and n6(alpha^a+epsilon)>1, whose final
  quotient has norm core strictly between zero and D.
status: open
depends_on: []
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8675_matched_binomial_supplier

[[theory/g0_cycles/_index|..]]

***

This is a specific unproved sufficient construction, not an equivalent
reformulation of cycle exclusion. The minimum-five restriction comes
from the original integer target. It is part of the statement before
testing the construction.

The matched root $\tau$ is well defined modulo $D$: powers of two and
three are units and $\tau^K=2$, $\tau^E=3$. Each permitted factor is
a unit in the closure quotient. Consequently exact division preserves
membership in the closure ideal: if $F=\pi Q$ and $\pi$ is invertible
modulo $\beta$, then $Q$ is a combination of $F$ and $\beta$.
Under hypothetical integer closure the full $D$ must divide the final
norm core. A core in $(0,D)$ contradicts this. This implication uses
[[theory/g0_cycles/L8668_full_cyclic_shared_algebra/_index|L8668's faithful
coprime closure algebra]], but the uniform supply is still open.

## Evidence and standing

Open, without a tier. The
[[research/g0_cycles/shared_integer_values/cyclic_algebra/algebra|explicit
matched-root factor identity]] repairs the eligible $(8,13)$ example
from norm 1631 to 233, even though the removed factor's norm shares
seven with $D$. The
[[research/g0_cycles/shared_integer_values/cyclic_algebra/calibration|finite complete
cells and native-orbit calibrations]] leave the stated domain unrefuted.

Removing the minimum restriction is false: the displayed $(20,33)$
word on the algebra page has divisible norm and no allowed first division.
A bounded unit search does not move it into the minimum-five domain.
No claim about all additive representatives or all algebraic units follows.

## Roadmap

Prove coverage of the precise selector, or refute it on a word satisfying
every stated hypothesis and repair the construction. This would settle
only the coprime-total branch; the full noncoprime branch still needs
the separate grouped-value construction or another faithful argument.
