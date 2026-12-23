---
name: theory/g2_divergence/L14186_delayed_first_contact/evidence
desc: |
  Rational checks for the interpolation bounds and both
  deadlines, with 178 zero insertions at small starts.
tags: []
sources: []
created: 2026-12-22T21:36:15Z
updated: 2026-12-22T21:40:45Z
---

# theory/g2_divergence/L14186_delayed_first_contact/evidence

[[theory/g2_divergence/L14186_delayed_first_contact/_index|..]]

[[theory/g2_divergence/L14186_delayed_first_contact/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14186_delayed_first_contact/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14186_delayed_first_contact/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both runs
use exact rational arithmetic. No data files are needed.

For [[theory/g2_divergence/L14186_delayed_first_contact/_proof|the bounds in (6) and (16)]],
bound the natural logarithms by 30 terms of the odd series in
$(x-1)/(x+1)$ and the exponentials by 20 Taylor terms, with
the remainders in the proof and outward rounding to multiples
of $10^{-16}$. Check the affine comparisons at both ends of
the first slope range. On each of eight interpolation intervals
check the binary residual after the curvature deduction and the
quadratic at its clipped minimum for both bounds on $A$.
The two deadline tests include the matching margins, the final
drop, both clock thresholds and the strict gaps between the
lower count and each removal bound.

Full mode tests the exact insertion before (5). Use $1\le w<x<1024$
and $1\le n,t\le18$ with $n>\lfloor\log_2 x\rfloor$.
Require $T^i x>x$ for $1\le i\le n$, $T^j w\ge x$ for
$1\le j\le t$ and $T^n x=T^t w$. Keep positive odd-count
difference $b$ and positive insertion length $\Delta$.
Check the translated parity word and unchanged odd count
for all 178 tuples. For $(x,n,w,t)=(511,17,461,1)$ also
check the common site, the cut, the shift and the exact residue.
Quick mode skips this finite search.

These are checks of constants and identities. The ternary norm
certificate has its own replay in `paper/checks/check_rates.py`.
The existence and number of delayed starts at large sizes, the
separation argument and the successive matches require the proof.
