---
name: theory/g1_tower/L3727_ternary_graph_mass_cascade/evidence
desc: Exact signed ternary coefficients, complete residual products and timed additive counts replay fixed-source returns and the late staircase witness.
tags: []
sources: []
created: 2026-10-27T22:37:05Z
updated: 2026-10-27T22:37:05Z
---

# theory/g1_tower/L3727_ternary_graph_mass_cascade/evidence

[[theory/g1_tower/L3727_ternary_graph_mass_cascade/_index|..]]

[[theory/g1_tower/L3727_ternary_graph_mass_cascade/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3727_ternary_graph_mass_cascade/evidence/main.py
```

Allow a few minutes, one thread and 4 GiB. The driver uses integer and
rational arithmetic, the standard library and the repository Checker.
All obligations remain active under `python -O`. It writes no files.
No sampled integral is a premise. This is author evidence, not an
independent verification or a cofinal H1 upper bound.

`assets/certificates.json` records all signed coefficient sums for the
seven specified cascade prefixes. The driver reconstructs the actual
states and every residue fibre, both rational certificates and their
sum. It also checks the homogeneous ternary/binary comparison at
depths 4,8,16,32,64. The repeated-state terminal is tested separately.

`assets/additive.json` gives eleven source/parameter/cut inputs and
their exact fourth moments and maximum lag multiplicities. These
include one fixed sixty-block staircase source through cut 3782,
after twice its bitlength. The source is reconstructed from its parity
residue and checked by ordinary iteration. Counts through cut 350 are
also compared with independent timed pair-sum convolution. The long
cases stream complete lag rows without reducing exponents modulo a
finite spatial group.

`assets/residuals.json` records five exact bidisk schedules and their
normalized energies and complete support endpoints. Integer coefficient
numerators and common denominators are reconstructed from the source,
cuts and step counts; no optimizer output is trusted. Every product
time row is summed, including the 2204353-term final product. Signed
and quinary periodic multipliers are checked with both endpoints paid.

`--quick` omits the source-65535 residual schedules and the additive
counts at cuts 1890 and 3782, and announces that reduced coverage.
The default is the full replay of every retained case.
