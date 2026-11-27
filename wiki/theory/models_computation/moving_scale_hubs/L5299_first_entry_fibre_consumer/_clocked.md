---
name: theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_clocked
title: "A first-crossing synchronous population consumer"
desc: "A cofinal long-clock energy upper bound implies boundedness; the upper supplier remains open."
created: 2026-10-27T20:41:45Z
updated: 2026-10-27T20:41:45Z
---

# A first-crossing synchronous population consumer

This conditional implication is author-recorded and unreviewed. The [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_clock|clocked boxed floor]] supplies theta=21/32 and the ordinary-time coefficient9/4. Write f_s(a)=#{1<=n<2A:T^s(n)=a}.

A bound at logarithmic clocks alone gives a conditional restriction on orbit speed. The following consumer instead asks for an upper estimate through the first-crossing clock, with no separate speed premise.

Let A>=2 be an integer. Define, with sources1<=n<2A,

    H(A)=A+ceil((9/4)log_2 A)+80,
    Q(A)=max_(0<=s<=H(A)) sum_(A<=a<2A) f_s(a)^2.

Then the COFINAL supplier

    Q(A)=o(A^(21/16)/(log A)^2)                       (LC)

implies boundedness. In particular, a cofinal O(A^kappa) bound for any
kappa<21/16 suffices. No independent orbit-speed premise is required.

Proof: fix a fertile b on a hypothetical unbounded orbit. Its first crossing
time tau ofA is at most A-1: all preceding vertices are distinct positive
integers belowA. Its crossing a lies in[A,2A). Apply the clocked floor withX=a. The
at least2^-47(a/b)^theta distinct predecessors reach a at clocks tau+d,
where0<=d<=(9/4)log(a/b)+77. All these clocks are at mostH(A), and the number
of possible d is O(logA). At one clock,

    f_s(a) >= c_b A^theta/logA,

with fixed positive c_b. Thus Q(A)>=c_b^2 A^(21/16)/(logA)^2 at every
sufficiently large scale, contradicting(LC). This is a pigeonhole over
arrival clocks of DISTINCT original integers; it does not add their repeated
visits. Taking a maximum over clocks avoids the factor A incurred by summing them.

The supplier(LC) itself is OPEN. The high-path integer-spacing estimate bounds g_s(a) by (s+1)(1+(2A-1)s/(3Y)). It is useful at logarithmic clocks with Y=A^(3/4); substituting s of order A loses the exponent. Neither a hub upper bound at K log A nor the short-time packet tests establish (LC). There is no proved converse or
strict-weakness classification for(LC). The upper estimate remains the missing step of this whole-target sketch.


The [[research/models_computation/moving_scale_hubs/clocked_hubs|weighted population sketch]] records the failed first-dip collapse and the remaining upper input.
