---
name: theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/_proof
desc: "Author proof with exact hypotheses, integral comparisons, and stated limits."
tags: []
sources: []
created: 2026-10-27T00:20:00Z
updated: 2026-10-27T00:20:00Z
---

# theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/_proof

***

## Construction and proof

For t in {1,-sqrt(2)} define the complete min-plus matrix

    A_t=3+[[0,2],[2+t,t]],

where 3 is added to every entry. With row difference delta=z_1-z_0, direct
min-plus multiplication gives

    delta'=clip(delta+t,[-2,2]).

Start with alpha=(0,0). Choose t=1 when delta<=0, and t=-sqrt(2) when
delta>0. The differences remain in [-sqrt(2),1], so clipping never occurs
on this word sequence. After r positive steps and s negative steps,
delta=r-s sqrt(2). Distinct prefix lengths give distinct differences by
irrationality, so the normalized state set is infinite despite its compact
interval bound. This is a finite algebraic matrix interpretation with a
genuinely infinite projective state set; it is not a finite additive control.

All edges are at least 3-sqrt(2)>1, so with beta=(0,0) the value is uniformly
proper. But literal weakness already fails:

    W(3)=3-sqrt(2) < 7-sqrt(2)=W(5).

Thus the example disproves automatic finiteness of the normalized control
for real weights. It does not rule out every other finite representation
of the scalar value, and it supplies no global weak model.
An exact Q(sqrt(2)) calculation tests 501 distinct normalized states and the
displayed failure; the preceding argument proves infinitely many states.


The row-difference formula follows from

    delta'=min(2,delta+t)-min(0,delta+t+2).

This is exactly clip(delta+t,[-2,2]). On the chosen feedback word,
delta<=0 gives delta+1 in [1-sqrt(2),1], while delta>0 gives
delta-sqrt(2) in (-sqrt(2),1-sqrt(2)]. Thus clipping never occurs.
Equality between two prefix differences would force both counts of
the two digits to agree, by irrationality; their lengths would agree
too. This proves infinitely many normalized states, not just the
finite count in the executable evidence.
