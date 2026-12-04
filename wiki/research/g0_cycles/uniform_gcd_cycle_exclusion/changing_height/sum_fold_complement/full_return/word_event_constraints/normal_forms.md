---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/normal_forms
desc: "Qualified reflection, band and high-letter clock comparisons for actual ordinary rows."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:35:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/word_event_constraints/normal_forms

***

Put B=2^H,C=B+1,c=B-1. For one complete positive source of forcing f,

    S=l+B*sigma, W=l-B*sigma,
    2^alpha S'=3S+fC, 2^alpha W'=eps(3W-fc).

For F_alpha(x)=(3x+f)/2^alpha, a normal row has sigma'=F_alpha(sigma),
while a flagged row has l'=B*F_alpha(sigma) and
sigma'=S'/B-F_alpha(sigma). A physical flag requires alpha>H and
v2(3sigma+f)=alpha-H; bare integrality is not equivalent to alpha>H.
For two actual repeated rows, both flags reverse their order, neither
preserves it, and a differing flag reverses order exactly when the upper
row flips with negative provisional W-mean, or the lower row flips with
positive provisional W-mean. These statements follow by subtraction.

For the full rotated unsigned and signed numerators, |K_i|<=P_i, hence

    |W_i| <= theta*S_i, theta=(c/C)*(D/M).

With at least three reversals the signed coefficient list has both signs
at every rotation, so the inequality is strict. A universal strict band
is false: H3, alpha=(1,4), final reversal only gives
S0=45/23,W0=35/41,theta=161/369 and W0=theta*S0.

Put x=-W/(2S), e=c/(2C), beta=theta/2 and
kappa_i=3S_i/(3S_i+fC). Then

    x'=eps*(kappa_i*x+(1-kappa_i)*e).

For q_i=1-kappa_i, qmax=max q_i and lambda=log(2^a/3^t), elementary
logarithm inequalities give

    (1-qmax)*lambda <= sum q_i <= lambda.

If u=D/3^t, the drift in band widths lies between
(1-qmax)F(u) and F(u), where F(u)=(u+2)log(1+u)/(2u).
For0<u<=1 the latter is between1 and about1.039721. The actual drift
need not be at least one band width, and u<=1 is not an unconditional
consequence of an unbounded primitive source. This calculation does not
exclude every residue-dependent or source-dependent potential.

## The full-source high-letter comparison

Take distinct actual repeated rows at the same sum phase. Between one
high letter and the next, include the final high letter, with total A.
There are no interior flags. The two provisional outputs before the final
possible reflections are odd integers. Their difference therefore gives

    2^(A+1) | W0-W1.

Writing delta=(W0-W1)/2, original primitivity makes delta nonzero. In the
strict-band domain,

    2^A <= |delta| < theta*S_i.

Thus a spacing supplier asserting A>=log2(theta*S_i) at even one such
block would contradict the complete source. At forcing one this is the
exact missing comparison M*2^A>=c*P_i. P_i must be the full rotated
numerator of that same ordinary source. A finite grid, seed orbit alone,
or loop fixed point does not provide it. L2349's stronger repeated-row
packing bound remains available; it supplies no upper row count and no
second actual row for primitive-sum Gap A.

For odd multiplier p the same composition formulas replace3 by p and
the band uses(2^a-p^t)/(2^a+p^t) when the positive denominator exists.
The actual native controls retain their distinct signs, forcings and
source domains. None of these identities alone separates the target.
