---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/local_rules
desc: "The full binary finite-window affine selector has only the identity, while source-specific and unbounded-state variants remain outside its hypotheses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/local_rules

***

To produce admission without a residue search, consider state-dependent
charts y=(lambda*x+v_s)/u_s with u_s=2^H(s). A binary source edge
s->t with current exponent e induces a target exponent
f=e+H(t)-H(s). Exact native intertwining is equivalent to

    u_s=lambda+2^e v_t-3v_s.

The positive-composition face additionally requires f>=1 and
H(t)=H(s) whenever e=1. The theorem
[[theory/g0_cycles/L2943_one_preserving_local_affine_rigidity/_index|L2943]]
proves that these exact conditions on every edge of any finite binary
window graph force the identity. Padding finite words with ones fixes
the boundary chart. Equal positive-word affine maps then have equal
exponent words by exact two-adic valuation decoding.

The exact rational linear relaxation was tested at widths1 through4,
with every possible position of the current letter: ten graphs in all.
Nine have only constant u. At width4/current-position2, using zero-based
indexing for the third letter, a second rational direction has u=a except

    u_1222=b, u_2221=(7a-3b)/4, u_2222=(3a+b)/4.

The power-of-two condition removes it. Writing b/a=2^j and
u_2222/a=2^k gives 3+2^j=2^(k+2). If j>0 the left side is odd
and greater than one; if j<0, multiplication by2^(-j) yields an
odd integer greater than one equal to a power of two. Hence j=0.
These finite kernels calibrate the proposal; the arbitrary-window
proof is not inferred from them.

The full binary language is essential. A rule required only on the
actual edges of one ordinary cycle, a restricted source grammar,
congruences in place of exact rational equalities, unbounded carry
states, or a target allowed to change source-one positions lies outside
the theorem. The reflected shadow also lies outside it because it has
zero letters. None of these exceptions is supplied automatically by
the obstruction; each still needs a whole-source construction.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence/_index|exact
kernel evidence]] keeps all ten rational systems and their checked
basis vectors. The theorem and tests remain author-recorded.
