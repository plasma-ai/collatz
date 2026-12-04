---
name: theory/models_computation/L9921_current_size_newton_reserve/_proof
title: "Proof: Current-size Newton reserves have a floor and guarded payment"
desc: "A current-size envelope has an unconditional positive floor and guarded descent; its 9/8 global payment fails at a literal native edge."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Proof: Current-size Newton reserves have a floor and guarded payment

***

Keep the actual-root carries and M of L9919. Set
P_B=C K_B^m M_B/q^B and T_B=J_(7/8)(P_B), with parameters

| Pair p,q | m | C | Guard threshold S |
| --- | --- | --- | --- |
| 243,128 | 7 | 2 | 4 |
| 9,8 | 12 | 5 | 8 |
| 2187,2048 | 106 | 2 | 4 |

The finite band gives K_B>=(p/q)^B(k-1/p), k>=1, while M_B>=2^B.
Therefore

```text
P_B>=C(1-1/p)^m [2p^m/q^(m+1)]^B>1.
```

For each row the exact integer inequalities
C(p-1)^m>p^m and 2p^m>q^(m+1) prove strictness. This is an
unconditional floor on every finite positive history, regardless of
whether its continuation terminates. It leaves payment to prove.

Since K_next/K<=(p+1)/q, put L=((p+1)/q)^m. If M_B>=S*2^B,
the carry update gives

```text
P_(B+1)/P_B <= L max((h+D/S)/q^2, 2/(qS)) <7/8.
```

The last strict inequality is verified as a rational inequality for
each displayed row. Thus every edge on this whole guard domain pays
one in T. For 9/8 the threshold is 8; using 4 with this crude size
ratio is insufficient. No optimality of the threshold is asserted.

The 9/8 global payment assertion is false. The actual inverse-root
history beginning (k,e)=(236860864,0) has at depths 9 and 10

```text
(K_9,e_9,A_9)=(683700679,0,0),
(K_10,e_10,A_10)=(769163264,1,2),
M_9=512, M_10=1024.
```

Consequently P_10/P_9=(769163264/683700679)^12/4>1, and exact
quantization gives T_9=T_10=1747. The original literal block 110
edge is 10939210859 to 12306612217. The evidence retains and replays
the complete inverse-root history and all intermediate parity and
halt guards; no independent endpoint is used.

The 243/128 and 2187/2048 global payment assertions remain open.
Their finite first tests pass, including 504 and 508 distinct short
roots and specified long words. The smallest nonterminal M_B/2^B
in those short fixtures is 342912 and 171057153 respectively.
These finite values do not prove HA. Since M_(B+1)<=2M_B, the
normalized amplitude M_B/2^B is nonincreasing; entry into its lower
region cannot be dismissed as an isolated spike.

Nor does h>4 alone force HA. At p,q=13,8, the actual positive
inverse-root path (3,0),(5,1),(8,0),(13,0) has A_2=1,D=11,
and M_2/2^2=11/4<4 at a nonterminal source. This is an abstract
arc control, not a native Collatz counterexample. The native ratios,
cosets and source restrictions remain essential inputs.

For GE, HA implies the signed-clock bound of L9920. The weaker
claim that T pays globally has not been shown to imply a uniform
R_* floor; it would instead provide a different natural paid block
reserve. The unconditional P floor alone proves neither assertion.


## Verification record

Author-recorded argument. The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|exact evidence]]
checks only its stated finite inputs and arithmetic reductions. No independent
review or formal verification is asserted.
