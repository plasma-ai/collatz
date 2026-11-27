---
name: theory/g0_cycles/L2880_fixed_block_cut_compression
desc: |
  Fixed-block reciprocity compresses segment-numerator cut symbols and
  both gcds to fixed moduli, giving exact contradictory cuts on two
  unbounded one-defect families already inside L717's stated exclusion.
tags: []
sources: []
id: L2880
statement: |
  For a nonempty positive integer exponent word w, put K(w)=|w|,
  A(w)=sum(w), E_i=sum_{j<i} w_j,
  rho(w)=sum_{i<K(w)} 3^{K(w)-1-i} 2^{E_i}, and
  Delta(w)=2^{A(w)}-3^{K(w)}. Fix nonempty such words B,C with
  A(B),A(C)>=2. Write U=2^{A(C)}, V=3^{K(C)}, r=rho(C),
  U0=2^{A(B)}, V0=3^{K(B)}, s=rho(B), d0=U0-V0,
  T_n=(U^n-V^n)/(U-V), and Delta_n=U0*U^n-V0*V^n.
  For every n>=1 with Delta_n>0, rho(C^n)=r*T_n,
  gcd(T_n,Delta_n)=gcd(T_n,d0), and the Jacobi symbols satisfy
  (T_n|Delta_n)=(T_n||d0|), including zero-symbol cases and with
  Jacobi symbol 1 at denominator 1. Both segment gcds and the symbol
  comparison at B|C^n are evaluable in O(log n) modular steps at
  moduli depending only on B,C, without assuming closure. The cut
  rejects when the segment gcds with Delta_n differ, or when both
  are 1 and (rho(B)*rho(C^n)|Delta_n) differs from
  (-3^{n*K(C)}*2^{A(B)}|Delta_n); rejection implies
  Delta_n does not divide rho(BC^n). For B=(1,1,1,2), n>=2,
  Delta_n is positive in each of the following families: C=(1,3),
  where this cut rejects exactly for n=0 or 1 modulo 3 or 7|n;
  and C=(1,1,4), where it rejects exactly for n!=5 modulo 12.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:08:20Z
updated: 2026-10-27T15:08:20Z
---

# theory/g0_cycles/L2880_fixed_block_cut_compression

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2880_fixed_block_cut_compression/_proof|_proof]]: Elementary derivation of the cut congruence, fixed-block reciprocity,
compressed gcd evaluation, and two exact residue-family classifications.

[[theory/g0_cycles/L2880_fixed_block_cut_compression/comparisons|comparisons]]: Adjacent mod-eight reciprocity and exact finite L576/L717 cut searches,
with their bounded domains and the remaining uniform-level gap.

[[theory/g0_cycles/L2880_fixed_block_cut_compression/evidence/_index|evidence/]]: Exact native controls, adjacent reciprocity, bounded defect searches,
fixed-block formula checks, and common-gcd repair witnesses.

***

**Statement.** The statement above gives a factorization-free evaluation
of the cut after a fixed block B in BC^n. Its moduli are independent of
the unbounded repetition count n. The [proof](_proof.md) derives the
congruence, the reciprocity identity including zero symbols, the gcd
compression, and both residue-family classifications.

**Conventions.** Powers of words mean concatenation; all letters are
positive integers. Jacobi denominators are positive odd integers, and
the symbol at denominator 1 is 1. A nonunit cut passes the original test
exactly when its two gcds agree; a unit cut passes exactly when its two
symbols agree. Passing is necessary for closure and is not sufficient.
The complexity counts modular steps for fixed B,C, not bit operations
uniform in the block sizes.

For B=(1,1,1,2), the two families have respectively

    K=2n+4, A=4n+5=2K-3, C=(1,3),
    K=3n+4, A=6n+5=2K-3, C=(1,1,4).

The first has even K and odd A at every n. Its unit-symbol contradictions
occur for n=0 or 1 modulo 3 with 7 not dividing n. The second has
unit-symbol contradictions for n=1 or 9 modulo 12, n>=2. Its n=1
negative-cell member is the actual native 3x-1 cycle through 17 and
passes the correct sign law.

**Standing.** Proved, tier 0: author-recorded elementary argument and
re-runnable exact checks. There is no independent verification or Lean
warrant. The proof assumes no unrefereed source theorem. The finite
checks supplement the proof; they do not establish its infinite domains.

**Integrality and scope.** An ordinary positive 3x+1 cycle forces
Delta(w)>0 and full Delta(w)-divisibility of rho(w) for one positive
integer source. The character test only rules out that divisibility on
the stated subfamilies. These words are already covered by the statement
of [[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717's
one-defect exclusion]], which is comparison context, not a premise here.
In its parameters B has k'=4,h'=1; C has k=2,h=2 or k=3,h=3,
and m=n+1. There is no new ordinary-source coverage of L526.
The even-K/odd-A assertion concerns a parity class, not the particular
near-critical cell of L619.

The [supporting calculations](comparisons.md) retain the adjacent
mod-eight recursion through j=43, direct checks through j=14, and
bounded L576/L717 searches. They expose the remaining gap when the
blocks grow with the standard-word level. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/opposite_symbol_reciprocity_ladder/_index|opposite-symbol
route poses the broader compression problem]]; this result supplies a
fixed-block special case, not its general bridge. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/minus_two_ledger_port/_index|minus-two
route records the sign character and the unresolved producer requirement]].
Both links are contextual; their open bridges are not premises.

[[theory/g0_cycles/L2881_cancelled_cut_nonclosure_witnesses/_index|L2881
records a sound common-gcd repair and exact prime-conductor survivors]],
so neither the original test nor that repair characterizes closure.

**How to verify.** Read the proof, then run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2880_fixed_block_cut_compression/evidence/main.py
```

The [evidence index](evidence/_index.md) states every finite domain and
the runtime. The checker remains active under `python -O`.

## Roadmap

The fixed-block theorem and its two corollaries have no remaining
mathematical gap in the author-recorded argument. Uniform cut selection
for growing L576 levels and full ordinary-cycle coverage remain outside
the theorem; the supporting calculations state those open links.
