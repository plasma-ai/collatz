---
name: spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/verify/README
title: Independent keyhole-renderings verification harness
desc: |
  Rerun and discipline notes for the adopted renderings verification
  harness: the exact commands for main.py and the four component
  verifiers, the frozen pin they attack, the exact-integer/Fraction
  arithmetic discipline, the structurally disjoint leg designs, and the
  negative controls that make each leg fail.
tags: []
sources: []
created: 2026-07-31T18:13:22Z
updated: 2026-07-31T18:13:22Z
---

# Independent keyhole-renderings verification harness

This harness belongs to verify vehicle `main.collatz.port.verify_renderings`.
It attacks the two lead cards frozen at commit
`fefd0171547395d888c6c7c82e43a5f1462ac5a1`.  It does not import or execute
author code.

## Exact rerun

Adopted home (this directory; `main.py` is the vehicle's `run_all.py`
byte-unchanged apart from its filename). From this directory:

```sh
python3 main.py
```

The four component verifiers, individually:

```sh
python3 algebraic_decoder_intrinsics.py
python3 spread_natkr.py
python3 positional_predicates.py
python3 finite_reading_impossibility.py
```

The steward's preserved transcripts (run logs, frozen-author reruns, and
live-ledger row captures) remain with the vehicle's committed seed tree in
branch history; the report of record beside this file quotes every verdict
row.

In the vehicle's seed tree the frozen-author reruns live under
`logs/author_battery/` (each transcript states its working directory, exact
command, stdout/stderr, and exit code) and the parent branch's exact
live-ledger rows in `logs/dependency_rows.log`. Machine-root and ephemeral
mutation-output paths in captured stdout were normalized after capture to
`<worktree>` and `<temporary-output.json>`; no mathematical value, PASS/FAIL
row, command, or exit code was changed.

## Arithmetic discipline

Every claim-bearing calculation uses Python integers, modular inverses, or
`fractions.Fraction`.  There are no binary floating-point values and no calls
to logarithms.  Comparisons such as \(3^K\gtrless2^A\),
\(3^a\gtrless2^p\), and density-window membership are integer power
comparisons.  The only RNG use has the literal seed `0xC011A72_20260731`; it
generates integer orbit starts, not probabilistic evidence.

## Structurally disjoint legs

### A. Decoder and intrinsics (D2, D7--D9)

- **Author route:** direct exhaustive grouping of every seed residue at fixed
  moduli through \(2^{19}\), plus a second direct grouping at fresh heights.
- **This route:** solve the numerator equation
  \(\widehat X=\rho+t(2^A-3)\) symbolically and pull it back with
  `pow(D,-1,2**A)`.  Only \(\rho=0,1,2\) can have two candidates; the anchor
  values distinguish the latter two.  N2 is attacked as a transition system
  of these at-most-two-element symbolic sets, not by grouping seeds.
- **Why the bug classes are disjoint:** range clipping, a missing terminal
  seed, or a wrong grouping key in an exhaustive enumerator cannot manufacture
  the closed-form candidate count and anchor values.  Conversely, a wrong
  modular inverse or numerator-lift formula is exposed by the author's direct
  partition.  Agreement therefore crosses algorithmic primitives.

This leg also isolates the D7 finding: the raw \((A,0)\) formula is correct,
but official admissibility requires \(K\ge1\), so the card's unqualified
“admissible rung” sentence is false under its own ruling.  For D9 it gives the
missing boundary attack: every \(Q\ge2\) rung maps seeds \(0,1,2\) to zero, so
a lossy-only family cannot be an exact decoder; a \(Q=1\) rung separates 2.

### B. Direct positional predicates (D3, D4)

- **Author route:** eventually-periodic word surrogates and finite period
  enumeration.
- **This route:** generate actual shortcut-orbit words from twelve fixed
  200-bit integer seeds, decode them from the symbolic two-rung coordinate,
  and compute run depths, local pd positions, the cylinder carry, and the
  positional sum directly.  A separate exact affine calculation checks 2,046
  periods through length 10.
- **Why disjoint:** an eventually-periodic surrogate encoding error cannot
  force agreement on directly evolved integer orbits.  The carry is evaluated
  twice, once by its recurrence and once by the exact positional sum.

The pd-free convention probe is mathematical rather than sampled: blocks
\(1^{L_m}0\), with `L_m=2*s_m+m+1`, have strictly increasing future maxima of
\(3d_k-2k\).  Hence they have no pd positions; the disclosed implication form
of \(\Phi_{H1}\) is true vacuously, while a convention demanding recurring pd
positions is false.  This confirms both materiality and adequacy of the card's
disclosure.

### C. Spread/NatKR (D1)

- **Author route:** take the first eligible rung above the previous one in a
  greedy scan.
- **This route:** use the exact consecutive bracket
  \(485/306<\log_2 3<1054/665\), scan fixed translated blocks of width 665,
  and take the *last* exact density-window hit in each block.  The window is
  tested as the pair of integer inequalities equivalent to
  \(4n/(4n-1)<2^A/3^K<n/(n-1)\).
- **Why disjoint:** the selection direction, interval decomposition, and
  certification primitive differ.  A greedy termination/window-slippage bug
  does not imply a hit in each independently fixed block; a bad CF bracket or
  block endpoint does not affect the author's first-hit ladder.

The finite block certificate does not prove infinite density.  The proof leg
is the standard irrational-rotation argument: the displayed open interval is
nonempty; every tail of an irrational rotation is dense; hence it is hit
infinitely often above every height.  The computation attacks the exact
inequalities and ladder junctions, not this imported classical theorem.

### D. Fixed-finite impossibility (D5)

For four adversarial finite families, including full canonical numerators, the
harness constructs the theorem's exact pair: seed 1 with word `(10)^infinity`
and the rational seed whose shared prefix is followed by `1^infinity`.  It
checks the entire `(R,Xhat,r)` reading at every named rung rather than merely
the positioned residue.

## Inputs that make legs fail

Each script prints its negative controls:

- replacing the anchor by a constant reading leaves the rho=1 doubleton;
- replacing N2 membership by equality of minima rejects genuine seed 2049;
- asserting `(5,0)` admissible fails the filed `K>=1` condition;
- claiming a lossy-only family decodes seed 2 fails because 0,1,2 all read 0;
- rung `K=1` misses the target-13 density window, and `1/3` is a concrete
  non-natural 2-adic test seed;
- flipping decoded bit 17 or suppressing the `+1` carry breaks the independent
  positional comparison;
- equating disclosed and recurring-pd conventions fails on the block word;
- adding rung `(10,1)` above a height-8 finite family distinguishes the two
  finite-reading witnesses, showing why the height bound is load-bearing.

Certified-bracket cap exhaustion is not applicable: no routine returns a
numeric enclosure under an iteration cap.  Every finite loop has a literal
bound and asserts that the required hit/count was obtained.
