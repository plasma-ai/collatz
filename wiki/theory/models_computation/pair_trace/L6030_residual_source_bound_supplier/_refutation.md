---
name: theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/_refutation
desc: "Complete unit source pools at 31 and 41 refute the proposed cap-drop supplier without an incoming-length cutoff."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T02:50:00Z
---

# theory/models_computation/pair_trace/L6030_residual_source_bound_supplier/_refutation

***

At n=31 and t=0, x_t=31 and A_t=1. The actual inverse word 01
takes 31 to 62 and then to 41. Both states are units. Its clock
is 3/4, so its residual source cap is 123/4<31 and the required
continuation clock is 4/3.

For an actual positive head into x with clock K>1, its source is
strictly below x. The checker completes every positive unit source
below 31 and below 41, respectively. None reaches the corresponding
endpoint, and each reaches the trivial cycle. Thus neither endpoint
has any unit incoming clock above one, for any incoming length or
odd count. The empty head attains one at both. A possible later
self-return cannot gain because a positive plus-map cycle has
multiplier below one. This proves both required maxima exactly and
refutes the implication.

The prefix is also accepted by the checked base inverse code of
L6027, but that optional property is unnecessary for the counterexample.
There is no all-time conclusion: the original source 31 later has
unit gains. Its unrestricted time-zero donor 27 is a nonunit and
does not change these unit maxima.

The retained identity is useful only as an upper bound. Along a unit
inverse prefix with current state z and clock k, put B=k*z/A_t.
An inverse even step leaves B constant; an inverse odd step gives

\[
 B_{\rm new}=B-\frac{k}{2A_t}.
\]

If a continuation has clock h>A_t/k, its positive integer source
is below B, by the exact nonnegative carry equation. Decreasing B
can remove possible donors. It does not create one. Changing the
original endpoint, rather than using this cap drop as an existence
principle, is outside the refutation.
