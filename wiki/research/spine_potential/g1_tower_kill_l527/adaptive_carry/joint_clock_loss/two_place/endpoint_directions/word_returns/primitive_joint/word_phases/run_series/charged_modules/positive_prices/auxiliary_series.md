---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/auxiliary_series
desc: "A Thue-Morse perturbed run series has an exact two-variable recursion; its arithmetic consumer and extension beyond that word class remain open."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-07T09:15:13Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/auxiliary_series

***

Consider the functional equation for `r_j=d+j+e_j`, with d>=4, where e_j is the parity of the binary digit sum of j. This word lies beyond ladders and two-phase increments.
All these runs tend to infinity and obey the local TO-H1 ratio bound.

Put q=2/3, Q=q^2, and define formal series

    Theta(Q,z)=sum_(n>=0) Q^(n^2) z^n,
    F(Q,z)=sum_(n>=0) e_n Q^(n^2) z^n.

Since `e_(2n)=e_n`, `e_(2n+1)=1-e_n`, their coefficients give the exact
two-variable relations

    F(Q,z)=F(Q^4,z^2)
            +Q z[Theta(Q^4,Q^4 z^2)-F(Q^4,Q^4 z^2)],
    Theta(Q,z)=Theta(Q^4,z^2)+Q z Theta(Q^4,Q^4 z^2).     (6)

The accumulated depths satisfy

    sigma_(2n-1)=2n^2+2dn,
    sigma_(2n)=2n^2+(2d+2)n+d+e_n.

Consequently the run series has the exact decomposition

    Psi = [Theta(Q,4q^(2d))-1]/2
          +q^d Theta(Q,4q^(2d+2))
          +q^d(q-1)F(Q,4q^(2d+2)).                     (7)

The coefficient proof of (6) is just the even/odd split; exact truncated
coefficient tests through degree 127 agree. Exact rational tests of (7)
use 8,16,32 run terms at d=4,8, with each split truncated at its matching
endpoint. The full identities follow from the formal derivation; at the
specified q the relevant real and binary-adic series converge.

**The first test's limit is precise.** Equation (6) is a two-variable,
two-transformation system. It is not a finite closed functional equation
over Q(z) with Q fixed: evaluating its right side changes Q to Q^4,
and successive steps visit Q^(4^h), not a finite set of parameters.
No transcendence or irrationality theorem for this system is imported
or proved. Moreover,
[[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_index|L13598 (tier 0)]]
shows that while `S(Q, z) = Theta(Q, z) - 2 F(Q, z)` decouples (6) into
`S(Q, z) = S(Q^4, z^2) - Q z S(Q^4, Q^4 z^2)` (giving
`Psi = (Theta(Q, 4 q^(2d)) - 1)/2 + ((q + 1)/2) q^d Theta(Q, 4 q^(2d+2)) - ((q - 1)/2) q^d S(Q, 4 q^(2d+2))`),
the `2^h` depth-`h` iterates under `{T_1, T_2}` are linearly
independent over `Q(Q, z)` for every `h >= 1`, so the `{T_1, T_2}`-orbits
of both `S` and `F` are infinite-dimensional over `Q(Q, z)` (no
finite-rank Mahler closure), and neither `S` nor `F` satisfies any
nontrivial linear `Q^2`-difference equation over `Q(Q, z)`. Thus it
exposes an auxiliary object beyond a fixed periodic
phase list, but does not supply the originally desired one-variable
consumer. Even a theorem for this one word class would not settle
general irregular TO words or the complete H1 domain. It is a scoped
possible input to new constructions, not a substitute win.
