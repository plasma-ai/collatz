---
name: theory/g1_tower/L840_post_support_pd_profile_completion
desc: |
  Every finite Boolean profile beginning with one has an exact
  positive integer realization after the seed's binary support.
  A linear bound on the prelude and a bound on every later score
  certify its full-orbit pd flags; the terminal zero remains pd.
tags: []
sources: []
id: L840
statement: |
  Let T(n)=(3n+1)/2 for odd positive integers n and T(n)=n/2
  for even n, and put d(n)=v_2(n+1). A time p is pd when
  3d(T^(p+j)n)<=3d(T^p n)+2j for every j>=0.
  Let v be any Boolean word of length L>=1 beginning with one,
  with one-count O. Put H=3O+3, M=L+H, and define its carry by
  C_0=0, C_(i+1)=3^(v_i)C_i+v_i*2^i, C=C_L.
  Let y_0=[-C*(3^O)^(-1)]_(2^M), and set y=y_0 if 3 does
  not divide y_0, or y=y_0+2^M otherwise. Then y is a positive
  odd integer prime to three, y<2^(M+1), and its actual parity
  word begins v 0^H. Its endpoint q=T^M(y) satisfies
  1<=q<=2*3^O, and for every k>=0,
  2^(3d(T^k q)-2(H+k)) <= (27/64)^(O+1)*(27/32)^k < 1.
  There exist a positive odd integer n and a time s with
  bitlength(n)<=s<=7(M+1)<=28L+28 and T^s(n)=y.
  Write r_i for the number of consecutive ones beginning at
  i in v followed by a zero, including r_L=0. For every
  p in [0,L], time s+p is pd on the full infinite orbit of n
  if and only if 3r_k-2k<=3r_p-2p for all k in [p,L].
  Every binary digit of n at a position at least s is zero.
  In particular s+L is pd of depth zero. No convergence
  assertion or full-H1 witness is supplied.
  [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L840.claim
depends_on: []
created: 2026-10-20T18:53:41Z
updated: 2026-10-20T18:53:41Z
---

# theory/g1_tower/L840_post_support_pd_profile_completion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L840_post_support_pd_profile_completion/_proof|_proof]]: A padded congruence gives an odd ternary-unit profile; coprime
inverse blocks place its suffix after all nonzero seed digits,
and the endpoint bound settles every initial pd comparison.

[[theory/g1_tower/L840_post_support_pd_profile_completion/evidence/_index|evidence/]]: Exact construction and branch replay for all 255 short profiles
and two larger staircases, including both ternary-unit lifts,
finite-support exhaustion and the whole-future endpoint bound.

***

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_ancestry/_index|ordered-carry attempt needs a finite resource consumed on the entire H1 tail]].
Replacing live-wire tags by exact sensitivity to the seed's
binary digits repairs one defect in that tagging convention.
It does not make finite pd advances demand a nonzero input
digit at a clock position inside the profile: every finite
profile can occur after the seed's last one bit.

The construction combines the padded endpoint method of
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829]]
with the coprime backward blocks and suffix transplantation in
[[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/_index|the clearance-conditioned wall]].
The extra padding permits a ternary-unit lift and also handles
one-counts one and two. The complete elementary argument is
included here; the wall's reviewed status is not imported.
No literature novelty is claimed for the inverse blocks.

## Proof

The
[[theory/g1_tower/L840_post_support_pd_profile_completion/_proof|proof checks the congruence, every branch guard, the whole-future score bound, and the prelude's binary-length bound]].
All pd assertions compare with the actual infinite future.
The zero digits after the initial support are literal digits
of the constructed integer, not missing or truncated input.

## Consumer and scope

For arbitrarily many increasing finite pd-depth floors above
any prescribed threshold, take `a>=3` and the word with
successive run lengths `5a,5(a+1),...`, separated by single zeros. The
[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/_proof|finite suffix-score calculation]]
identifies those floors. This claim places the whole finite
profile beyond the initial support, with the same pd decisions.

The profile's final zero is pd. Thus these are not minimum
records over the entire future and are not certified H1
witnesses. A full-H1 argument might still force fresh ones
somewhere in the initial tape by a nonlocal theorem. That is
the original unproved consumption link, not a consequence
of sensitivity or of any finite profile in this statement.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L840_post_support_pd_profile_completion/evidence/main.py
```

The
[[theory/g1_tower/L840_post_support_pd_profile_completion/evidence/_index|evidence covers every word of lengths one through eight beginning with one and two larger staircases]].
It checks actual branches and the exact endpoint inequality.
The universal quantifiers follow from the written proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The checks are
author checks, not an independent verification. The declaration
named in the `lean:` field, `Collatz.L840.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins
and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded (tier 0).

## Roadmap

The finite post-support construction is complete. A finite
resource with consumption on a full H1 tail remains open in
the linked research account.
