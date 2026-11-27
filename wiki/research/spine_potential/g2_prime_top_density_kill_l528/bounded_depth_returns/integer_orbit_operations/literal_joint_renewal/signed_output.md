---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/signed_output
desc: "A conditioned signed basis removes geometric reachability for certified outputs, but its input reciprocal-quality price requires a separate ratio."
tags: []
sources: []
created: 2026-10-29T07:47:36Z
updated: 2026-10-29T10:43:52Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/signed_output

Let independent primitive local generators be $u=(a,b)$, $v=(c,d)$,
with positive prices $P_u,P_v$. For an output $w=(r,s)$ define

$$\pi_{uv}(w)=
\frac{P_u|dr-cs|+P_v|-br+as|}{|ad-bc|}.$$

Suppose a native signed-basis construction at selected cuts has established
$P(w)\leq\pi_{uv}(w)\leq49P(w)$. This geometric estimate is a
hypothesis of the interface here, not a cofinal theorem proved on this page.
If the output has separately certified literal provenance, nonzero
evaluation and actual original quality $Q(w)$, then

$$\frac{P(w)}{Q(w)}
\leq\frac{\pi_{uv}(w)}{Q(w)}
\leq49\frac{P(w)}{Q(w)}.$$

Thus signed output replacement can remove a finite pivot-component
reachability restriction at those cuts. A factor $49^2$ for a pair is
harmless to
[[theory/g2_divergence/L11331_coupled_polynomial_consumer/_index|L11331's fixed-exponent consumer]].
There is no need for the input generators to have high quality if output
quality is separately supplied.

A signed output need not itself be one positive fixed-cycle literal pair.
The literal frame still requires its descriptor, or an explicit enlargement
of the admitted construction. Also the estimate supplies neither output
quality nor a repayment bound relative to the carried pair.

If inputs instead carry $N_u=P_u/Q_u$, $N_v=P_v/Q_v$, their paid norm is

$$\pi_Q(w)=
\frac{N_u|dr-cs|+N_v|-br+as|}{|ad-bc|}.$$

The automatic comparison is only

$$\frac{\pi_Q(w)}{P(w)/Q(w)}
\leq49\,\frac{Q(w)}{\min(Q_u,Q_v)}.$$

The extra quality ratio is not controlled by the geometric hypothesis.

## Actual native countertest

For $n=1783422971$, take native odd input times 47 and 48 and common
cut 49. The two generators are the full-conductor literal pairs from
each odd input to its next cut. The output is the actual literal row
$(1,7)$ from descriptor $(49,35;52,48;1)$.
Complete original qualities are

$$Q_u=\frac{281474976710656}{2974825937771873},\qquad
Q_v=\frac{281474976710656}{18130429711630409},\qquad
Q(w)=\frac{72057594037927936}{5903915444620163}.$$

The exact rational replay gives $3.44<\pi_{uv}(w)/P(w)<3.45$, but

$$1383<\frac{\pi_Q(w)}{P(w)/Q(w)}<1384.$$

It verifies the integer signed coefficients, their complete common content,
both originals and the literal output descriptor. This refutes transferring
the constant 49 automatically to the input-quality norm. It does not refute
the geometric estimate or every possible source-dependent weighted bound.

## Supply is not monotone at arbitrary cuts

For source 27 and quality threshold $1/2$, complete local squares give:

| Cut | State | Price ceiling | Number of eligible nonzero primitive rows |
| --- | --- | --- | --- |
| 19 | 263 | 4 | 2 |
| 20 | 395 | 7 | 1 |
| 20 | 395 | 8 | 2 |
| 39 | 3644 | 28 | 3 |
| 45 | 4616 | 70 | 1 |
| 45 | 4616 | 71 | 2 |

Cuts 19 and 20 are full pd; cuts 39 and 45 are projected even cuts.
All precede the first original floor exit. The 28-price witness is not
asserted to be the intrinsic second minimum at cut 39.
These are exact nonmonotonicity controls, not counterexamples to a delayed
renewal-or-descent law. A theorem at selected cofinal cuts cannot silently
be transferred to arbitrary supplied cuts.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/evidence/_index|direct evidence]] checks this interface and all six squares without cached search data.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/intrinsic_repairs|complete fixed-basis census tests]]
show that accumulated credit can pay intrinsic signed outputs even when a
local reset fails. Their output qualities and complete original gcds are
reconstructed; their large input-quality tax is retained. Those targets
are not asserted to be literal partial-clearing atoms.
