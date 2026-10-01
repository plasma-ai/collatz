---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/ENCODING_LEMMA_AUDIT
title: Adversarial audit of the drafted macro-step lemma
desc: |
  The prefix invariant and unique-carry lemma proved for the schema,
  the barrier comparison (nonregularity, twin, ghost), and the
  remaining obligations isolated.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-07-31T11:31:03Z
---

# Adversarial audit of the drafted macro-step lemma

***

## Exact theorem supported by the schema

Fix a well-formed round state `(D,b,d,c)` with `D>=1`, `d in {1,2}`, `0<b<3^D`, and unary capital `c>=0`. Fix a chosen next depth `delta in {1,2}`, set `D'=D+d`, `q=2^(1+delta)`, and `A=3^d b+1`.

For the literal arithmetic rules (the 2,113-rule family
`literal_srs_smoke.py` generates at run time; regenerable, never committed —
the committed artifact is the compact family `compact_typed_rules.json`):

1. every initial-carry branch terminates in at most `3D'+O(1)` rewrites;
2. exactly one branch reaches `ACCEPT_p`;
3. its initial carry is `j=[-A(3^D')^{-1}] mod q`;
4. its output word has exactly D' ternary digits and value `b'=(A+j3^D')/q`, with `0<b'<3^D'`;
5. `p=b' mod 2`.

If `p=1`, the quota controller succeeds exactly when

    c + 581 >= 0                 for delta=2,
    c - 1419 >= 0                for delta=1,

and returns the corresponding capital. After multiplying by 5 and undoing the initial shift `c_0=2000*slack`, this is exactly the registered prefix condition with credits `+2905,-7095` and floor `-10000*slack`.

## Proof, not just finite evidence

The append phase plainly emits the base-3 digits of A. Its bound is

    A <= 3^d(3^D-1)+1 < 3^(D+d).

On a division branch with initial remainder j, after k input digits let `a[1..k]` and `y[1..k]` denote the input/output prefix values and r_k the head remainder. The local rule equation gives inductively

    j*3^k + value_3(a[1..k]) = q*value_3(y[1..k]) + r_k.

Thus the right-end rule is available exactly when `q | A+j3^D'`. Since `gcd(3^D',q)=1`, exactly one j in `[0,q)` works. The same identity gives the quotient. Because `j<=q-1` and `A<3^D'`,

    0 < (A+j3^D')/q < 3^D',

so this quotient is canonical. Finally `3=1 mod 2`, hence a ternary word's parity is its digit sum mod 2, exactly the head accumulator.

The B-head moves strictly right, K strictly left, H strictly right, the increment-state index grows to 581, and the decrement-state index grows to 1419 while tape length falls. No auxiliary phase has an infinite rewrite. The literal execution checked the only implementation-sensitive points: all 2,360 registered rows, all 11,752 wrong-carry branches stopping, 1,952,488 bounded-context rewrite steps, maximum branch length 296, and the quota teeth.

Consequently, after adding the routine typed handoff rules, an infinite rewrite from a well-formed state is equivalent to an infinite adaptive depth sequence whose unique canonical outputs are all odd and whose scaled quota capital never becomes negative. Bad-carry branches cannot manufacture nontermination: they stop at the right delimiter.

## Known-barrier comparison

The locality brick in `locality_boundary.md` attacks `D -> bin(3^D)`. This schema never performs that map. `3^D` is the place-value modulus of a D-symbol ternary word, and division by 4 or 8 has only remainders 0 through 7. The schema therefore avoids, rather than contradicts, the nonregularity proof.

The +1 enters as the final appended ternary digit. The fresh producer and both smoke paths show that deleting it changes all 2,360 registered outputs. The deposit-minus twin requires a different borrow rule, so the plus rule set does not silently prove the false twin statement. The exact canonical relation is part of well-formedness, so the constant-stride ghost has no start configuration.

## Deepening dispositions

**Typed whole-system generation is closed as probed.** `full_typed_srs_smoke.py`
generated all handoffs from one round boundary to the next.  Its 2,133-rule
unary version recreated the exact next well-formed boundary on all 1,187 odd
registered rows, stopped at the parity-fire state on all 1,173 even rows, and
blocked all 608 registered insufficient-capital depth-1 branches.  The
verdict is the JSON `full_typed_srs_smoke.py` writes to its `--output` path;
the complete 2,133-rule family regenerates from the same run (regenerable,
never committed — the committed compact family is `compact_typed_rules.json`).

**The SAT-hostile unary interface is not intrinsic.**  A little-endian binary
capital tape with at least eleven digits implements `+581` and conditional
`-1419` by fixed finite-state carry/borrow heads.  The digit invariant is the
ordinary one: after position `i`, the emitted low bits plus the live
carry/borrow represent exactly the processed low part of the operation.  Once
the constant's highest bit is passed, carry/borrow propagates through the
unbounded remaining tape; borrow at the end marker has no rule, so and only so
subtraction underflows.  `binary_counter_smoke.py` checked every capital in
`[0,20000]` plus 200 deterministic 256-bit controls.  Integrated with the
typed arithmetic system, it reduces 2,133 rules to **223**, while reproducing
all 2,360 value/parity/capital handoffs and all insufficient-capital teeth
(`compact_typed_srs_smoke.py`, `compact_typed_rules.json`; the verdict JSON
written to `--output`).  The tape remains unbounded; this is a semantic
compression, not a quota truncation.

## Semantic bridge deepening

`DOOR_BRIDGE_SCOPE.md` records the one-way implication that a future
certificate actually needs.  If `k_2(n)` of the first `n` quota letters are
depth 2, the counter change is

    Q_n = 581 k_2(n) - 1419(n-k_2(n))
        = 2000 n (p_n-1419/2000).

The filed M2 bound places a supercritical tail at
`p_n > p* - O(1/n)`.  Exact integer comparison
`3^3419 < 2^5419` proves `p*>1419/2000`
(`bridge_arithmetic_check.py`; its `--output` verdict).  Hence
`Q_n` is bounded below, so a finite capital preload makes every prefix quota
legal.  An eventually-all-odd supercritical corner tail would then expand,
round by round, to an infinite rewrite.  Therefore all-string termination
implies the E-prime corner parity criterion, subject to M2 and E-prime's filed
tier-0 standings.

This also changes the role of malformed-string factoring.  The difficult
forward direction in `MALFORMED_FACTORING_CANDIDATE.md` is not required for
certificate soundness: a malformed loop can prevent the all-string system
from admitting a termination certificate, but cannot invalidate a certificate
that proves termination of every finite string.  Factoring is therefore a
searchability/completeness issue, not a soundness prerequisite.

## Earliest remaining obligations

1. **Independent proof audit of macro expansion and the one-way bridge.** The general invariant, binary compression, quota-gap derivation, and quantifier alignment are author proofs in lead artifacts. Fresh-context verification is owed before filing candidate-proof language.
2. **Malformed-string searchability.** `static_rule_audit.py` verifies the syntactic premises on all 223 rules, and `MALFORMED_FACTORING_CANDIDATE.md` proposes controller factorization. Its interval-isolation step remains the weakest link. Failure here would obstruct an all-string certificate search but not the soundness implication above.
3. **Certificate search.** No matrix interpretation was searched. The compact exact interface leaves 223 rules, a materially smaller but still unpriced SAT instance.
4. **Full-door scope.** The bridge reaches only the depth-`{1,2}`, low-lift, exactly supercritical corner parity criterion. It does not establish L568's full windowed-minimum door, the pd-class kill, or L528.

The first probe therefore lands its stated target — a fence-legal rule schema plus smoke — but not stage-(b)'s full encoding lemma and not stage (c).
