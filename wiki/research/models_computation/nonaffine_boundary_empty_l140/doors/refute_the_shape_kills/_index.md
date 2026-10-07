---
name: research/models_computation/nonaffine_boundary_empty_l140/doors/refute_the_shape_kills
desc: |
  Open attack brief against both shape kills: re-derive F1-F3 and
  the key-periodicity reduction independently, re-realize the
  forced halving-cycle tie families with an independent stepper,
  probe the localization hand-off (does every lex/piecewise-affine
  candidate really route through L138's boundary condition), and
  hunt for a shape-(a) secondary or shape-(b) cutoff that escapes
  the flat-tie instances. Recorded for a fresh-context verifier; no
  prior verification outcome is carried.
tags: []
sources: []
status: open
created: 2026-07-23T18:30:00Z
updated: 2026-10-07T21:10:46Z
---

# research/models_computation/nonaffine_boundary_empty_l140/doors/refute_the_shape_kills

[[research/models_computation/nonaffine_boundary_empty_l140/doors/_index|..]]

***

**Open.** This door records the standing refutation
program against L140. No prior verification outcome warrants
anything here; the door stays open until a fresh-context verifier
runs the program against this tree's artifacts. L140's card
describes an independent refutation review that pressed surfaces
2-4 below and ran an adversarial (Q, K, M) sweep; no record of it
is retained, so it warrants nothing here.

**Attack surfaces, in order of leverage.**

1. **The localization hand-off.** Both kills begin by invoking
   [[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
   to replace "MS certificate with boundary shape X" by "strict
   T-monovariant of shape X". Probe the well-foundedness
   precondition: shape (a)'s target image(A) x W_B under lex is
   claimed well-founded because image(A) is a well-ordered subset
   of Q_{>=0}. Attack the finitely-many-denominators argument
   (finitely many polynomials with rational coefficients over
   integer arguments) with adversarial coefficient choices; a
   lex target that fails well-foundedness would void the
   localization step for that candidate, not the emptiness — but
   it would break the stated reduction.
2. **The flat-tie families.** Re-realize the halving cycles of
   [[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
   with an independent stepper and check the claimed per-instance
   data (n == 0 mod 2W, v_2(n + 1) = 0 = v_2(n/2 + 1)) off the
   author's modulus grid — off-grid moduli, large odd parts, and
   moduli whose 2-part exceeds 4 are the stress directions. Any
   realized edge instance with a nonflat v_2 pair would break the
   f(0) > f(0) step.
3. **The key-periodicity reduction.** Shape (b)'s kill rests on
   min(v_2(n + 1), K) being exactly periodic mod 2^(K+1).
   Enumerate the key table independently for K beyond the
   evidence's K <= 6 and probe the boundary case n == -1 mod 2^K
   (where the cap binds). A key that distinguishes two residues in
   the same 2^(K+1) class would put shape (b) outside the
   per-residue-affine class and void the Corollary S hand-off.
4. **The generalized-secondary corollary.** The corollary refines
   the modulus to P = lcm(4, M, Q) and asserts L139's proof runs
   verbatim at any multiple of lcm(4, M). Verify that claim
   against L139's proof steps (the self-loop, flood, walk, and
   cycle steps are stated for P = lcm(4, M)); a step that fails at
   a proper multiple would reopen capped-key secondaries for some
   Q.
5. **Escape hunt.** Search for a secondary outside the killed
   forms that still consumes only v_2 data: e.g. f applied to
   v_2(n + c) for shifts c != 1, or keys on v_2 of affine images.
   Any survivor is not a refutation of L140 as stated but marks
   the sharpness frontier — file it on the reopening door,
   [[research/models_computation/nonaffine_boundary_empty_l140/doors/beyond_the_seeded_shapes/_index|beyond_the_seeded_shapes]].

**What would count.** A realized flat-tie instance failing its
claimed 2-adic data, a key-table collision, or a break in the
well-foundedness or verbatim-refinement steps refutes the proof as
written. The evidence's mutation probes (wrong key modulus, flat
facts probed off the 0-mod-4 classes) are the committed first
lines of this program.
