---
name: theory/g1_tower/L831_greedy_inverse_trap
desc: |
  At n=5871 the least-exponent inverse policy is permanently trapped
  above n, although a 12-odd-step predecessor 5791 exists. Its minimum
  possible peak is 125252, above the endpoint's whole forward maximum.
tags: []
sources: []
id: L831
statement: |
  For the shortcut map T, let n=5871 and E=4n+1=23485.
  The seed n is pd for d(x)=v_2(x+1), has initial depth four,
  first even gap one, and n=0 modulo 3. Its orbit reaches 1,
  and the maximum on the entire forward orbit of E is 75248.
  For a positive odd ternary unit y let G(y)=(2^k*y-1)/3,
  where k>=1 is least such that the output is an integer prime
  to three. Then every iterate of G starting at E is at least n.
  Nevertheless the backward exponents
  (2,3,1,1,2,1,1,2,1,1,1,1) give positive odd ternary units
  throughout and end at 5791<n, whose actual 17-step word
  reaches E. Among all positive integers m<n and all h>=0
  with T^h(m)=E, the minimum of max_(0<=j<=h) T^j(m)
  is exactly 125252. Thus both the least-exponent policy and
  a height cap at E's whole forward maximum can miss an
  available smaller predecessor. No H1 assertion is made.
  [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L831.claim
depends_on: []
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# theory/g1_tower/L831_greedy_inverse_trap

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L831_greedy_inverse_trap/_proof|_proof]]: Actual inverse branches give the smaller seed; complete closure below
the required peak and a finite forward census certify the two failures.

[[theory/g1_tower/L831_greedy_inverse_trap/evidence/_index|evidence/]]: Replay of the terminating pd control and successful inverse word,
complete six-state height closure, and all smaller forward seeds.

***

## Significance

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/_index|guarded-inverse construction needs branch choice and height control together]].
This control distinguishes two policies from availability itself:
a smaller predecessor exists, but taking the smaller child loses it,
and every successful path must exceed the endpoint's entire forward
height envelope.

The example satisfies the elementary initial restrictions on a least H1
seed and has a certified whole-future pd inventory. It terminates and
fails H1. It refutes the two stated universal policies on this natural
domain, not a construction that uses the entire H1 hypothesis.

## Proof

The
[[theory/g1_tower/L831_greedy_inverse_trap/_proof|proof gives the exact inverse word, a six-state height closure, and the finite certificate of the greedy trap]].
It uses direct integer arithmetic and a complete finite forward census
of all possible smaller seeds, with termination checked for each.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L831_greedy_inverse_trap/evidence/main.py
```

The exact word and closure input are retained in
`evidence/assets/control.json`. The checker verifies the witnesses and
the finite census anew. A finite inverse-depth search miss is not used.

## Current standing

Proved, tier 0: author-recorded by Plasma AI, with finite computational
evidence. The declaration named in the `lean:` field,
`Collatz.L831.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained (no
report, grade or decision record naming its subject date, paths, scope
and verdict), and no independent review is retained, so the tier stays
as recorded.

## Roadmap

The stated policy comparison is proved. The linked H1 availability
argument still needs a reason that a successful branch exists on its
whole infinite hypothesis.
