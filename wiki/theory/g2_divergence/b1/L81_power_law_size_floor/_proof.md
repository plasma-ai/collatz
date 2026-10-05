---
name: theory/g2_divergence/b1/L81_power_law_size_floor/_proof
title: Proof of L81 (power-law size floor)
desc: |
  Proof of L81 (power-law size floor): the mod-3 bridge (S_V
  witnesses are odd, the shifted root 3m+1 is fertile and in B,
  predecessors of a B-element lie in B) followed by the two-line
  consumption of L40's root-uniform predecessor floor at the root
  3m+1. Four steps, each elementary given L9 and L40.
tags: []
sources: []
created: 2026-07-23T20:57:32Z
updated: 2026-07-23T20:57:32Z
---

# Proof of L81 (power-law size floor)

***

Setting and notation as in the
[[theory/g2_divergence/b1/L81_power_law_size_floor/_index|claim statement]]:
C is the charter map (C(n) = n/2 for even n, 3n + 1 for odd n), T the
shortcut map, B the bad set, V = 2^68 the verified convergence floor,
sigma_T(n) the least k >= 1 with T^k(n) < n (infinity if none),
S_V = {m > V : sigma_T(m) = infinity}, Pred(y) the full C-predecessor
set of y (y itself included), P_y(x) = #(Pred(y) cap [1, x]), and
N_B(x) = #(B cap [1, x]).

Inputs consumed:

- [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] parts (a)
  (forward closure: C(B) subset B), (b) (floor: every B-orbit value
  exceeds V), and (d) (orbit-minimum bridge: S_V subset B, and B is
  nonempty iff S_V is nonempty).
- [[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]
  (root-uniform predecessor pressure: for EVERY m in Z_{>=1} with 3
  not dividing m and every real x >= m,
  P_m(x) >= (1/4)(x/m)^(9/40), constants absolute).

Assume B is nonempty; we produce the witness and prove (i)-(iii).

## Step 1: S_V is nonempty and consists of odd numbers greater than V

B nonempty gives S_V nonempty by L9(d) (B nonempty iff S_V nonempty).
Fix m in S_V; by definition m > V and sigma_T(m) = infinity. If m
were even then T(m) = m/2 < m, so sigma_T(m) = 1 (the least k >= 1
with T^k(m) < m), contradicting sigma_T(m) = infinity. Hence m is
odd.

This oddness, together with Step 2, is the mod-3 bridge: it is what
lets root-uniform counting at NON-multiples of 3 reach a hypothetical
bad set, whose elements carry no residue guarantee of their own.

## Step 2: the root m' = 3m + 1 is fertile and lies in B

Since m is odd, C(m) = 3m + 1 =: m'. Modulo 3, m' = 3m + 1 == 1
(mod 3), so 3 does not divide m'. Since m > V, m' = 3m + 1 > 3V.
Finally m in S_V subset B (L9(d)), and forward closure L9(a) gives
m' = C(m) in B. This proves (i).

(Note that m' itself is generally NOT in S_V: m' is even, so
T(m') = m'/2 < m' and sigma_T(m') = 1. This is why Step 3 must run
through B-membership, not S_V-membership.)

## Step 3: predecessors of a B-element lie in B

Claim: Pred(m') subset B, which is (ii).

Let n in Pred(m'), i.e. C^k(n) = m' for some k >= 0, and suppose n is
not in B: then C^j(n) = 1 for some j >= 0. Two cases.

If j >= k: the C-orbit of m' = C^k(n) visits 1 (at step j - k),
contradicting m' in B (Step 2).

If j < k: then m' = C^k(n) = C^{k-j}(1) lies on the forward C-orbit
of 1, which is the 3-cycle 1 -> 4 -> 2 -> 1 (C(1) = 4, C(4) = 2,
C(2) = 1); so m' in {1, 2, 4}, contradicting m' > 3V (Step 2).

Hence n in B. (The argument shows generally that predecessors of any
B-element lie in B; only m' in B, m' > 4, and the trivial-cycle
computation are consumed.)

## Step 4: counting

Fix a real x >= m'. Step 3 gives
Pred(m') cap [1, x] subset B cap [1, x], so N_B(x) >= P_{m'}(x).
Step 2 gives 3 not dividing m', so L40 applies at the root m' for
every real x >= m':

    P_{m'}(x) >= (1/4) (x/m')^(9/40).

Chaining the two inequalities and substituting m' = 3m + 1 gives
(iii). QED

## Remarks

1. **The bridge is floor-agnostic.** Steps 1-3 never reference which
   counting floor is plugged into Step 4 -- only that the root class
   reached is "3 does not divide m'". Any root-uniform floor with
   those quantifiers (every root not divisible by 3, every real
   x >= root, absolute constants) chains identically; this is how
   [[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]]
   consumes Steps 1-3 verbatim at the sharpened exponent 27/64.
2. **Map hygiene.** Everything here is the C map; sigma_T enters only
   through the definition of S_V, exactly as bridged in L9(d).
3. **Computation.** No new computation is load-bearing: Steps 1-3 are
   one-line integer/congruence arguments (parity of S_V elements, the
   congruence 3m + 1 == 1 mod 3, the trivial cycle 1 -> 4 -> 2 -> 1),
   and Step 4 cites L40, whose own certificates are machine-checked
   in that claim's evidence. `evidence/main.py` here re-checks the
   bridge arithmetic and the end-to-end floor shape at concrete
   shifted roots. Nothing uses floating point.
