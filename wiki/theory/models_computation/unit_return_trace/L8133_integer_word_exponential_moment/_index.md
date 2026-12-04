---
name: theory/models_computation/unit_return_trace/L8133_integer_word_exponential_moment
title: "Integer inverse-word exponential moment"
desc: "For every positive odd integer y>=1025, the critical inverse-word length distribution pi_y(k)=lambda^k h_k(y)/G_c(y) has finite exponential moment at 1/((21/20)lambda), where h_k is the plus-three arithmetic density and lambda=3^(log_2(3))/6."
id: "L8133"
statement: "For every positive odd integer y>=1025, the critical inverse-word length distribution pi_y(k)=lambda^k h_k(y)/G_c(y) has finite exponential moment at 1/((21/20)lambda), where h_k is the plus-three arithmetic density and lambda=3^(log_2(3))/6."
status: "open"
depends_on: ["L8129", "L8131"]
created: "2026-10-27T21:42:00Z"
updated: 2026-10-28T00:12:00Z
---

# Integer inverse-word exponential moment

[[theory/models_computation/unit_return_trace/_index|..]]

***

For every positive odd integer y>=1025, the critical inverse-word length distribution pi_y(k)=lambda^k h_k(y)/G_c(y) has finite exponential moment at 1/((21/20)lambda), where h_k is the plus-three arithmetic density and lambda=3^(log_2(3))/6.

Set s=log_2(3), lambda=3^s/6 and beta=21/20. The arithmetic construction defines h_k at every positive odd integer. Critical convergence gives

    G_c(y)=sum_{k>=0}lambda^k h_k(y),
    pi_y(k)=lambda^k h_k(y)/G_c(y).

Thus pi_y is an unconditionally defined probability distribution on word lengths. The open assertion is

    sum_{k>=0}(1/(beta*lambda))^k pi_y(k)<infinity

for every positive odd integer y>=1025. This is exactly G_beta(y)<infinity, since G_c(y) is finite and positive. Its required exponential parameter exceeds one. A finite first moment or convergence of the undiscounted probability sum does not imply it.

The elementary integer packing bound h_k(y)<=3y^s lambda^(-k) is precisely critical and supplies no exponential improvement. The positive rational 306-phase profile, with exponents floor((j+1)485/306)-floor(j*485/306), has all coordinates between 72058 and 143791, all nonintegral, and weight 6^306/3^485>(21/20)^306. Therefore the assertion is false if the integer inputs are replaced by all positive rationals in the same height range. Its denominators are prime to six; simply clearing them changes the original unit input.

The next mathematical input must control the long inverse-word tail at each fixed positive integer. It must use the word congruences together with literal integer height strongly enough to improve the exponential rate. Repeating finite density tables, the critical convergence proof, or a finite negative-pole correction supplies no such estimate. No claim of a strictly weaker keystone is made.


**Dependency roles.** [[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_index|L8129 defines h_k]]; [[theory/models_computation/unit_return_trace/L8131_critical_green_convergence/_index|L8131 proves the normalizing sum finite]]. [[theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_index|L8130 gives the conditional cycle-exclusion consequence]].

**Standing.** Open; neither convergence nor cycle exclusion is established.

## How to verify

Read the definition and conditional consumer below; [[research/models_computation/unit_return_trace/arithmetic_boundary/evidence/_index|Shared evidence gives the exact finite scope and replay command]].

[[theory/models_computation/unit_return_trace/L8139_green_first_hit_bound/_index|Finiteness also forces a uniform logarithmic first-hit bound]]. [[theory/models_computation/unit_return_trace/L8138_integer_light_subsequence/_index|The weaker sufficient light-subsequence assertion avoids assuming this full Green moment]]. The first-hit argument alone does not prove logical independence between that liminf assertion and stopping-time bounds.

## Roadmap

The stated proposition is open. [[theory/models_computation/unit_return_trace/L8130_subcritical_green_criterion/_index|The conditional criterion explains its consequence]].
