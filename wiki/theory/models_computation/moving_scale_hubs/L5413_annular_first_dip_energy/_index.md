---
name: theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy
title: "Complete annular first-dip energy is subcritical"
desc: "Odd inverse paths in a factor-four annulus are chains; a ternary residue count bounds their complete boundary-fibre energy and isolates post-dip mergers."
id: L5413
statement: "For the shortcut Collatz map, let A>=4 be dyadic, D=A/2, H=2A, N=3A/4, k=floor(log_3 N), and sigma=log_3 2. For any set S of odd integers in [D,H), count its distinct starts by their first boundary value outside [D,H), or by their internal cycle. The sum of squared class sizes is at most 2kN+4N^(2 sigma). For the new selected starts N_A={n:A<=n<2A, n=1 mod 4, 3n<4A-1}, let w_A(b) count their first boundary values (internal cycles omitted), and let pi_A(b)=b for b>=2A and pi_A(b)=ell_(2A)(b) otherwise, where ell_(2A)(b) is the first value >=2A on the orbit of b, or a negative cycle label when that orbit never reaches 2A. Then L5412's U(A)=D_A+V_A, where D_A=sum_(b:pi_A(b)>=2A) w_A(b)^2 and V_A=sum_(b!=c, pi_A(b)=pi_A(c)>=2A) w_A(b)w_A(c). In particular D_A<=2kN+4N^(log_3 4)=o(A^(41/32)/(log A)^2)."
status: proved
tier: 0
lean: Collatz.L5413.claim
depends_on: ["L5405", "L5412"]
created: 2026-10-26T18:54:43Z
updated: 2026-11-23T20:33:20Z
---

# Complete annular first-dip energy is subcritical

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy/_proof|_proof]]: A chain decomposition, finite ternary cylinders, and exact future-label transport.

***

The first-dip graph is completed to a boundary or an internal cycle.
There is no time cutoff and no unresolved remainder inside the annulus.
The exponent \(\log_3 4\) is smaller than \(41/32\), since
\(2^{64}<3^{41}\).

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5405_primitive_return_leaf_recurrence/_index|The selected-leaf identity]]
identifies the new odd starts with the transported source.
[[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_index|The selected-leaf floor]]
supplies the whole-target consumer and its comparison exponent; it is
not needed for the annular counting bound itself.

The remaining term \(V_A\) counts ordered pairs from **different**
first boundary classes that subsequently share an upper exit. This
term includes pairs between a direct upper exit and a dipped class.
Replacing its exact future labels by a smaller-box graph is not valid.

On a fixed unbounded orbit, L5412 and the negligible diagonal imply
\(V_A+V_{2A}\ge c_b A^{41/32}/(\log A)^2\) at every sufficiently
large dyadic height, for some \(c_b>0\). Thus a cofinal adjacent-pair
upper bound of smaller order would suffice. In particular an eventual
bound \(V_A\le C A^{5/4}\) would prove boundedness. Neither estimate
is supplied here.

**Standing.** Proved by the argument in [_proof.md](_proof.md). The
declaration named in the `lean:` field, `Collatz.L5413.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its proof uses the Lean
declarations of L5405 and L5412. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0). This closes the
annular part of the first-dip partition; it does not bound the full
selected energy or prove boundedness.

## How to verify

Check the unique odd predecessor and unique boundary-chain arguments,
the residue count, and the chain-square inequality. The
[[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
reconstructs complete annular graphs, including both controls. From
the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

## Roadmap

The stated result has no remaining author-proof gap. A cofinal
adjacent-pair upper bound for \(V_A+V_{2A}\) of smaller order than
\(A^{41/32}/(\log A)^2\), with the actual post-dip selector retained,
would prove boundedness through
[[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_index|the selected-leaf floor]];
it is not proved. The
[[research/models_computation/moving_scale_hubs/_index|whole-target sketch]]
identifies the upper estimates still needed for boundedness.
