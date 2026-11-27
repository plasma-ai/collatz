---
name: theory/g2_divergence/L875_joint_prefix_survivor_completion
desc: |
  Every fixed capped parity prefix and every fixed leading binary
  prefix occur together on infinitely many convergent positive orbits
  with that full depth cap. An explicit backward chain of depth-one
  survivors supplies all leading prefixes. A bounded continuous
  phase/parity correction cannot make logarithmic height nonincreasing
  on all survivors. Neither result is a counterexample to SAT.
tags: []
sources: []
id: L875
statement: |
  Use T(x)=(3x+1)/2 for positive odd x and T(x)=x/2 for positive even x.
  Put y_0=1. Given y_j, let v_j be the least v in {3,4,5,6,7,8}
  for which 2^v y_j == 1 (mod 3) and 2^v y_j != 1 (mod 9), and put
  y_(j+1)=(2^v_j y_j-1)/3.
  (a) This sequence is defined for every j. Its values are positive odd
  integers coprime to 3, satisfy y_(j+1)>=(7/3)y_j, and belong to S_1:
  each reaches 1 and every future odd point has v_2(x+1)=1.
  The phases {log_2 y_j} are uniformly distributed modulo one uniformly
  over moving windows in the construction index j. In particular every
  nonempty finite binary word beginning with 1 is the leading word of
  infinitely many y_j.
  (b) Fix B>=1, a finite binary parity word u avoiding 1^(B+1), and
  a nonempty finite binary word a beginning with 1. There are infinitely
  many positive integers n whose first |u| parities are u, whose
  canonical binary expansion begins with a, and whose T-orbits reach 1
  with v_2(T^t(n)+1)<=B at every t>=0. If u begins with 1, these n are
  odd and belong to S_B. The same holds with n odd when u is empty.
  The two prefixes are fixed independently of the size of n; no claim
  is made at lengths growing with log_2 n or for an entire infinite
  prescribed parity word. The y_j run backward through convergent
  orbits and are not successive forward points of a divergent orbit.
  (c) For B>=2 let K_B be the space of one-sided binary words avoiding
  1^(B+1), with its prefix topology, and let f be a continuous real
  function on K_B times the unit circle. For a positive integer x
  whose full future has depth at most B, let w(x) be its full parity
  word and put V_f(x)=log_2 x+f(w(x),{log_2 x}). There is no finite
  X such that V_f(T(x))<=V_f(x) for every such x>=X. This rules out
  only this universal bounded-correction ansatz, not an inequality
  restricted to a divergent orbit or to an all-future value floor.
  (d) For every integer r>=0, let E=10+54r,
  n_r=(2^E-133)/81 and m_r=(2^(E-3)-11)/9. These are odd members of
  S_2, n_r tends to infinity, T^3(n_r)=m_r>n_r, and both values have
  bit length 4+54r, popcount 3+27r and zero count 1+27r. Consequently
  for any real function G of the nonnegative integer zero count
  Z(x)=bit_length(x)-s_2(x),
  log_2 x+G(Z(x)) cannot be eventually nonincreasing at every shortcut
  step on all positive depth-capped survivors when B>=2.
  [map: shortcut T; S_B is the whole forward odd-point survivor set]
status: proved
tier: 0
depends_on:
  - L582
  - L874
created: 2026-10-21T00:13:12Z
updated: 2026-11-26T21:53:56Z
---

# theory/g2_divergence/L875_joint_prefix_survivor_completion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L875_joint_prefix_survivor_completion/_proof|_proof]]: An explicit depth-one inverse chain has irrationally rotating leading
phases. Attaching a capped parity cylinder to suitable even multiples
of its points gives joint leading/parity prefix realizability with
convergence and the full depth cap preserved.

[[theory/g2_divergence/L875_joint_prefix_survivor_completion/evidence/_index|evidence/]]: Exact inverse-chain certificates and joint completions for every
capped parity word of length at most seven, at bounds one through
three, with all 64 leading seven-bit words represented for each.
Finite controls do not prove the infinite distribution statement.

***

## Significance

[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_index|L874]]
would exclude a divergent orbit constrained to a language whose
leading-prefix proportion vanishes. This claim shows that the whole
survivor set `S_B` does not have that property: already `S_1` has every
leading prefix. Even imposing a fixed capped parity prefix leaves
all fixed leading prefixes available.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/_index|SAT
sketch]] therefore still needs recurrence coupled to actual growing
values, or a positional property beyond joint fixed prefixes. The
construction supplies convergent controls, never a divergent
counterexample or an obstruction to every whole-orbit method.

Clause (c) makes a related limitation precise: adding a bounded
continuous phase/parity potential to logarithmic height cannot give
eventual one-step descent on the whole survivor set. A potential that
uses the global future floor or grows with bit length is outside its
scope.

Clause (d) tests a specific unbounded replacement. Even an arbitrary
function of the total zero count cannot correct logarithmic height
to give that universal descent: a growing family returns after three
steps with the same zero count and a larger value. This leaves
potentials using actual positions or the global future condition open.

## Proof and dependency roles

The proof in [_proof.md](_proof.md) constructs the backward chain,
checks its full forward survival, and then attaches any finite capped
word by a congruence. Only
[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|L582(i)--(ii),
the unit carry and primitive-root congruence]], are consumed from L582.
The parity-cylinder bijection is re-derived here; no pd-certificate
preservation statement from L582 is used. The uniform passage from
Fourier means to interval frequencies consumes the approximation
argument in [[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_proof|L874's
proof, section 2]], not its divergent-orbit hypothesis. The needed
Fourier estimate for this backward sequence is proved here.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L875_joint_prefix_survivor_completion/evidence/main.py
```

The exact driver builds 256 backward edges and completes every capped
parity word of length one through seven at bounds one through three.
For each it checks witnesses for all 64 leading words of length seven.
Infinite realizability and distribution rest on the written proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. No independent review,
formalization, or claim of priority is asserted.

## Roadmap

Nothing in this statement is open. Its prefix lengths are fixed; the
moving threshold needed for the SAT recurrence consumer is unresolved.
