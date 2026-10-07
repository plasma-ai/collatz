---
name: research/g2_divergence/c2/pin_graft_calculus_l162/doors/close_the_subfloor_band
desc: |
  Door on L162: close the band A in [1, ~894) below the corollary's
  floor (894 rests on the sharper Perron certificate in L162's proof,
  cap constant 888.03...; L89's retained vector gives about 896.4) --
  exhibit a certified-exponent R1 model with a class-1 element of size
  below the floor, or prove the pin must cost exponent there. Either
  outcome sharpens the missing-ingredient characterization. Open.
tags: []
sources: []
status: open
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T22:31:16Z
---

# research/g2_divergence/c2/pin_graft_calculus_l162/doors/close_the_subfloor_band

[[research/g2_divergence/c2/pin_graft_calculus_l162/doors/_index|..]]

***

**Target.** A witness model of (i)-(vii) + (vii''_{2,A}) with counting
exponent < 1 for some A in [1, ~894) -- below the cap constant K of the
certified sigma*-unfolding family -- or a proof that none exists.

**Why the band is exactly this.** At eps = -1 the pin is satisfiable
in-class all the way down to A = 1: the true data of tree_{-1}(1)
realizes it, its element 1 lying in class 1, but true backward trees
have unknown counting exponent, so they certify no exponent.
([[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]]'s
union-of-true-trees floor A = 3^2 - 1 = 8 is a +1 statement, its
witnesses being negation pullbacks.) From the other side,
certified-exponent coverage stops at the cap constant K of the
certified witness's vector: by root-size uniformity of the cap form
the corollary covers every A >= K, and nothing below. L89's committed
vector gives K about 896.4, so the dependency grade supports every
A >= ~896.4; L162's floor 894 rests on a sharper certificate of the
same Perron bound, displayed in its _proof.md section 5 with cap
constant K' = 3091250/3481 = 888.03..., which no retained machine
evidence checks.

**The two ways through.**

- **Close it:** graft a SMALL pinned component onto a certified
  witness under the cap-composition law K1/c1 + K2/c2 <= 1 -- the
  exact shape the pin-graft theorem prepares. The obstruction is
  supply: a certified-cap component whose root (or any class-1
  element) sits below K. Sharper Perron vectors shrink K, so one
  route is to machine-check the sharper vector of L162's _proof.md
  section 5, oriented as L89's T (the machine evidence's fresh vector
  certifies the transposed matrix and so gives no cap constant for
  M*).
- **Wall it:** prove that every R1 model of (i)-(vii) with a class-1
  element of size < K_0 (some absolute constant) has counting
  exponent 1. That would be a genuine mixed-axiom obstruction -- the
  pin costing exponent below the cap constant -- and would be
  missing-ingredient territory: it would show sub-floor value-pins
  carry real arithmetic content that level data cannot absorb.

**Status.** Open: no certified-exponent pinned model with a class-1
element below K is exhibited, and no walling theorem is known. Either
outcome sharpens the missing-ingredient characterization (L151, this
theme).
