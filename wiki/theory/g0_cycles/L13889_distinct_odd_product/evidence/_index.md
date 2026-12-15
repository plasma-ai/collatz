---
name: theory/g0_cycles/L13889_distinct_odd_product/evidence
desc: |
  Check a drop on the middle interval, the small products, the inverse
  duration grid and the rational comparisons.
tags: []
sources: []
created: 2026-12-15T10:15:41Z
updated: 2026-12-15T10:17:09Z
---

# theory/g0_cycles/L13889_distinct_odd_product/evidence

[[theory/g0_cycles/L13889_distinct_odd_product/_index|..]]

[[theory/g0_cycles/L13889_distinct_odd_product/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L13889_distinct_odd_product/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L13889_distinct_odd_product/evidence/main.py --quick
~~~

Full mode needs Python with the repository tools and a C++17 compiler
supporting unsigned 128-bit integers. Set `CXX` to select the compiler.
Allow several minutes. The program compiles `util/drop.cpp` into a
temporary directory. There are no external certificate files.

* The drop verifier covers $[2^{24},2^{39})$ by whole residue classes
  and 8,817,030,838 remaining inputs in 17,221,289 classes. The latest
  successful block date is 560. A failure at date 1030 or an unsafe
  input to a block stops the calculation.
* Below $2^{24}$ the check covers 8,388,608 odd inputs. The maximum
  numerator is 5,382,204,534 at 993 with denominator $2^{32}$.
  Exceeding 4096 steps before a smaller odd input fails the check.
* The minimum duration tables are checked through depth 15. Cumulative
  counts bound the higher depths. The grid has 15,136 intervals and
  ends at $2^{512}$. The integral subtotal is at most
  $1445992578/10^{10}$.
* Rational comparisons bound the tail and combine the three ranges.

Quick mode checks only the rational comparisons with the stated
finite bounds as inputs. The [[theory/g0_cycles/L13889_distinct_odd_product/_proof|proof]]
justifies the counting arguments and their coverage.
