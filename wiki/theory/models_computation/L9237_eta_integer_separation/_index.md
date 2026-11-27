---
name: theory/models_computation/L9237_eta_integer_separation
title: "Eventual integer separation for the normalized cofactor center"
desc: "The required eventual height estimate for the center normalized by the exact integer recurrence remains open."
tags: []
sources: []
id: "L9237"
statement: "Let A_0=1 and A_(h+1)=A_h+2^(h+2)A_h^2, let L be the 2-adic limit, and let eta be the unique even 2-adic root of 3^(eta+3)L=-1. There exists h_0 such that v2(h-eta)<h for every positive even integer h>=h_0."
status: "open"
depends_on: ["L9233"]
created: 2026-10-28T03:46:30Z
updated: 2026-10-28T03:46:30Z
---

# Eventual integer separation for the normalized cofactor center

[[theory/models_computation/_index|..]]

***

[[theory/models_computation/L9233_exact_cofactor_centers/_index|The root and corrected cofactor identity]] give the
equivalent statement \(s(h,1)<h\) for all sufficiently large even \(h\),
including the equality case. Excluding finitely many rational candidates,
or proving irrationality, does not establish this bound.

Its strength relative to convergence is unknown. It is not claimed to be a
strictly weaker keystone. [[theory/models_computation/L9235_point_separation_capture_obstruction/_index|The generic-center countermodels]]
show that this bound alone cannot replace a theorem about the full exceptional
capture set; those countermodels do not refute this normalized statement.

**Standing.** Open. Finite reconstructions and approximation tests do not prove the eventual statement.

## How to verify

The
[[research/cofactor_approximation/evidence/_index|shared evidence page]] specifies the finite checks
and their limits. From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/evidence/main.py
```

## Roadmap

The [[research/cofactor_approximation/arithmetic|arithmetic construction tests]] isolate the missing
height bound. Even this bound would leave the
[[research/cofactor_approximation/_index|capture and original-payment obligations]] open.
