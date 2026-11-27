---
name: theory/models_computation/recursive_capture/L5867_guarded_shadow_capture
desc: "Guarded shadow transport and unbounded packet captures with literal smaller owners."
tags: []
sources: []
id: L5867
statement: |
  For a positive integer n=q*8^t-3 with q,t>=1, let X=q*9^t-3 and let w be an actual S-word at X, with counts a=#o+#u, b=#o+2#u+2#p, slope sigma=3^a/2^b, and gamma=w(-3). Every inverse word W consuming f<=2t+a divisions by 3 is guard-valid at w(X) if and only if it is guard-valid at gamma in Z[1/2], and W(w(X))=W(gamma)+sigma_W*sigma*q*9^t. If W(gamma)=-1, a V tail gives a literal smaller owner for every sufficiently large t realizing w. If W(gamma)=-3, the maximal tail (UV)^floor((2t+a-f)/2) pays exactly when rho*(9/8)^ceil((f-a)/2)<1, where rho=sigma_W*sigma and the tail budget is nonnegative. These tests use the stated budget and are not necessary for unrestricted capture. In particular an actual exit p o^H p, H>=1, gives m=(n-3)/2; an actual exit p o^H uoppoopuooop, H>=2, gives m=(3n-15)/8. Both are valid for every t>=1 and pay below an earlier positive original N=(64n-45)/81 whenever N has literal oouu stem to n. The analogous guard transport for n=q*2^t-1 has budget t+a, and its maximal V-tail return to -1 pays exactly when rho*(3/2)^(f-a)<1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:20:10Z
updated: 2026-10-28T11:21:25Z
---

# theory/models_computation/recursive_capture/L5867_guarded_shadow_capture

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5867_guarded_shadow_capture/_proof|_proof]]: Complete author argument for L5867 at its stated scope.

[[theory/models_computation/recursive_capture/L5867_guarded_shadow_capture/evidence/_index|evidence/]]: Executable author replays for L5867, with explicit finite domains.

***

The [author proof](_proof.md) establishes the stated scope. No independent
verification or formal proof is claimed.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/_index|shadow capture construction]] explains the
conditional productions, rejected finite cover and remaining original-preserving
outer rank. The [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/evidence/_index|shared executable evidence]]
replays the stated finite domains; it does not replace the infinite argument.

## Roadmap

The stated author argument is complete. Universal capture and termination
across actual exits remain open.
