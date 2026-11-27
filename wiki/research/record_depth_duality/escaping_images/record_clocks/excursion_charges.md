---
name: research/record_depth_duality/escaping_images/record_clocks/excursion_charges
desc: "Native obstructions to separate logarithmic excursion charges, and the remaining joint incoming/outgoing cylinder problem."
tags: []
sources: []
created: 2026-10-28T14:40:00Z
updated: 2026-10-28T14:40:00Z
---

# research/record_depth_duality/escaping_images/record_clocks/excursion_charges

***

The [[research/record_depth_duality/escaping_images/record_clocks/_index|record-clock consumer]]
needs the complete accumulated time of one positive source. Local delay
and incoming depth cannot be maximized separately and then added.

## Three failed payments

The all-odd record path $r_i=3^i2^{k-i}-1$, $0\le i\le k$, has $k$
one-step edges. Summing their logarithmic root bills gives $\Theta(k^2)$,
whereas its actual time and final logarithmic height are $\Theta(k)$.
Therefore local inequalities $\ell(r)\le C\log_2r$ cannot be summed
and declared logarithmic in the final record.

For $e=\lfloor(\log_2 3-1)k\rfloor$ put $r=2^e(2^k-1)$. The
word $0^e1^k$ takes it to $3^k-1$. It is a first-record excursion when
$2\cdot3^{k-1}-1<r$, as holds at the tested positive approximations
$(e,k)=(7,12),(31,53),(389,665)$. Its length is $e+k$ and its
logarithmic gain is

$$\delta+\log_2(1-3^{-k})-\log_2(1-2^{-k}),\qquad
\delta=(\log_2 3-1)k-e.$$

At $k=665$ the length is $1054$, yet the gain is tiny. The
[[theory/models_computation/L9544_local_record_potential_obstruction/_index|local-potential obstruction]]
already excludes a fixed charge $C\log_2(f(r)/r)+K$ for every edge.
Its source at $k=665$ is $2\pmod9$ and has incoming depth one.
This shallow example cannot be made a universal rule:
[[theory/models_computation/L9566_deep_past_slow_excursions/_index|L9566]]
joins arbitrarily deep actual pasts to excursions with
$\ell(r)\ge\eta\log_2r$ for every $0<\eta<1$. Its finite joined
examples have incoming/outgoing lengths $(2,19),(8,84),(105,1054)$.
The result refutes bounded incoming depth at those thresholds, not a joint
logarithmic budget.

## Exact concatenation and its limited periodic floor

For $W=0^e1^k$, set $A=3^k$, $M=2^{e+k}$ and
$B=2^e(3^k-2^k)$. The affine map is $(Ax+B)/M$ on one source
class modulo $M$. Compose a following map $(ax+b)/m$ by

$$(A,B,M)\longmapsto(aA,aB+bM,mM).$$

Solve the source congruence for the whole word once, impose the proper-prefix
thresholds, and replay every native guard. The construction does not replace
the source after a join. For $j$ repetitions of a fixed expansive word,
the positive numerator $(A-M)x+B$ is divisible by $M^j$, so

$$x\ge\frac{M^j-B}{A-M}.$$

The conjugacy proof is included in
[[theory/models_computation/L9567_binary_macro_interface/_index|L9567's periodic-floor argument]].
Different words have different fixed points, so no mixed induction follows.

The finite tests compose every word of one through four blocks from
$\{(7,12),(31,53),(389,665)\}$ and repeat each block two, three and
four times. For two repetitions the source bit lengths are $39,170,2109$
and total times $38,168,2108$. At unbounded positive approximations,
the same original-source congruence gives two long excursions with nearly
equal logarithmic heights. In particular a fixed multiplicative separation
of those heights is not available for delay thresholds below one half of
the logarithmic source size.

A proposed mixed floor $x\ge2^{m-1}$ for total length $m$ fails at
the three-block word $((31,53),(7,12),(7,12))$: its legal original source
has $121$ bits while $m=122$. The exact source and intermediate records
are retained in the evidence assets. This defeats that floor, not every
positive exponential floor.

## Remaining arithmetic input

Keep the full incoming and outgoing cylinder at the unchanged root.
An estimate for its complete clock must control nonperiodic compositions
and signed offsets. Periodic divisibility, the separate residue filters,
and larger minimum censuses do not provide this estimate. No contradiction
to a uniform weaker joint bound has been established.
