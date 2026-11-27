---
name: theory/g1_tower/L3613_late_phase_inventory/_proof
desc: The half-price source estimate excludes high endpoints, and fixed low-phase birth collections then give exact stabilization.
tags: []
sources: []
created: 2026-10-27T03:47:12Z
updated: 2026-10-27T03:47:12Z
---

# theory/g1_tower/L3613_late_phase_inventory/_proof

***

Write V(Q) for the unpriced ranked reward of a packing Q with declared
endpoint A. The source estimate in
[[theory/g1_tower/L3606_ranked_spatial_packing/_proof|L3606, Finiteness
with one endpoint price]] says that for every eta>0 there are finite
constants C_eta,D_eta such that

```text
V(Q) <= eta*A+C_eta*log2 M+D_eta.
```

Take eta=p/2 and enlarge the constant
C=C_(p/2)*log2 M+D_(p/2) to be nonnegative. Then

```text
V(Q)-p*A <= C-(p/2)*A.
```

Choose an integer H>2C/p. Every endpoint A>=H has negative score.
The inequality includes every compatible interval in Q; adding early
source intervals cannot subsidize a high endpoint past this bound.

If a terminal piece has phase at least O_j>=H, every packing containing
it has endpoint at least H and is negative. The empty packing has value
zero. Therefore no nonnegative packing, and in particular no maximizing
packing over a class containing the empty packing, includes that piece.
This conclusion is uniform over the terminal endpoint and the number,
lengths, ranks and selection rule of its intervals.

For the stabilization statement, write C_i for the fixed finite birth
collections and let u_i be a lower bound on every phase in C_i, with
u_i tending to infinity. Only finitely many C_i can contain a phase
below H. After all these collections have appeared and O_j>=H,
every nonnegative allowed packing consists only of pieces from this
fixed finite union. Earlier collections do not change by hypothesis,
so the same finite optimum is available at every later horizon. Allowing
all binary subintervals of a fixed interval still gives a finite set.
Fixed maximal completion at the same original phase also gives a
finite set and does not change the conclusion.

For actual complete exit stretches let N_i=e_i-e_0 and let O_i count
all odd letters between e_0 and e_i. A birth from the stretch starting
at e_i has original phase O_i+o_i, while an interval at terminal phase
a has original phase O_j+a. Along a hypothetical H1 chain both relevant
lower phase bounds tend to infinity, since the selected odd depths do.
The direct source bits in a birth support
[N_i+v_i,N_(i+1)), with v_i=bit_length(A_i), depend only on that
fixed prefix. The same is true of the enlarged support
[N_i+1,N_(i+1)). Thus the direct fixed-support constructions satisfy
the stabilization hypotheses. Recursive deletion has a different
definition; the general exclusion of every late terminal piece still
applies whenever its final pieces form a source packing with the
stated original phases.

The argument fixes one ordinary positive integer M in the source
estimate. A varying family of finite integer realizers may have varying
H; no uniform cutoff over those seeds follows. There is no finite
binary source for an arbitrary 2-adic limit. This coercivity argument
does not use a positive Collatz reset and gives no orbit exclusion by
itself, so it cannot distinguish the multiplier or toll controls. The
positive-toll and multiplier-three distinctions remain in the separate
paid reset and closing coefficient. Seed seven is unaffected.
