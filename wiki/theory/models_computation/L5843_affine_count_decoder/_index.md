---
name: theory/models_computation/L5843_affine_count_decoder
desc: "Unique affine-count decoding and complete finite inverse-head queries."
tags: []
sources: []
id: L5843
statement: |
  For o(v)=3v/2, u(v)=(3v-1)/4 and p(v)=(v-1)/4, a formal word of
  specified counts (a,b) and offset D in (3^a v-D)/2^b is unique if it exists.
  The offset recursion in the proof decides existence with the decreasing integer
  rank b. It gives complete zero-head spectra at nonintegral negative dyadics and
  complete reduced cycle-head queries to v=2, the latter using only binary counts
  d,d+1,d+2 for reduced input A/2^d. These are inner finite decisions, not bounds
  on the actual forward time needed for a smaller-owner certificate.
status: proved
tier: 0
lean: Collatz.L5843.claim
depends_on: []
created: 2026-10-27T22:57:11Z
updated: 2026-11-24T18:27:42Z
---

# theory/models_computation/L5843_affine_count_decoder

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5843_affine_count_decoder/_proof|_proof]]: Unique first-letter recursion, complete zero spectra and three-count cycle-head decisions.

[[theory/models_computation/L5843_affine_count_decoder/evidence/_index|evidence/]]: Exact reproducible checks for L5843, with their stated finite scope.

***

For o(v)=3v/2, u(v)=(3v-1)/4 and p(v)=(v-1)/4, a formal word of
specified counts (a,b) and offset D in (3^a v-D)/2^b is unique if it exists.
The offset recursion in the proof decides existence with the decreasing integer
rank b. It gives complete zero-head spectra at nonintegral negative dyadics and
complete reduced cycle-head queries to v=2, the latter using only binary counts
d,d+1,d+2 for reduced input A/2^d. These are inner finite decisions, not bounds
on the actual forward time needed for a smaller-owner certificate.

[[theory/models_computation/L5843_affine_count_decoder/_proof|The proof gives the complete scope and deductions]].

[[theory/models_computation/_index|The models and computation chapter frames the literal integer grammar]].

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/_index|The head-compiler sketch identifies the remaining occurrence and outer-termination gap]].

## Standing and verification

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L5843.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). It
states uniqueness of the decoded word, the decoder's acceptance of exactly
the words of the given form, the complete zero-head spectra, the complete
reduced cycle-head queries with their charge-capped form and the integer
inputs. No `Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, so the tier stays as recorded. No
independent review is claimed.
The finite evidence is described in [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/evidence/_index|the shared evidence contract]].

```sh
uv run --no-sync python wiki/theory/models_computation/L5843_affine_count_decoder/evidence/main.py
```

## Roadmap

The stated local result is proved. Universal original-preserving capture remains open.
