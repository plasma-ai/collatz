---
name: g2_divergence/div/L535_chain_pin_weld/evidence
desc: |
  Exact small-level evidence for L535's return-gap pin shadow:
  exhaustive returned down-windows through level 17, same-word
  congruence modulo 2^E, the per-word occupancy bound, and witnesses
  showing that the pin's exponent +1 cannot simply be deleted.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T00:00:00Z
---

# g2_divergence/div/L535_chain_pin_weld/evidence

[[g2_divergence/div/L535_chain_pin_weld/_index|..]]

[[g2_divergence/div/L535_chain_pin_weld/evidence/main.py|main.py]]:
deterministic exhaustive integer checks on all odd candidate exits in
\(B_j\), \(3\le j\le17\).

***

Run from the repository root after installing the shared `tools`
package:

```sh
python math/g2_divergence/div/L535_chain_pin_weld/evidence/main.py
```

Expected runtime is under a few seconds. Every verdict path uses exact
integer arithmetic. Exit 0 means the stated finite scan passed; it is
not an independent verification of the chain-pin weld.

The scan exercises only clauses whose formulas are present in-tree:
the return-gap pin, the same-word modulus, and L341's word occupancy
bound. It also reports whether any scanned returned window has excess
at least two; none does, and none with gap \(g \le 1.7095\,(j-1)\)
can. Writing a returned down-window as \(2^E y = 3^g x + c\) with
\(c > 0\), \(x < 2^{j+1}\), \(y \ge 2^j\), return itself forces
\(2^E > 3^g x/y > 3^g/2\) -- the pin \(2^{E+1} > 3^g\) in one line --
and, since \(c/2^E \le (3/2)^g - 1\) by termwise geometric
domination, excess \(D = E - g\log_2 3 \ge 2\) additionally forces
\((3/2)^g > 2^{j-1} + 1\), a gap \(g > 1.7095\,(j-1)\). The reported
zero is therefore structurally forced at every shorter gap and
empirical only on the scanned long-gap windows (375 of the 17,791,
all still cheap; the maximum excess attained anywhere is
\(D = 20 - 12\log_2 3 \approx 0.98045\), the \(2^{20}/3^{12}\) comma
near-miss, at \(j=8\), \(x=501\), \(g=12\), \(E=20\), and no scanned
window reaches \(D \ge 1\)). The excess line accordingly carries no
information about the weld lemma's dip clause; the check with content
is the 7,590-window witness set on which deleting the pin's exponent
\(+1\) makes the pin false. The source door does not give the exact
interior-dip threshold, the D1--D5 formulas, the sharing cutoffs, or
the general channel partition, so this leg deliberately does not
pretend to check them.
