---
name: theory/g0_cycles/L2321_ps_response_small_ball/_proof
desc: "Exact PS Green response and a conditional lacunary small-ball bound isolate the remaining canonical norm-gap requirements."
tags: []
sources: []
created: 2026-10-27T16:52:22Z
updated: 2026-10-27T16:52:22Z
---

# theory/g0_cycles/L2321_ps_response_small_ball/_proof

This is the argument for [[theory/g0_cycles/L2321_ps_response_small_ball/_index|L2321]]. Standing is author-recorded only.


## Exact response with varying block multipliers

Consider a closed affine block recurrence y_(i+1)=r_i*y_i+beta_i with
fixed positive rational r_i and rho=product_i r_i !=1. Put
P_0=1 and P_i=product_(j<i)r_j. Changing only beta_j by Delta beta_j gives

```text
Delta y_i = Delta beta_j * P_i / ((1-rho)*P_(j+1))
            * (1 if j<i, rho otherwise).
```

Iterate the recurrence to express y0 as its complete affine offset divided
by 1-rho; a change at j contributes Delta beta_j*rho/P_(j+1) to that
offset. At i this is multiplied by P_i, plus the direct contribution
Delta beta_j*P_i/P_(j+1) when j<i. Combining the two terms proves the
formula exactly.

Take a cluster partition with a nonempty unused arc between each pair of
consecutive clusters, including the cyclic last-to-first pair. After fixing
every block containing a support label, a literal coefficient
form collapses to C+sum_i c_i*y_i on block endpoints. Its response numerator
on an unused arc is constant:

```text
Q_j=sum_(i>j)c_i*P_i + rho*sum_(i<=j)c_i*P_i.
```

The response to beta_j is Q_j/((1-rho)P_(j+1)). Across a cluster,
the jump in Q is (rho-1) times that cluster's homogeneous coefficient
expressed at the common cut. If all unused-arc responses vanish, each
cluster leading coefficient vanishes, and the form is a formal constant.
A nonconstant form therefore has some nonzero arc response. This does
not bound the amplitude of that response or the length of its arc.

## A conditional small-ball bound on a fresh regional arc

In a climb block split the four constants into {65,125} and {89,179}.
First condition on which pair is used. The remaining independent fair
bit changes the offset by either 60/64 or 90/64. The ratio between these
two possible differences is 3/2. On a fixed unused climb arc the other
response factor changes by 64/81 per block. Select positions seven
blocks apart, then order their absolute responses increasingly. Because

```text
(81/64)^7 > 9/2,
```

each response is more than three times its predecessor. On a descent
arc the two constants differ by 12/64 and 64/9>3, so every block may be
selected. Condition on all unselected blocks and the climb pair choices.

Let d be the least absolute selected response, and m the number of selected
independent fair bits. Any two resulting form values differ by more than
d/2: take the largest response at which their bit choices differ and
subtract the geometric sum of all smaller responses. Thus every real
interval of length at most d/2 has probability at most 2^-m.

This lemma applies only when Q is nonzero on the chosen fresh arc and
all coefficients and internal blocks are fixed before the remaining bits.
It gives no uniform d, m, or valuation-branch count for differences of
normalized canonical norms. Conditioning on realized valuations is not
permitted. The strict-member barrier L2320 instead uses deterministic
real separation and does not depend on this lemma.

The exact response test enumerates 32 words with two climb blocks, one
descent block and closing exponent two, checking 384 response identities.
It also checks both rational stride inequalities. No asymptotic amplitude
claim follows from these tests.
