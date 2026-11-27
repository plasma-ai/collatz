---
name: theory/spine_potential/L8962_late_head_moment_bound
desc: "A uniform higher moment of complete incoming late-head costs is an open sufficient supplier for the fixed-source Green norm."
tags: []
sources: []
id: L8962
statement: |
  For positive shortcut Collatz let b be L8953's complete incoming
  measure, s=1/4, h(n)=floor(log_2 n), and
  L_H(n)=sum_(h(n)<=t<=H,t<sigma(n))lambda_t(n)^s.
  There exist p>1 and C<infinity such that for every k>=1 and H>=0,
  sum_(2^k<=n<2^(k+1))b(n)L_H(n)^p <= C*2^(-k/4).
  No such p or C is established here.
status: open
depends_on: [L8953]
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8962_late_head_moment_bound

[[theory/spine_potential/_index|..]]

***

**Dependency roles.**
[[theory/spine_potential/L8953_half_descent_green_identity/_index|L8953 supplies b and its tail bound]]
b(B_k)<=C_B 2^(-k/4).

By Holder, the displayed hypothesis would imply

```text
sum_(n in B_k)b(n)L_H(n)
 <= C^(1/p) C_B^(1-1/p) 2^(-k/4).
```

Nonnegative limits and summation over k would establish
[[theory/spine_potential/L8957_late_head_summability/_index|the required late-head norm]].
This is a stronger sufficient target, with no strict-weakness or K claim.

**Standing.** Open, no tier. The
[[research/spine_potential/late_source_green/labelled_windows/diagnostics|finite tests at p=3/2 and p=2]]
retain complete heads but only finitely many original ancestors.
They do not certify the stated uniform bound.

The all-odd family restricts the allowable p. At n=2^J-1,
h=J-1, b(n)>=v(n)=2^(-5J/4), and the first late coefficient is
(3/2)^(J-1). The claimed constant would have to exceed

```text
2^(-J-1/4) (3/2)^(p(J-1)/4).
```

Thus p>4/log_2(3/2) is impossible for this proposed supplier. This
does not refute p=3/2 or p=2.

## Roadmap

Bound the complete-b mass of high-cost labelled heads,
retaining every original ancestor price and all horizons. The
[[research/spine_potential/late_source_green/labelled_windows/_index|expanded-cohort correlation attempt]]
is the present route; no independent future sample may replace it.
