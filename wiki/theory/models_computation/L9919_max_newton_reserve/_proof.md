---
name: theory/models_computation/L9919_max_newton_reserve/_proof
title: "Proof: A contracting max reserve with bounded-switch floors"
desc: "Actual Newton carries give a total natural quantizer with exact payment condition and whole-height floor proofs for bounded switch counts."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Proof: A contracting max reserve with bounded-switch floors

***

Use the actual entire inverse-root history
(K_0,e_0),...,(K_B,e_B) of L9918, not independent endpoints. Let
k=K_0, h=p-q and r_B count changes in e_0,...,e_B. Put

```text
A_B=Delta^B K_0=sum_(j=0)^B (-1)^(B-j) binom(B,j) K_j,
c_B=Delta^(B+1)e_0,
q A_(B+1)=h A_B+c_B,    |c_B|<=2^B.
```

The recurrence follows by taking B forward differences of the arc
equation. The positive and negative binomial coefficients each sum
to 2^B, proving the last bound for one binary history.

For the three native pairs let D=3q-p=2q-h>0 and set

```text
M_B=max(D|A_B|,2^B),   theta=7q/16,
G_B=k^5 theta^r_B M_B/q^B,
J_a(x)=min{j>=0:a^j x<=1},   N_B=J_(7/8)(G_B).
```

D equals 141,15,3957 and theta equals 56,7/2,896. All arguments
of J are positive rationals, and J is total by exact multiplication.
The carry bound gives

```text
D|A_(B+1)| <= (h/q)D|A_B|+(D/q)2^B
            <= ((h+D)/q)M_B=2M_B.
```

The other term 2^(B+1) is also at most 2M_B. Thus M_(B+1)<=2M_B.
A switch increases r by one, and a nonswitch does not change it.
Since theta>=1, G_(B+1)<=7G_B/8 on every actual native arc edge.
When x>1 and x'<=a x, J_a(x')<=J_a(x)-1; when x<=1, both ranks
are zero. Consequently strict payment by N is equivalent to G_B>1
at every nonterminal source. This floor, denoted MF, is separate from
the proved contraction. At q=2 the unfinanced factor is 1 and
theta=7/8<1 cannot pay a nonswitch; the infinite control is excluded
from this argument's hypotheses.

Here is a whole-height proof of MF for bounded switch count. Write
beta=log_q p, kappa=log_q k, epsilon=log_q(1+1/(pk)). The finite
band in L9918 gives K_j<=(p/q)^j(k+1/p). If switches occur at
j_1<...<j_r, the exact constant runs imply

```text
j_1<=kappa,
j_(i+1)<=beta(j_i+1)+kappa+epsilon,
B<=beta(j_r+1)+kappa+epsilon.
```

For example q^(j_(i+1)-j_i-1) divides the actual K_(j_i+1), not
a separately chosen realization. With S_r(beta)=sum_(i=0)^r beta^i,
S_(-1)=0, iteration yields

```text
B<=S_r(beta) kappa+(beta+epsilon)S_(r-1)(beta).
```

For r=0 this is q^B|k. Since q>=8, epsilon<1/(qk): the binomial
expansion bounds (1+1/(pk))^(qk)<sum_(j>=0)1/j!<3<q.
Write q=2^Q, gamma=(Q-1)/Q and tau=(5Q-6)/(5Q). The exact
inequality 7^5>2^14 gives log_q theta>tau, and the term 2^B in M
gives log_q G>=5kappa+r log_q theta-gamma B. For beta<b, k>=K_0,
it therefore suffices that

```text
C_r=5-gamma S_r(b)>0,
C_r log_q K_0+r tau-gamma[b+1/(qK_0)]S_(r-1)(b)>0.
```

| Language | b | K_0 | r covered |
| --- | --- | --- | --- |
| 243/128 | 8/7 | 512 | 0 through 3 |
| 9/8 | 16/15 | 4096 | 0 through 5 |
| 2187/2048 | 51/50 | 2048 | 0 through 4 |

The bounds beta<b mean the exact integer inequalities
p^denominator<q^numerator. At the largest r in each row the
coefficients C_r are 1835/2401,617443/2278125,168159/625000, and
the positive margins are respectively 247012041/2753658880,
162038509/7464960000,156220749671/14417920000000. The evidence
checks each listed r, not only the last, using rational arithmetic.

For 1<=k<K_0, enumerate both labels, impose the coset and reject
states with a positive predecessor. This finite complement is complete
because every state has its unique actual root. The exact replay gives
9 roots and no edges in the GE case; 6370 roots and 2120 literal
edges in the 9/8 case; and 29 roots and no edges in the eleven-step
case. The 9/8 minimum covered nonterminal G is 15, and its longest
path has 6 edges from (1208,0). Every path terminates within the
256-vertex check limit; reaching that limit raises a failure. These
counts are a finite exception certificate to the displayed symbolic
bound, not an unbounded root census.

Unbounded r remains open. The geometric sum S_r(beta), beta>1,
eventually makes C_r negative. This breaks this particular extension
of the segment estimates, but does not produce a native history
violating MF. The missing input must retain the actual binary
reconstruction and quotient, not just independent run bounds.


## Verification record

Author-recorded argument. The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|exact evidence]]
checks only its stated finite inputs and arithmetic reductions. No independent
review or formal verification is asserted.
