---
name: theory/g2_divergence/L13886_descent_with_adaptive_corrections/evidence
desc: |
  Check the four-point and pair inequalities and the rational exponent comparisons.
tags: []
sources: []
created: 2026-12-15T07:05:01Z
updated: 2026-12-15T07:05:45Z
---

# theory/g2_divergence/L13886_descent_with_adaptive_corrections/evidence

[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|..]]

[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L13886_descent_with_adaptive_corrections/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13886_descent_with_adaptive_corrections/evidence/main.py --quick
~~~

The full command requires a 64-bit C++17 compiler and GMP with
its C++ bindings. Set `CXX`, `CPPFLAGS` and `LDFLAGS` if the
compiler, include files or libraries are outside the usual search
paths. For example, with a separate GMP installation use
`CPPFLAGS="-I$GMP_PREFIX/include"` and
`LDFLAGS="-L$GMP_PREFIX/lib"`. Allow several minutes and 2 GB
of free memory. The compiled programs run sequentially in
temporary directories.

The helpers under `util/` compute the integer vectors and check
the inequalities in the [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|proof]].

| Program | Tilt | Rows | Strict upper bound |
| --- | --- | ---: | --- |
| `verify_four.cpp` | $147/100$ | 5,658,372 | $568946523/10^8$ |
| `verify_pair.cpp` | $839/500$ | 8,388,608 | $381953330/10^8$ |

Both use floating point iteration only to propose a positive vector.
The last pass checks each required row with integers at the stated
fixed bound. A failed comparison or a different success line fails
the full check. No saved output is needed.

The Python comparisons enclose logarithms using fractions and a
geometric tail bound. Quick mode checks only these comparisons,
taking the two vector bounds as inputs. The short run cannot
certify the vector bounds. The projection, separation and path
counting arguments are mathematical inputs to the conclusion.
