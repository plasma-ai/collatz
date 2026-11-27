---
name: theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path
title: 'L1171: an unmarked quadratic path and entropy interface'
desc: A block Schur comparison charges every paired output phase; exact killing represents reached energy and gives a simultaneous low-entropy path if joint mixing fails.
tags: []
sources: []
id: L1171
statement: For n>=1 and primitive xi modulo 3^n, use the actual reached coefficients c_j(A), E_j=sum_A|c_j(A)|^2 and geometric convolution K of L1168. Put J=floor(n/2). Under independent paired increments P(b=h)=(h-1)2^(-h), let B_i=sum_(r<=i)b_r and V_i(B)=|1-e(-xi 2^(1-B)/3^(n-2i+2))|^2. Then E_n<=E product_(i=1)^J(1-V_i(B_i)/16). Moreover, kappa_i(B)=|c_(2i)(B)|^2/(K^2|c_(2i-2)|^2)(B), with value zero at zero denominator, satisfies 0<=kappa_i(B)<=1-V_i(B)/16. The corresponding killed paired-height walk, with the exact final single-letter killing when n is odd, has total surviving mass E_n. Its terminal-conditioned law Q_2 relative to the original increment law P_2 satisfies D(Q_2||P_2)+(1/16)E_(Q_2)sum_i V_i(B_i)<=log(1/E_n). A uniform exponential lower tail for sum_i V_i gives (H). If (H) fails, actual frequencies admit these path laws with both relative entropy and expected phase sum o(n).
status: proved
tier: 0
depends_on: [L1168]
created: '2026-10-24T21:00:00Z'
updated: 2026-10-24T21:09:00Z
---

# L1171: an unmarked quadratic path and entropy interface

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_proof|_proof]]: Conditional compositions give Schur bounds; exact one-step and paired killing give a common-path inverse profile for failure of joint mixing.

[[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/composition_fibers|composition_fibers]]: A bounded Bezout construction gives a polynomial unit-phase observation on typical height fibers; full averaging still admits coherent local rows.

***

## Statement

Retain one primitive frequency and the actual coefficients from c_0=delta_0.
For the original independent paired-height walk define

    J=floor(n/2),  P(b_i=h)=(h-1)2^(-h),  B_i=sum_(r<=i)b_r,
    V_i(B)=|1-e_(3^(n-2i+2))(-xi 2^(1-B))|^2.

Then

    E_n <= E product_(i=1)^J (1-V_i(B_i)/16).

Every output column is charged, without restricting to b_i=3. This is
a quadratic comparison for the complex transfer operator, not a
pathwise bound on each original character.

The exact block killing functions

    kappa_i(B)=|c_(2i)(B)|^2/(K^2|c_(2i-2)|^2)(B)

lie in [0,1-V_i(B)/16], with zero used at zero denominator. Their
surviving mass at each checkpoint is |c_(2i)|^2. Append the exact
single-letter killing if n is odd. For the resulting terminal-conditioned
path law Q_2 and original independent-increment law P_2,

    D(Q_2||P_2)+(1/16)E_(Q_2) sum_i V_i(B_i) <= log(1/E_n).

Consequently failure of (H) yields actual frequencies and one common
path measure at each frequency with sublinear relative entropy and
sublinear expected phase cost. A uniform exponential lower tail for
the unmarked phase sum would rule this out and prove (H); that input
is open.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_index|L1168 supplies the actual coefficient recursion and the equivalence between positive terminal-energy decay and joint mixing]].
The [proof](_proof.md) derives both the positive comparison and exact
killing representation. [Composition fibers](composition_fibers.md)
give a typical-height extension and an obstruction to uniform local
row contraction.

## Standing and verification

**Proved, author-recorded (tier 0).** No independent examination or Lean
proof is retained. Verification is by the displayed conditional
composition identity, two Cauchy--Schwarz inequalities, and the exact
relative entropy calculation. No numerical output is a premise.

Negating xi conjugates the characters and preserves the conclusions.
The same operator algebra holds at base five and therefore cannot alone
prove a positive rate. These are statements about finite residue laws,
not individual positive-integer orbits. The
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|conditional density theorem would consume a proved mixing rate downstream]].

## Roadmap

The identities and conditional implications have no remaining gap.
The [[research/models_computation/tao_power_rate/reached_energy|research sketch states the open common-frequency entropy and accumulated-phase bound]].
Polynomial exit pinning does not yet yield the required linear total
charge. No necessity of this particular positive supplier for (H) is claimed.
