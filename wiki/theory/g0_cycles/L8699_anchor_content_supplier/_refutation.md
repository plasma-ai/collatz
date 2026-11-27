---
name: theory/g0_cycles/L8699_anchor_content_supplier/_refutation
desc: "A complete 179-return witness has no strict anchor certificate but does have a strict internal physical certificate."
created: 2026-10-28T21:41:38Z
updated: 2026-10-28T21:41:38Z
---

# theory/g0_cycles/L8699_anchor_content_supplier/_refutation

Read the following three lines consecutively as a word of single-digit
padding entries:

~~~text
2416431531612341352430632304240614260524060236016203453412513035246016
0235303602642161213032606260136124161531624151252145215324213162423415
230241535243230234263230263052614132603
~~~

The canonical full word is the field **anchor_counterexample** in
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/assets/_index|the exact fixture asset]].
The checker reads that asset and requires exactly $N=179$ and
$\sum a_i=508$. Its canonical totals are $(\ell,e)=(1224,1940)$.
It verifies:

- $D=2^{1940}-3^{1224}>0$, $D\bmod43^2=1763$, and $G\bmod43=2$;
- the reduced anchor denominator has 1927 bits;
- the two physical halves join at the actual opposite anchor and close;
- all 2448 physical values are distinct, their exponent sum is 3880,
  and their minimum is strictly between 7324 and 7325;
- the padding word is square-free at every cyclic cut;
- every one of the $179\cdot178=31862$ proper cyclic return segments
  has $|x_j-x_i|/g_P>1095/1000$.

The least ratio is below $1096/1000$, at zero-based anchor index 148
and return length 148, with $g_P=313$. Thus every premise holds and
no proposed strict anchor certificate exists.

For clarity, the tested internal-physical repair is on this same
source. At physical index 5, length 2016 and exponent sum 3192,

$$
322409<|y-x|<322410,\qquad
g_P=449995=5\cdot7\cdot13\cdot23\cdot43.
$$

It does satisfy the strict comparison. The distinction between anchor
and physical endpoints is therefore substantive. The source is rational,
so neither the counterexample nor its repair asserts an ordinary
integer cycle.

The exact replay enumerates all the specified anchor segments, checks
the physical certificate, and checks the denominator-cleared integer
control with its changed full forcing. Its input is the complete word,
not a successful search summary.
