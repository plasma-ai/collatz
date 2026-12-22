---
name: theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/evidence
desc: |
  Check the product divided by the last mantissa
  below the second cutoff of L13889.
tags: []
sources: []
created: 2026-12-16T10:03:12Z
updated: 2026-12-16T10:03:12Z
---

# theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/evidence

[[theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/_index|..]]

[[theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/evidence/main.py --quick
~~~

Allow one minute and about 100 MB. Only Python and the repository
tools are needed. The full check uses integer arithmetic on all
8,388,607 odd starts strictly between 1 and $2^{24}$. It checks
first descent within 4096 shortcuts and the maximum rounded
numerator 4,639,348,174, first attained at 27. The recurrence
and the reduction to this finite interval are in the
[[theory/models_computation/tao_power_rate/L13912_two_leading_digit_observations/_proof|proof]].

Quick mode checks the scalar comparisons assuming that maximum.
Neither mode rechecks L13889 or the asymptotic inputs.
