---
name: theory/g1_tower/L3804_normalized_word_restoration
desc: Complete normalized stretch membership has a finite exact test after arbitrary ternary bank factors are restored.
tags: []
sources: []
id: L3804
statement: |
  Let m,m_prime,C be positive integers prime to six and D,K positive
  integers with 2^K m_prime=3^D m+C. A complete stretch starts immediately
  after an initial odd run of depth d>=1 at the ordinary state
  3^(d+v)m-1, where the raw initial bank is 3^v m and v>=0. It consists of
  G>=1 shortcut letters, begins with an even letter, and ends with an even
  letter whose output is odd. Write d_prime=v2(x+1),
  v_prime=v3((x+1)/2^d_prime), and z=d+v. Such a stretch realizes the
  normalized edge exactly when its terminal outside bank is m_prime,
  G+d_prime=K, D=z+o-v_prime, and its shifted toll is 3^v_prime C,
  where o is its number of odd letters. Every realization satisfies
  1<=z<=D+K-2-floor(log_3 C) and 1<=G<=K-1.
  Consequently simulation of these finitely many z,G is a necessary and
  sufficient membership test. Record each accepted transition
  z -> z_prime=d_prime+v_prime. Matching z_prime to the next z concatenates
  these stretches and terminal odd runs on one positive integer orbit;
  the post-run segment has K letters and D+z_prime-z odd letters.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:50:00Z
updated: 2026-10-28T13:04:48Z
---

# theory/g1_tower/L3804_normalized_word_restoration

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3804_normalized_word_restoration/_proof|_proof]]: Complete normalized stretch membership has a finite exact test after arbitrary ternary bank factors are restored.

***

The [proof](_proof.md) establishes the stated scope. This is an
author-recorded result, tier 0, with no independent review or formal
verification. It does not settle L527 or L3797.

**Scope.** The positive shortcut recurrence is used directly; the test imposes additional word structure beyond the generalized path in L3797.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/_index|word-return and center-selection approach]] explains
how the result constrains the open one-integer argument. Its
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/evidence/_index|portable finite evidence]] checks the identities
and controls without asserting any infinite realization.

## Roadmap

The stated result is closed at author standing. The cofinal selection and
arbitrary-length per-bank minimum-clock obligations remain open.
