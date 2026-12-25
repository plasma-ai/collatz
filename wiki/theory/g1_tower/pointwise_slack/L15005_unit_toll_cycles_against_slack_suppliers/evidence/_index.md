---
name: theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/evidence
desc: |
  Recompute the seven-edge floor cycle exactly, bound its margin
  against L8843 by integer powers, and test the unit-toll product
  identity on rational cycles.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/evidence

[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/_index|..]]

[[theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/L15005_unit_toll_cycles_against_slack_suppliers/evidence/main.py
~~~

Each mode takes a few seconds. The optional `--quick` flag tests
fewer rational cycles and runs every other check unchanged. The
program uses the standard library and the repository checker, with
Python integers and `fractions.Fraction` only; no logarithm is
evaluated in floating point.

**Checked.** For part (b): the banks from bank 1 under the rule
$m_{i+1}=\lceil3^{D_i}m_i/2^{K_i}\rceil$, the return to bank 1,
the small banks 1703 and 53 and the bit sizes of all banks, that
every bank and toll is prime to six, that $0<C_i<2^{K_i}$, the
floor $C_i^{1000}\le2^{951K_i}$ on each edge, the bound
$C_i^{10000}<2^{9504K_i}$ quoted on the card, $N=1539$,
$\sum D_i=971$, $\min D_i=99$ and $\min K_i=183$, the margin
bounds $36.8<\tfrac{97}{100}N-\log_2P<36.9$ and
$36.81<\tfrac{97}{100}N-\log_2P<36.82$ through exact powers of $P$
and $2$, and the bound $\log_2P\le\tfrac{951}{1000}N$, which alone
gives a margin of at least $29.241$. Three repetitions from bank 1
are checked to reproduce the banks and tolls of one period. As
controls, the floor test admits the one-edge loops $D=41$, $K=65$ of
L8844 and $D=46$, $K=73$ at bank 1, each with a positive margin.
Among the least one-edge loops at bank 1, with toll $2^K-3^D$ and
$K$ the bit length of $3^D$, the test admits $D=46$ and rejects
every $D$ from 47 to 199. For part (a): the
product identity $2^N=\prod_i(3^d+1/m_i)$, with exact closure and
positive banks, on every rational unit-toll cycle with
$1\le d\le4$, period at most 3, clocks at most 14 (8 in quick mode)
and $2^N>3^{dt}$; the banks come from $m_0=S/(2^N-3^{dt})$.

**Not checked.** No integer unit-toll cycle in the two grids
meets the depth and clock requirements in part (a). The rational
cycles test the identity in L8489. The linear growth of the violation in the
number
of repetitions is algebra in the proof. A changed edge list makes
several checks fail, among them the floor and margin checks.
