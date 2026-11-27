---
name: theory/models_computation/moving_scale_hubs/L5402_last_low_fibre_floor/_refutation
title: "A power floor for each last-low fibre is false: counterexample"
desc: "Exact argument and scope for the claim."
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# A power floor for each last-low fibre is false: counterexample

***

For even \(k\), put \(m=2^k-1\), \(a=3^k-1\), and
\(D=2^k\). Then \(3\mid m\). Such a root and every doubling of it
have no odd immediate predecessor, so

\[
\operatorname{Pred}_T(m)=\{2^jm:j\ge0\},\qquad
P_m(a)=1+\lfloor\log_2(a/m)\rfloor.
\]

For \(\epsilon=\log_3 2\), strict subadditivity of \(x^\epsilon\)
gives \(m<a^\epsilon<D=m+1\). The actual integer orbit segment is
\(T^jm=3^j2^{k-j}-1\) for \(0\le j\le k\); all values after \(m\)
are at least \(D\). Thus this is a last-low root.

At \(k=160\) the count is exactly \(94\), while the exact integer
comparison

\[
236623599^{64}(3^{160}-1)^{41}
>94^{64}222935164968095780060^{64}(2^{161})^{41}
\]

proves the asserted lower bound exceeds \(94\). The checked tail
reaching \(1\) makes \(a\) nonperiodic. This disproves the statement,
not just a proposed proof. Replacing \(m\) by its fertile post-odd image
does not repair the fibre claim: it enlarges the predecessor set.
