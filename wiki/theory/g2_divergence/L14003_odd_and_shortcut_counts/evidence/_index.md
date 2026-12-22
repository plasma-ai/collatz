---
name: theory/g2_divergence/L14003_odd_and_shortcut_counts/evidence
desc: |
  Compare first visits, cuts and a signed change of row
  by exact integer enumeration.
tags: []
sources: []
created: 2026-12-16T14:29:39Z
updated: 2026-12-16T14:29:39Z
---

# theory/g2_divergence/L14003_odd_and_shortcut_counts/evidence

[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_index|..]]

[[theory/g2_divergence/L14003_odd_and_shortcut_counts/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14003_odd_and_shortcut_counts/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14003_odd_and_shortcut_counts/evidence/main.py --quick
~~~

Both modes run the same checks. The first enumerates all starts
through $2^{11}$ times the largest site of each list. This is
complete through time 11 since one shortcut reduces size by at
most a factor of two. The five lists begin at $3,69,17,9,27$
and have lengths $2,3,3,6,9$. Forward enumeration stops at
the first listed site. Inversion through the other parents
uses the first tilted minimum through each parent at tilts
$1/128$ and $1/256$. Sorted triples of site index, date and
start must agree with multiplicity. The totals in order are
$121,207,283,348,558$.

The second check uses $17\to13$ under the odd return.
At odd depth seven at $17$ the ceiling for offset zero is
eight. At offset $\epsilon_{17}$ it is seven since
$128\cdot17<3^7<128(17+1/3)$. The change in this signed row is
$$
 Q_8(17)-Q_7(17)
   =\frac{-232166730786624994303}{31133565206482640661760}.
$$
This is one negative term on the old branch, at a site which
reaches one. The finite checks do not test an infinite path.
