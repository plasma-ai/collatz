---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/pole_renewal
title: "An ordinary parameter path through renewing poles"
desc: "Exact paid pole bridges motivate an unbounded return-or-original-descent rule; ordinary recurrence and full-future depth remain open beyond proper entry."
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T14:06:10Z
---

# An ordinary parameter path through renewing poles

***

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/gauge_returns|fixed-gauge consumer and reset conditions]]
permit this construction attempt. It has one fixed smaller ordinary
output and exact finite returns. Infinite completion and coverage
by useful infinite return paths remain open; no all-length ordinary
family is claimed.

## Pole parameters and actual branches

For gauge seven, write

$$
P_J(s):\quad x=3^J s-1,\quad y=7s-1,\quad E=0,
\qquad J\ge0,\quad s\in\mathbb Z_{>0},\quad 3^Js>1.
$$

A common odd step is possible exactly when $s$ is even; it sends
$(J,s)$ to $(J,3s/2)$. When $s$ is odd, a bridge begins with the
literal common zero. The new parameter is derived from this same
pair, not selected independently at the next pole.

[[theory/g2_divergence/L9389_paid_finite_pole_renewal/_index|L9389 proves two finite bridges with closed insertion runs]]:

| Input/output words | Domain at $P_3(s)$ | Return | Insertion bound |
| --- | --- | --- | --- |
| `00000101111` / `00101110100` | $s=883\pmod{2048}$ | $P_3((243s+471)/2048)$ | 3 |
| `010001011011110111111` / `011011101111101000100` | $s=2039249\pmod{2097152}$ | $P_5((531441s+516927)/2097152)$ | 4 |

Both bridges pass through level zero. Thus they respect
[[theory/g2_divergence/L9388_fixed_gauge_return_reset/_index|L9388's obstruction to remaining at high levels]].
Their domain identities hold on whole ordinary cylinders, but they
are only two domains and do not form a return cover.

## Full original payment and minimum test

The original family $n=8s_0-1$, $m=7s_0-1$ pays one $0<m<n$ and
starts at $P_3(s_0)$ after the fixed comparison shift
$x_t=T^{t+3}(n)$, $y_t=T^t(m)$. Its initial affine data are
$A=7/27$, $B=-20/27$. The level thereafter counts all original
input odd steps through clock $t+3$ minus output odd steps through $t$.
Neither the original input nor the output changes at a return.

The first bridge alone descends below $n=8s-1$ after its first two
zeros. A least divergent original cannot use it there. The
level-raising bridge has a paid example that passes this stronger
first test: $s_0=16144400$ gives

$$
n=129155199,\qquad m=113010799.
$$

Four common odds put the actual parameter on the second domain.
At comparison clock 25 the pair reaches
$P_5(20711526)$, before any original descent. Its first original
descent is at clock 129. The complete pair obeys insertion bound
four, and its output never reaches the original $n$. Both orbits
converge, so this is neither a counterexample nor a divergent-source
supplier. It shows that finite renewal before descent need not be
paid by a proper ancestor.

## Conditional infinite consumer

Suppose this same paid ordinary pair has cofinal poles. Suppose its
intervening literal bridges have one uniform insertion bound $H$,
begin with a common zero, and end with an output zero; every inserted
odd run must close within its bridge. Common odd waits at poles add
no insertions. Therefore the full future obeys

$$
D_y(t)\le D_n(t+3)+3H.
$$

With the original multipliers $P_n(u)=3^{q_n(u)}/2^u$, a pole says

$$
F_y(t)=\frac78 F_n(t+3).                                  \tag{1}
$$

Indeed $3^{q_n(t+3)-q_y(t)}(y_t+1)=7(x_t+1)$ and the clocks
differ by three. The factor in (1) is $7/8$, not seven.
[[theory/g2_divergence/L9387_short_insertion_amplitude_transport/_index|L9387 therefore transfers divergence and H2 to this same output]].
A least divergent H2 original would be contradicted by $m<n$.
No real-completion theorem or exponential input growth is imported.

## Exact broken links and the next construction

| Link | Standing | Missing input or repair |
| --- | --- | --- |
| Paid entry for every least divergent H2 original | Proved at author standing | [[theory/g2_divergence/L9396_paid_entry_and_adjacent_reset/_index|L9396 supplies the complementary strip and an adjacent merger-or-reset]]; neither supplies future recurrence |
| Iterate the 11-step word | False | Its least parameter returns to 105, outside the required residue; infinite repetition forces the nonordinary rational $471/1805$ |
| Repeat the 21-step word at returned level five | False | Its first three budgets are 118, 177, 85; the fourth proposed common zero is impossible |
| Return-or-original-descent on the current integer $(J,s)$ | Open | Derive a next literal bridge domain, or a proved descent or merger, without changing $n,m$ |
| Escape a fixed finite coefficient cover | Open | Require an unbounded family of levels or off-pole coefficients, with the necessary low-level resets |
| One uniform insertion bound across that family | Open | The two bounds 3 and 4 do not imply a uniform bound for future bridges |

A fixed finite collection of closed coefficient bridges, even with
arbitrarily long common-odd pole waits, has a finite coefficient
palette. On a word-complete source it remains subject to
[[theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_index|L4539's finite-cover rigidity]].
An unbounded family must be justified, not inferred from longer waits
or a larger finite catalogue.

The [expanding return construction](expanding_renewal.md) also
supplies a nineteen-block path after original seed exhaustion, with
all source values above the original. Its next guard fails, and
allowing every common-odd waiting length does not repair that
endpoint. The [ordinary-completion analysis](ordinary_completion.md)
retains its exact counter, unit equation and tested failure points.

The next link to attack is a **return-or-original-descent rule on the
actual integer parameter**. Both paid examples survive their return
tests before original descent, so this repair remains live.
Its mechanism must derive domains for an unbounded family and control
every insertion run, including junctions. Choosing a fresh positive
lift at each finite horizon repeats the $B=2^L$ payment error and
cannot complete one source. A finite return certificate that ends
with an unfinished inserted run supplies no full-depth bound.

## Integrality and controls

Positive integrality makes pole waits finite and pays every binary
domain with the current actual parameter. The proper output formula,
fixed clock shift and non-ancestor check all refer to the same
original pair. The rational repeated-word parameter is explicitly
excluded as ordinary completion.

The budget identities also have signed and quinary versions, and
the positive cone has a quinary analogue. They alone cannot supply
descent. Positive-three arithmetic enters the displayed branch
domains and the full H2 consumer, including $v_2(x+1)$ and $27<32$.
Native cycles remain controls, with no map-independent merger claim.
