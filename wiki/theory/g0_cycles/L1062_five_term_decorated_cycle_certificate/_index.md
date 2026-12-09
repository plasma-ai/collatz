---
name: theory/g0_cycles/L1062_five_term_decorated_cycle_certificate
desc: "An explicit five-term signed residual on a two-period decoration of a cycle word, with a strict positive size bound that certifies the near-critical family."
tags: []
sources: []
id: L1062
statement: |
  Let v=(e_0,...,e_(t-1)) have positive integer letters with
  e_(t-1)>=2. Put a=sum e_i, X=2^a, Y=3^t, r=rho(v),
  rho(v)=sum_(i<t) 3^(t-1-i)*2^(sum_(j<i)e_j), and assume X>Y.
  Put u=Y/X and c=r/X. For p>=4 let q=p+1, d=2pq, and
  b_(2s)=1_(p divides s), b_(2s+1)=1_(q divides s), cyclically
  modulo d. Form w by concatenating d copies of v, changing only
  the last letter of copy j by b_(j+1)-b_j. Let x_j be the rational
  odd cycle value at the start of copy j. For 0<=i<p, 0<=h<q,
  let s(i,h) be the unique residue modulo pq congruent to i modulo p
  and h modulo q, and put z_(i,h)=x_(2s(i,h)). The five distinct
  values give R=z_(0,1)+z_(0,3)-z_(p-1,2)-z_(p-2,2)+z_(p-3,2),
  where
  R=c*u^(2p-7)*(1-u^2)*(1-u^4)/(1-u^(2p))
    +c*(1-u^2)^2/(2*(1-u^(2q))).
  In particular 0<R<(3/2)*c*(1-u^2). If (3/2)*c*(1-u^2)<=1,
  the word w does not realize an integer 3x+1 cycle. With
  Delta=2^(ad)-3^(td), Delta*R is an odd integer, so this is a
  nonzero residual below the full conductor. The size hypothesis
  holds when v_i=floor((i+1)a/t)-floor(ia/t), 3/2<a/t<2,
  and 0<a*log(2)-t*log(3)<1/t, for every p>=4.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T17:36:09Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1062_five_term_decorated_cycle_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/_proof|_proof]]: Derivation of the separated grid, the five-term cancellation, and the near-critical size estimate.

[[theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/evidence/_index|evidence/]]: Exact reconstruction of the five-term residual on decorated words, its necessary size hypothesis, and the sign and multiplier controls.

***

The [proof](_proof.md) constructs a five-term certificate using the original
cycle coordinates. It cancels the constant terms of a separated grid and
leaves two positive second differences. No reduced denominator, gcd estimate,
or residue modulo the conductor is used to choose the five indices.

The construction applies to the near-critical decoration in
[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_index|L1052,
whose rational orbit minima grow faster than their lengths and whose
conductor gcd is almost full]]. Thus those properties alone do not exclude
fixed-support signed certificates. L1052 is comparison context: the proof
here derives its formula and size bound directly from the displayed word.

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean proof is claimed. This covers the specified decorated words; it does
not supply a five-term certificate for arbitrary words or prove L526.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|signed
carry argument]] states the missing uniform coverage input.

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/evidence/main.py
```

The entry point reconstructs three words from their parameters, checks the
full-conductor identity and bounds exactly, and retains a case showing why
the size hypothesis is necessary for this particular certificate. It also
checks the sign and multiplier controls. The infinite statement rests on
the proof, not on these finite checks.

No open obligation remains in this lemma. Finding comparable cancellations
in unrestricted words remains open.

## Roadmap

The stated decorated-word certificate is closed at author standing (tier 0; no independent review or Lean formalization). Constructing comparable fixed-support signed cancellations for unrestricted words in [[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|the signed carry sketch]] remains open.
