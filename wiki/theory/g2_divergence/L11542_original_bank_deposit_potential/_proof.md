---
name: theory/g2_divergence/L11542_original_bank_deposit_potential/_proof
title: Proof of the original-bank deposit criterion
desc: Original-cylinder lifts, alternating switch sums and a finite-bank monotonicity
  argument.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# Proof of the original-bank deposit criterion

***

Keep the notation and original source of L11541. The shift
$c2^{2k+3h}$ is divisible by the modulus of the whole initial source
word, whose length is $2k+3h$. Thus every positive $M_c$ has that same
word. Since $v_2(M)=2k$ and $h\geq1$, it also has depth $2k$.
For $c<0$ it is smaller than $M$ at the same depth. Hence it is still
strictly cheaper in J9 than the original input, by L4936. No endpoint
is repriced. The initial word has $2k+3h-1$ odd letters, so its shifted
endpoint changes by $c3^{2k+3h-1}$. Therefore

$$R_{c,0}=3^{h-1}(1+3^{2k+2h}c),\quad
\theta_{c,0}=1+3^{2k+2h}c.$$

The input coordinate and original slope are unchanged. L4937's run
recurrence applies to this guarded affine state as well: the altered
initial reference is an integer, and the initial word and every subsequent
literal parity guard are retained. Equivalently, the same recurrence
follows directly by composing the actual source word and moving the input
pole; no positive rational shadow is substituted for a source.
All transport assertions are conditional on the stated guarded continuation.

For each member the proof of L11541 now starts at $\theta_{c,0}$, giving

$$\theta_{c,i}=\theta_{c,0}+S_i+W_{c,i},\qquad
W_{c,i}=\sum_{j<i}H_{c,j}/\overline Q_{c,j+1}.$$

Every $W_{c,i}$ is nondecreasing, whereas $S_i$ is common to the bank
and lies in $[-8/9,0]$. At a run boundary put $s=R/3^e$.
The exact switch equation becomes

$$s'=g^r s+H/3^{e'}+\sigma,\qquad H\geq0.$$

On an I run, $s\geq8/9$ implies $s'\geq0$ on the J side.
On a J run, $s\geq0$ implies $s'\geq1$ on the I side.
Native shifted maps preserve nonnegative references inside runs.
Within at most two runs an I-side value is at least one. Repeating
L11541's alternating-sum proof from that cut gives a strictly positive
normalized floor. The original source is unchanged. Thus the asserted
union is absorbing and excludes cofinal nonpositive references after entry.

The weaker rule $R\geq0$ on the I side is false: the literal positive
paired cut $X=44,Y=219,e=2,R=3,p=-4$ has reference $B=2$.
One I block gives source word 010 and $X'=50,Y'=83,e'=1,R'=-1,p'=-6$;
indeed $83=-1+(3/2)(50+6)$. Its initial $s=1/3$ lies outside the
absorbing region. This is a state counterexample, not a claimed paid pair.

For a fixed nonempty finite available bank define

$$L_i=\min_{c\in C}(\theta_{c,i}-S_i)
=\min_{c\in C}(\theta_{c,0}+W_{c,i}).$$

It is a minimum of finitely many nondecreasing sequences, hence is
nondecreasing. If $L_i\leq K$ at arbitrarily late cuts, some fixed
member attains that bound infinitely often. Monotonicity bounds its entire
$W_c$ sequence. Conversely a bound on any one $W_c$ bounds $L$.
The completion identity from L11541 applies to each member:

$$Y_{c,i}/\overline Q_{c,i}
=\theta_{c,i}+(X_0+4-2S_i)/2.$$

This proves the equivalence with finite completion and its divergence
consequence. If $R_{c,i}\leq0$ cofinally, the left side is positive and
at most $(X_0+52/9)/2$ at those cuts; monotonicity again bounds the whole
completion. None of these criteria ensures bounded complete future depth.
A bounded potential and a depth bound on separate members or subsequences
cannot be combined without a joint-selection argument.

The finite bank and ordinary positive originals are essential: they permit
extraction of one unchanged member and the deterministic divergence
argument. Negative references are arithmetic coordinates, not negative
ordinary sources. The positivity of native shifted deposits is specific
to the plus map; the signed controls have negative deposits, while the
quinary controls fail the literal ternary identities.
