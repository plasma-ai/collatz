---
name: theory/models_computation/L22_sigma_chi_agreement/_proof
desc: |
  Proof of L22 (sigma/chi agreement through level 30): sigma >= chi
  from the affine identity with rho >= 0, the per-class descent
  inequality at the least member exceeding 1 with strict
  monotonicity propagation, completeness of the first-dip
  enumeration via the Terras bijection, and the finite exact audit
  of all 1,166,059 classes with n = 1 the unique tight point.
tags: []
sources: []
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T19:38:23Z
---

# theory/models_computation/L22_sigma_chi_agreement/_proof

[[theory/models_computation/L22_sigma_chi_agreement/_index|..]]

***

Throughout, T is the shortcut map at (3, +1), and (a_j, rho_j) is
the prefix data after j steps: T^j(n) = (3^{a_j} n + rho_j)/2^j
with rho_j >= 0 (proved with the Terras bijection on
[[theory/models_computation/L20_dk_exactly_regular/_proof|L20's proof
page]], steps 0-1).

## Step 1: sigma >= chi always

chi(n) = j means n's parity word survives (3^{a_i} > 2^i) through
i = j - 1 and dips at j (3^{a_j} < 2^j). Before the dip,
T^i(n) = (3^{a_i} n + rho_i)/2^i > n since 3^{a_i} > 2^i and
rho_i >= 0. So no descent occurs before chi(n), i.e.
sigma(n) >= chi(n) whenever chi(n) is defined.

## Step 2: per-class descent at the dip, with propagation

On the class of a prefix p first dipping at level j, the descent
event T^j(n) < n is exactly the integer inequality n d_p > rho_p,
d_p = 2^j - 3^{a_p} > 0
([[theory/models_computation/L20_dk_exactly_regular/_proof|L20's proof
page]], steps 1-2). The left side is strictly increasing in n.
Define n_min as the LEAST CLASS MEMBER EXCEEDING 1 — for every
class except that of n = 1 this is simply the least member; the
explicit exclusion is load-bearing, because the literal least
member of the class of 1 has margin exactly 0. If n_min satisfies
the inequality, every class member exceeding 1 does.

## Step 3: the audit

Enumerate, by depth-first search over the survivor tree with exact
(a, rho, class residue) state, EVERY prefix first dipping at some
level j <= 30. There are exactly 1,166,059, distributed over the
19 Beatty dip levels {1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18,
20, 21, 23, 24, 26, 27, 29}
([[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]
(ii)), with per-level counts equal to the survivor DP's
independent prediction f_{j-1}(a_j). For each class, verify
n_min d_p - rho_p > 0. Result: zero violations; the per-level
minimum margin is 2 at j = 1, 4 at j = 2 and 24,159,191,040 at
j = 29, and is not monotone in j (438,272 at j = 12, 303,104 at
j = 13).

## Step 4: from classes to integers

Every n > 1 with chi(n) <= 30 lies in exactly one audited class:
its parity prefix survives through chi(n) - 1 and dips at
chi(n) <= 30, so its class mod 2^{chi(n)} is reached by the
survivor-tree search at depth chi(n) - 1 and recorded on the
dipping extension; uniqueness is the Terras bijection. By Step 2
the audit's inequality at n_min propagates to n, so
T^{chi(n)}(n) < n; with Step 1, sigma(n) = chi(n). QED.

## The tight point

n = 1 is the unique threshold-tight point of the whole audit:
across all 1,166,059 classes, the literal least member (n = 1
permitted) fails the strict inequality exactly once — the class
1 mod 4 at level 2, where d = 1, rho = 1 and n d = rho exactly at
n = 1. This is why the statement excludes n = 1 and why no
smaller-margin class exists anywhere in range.

## Machine evidence

`evidence/main.py` re-runs the whole of Step 3 from scratch
(enumeration, per-level DP cross-check, every margin, per-level
minima, the unique tight point), adds an independent whole-number
scan sigma(n) = chi(n) for 1 < n <= 2^20 (full mode) on the shared
``tools`` orbit functions, and carries mutation probes (a margin
computed with the threshold shifted by one member, and an
enumeration that drops one dip level, are both caught). Quick
about 0.1 s, full about 6 s; exact integers only.
