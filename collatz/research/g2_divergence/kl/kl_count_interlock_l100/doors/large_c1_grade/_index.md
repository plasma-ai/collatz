---
name: research/g2_divergence/kl/kl_count_interlock_l100/doors/large_c1_grade
desc: |
  Open door: is the L40-grade counting floor jointly satisfiable
  with bad-set density arbitrarily close to 1? The (1/4, 1/4) proof
  needs C1 <= 7 (self-witness) and small witness ratios; S_W(m) has
  C1 = 11m, so the m-variants are BX-compliant but not claimed to
  carry the uniform grade. Routes: a large-C1 grade transfer or a
  different witness family.
tags: []
sources: []
status: open
created: 2026-07-23T21:00:59Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/kl/kl_count_interlock_l100/doors/large_c1_grade

[[research/g2_divergence/kl/kl_count_interlock_l100/doors/_index|..]]

***

**Status: open.**

**The question.** L100 proves the L40-grade floor jointly satisfiable with
bad-set lower density >= 1/5 (witness S_W). The density-amplified variants
S_W(m) of L49 push the bad-set density to 1 - 1/m and remain fully
BX-compliant ([[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]] (iii)),
but the grade proof does NOT extend to them: is "L40-grade counting +
bad-set density arbitrarily close to 1" jointly satisfiable?

**Why the proof breaks at large C1.** Two of its inputs degrade with the
Ax2 constant. The self-witness case of Lemma GT needs 2 C1 <= 15 s(u) --
at C1 = 11m this fails for every root with s(u) < 22m/15, and more
importantly the engine's floor is anchored at s~ = s + 22m, so the
transferred constant collapses for small roots. The cycle-witness ratio
certificates likewise inflate: the F-track certificate becomes
s~(w) = lambda-scaled 3m-type expressions against 16 s(u_min) with the
additive 22m term dominating small cycle minima. Nothing here refutes the
grade for S_W(m); the certificates simply stop being uniform in the root.

**Routes recorded.** (1) A large-C1 grade transfer: a Lemma-GT variant
whose ratio threshold scales with C1 (e.g. witness ratio 16 replaced by a
C1-dependent window paired with a deeper engine anchor), which would need
a matching re-derivation of the engine constant at scaled s~. (2) A
different witness family: a high-density construction whose Ax2 constant
stays bounded as the bad-set density approaches 1 -- no such construction
is known; the L49 family buys density with block length, and the block
length is what inflates C1.

**Value if closed.** Either answer sharpens the interlock: satisfiable
would upgrade L100's verdict to "counting at the L40 grade forces NO
nontrivial density bound"; unsatisfiable would be the first theorem
extracting a density bound from a counting floor plus BX -- a genuine
wall-piece for the floor program.
