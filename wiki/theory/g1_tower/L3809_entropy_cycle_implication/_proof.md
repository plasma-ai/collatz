---
name: theory/g1_tower/L3809_entropy_cycle_implication/_proof
desc: A uniform entropy staircase estimate would imply uniform separated cycle loss, so it does not bypass that open arithmetic supplier.
tags: []
sources: []
created: 2026-10-28T15:10:00Z
updated: 2026-10-28T15:10:00Z
---

# theory/g1_tower/L3809_entropy_cycle_implication/_proof

***

Assume the entropy staircase inequality in the statement. Fix ANY positive generalized cycle with
r edges, bank b, totals N,S and T=sum log C_i. Positivity of the eliminated
identity gives S<N/a. Repeat the same cycle q times. ESI says

```text
q N <= (1+eps)(log b+q T)+eps log b
       +A_eps q r log_2(e(N+S)/r)+B_eps.
```

Divide by q and let q tend to infinity. Every bank and B charge disappears:

```text
N <= (1+eps)T+A_eps r log_2(e(N+S)/r).                 (1)
```

Choose 0<eps<1/99 and enlarge A_eps to a positive number if needed.
Set c_0=e(1+1/a), A'=A_eps/(1+eps), lambda=1/(1+eps)-.99>0 and x=N/r.
Then

```text
(.99N-T)/r <= -lambda x+A' log_2(c_0 x).              (2)
```

The right side has a finite supremum on x>0, attained at
x=A'/(lambda ln 2). Its nonnegative part is uniform over the period, bank,
exponents and tolls. This proves ESI -> L3789 with h=1. On floor cycles,
(1) even bounds the average clock uniformly over all banks:

```text
(rho-eps phi)N <= A_eps r log_2(c_0 N/r)
```

when eps<rho/phi. This extra cycle theorem is unproved. It is not supplied
by the strict staircase restriction. The repetition audit is an implication,
not a counterexample to ESI, and it gives no strict-strength classification
against L527.

## Conditional tending-clock consumer

The assumed estimate would also exclude the L3797 path. Write
rho=.049, phi=.951 and a=log2(3). The floor, fixed-source envelope and
S_j<=N_j+c/a give

```text
[rho-eps(phi+a-1)]N_j
 <= (1+2eps)log2 M+eps c+B_eps
      +A_eps j log2(e(N_j+S_j)/j).
```

Choose eps=rho/[2(phi+a-1)] and divide by N_j. Since N_j/j tends to
infinity and S_j<=N_j+O(1), the right side tends to zero while the left
coefficient is rho/2. This conditional contradiction does not provide the
assumed estimate. The uniform cycle implication must still be faced.

**Verification scope.** Author-recorded argument, with finite controls only; no independent tier is inferred.
