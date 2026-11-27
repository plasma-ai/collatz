---
name: theory/models_computation/relational_induction/L8274_paid_prefixed_funnel
desc: "A fixed incoming prefix pays the half-Mersenne ladder on the full r=53 family and gives a guarded asynchronous return on a wider native cylinder."
id: L8274
statement: "Let T be the shortcut 3x+1 map, V=OOOOEOOOEEE, B=EO V^5, P=OOEOOEEEOOEOEEEO and S=OOE V^53 B^7 P OOEO (OEO)^20. Suppose n is a positive multiple of 9 native on S, x=T_S(n), and 16 divides x+6. Define H=(OOE)^11 Q, where Q is the length-99 word in the proof, and C_H=558245026568800274973983582068981977260413. Then m=(2^128*(x-10)-C_H)/3^86 is an integer with 0<m<n, H is native on m and T_H(m)=(x-10)/16. Write x+6=2^e*w with e>=4 and w positive odd, and Y=3^(e-4)*w-1. The source follows EOEE O^(e-4) to 3Y+2 and m follows H O^(e-4) to Y. If Y=2 modulo 4, the paths merge after EE and EO respectively. If Y=0 modulo 4, those two paths instead follow EO and EE to (9u+2,u), u=Y/4>0. In particular every original in L8272's full r=53 exponent progression, without its binary refinement, co-orbits a positive integer smaller than itself; its displayed merger clocks are e+1067 and e+130. No universal native coverage or global decreasing trace is asserted."
status: proved
tier: 0
depends_on: [L8272]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:29:51Z
---

# theory/models_computation/relational_induction/L8274_paid_prefixed_funnel

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/_proof|_proof]]: Exact incoming-word arithmetic, an original-price inequality and two native half-ladder compositions.

[[theory/models_computation/relational_induction/L8274_paid_prefixed_funnel/evidence/_index|evidence/]]: Exact affine constants, uniform integrality and price, both native terminal guards and altered-map controls for the prefixed funnel.

***

The [proof](_proof.md) retains the fixed original n throughout. The
incoming head precedes a ladder point which itself exceeds n; payment
is proved for the incoming head, not for that intermediate point.

**Dependency role.**
[[theory/models_computation/relational_induction/L8272_paid_terminal_ladder_class/_index|L8272's full native constructor]]
supplies the exponent progression, its native source prefix and the
endpoint x=2^e-6 for the final corollary. The wider guarded return
and its price calculation are proved here directly.

The [evidence specification](evidence/_index.md) gives exact arithmetic
checks, ordinary native fixtures for both terminal guards, and controls.
This is an author-recorded proof at tier 0, with no independent review.
The [[research/models_computation/relational_induction/original_price_clauses/prefixed_funnel|incoming-prefix analysis]]
explains the surviving complementary state and the global obligation.

## Roadmap

The full r=53 terminal progression is covered. The complementary
guard still requires a rule for (9u+2,u) at the unchanged original
price. Other source histories and a global decreasing trace remain open.
