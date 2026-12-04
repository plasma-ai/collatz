---
name: theory/models_computation/L9647_quantitative_native_window_depth/_proof
desc: "Exact argument, hypotheses, costs and limits."
tags: []
sources: []
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T10:43:46Z
---

# theory/models_computation/L9647_quantitative_native_window_depth/_proof

***

## Native setup and finite bad pairs

Use [[theory/models_computation/L9645_native_chart_window_saturation/_index|L9645's native charts,
integer-pair class, relative source cylinders and cyclic energy identity]].
Retain the original positive conductor D=2^A-3^K and rotations x_i=rho_i/D.
For each edge write

    c_next = ell_s c_s + beta_s,
    mu_s = ell_s h_next/h_s in (0,1),
    d_s = h_next c_next - h_s c_s,
    p_s = h_next beta_s/(1-mu_s),
    alpha_s = (1+mu_s)/(1-mu_s),
    g_s = h_s-ell_s h_next > 0.

The strict energy condition at a fixed center C is

    alpha_s d^2 - 2(p_s-C)d > 0  for nonzero admissible d.       (1)

It fails exactly on the closed interval with endpoints 0 and
2(p_s-C)/alpha_s, omitting zero. Intersect that interval with L9645's
even-pair arithmetic progression. Call the resulting finite set Bad_s(C).
If an edge has no even integer pair at all, that incompatibility already
excludes an ordinary source; the bound below addresses the remaining case.

An admissible d determines a unique even pair because

    d = h_next beta_s - g_s c_s.                               (2)

Every edge has a unit-conductor endpoint U among the two repeated-prefix
charts. Write its chart as c_U=(x_U+epsilon_U B_U)/T_U, where
T_U=2^a_U and epsilon_U is minus the sign of D_U. Inverting the candidate
pair gives the integer X=T_U c_U-epsilon_U B_U. Define

    Y = max(1, all |X| from all Bad_s(C)),
    x_* = max_i rho_i/D.

These are finite for each fixed center and fixed weights. This definition
does not bound Y uniformly as C varies.

## Exact valuation and detection depth

Let d_s^* be the actual complete-source difference. If the unit endpoint is
the start of the edge, subtract (2) at the actual pair to obtain

    d-d_s^* = -g_s (X-x_U)/T_U.

If it is the end, c_next-c_next^*=ell_s(c_s-c_s^*) introduces one
additional factor 1/ell_s. Since D is odd, in the two cases respectively,

    v_2(d-d_s^*) = kappa_s + v_2(DX-rho_U),
    kappa_s = v_2(g_s)-a_U,
    kappa_s = v_2(g_s)-a_U-v_2(ell_s).                         (3)

Nonintegrality at one rotation implies nonintegrality at every rotation:
the recurrence 2^e rho_next=3rho+D propagates divisibility by the odd D
around the cycle. Hence every integer DX-rho_U in (3) is nonzero. For any
nonzero integer n, v_2(n)<=log_2|n|. Also

    |DX-rho_U| <= D(|X|+x_U) <= D(Y+x_*) < 2^A(Y+x_*).

Consequently the integer valuation in (3) is strictly smaller than
A+log_2(Y+x_*)+kappa_s. The safe integer depth

    b_* = max(1, A+ceil(log_2(Y+x_*))+max_s kappa_s+1)          (4)

therefore makes d different from d_s^* modulo 2^b_* for every bad pair.
L9645's actual native lookahead realizes arbitrarily large relative depths.
Joining that class to the even-pair class eliminates every Bad_s(C), which
is exactly (1) on the remaining nonzero candidates. This proves the claim.

The congruence in (3) is a congruence of the actual source, not a choice of
independent residues. Formula (4) is a bound on relative dyadic depth; the
number of source arcs needed is obtained from their actual exponent sums.

## Ordinary-integral obstruction and finite calibration

If the source is ordinary, its actual even pair survives every depth. The
cyclic energy identity and the nonzero homogeneous edge force at least one
actual difference to fail (1). Its DX-rho_U is zero, so (3) has infinite
valuation there and the proof of (4) does not apply. A source-dependent
selection theorem justified before nonintegrality is known is still open.
This conditional bound does not prove such a theorem impossible.

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/_index|exact evidence]] reconstructs nine words and weights
at the centers 0, 1/3 and -17. At center zero the rotated word (2,2,1)
has bad-pair counts (0,3,2), with b_*=10; (1,1,3) has (0,0,6),
with b_*=12. The seven other retained sources have empty bad sets at that
center. These are tests of (2)--(4), not a universal certificate selector.

Native 5x+1 cycles retain their actual integer pairs and cannot be removed
by this argument. The two positive 3x-1 control cycles lack the contraction
product used in these charts. Terminal repetitions retain zero native
coordinates. The dependence on a single positive integer source enters
through the integer pairs, the original numerators, and the surviving
DX-rho_U=0 case; rational saturation alone does not exclude that case.
