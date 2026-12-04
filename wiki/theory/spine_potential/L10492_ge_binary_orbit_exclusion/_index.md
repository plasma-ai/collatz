---
name: theory/spine_potential/L10492_ge_binary_orbit_exclusion
title: "The fixed two-block exclusion GE_bin"
desc: "The open positive-source exclusion for the two specified seven-step blocks."
tags: []
sources: []
id: L10492
statement: |
  No positive ordinary integer x has, for the shortcut Collatz map
  T(x)=x/2 if x is even and T(x)=(3x+1)/2 if x is odd, an infinite
  parity sequence in {1101110,1110110}^N. Equivalently, there is no
  infinite ordinary integer sequence y_j>0, y_0=106 mod115, with bits
  epsilon_j and 128 y_(j+1)=243 y_j+115 epsilon_j.
status: open
depends_on: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T23:02:19Z
---

# The fixed two-block exclusion GE_bin

[[theory/spine_potential/_index|..]]

***

**Standing.** Open; no exclusion or counterexample is claimed.

The [[research/spine_potential/ge_bin_source_forms/_index|source-form argument]] explains the role of this statement.

## Roadmap

The dictionary, terminal estimate, finite pencil and linear-height nonroot
supply are proved at author-recorded standing. A fixed hypothetical survivor
forces the short-form images eventually to span its positive-source line.
The missing input is an affordable form escaping that line, with a sign,
coset-content or other proved nonvanishing certificate.
The [[research/spine_potential/ge_bin_source_forms/short_forms|joint sign/content account]]
states the exact remaining supplier and its complementary first tests.
No strictness relative to this win is asserted.

## How to verify

Read the open sketch and the dictionary. The [[research/spine_potential/ge_bin_source_forms/evidence/_index|shared evidence]] checks finite identities, controls and retained witnesses; it does not prove a universal form supplier. From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~
