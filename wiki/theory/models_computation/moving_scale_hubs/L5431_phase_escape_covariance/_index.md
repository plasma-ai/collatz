---
name: theory/models_computation/moving_scale_hubs/L5431_phase_escape_covariance
title: "Finite residue cells need not have negative exit covariance"
desc: "Exact supported fork masses correlate positively with complete upper exits in small dyadic residue cells."
id: "L5431"
statement: "For every dyadic A>=4 and d>=0, partition odd v<2A into cells by their dyadic band and residue modulo 3^d. With f=f_(2A) and B=B_(32 log_2 A+7) from L5429, every cell C satisfies |C| sum_C f(v)B(v) <= (sum_C f(v))(sum_C B(v))."
status: "refuted"
tier: 0
depends_on: ["L5429"]
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# Finite residue cells need not have negative exit covariance

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5431_phase_escape_covariance/_refutation|_refutation]]: Exact supported fork masses correlate positively with complete upper exits in small dyadic residue cells.

***

The [[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|actual finite-arm polynomial and complete exit mask]]
are used without independence assumptions. Write
\(n=|C|\), \(m=\sum_C f\), \(b=\sum_C B\), and \(z=\sum_C fB\).
The exact counterexamples are:

| \(A\) | Shell | Modulus | Residue | \((n,m,b,z)\) |
|---:|---|---:|---:|---|
| 128 | \([32,64)\) | 1 | 0 | \((16,4,4,4)\) |
| 128 | \([32,64)\) | 3 | 2 | \((5,2,4,4)\) |
| 1024 | \([32,64)\) | 9 | 1 | \((2,1,2,2)\) |
| 1024 | \([128,256)\) | 27 | 2 | \((3,2,32,32)\) |

Each row has \(nz>mb\). These refute the universally quantified constant-one
inequality at the displayed resolutions. They do not refute an eventual
estimate with an additive error, a growing resolution, or another partition.

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared executable evidence]]
reconstructs the finite integer witnesses and identities. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite tests do not prove an eventual upper estimate or award an independent tier.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5431_phase_escape_covariance/_refutation|_refutation.md]].

## Roadmap

The stated assertion is refuted at author-recorded tier 0. The refutation does not settle the boundedness target or stronger repairs outside its quantifiers.
