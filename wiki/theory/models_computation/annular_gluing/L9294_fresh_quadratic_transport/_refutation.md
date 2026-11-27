---
name: theory/models_computation/annular_gluing/L9294_fresh_quadratic_transport/_refutation
title: "Fresh quadratic transport fails at 63"
desc: "The exact 34-step first descent from 63 to 61 increases x*n squared despite its mildly contracting coefficient ratio."
tags: []
sources: []
created: 2026-10-28T05:27:32Z
updated: 2026-10-28T05:27:32Z
---

# Fresh quadratic transport fails at 63

***

The actual odd orbit of 63 first falls below 63 at time 34, reaching 61.
Its valuation word is

```text
1,1,1,1,1,4,1,2,1,1,2,1,1,1,2,3,1,1,2,1,2,1,1,1,1,1,3,1,1,1,4,2,2,4
```

The total is A=54, with 1<2^54/3^34<2. Nevertheless,

\[
\frac{2^{54}61^2}{3^{34}}-63^2
 =\frac{839842687805850103}{16677181699666569}>0.
\]

The evidence reconstructs every native step, checks that all earlier
states are at least 63, and verifies this exact rational difference.
The positive period-center parameter is
48215861999407177/1337216809815415. There is no twice-repeated-word
separation hypothesis here. Consequently this counterexample does not
contradict [[theory/models_computation/annular_gluing/L9287_quadratic_repeated_returns/_index|the repeated-word payment theorem]].

The smaller expanding returns 27--12-->31 and 41--21-->47 also
increase x*n^2, to 7688/9 and 17672/9 respectively. They do not meet
the contracting-ratio hypothesis of this claim, but delimit the broader
attempt to make the quadratic interaction monotone on every return.
Neither observation refutes an all-prefix square bank or the separate
10m solvency proposal. The
[[theory/models_computation/annular_gluing/L9292_finite_cubic_price/_index|cubic first-descent price]]
is a repair with passing first tests and an unproved universal premise.
