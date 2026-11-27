---
name: theory/models_computation/pair_trace/L7503_reduced_center_payment_monotonicity/_refutation
desc: "The orbit 27,41,62,31,47 gives reduced payments 4 and 20 at times three and four."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7503_reduced_center_payment_monotonicity/_refutation

***

The first four steps from 27 are 27,41,62,31,47. Their odd-choice word
is 1101. The successive pairs (P_v,2^v) are (3,2),(9,4),(9,8),(27,16),
so all four nonempty coefficient prefixes expand.

At time three, (P_3,B_3,2^3)=(9,5,8). Thus g_3=gcd(1,5)=1 and
R_3=(31-27)/1=4. At time four, (P_4,B_4,2^4)=(27,23,16), so
g_4=gcd(11,23)=1 and R_4=(47-27)/1=20. Hence R_4>R_3, contradicting
the asserted monotonicity under its stated hypotheses.

The definition of R does keep exact integrality. In general
(P_v-2^v)m+B_v=2^v(T^v(m)-m), and g_v is odd, so g_v divides
T^v(m)-m. The counterexample does not challenge that identity; it
challenges the extra inequality needed to turn it into a decreasing
budget.
