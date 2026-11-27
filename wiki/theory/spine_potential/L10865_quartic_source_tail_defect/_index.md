---
name: theory/spine_potential/L10865_quartic_source_tail_defect
desc: "The first two positive defects are paid with quartic age weights; the remaining finite original-source tail is open."
tags: []
sources: []
id: L10865
statement: |
  Use the explicitly original-labelled V_(H,g), D_(H,g), W_H and N_H
  of L10864, and set theta_g=(1+g/64)^4. There are C<infinity,
  beta<17/8 and an infinite set S of positive band indices such that
  sum_(2<=g<N_H)theta_g D_(H,g)<=C W_H2^(beta H) for every H in S.
status: open
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:43:46Z
---

# theory/spine_potential/L10865_quartic_source_tail_defect

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No uniform proof or refutation is supplied.

The displayed estimate remains open. The terms g=0,1 omitted from it
are paid without a future independence hypothesis, as follows.

Let alpha=log_2 3 and o be the first H-step odd count of z in B_H.
The exact inherited image is 3^o<=R(z)<2*3^o ([[theory/spine_potential/L10866_exact_inherited_image_transfer/_index|L10866]]). By induction,
using T(u)+1<=(3/2)(u+1), the actual j-window multiplier satisfies

```text
lambda_tau_j(z)<=2^(alpha^(j-1)-H)3^(alpha^(j-1)o).
```

In detail, x_i+1<=(2*3^o)^(alpha^(i-1)), so the next window length
is at most alpha^(i-1)log_2(2*3^o). Multiplying the subsequent
(3/2)-growth ceilings gives the displayed multiplier inequality.
The first-H parity bijection and original-weight Holder exponents
(9/8,9) now give, for each fixed j,

```text
sum_(z in B_H)w(z)lambda_tau_j(z)^(49/80)
 <=C_j W_H2^(b_j H),
b_j=[log_2((1+3^(9r alpha^(j-1)))/2)-9r]/9.
```

The valuation sum used here is sum_(B_H)w^(9/8)<=C2^(-31H/32),
as in [[theory/spine_potential/L10860_two_window_source_moment/_index|L10860]]; its strict ratio is certified by 2^63<3^40. No second
parity block is averaged. [[theory/spine_potential/L10860_two_window_source_moment/_index|L10860]] gives b_2<55/64. For j=3, the
certificates alpha<8/5 and (1+3^(-8))^16<2 give

```text
b_3 < [9r(8/5)^3+1/16-1-9r]/9
    =13441/7500<9/5<17/8.
```

Since D_g<=V_(g+2), these bounds pay g=0,1. [[theory/spine_potential/L10864_higher_degree_finite_source_consumer/_index|L10864]] then shows
that the open residual suffices for [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]. More generally, each fixed
number of initial ages can be paid by a sufficiently large fixed p;
that observation supplies no induction through N_H.

[[theory/spine_potential/L10861_finite_source_tail_defect/_index|L10861]] implies this residual: theta_g^(4,64)<=theta_g^(2,64)(1+N_H)^2,
so its exponent below 7/8 becomes one below 17/8. Strict weakening is
unknown. A window-survival estimate such as [[theory/spine_potential/L10883_sampled_survival_depth_rate/_index|L10883]] would also suffice;
it is a sufficient proposed supplier, and no reverse implication is proved.

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

Prove or refute the stated estimate while retaining its actual source labels and quantifiers.
