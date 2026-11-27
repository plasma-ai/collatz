---
name: theory/g2_divergence/L4698_guarded_reset_original_height
title: Primitive original height and cost of a guarded reset
desc: The exact original contact quotient of a guarded reset is at least eleven, while its actual deposit admits a size budget and a negative-power relative bound.
tags: []
sources: []
id: L4698
statement: |
  Use the positive shortcut map T, d(x)=v2(x+1), I=110, W_r=I^r0, P=11110110111011011110 and HEAD=P W8 W8 W16 W32. Let one positive original n have actual word HEAD W_r W_s I^6, where r=6+256k, k>=0 and s>=6, and retain its positive J9-cheaper source m=(129n-239)/256. At the end of HEAD write the pair as x_F,y_F, put X=x_F+5=2^(3r)H, e=r/2+4 and B=(3r-8)/2. At the end of W_r the actual pair is x=(3^(2r)H-5)/2, y=(101+43*3^B H)/512. Suppose L=d(y) and 3s>=L+9. For the input center -u/v corresponding to y=-1, v=43 and u=(613*3^e+215)/2. Its exact contact is K=L+8 and its primitive ternary cancellation is c=e. With t=217+3r, o=143+2r and x=(3^o n+A_t)/2^t, put U=(2^t u+43A_t)/3^e and V=43*3^(o-e). Then U,V are primitive, the entire matched input word stays negative, nV+U=2^(t+K)h, and h=oddpart(y+1) satisfies 2^(L+9)h=613+43*3^B H, h/H>(43/613)*3^(r-8) and h>=11. Consequently the strict height-one budget of L4680 cannot hold at this center. The whole reset source gain is G=3^((3r-2)/2)/2^(3r+1) and its deposit A=(y+1)/G-(y_F+1)=613/(512G)-26/27. With a_F=43/6912 and a=43/(256*3^e), one has A/(a_F^2 X)<156928/16641<10, A+20a^2(x+5)/G<=20a_F^2 X, and A/(y_F+1)<(49653/43)*X^(-3/4). These statements concern the specified first guarded reset, not every later state, every center, an infinite positive realization, a source completion bound or cofinal output H2.
status: proved
tier: 0
depends_on: [L4680, L4697]
created: 2026-10-28T10:24:00Z
updated: 2026-10-28T10:32:35Z
---

# Primitive original height and cost of a guarded reset

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4698_guarded_reset_original_height/_proof|_proof]]: Retain the ordinary positive conductor, full ternary cancellation and negative word to separate contact height from the actual source charge.

***

The [proof](_proof.md) is author-recorded, tier 0. The integral contact
quotient h and the ternary exponent e are distinct. A large h obstructs
the specified height-one return, but does not prevent paying this reset's
actual completed deposit.

**Dependency roles.** [[theory/g2_divergence/L4697_guarded_reset_word_programming/_index|L4697 supplies the complete guarded reset and its originally paid source]].
[[theory/g2_divergence/L4680_original_center_transport/_index|L4680 supplies the primitive original pullback and whole-word height identity]].

## How to verify

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/adaptive_original_charge/evidence/main.py
```

The `reset_precision` helper reconstructs the full positive originals for
L=1,2,4,6, computes the cancellation and both primitive coordinates,
checks the complete negative word, and checks the deposit inequalities
in exact arithmetic. The proof, rather than this finite sample, gives
the all-parameter result.

## Roadmap

[[theory/g2_divergence/L4699_relative_source_deposit_budget/_index|A relative-cost product budget can accumulate summable costs without forbidding rising slopes]].
[[research/g2_original_source_carry/adaptive_original_charge/relative_costs|The missing input is a bound along one unchanged original future, together with cofinal full-depth coverage]].
