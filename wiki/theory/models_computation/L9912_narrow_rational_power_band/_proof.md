---
name: theory/models_computation/L9912_narrow_rational_power_band/_proof
title: "Proof: A narrower rational-power band is empty"
desc: "An elementary run argument excludes the symmetric band below 1 divided by p times one plus (q/p)^2."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Proof: A narrower rational-power band is empty

***

Discard a finite prefix and let M_j be the nearest integer to
eta(p/q)^j, with error z_j=eta(p/q)^j-M_j. The errors have absolute
value <=c/p<1/p. The integers Delta_j=qM_(j+1)-pM_j=pz_j-qz_(j+1)
lie in {-1,0,1}, since c(1+a)<2. Delta=1 forces z_j>0>z_(j+1),
Delta=-1 forces the reverse, and Delta=0 preserves their sign.

No z_j is zero. If one were, the next error would have absolute value
|Delta|/q<1/p, forcing Delta=0; this continues forever. The resulting
integer geometric sequence would make q^m divide M_j for every m,
contradicting eventual positivity and eta>0. Put epsilon_j=1 when z_j<0
and zero otherwise. Then Delta_j=epsilon_(j+1)-epsilon_j.

Solving the bounded error recurrence forward yields, uniquely,

```text
phi_j=(1-a) sum_(k>=0) epsilon_(j+k) a^k,
p z_j=phi_(j+1)-epsilon_j.
```

For example, substituting the series verifies the recurrence, and the
difference of two bounded solutions would grow by p/q, so is zero.
Consider a run of L>=2 ones after a zero, and let x be phi just after
the run. At the two transitions the band condition gives

```text
1-a^L+a^L*x <= c,             x >= 1-c.
```

Hence c>=1/(1+a^L)>=1/(1+a^2), a contradiction. Complementing the
digits gives the same obstruction for a run of zeros. After the first
switch all runs therefore have length one, unless the word becomes
constant. The word is eventually constant or alternating.

For an eventually periodic Delta word of period ell, composition gives
q^ell M'=p^ell M+C with fixed integer C. Put D=p^ell-q^ell. Repeating
the period makes q^(ell N) divide D M+C for every N, since p and q
are coprime. Thus D M+C=0, and the periodic subsequence is constant.
That contradicts M_j=eta(p/q)^j+O(1), completing the proof.

For 243/128, the threshold is 59049/75433>3/4. A total symmetric
width 1.5/243 has half-width (3/4)/243 and is therefore covered.
The native word d=(9,8,8,8) fails the corresponding local band bridge:
its least source is 38288915, and every symbolic completion has
p z_0>=1-(128/243)^3=12251755/14348907>3/4. This last finite witness
is not an infinite integer orbit and does not refute a hypothetical
eventual narrowing theorem for infinite native paths.


## Verification record

Author-recorded argument with exact finite checks under the
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|shared evidence contract]]. No independent
examination, formal verification, or all-input clock floor is asserted.
