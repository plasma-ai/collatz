---
name: theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence
desc: |
  Check the three integer vector bounds
  and the exponent comparisons.
tags: []
sources: []
created: 2026-12-18T04:50:07Z
updated: 2026-12-18T04:50:07Z
---

# theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence

[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|..]]

[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/main.py --quick
~~~

The full check requires a 64-bit C++17 compiler and GMP with
its C++ bindings. Allow several minutes and 2 GB of free memory.
Use `CXX`, `CPPFLAGS` and `LDFLAGS` to set the compiler or
search paths as needed. The programs run sequentially in
temporary directories.

| Program | Order | Tilt | Rows | Strict cap |
| --- | ---: | ---: | ---: | ---: |
| `verify_four.cpp` | 6 | $38/25$ | 5,658,372 | $6.37675795$ |
| `verify_pair.cpp` | 10 | $861/500$ | 33,554,432 | $3.97089988$ |
| `verify_pair.cpp` | 11 | $839/500$ | 8,388,608 | $3.81937414$ |

The helpers under `util/` use floating point only to propose
positive vectors. Start with ones. Iterate the weighted norms
from [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|the proof, (2)]],
taking the larger norm over the two classes for four points.
For orders six and ten normalize by the maximum ratio of new
to old entries and use 300 steps. At order eleven normalize
by the largest new entry and use levels 4 to 12 successively.
Use 70 steps through level 6, then 50 steps at each higher level.
At each refinement copy by reducing both coordinates to the
preceding moduli. Round to positive integers at scale $10^{12}$
for four points and $10^{13}$ for pairs, using a minimum of one.
Each final inequality is checked strictly with integers.
Both lift classes are checked on every four-point row.
The driver requires the expected row count and cap for each run.

The quick check omits the vector construction and verification.
It uses the three caps as inputs and checks the remaining
scalar inequalities with rational intervals. For $1\le x\le2$
put $z=(x-1)/(x+1)$. The enclosure of $\ln x$ uses twice
the odd series through degree 79 with remaining error at most
$2z^{81}/(81(1-z^2))$, rounding outwards at scale $10^{-32}$.
Powers of two and monotonicity give the other logarithms.
The separation, projections and counting arguments require
the mathematical proof.
