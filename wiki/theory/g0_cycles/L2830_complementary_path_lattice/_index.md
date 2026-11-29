---
name: theory/g0_cycles/L2830_complementary_path_lattice
desc: "Exact integer parametrization and reversal count for two ordinary half paths with a periodic normalized sum."
tags: []
sources: []
id: L2830
statement: |
  Let t,a be positive integers, h a nonnegative integer, and e,f
  positive integer words of length t with sums a+h,a-h.
  Suppose D=2^a-3^t>0 and d is positive odd. Put A=3^t,
  B=rho(e), C=2^h rho(f), F=B+C, G=B-C, and suppose D divides dF.
  Write S=dF/D, L=2^(a+h+1), and let r be the least positive residue
  of A^(-1)(2^(a+h)-dB) modulo L. All pairs of positive ordinary
  3x+d paths x->X and y->Y having exact words e,f and satisfying
  x+2^h y=2^h X+Y=S are precisely x=r+Lk,
  y=(S-r)/2^h-2^(a+1)k, with integer
  0<=k<=floor((S-1-r)/L). Define b0=S/2,
  b1=(AS-dG)/(2A), lo=max(0,min(b0,b1)), hi=min(S,max(b0,b1)).
  The number with (x-2^h y)(2^h X-Y)<0 is zero if lo>=hi,
  and otherwise max(0,ceil((hi-r)/L)-floor((lo-r)/L)-1).
  The least residues also have the recursive construction given in
  the conventions; at d=1 every unreduced prefix residue lies
  strictly between zero and its modulus.
status: proved
tier: 0
lean: Collatz.L2830.claim
depends_on: []
created: 2026-10-27T10:00:13Z
updated: 2026-11-25T01:24:40Z
---

# theory/g0_cycles/L2830_complementary_path_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2830_complementary_path_lattice/_proof|_proof]]: Exact itinerary residues, complementary endpoint sums, an interval count and the unit prefix bound.

***

For a positive word $v=(v_0,\ldots,v_{n-1})$, set

$$
\rho(v)=\sum_{j=0}^{n-1}3^{n-1-j}2^{v_0+\cdots+v_{j-1}}.
$$

An ordinary path consists of positive odd integers and uses the exact
valuation at every step: $2^{v_i}x_{i+1}=3x_i+d$ with
$v_i=\nu_2(3x_i+d)$. In particular its endpoint is odd. The count concerns
finite pairs of paths; exchanging their endpoints is an additional condition.

**Recursive convention.** The empty tail has residue $r_v=1$ modulo
$L_v=2$. For a prefix $bv$, choose the unique $j\in\{0,1,2\}$ with
$2^b(r_v+L_vj)\equiv d\pmod3$. Reduce
$(2^b(r_v+L_vj)-d)/3$ modulo $2^bL_v$ to obtain the next least positive
residue. The unit clause says this reduction never needs to add a modulus.

The [proof](_proof.md) also gives the integer endpoint-defect form of the
same lattice. This formula enables the
[[theory/g0_cycles/L2831_unit_complementary_reversal_exclusion/_index|open unit reversal exclusion]];
it does not prove its vanishing conclusion.

**Relation to the existing window.** At $d=1$, the substitution
$n=2x-S$ identifies this lattice with
[[theory/g0_cycles/L2127_boundary_residue_window/_index|L2127's ordinary residue window]].
The present self-contained formulation extends the forcing, makes
the interval count and least-residue parameter explicit, and gives
the prefix recursion. The unit parametrization itself is already
held in L2127; it supplies no new orientation exclusion.

**Standing.** Complete author-recorded arithmetic proof, tier 0. The
declaration named in the `lean:` field, `Collatz.L2830.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/_index|finite evidence]]
checks the formulas against direct ordinary trajectories, including
inhabited unit pairs and a changed-forcing reversal that is not a cycle.
From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/main.py
```

## Roadmap

The parametrization is complete. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|weighted-count sketch]]
identifies the missing arithmetic evaluation of the unit reversal count.
