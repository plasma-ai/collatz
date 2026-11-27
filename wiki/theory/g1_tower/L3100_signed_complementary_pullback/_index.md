---
name: theory/g1_tower/L3100_signed_complementary_pullback
desc: |
  A four-row signed carry cancellation recovers complementary-period
  precision in one original seed, with complete prefix pullback and root
  conditions. The two-half determinant need not inherit the divisor.
tags: []
sources: []
id: L3100
statement: |
  For (a,eta) in {(3,1),(3,-1),(5,1)}, use y=(a-2)x+eta and deposits
  2^|W| y'=a^O(W)y+eta E(W). Let 2k consecutive macro words, k>=2,
  have common length L>=1 and odd count O, with E_j+E_(j+k)=C for
  0<=j<k. Set P=a^O, Q=2^L, E_u=E(W_0...W_(k-1)),
  A=(P-Q)(P^k+Q^k), B=eta((P-Q)E_u+Q^k C), and
  R=(P^k-Q^k)/(P-Q). After any actual prefix of length t, odd count o,
  and deposit E_t, define F(M)=A[a^o((a-2)M+eta)+eta E_t]+2^t B,
  where M is the original integer x-seed. For every finite integer
  realizer, the four-row carry image D=-Y_(k-2)+Y_(k-1)-Y_(2k-2)
  +Y_(2k-1), Y_j=y_(t+jL), equals P^(k-2)F(M)/(2^t Q^(2k-1))
  and belongs to Q Z. Hence 2^(t+2kL) divides F(M). Its content is odd,
  and the full period form equals R F. If the endpoint suffixes agree for
  lambda further letters, the primitive form U M+V is divisible by
  2^(t+2kL+lambda). At every positive realizer where it is nonzero,
  M >= (2^(t+2kL+lambda)-|V|)/|U|. An actual zero occurs exactly when
  the two period endpoints coincide. [map: generalized shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:14:50Z
updated: 2026-10-26T06:14:50Z
---

# theory/g1_tower/L3100_signed_complementary_pullback

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3100_signed_complementary_pullback/_proof|_proof]]: Signed endpoint cancellation, the complementary factor, complete seed
pullback, parity precision, and the admissible-root exception.

[[theory/g1_tower/L3100_signed_complementary_pullback/evidence/_index|evidence/]]: Exact finite checks of signed return identities, prefix contents,
primitive roots, actual integer lifts, and all three cyclic controls.

***

**Standing.** Proved, tier 0: author-recorded. No independent review or
formal verification is claimed. The [proof](_proof.md) is elementary and
includes the signed carry calculation before invoking period precision.

**Scope.** Binary macro complementation implies the constant-pair hypothesis;
equal lengths and odd counts alone do not. All endpoints are affine
functions of the same original seed. This is a finite certificate theorem,
with no assertion that useful occurrences exist along every H1 orbit.

**Relation to other results.**
[[theory/g1_tower/L1451_affine_carry_certificates/_index|L1451]] provides the
general affine carry-certificate framework in which this is an explicit
signed construction. The proof here rederives its needed divisibility.
[[theory/g2_divergence/L1020_complementary_return_certificates/_index|L1020]]
gives complementary period certificates; the present result identifies their
precision inside a signed actual-endpoint image and pays the original prefix.

## How to verify

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3100_signed_complementary_pullback/evidence/main.py
```

The finite checks exercise the three controls, completed prefixes, root
exceptions, and the failed two-row determinant. The written proof supplies
the unrestricted quantifiers.

## Roadmap

The stated finite theorem has no open proof step. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/signed_return_selection/_index|selection
argument]] records the open all-H1 occurrence and primitive-height input.
