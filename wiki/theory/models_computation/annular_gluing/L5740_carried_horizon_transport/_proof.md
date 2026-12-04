---
name: theory/models_computation/annular_gluing/L5740_carried_horizon_transport/_proof
title: "Exact profile transport and failure of native-horizon reset \u2014 proof"
desc: "Carrying a horizon gives an exact profile identity, but two explicit smaller predecessors lose profile and source-cap control when reset to their native heights."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# Exact profile transport and failure of native-horizon reset — proof

Use \(F_x(B)=\max_{A_r(x)\le B}(19r-10A_r(x))\) and
\(H(x)=\lfloor\log_2(x^{16})\rfloor\). A window with budget \(B+a\)
consists of its initial weight zero and the actual endpoint profile with
offset \(19-10a\). This proves the identity. Since the maximum is at least
its second argument and \(2^az=3x+1\),
\[
\frac{x^{10}2^{F_x(B+a)}}{z^{10}2^{F_z(B)}}
\ge\frac{2^{19}}{(3+1/x)^{10}}>2^3\quad(x\ge33),
\]
using \((100/33)^{10}<2^{16}\). The same identity holds in native
arithmetic with its native valuation; a positive drift of this size is
not available for \(5n+1\).

| x | z | H(x) | H(z)+1 | F_x(H(x)) | F_x(H(z)+1) | M(x,3) | M(z,12) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1224961663 | 1837442495 | 483 | 493 | 789 | 818 | 74324131 | 147837905 |
| 2081751768559 | 3122627652839 | 654 | 665 | 1309 | 1330 | 16652760029363 | 27196678661926 |

All entries are exact integer computations from the displayed positive
sources. In each case \(x<z\), but reducing the endpoint height requires
carrying a budget exceeding \(H(x)\). For a first-crossing anchor with
gain \(g\), the last letter is one, so the predecessor has gain
\(g-9\in[-5,3]\) and overshoot \(h-1\), possibly zero. It therefore
also leaves the first-crossing state class. Merely allowing the shifted
gain does not repair the displayed cap failure.

These are counterexamples to local reset/cap policies, not P16 failures.
A source-conditioned invariant may use additional information. None is
provided by the transport identity alone.

**Native control.** For \(3n-1\), the cycle \(5\to7\to5\) has
valuations 1,2 and weight increment 8. Since \(H(5)=37\), its exact
profiles are \(F_5(37+3r)=105+8r\) for every \(r\ge0\): twelve plus
\(r\) complete turns contribute \(96+8r\), followed by the first
letter's increment 9. Earlier peaks are smaller. Returning to the same
integer can increase a carried horizon and profile indefinitely. The
identity itself therefore supplies no sign-sensitive height induction.
