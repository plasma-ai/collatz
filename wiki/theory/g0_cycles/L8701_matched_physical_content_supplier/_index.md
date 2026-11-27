---
name: theory/g0_cycles/L8701_matched_physical_content_supplier
desc: "L8701: A complete 2448-state matched rational unit cycle refutes the all-physical strict-content supplier."
id: L8701
statement: >-
  For every odd nonempty padding word w of canonical returns P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8), read in temporal order, let Phi_w(X)=(3^ell X+C)/2^e, D=2^e-3^ell>0, and G=(C+D)/258. Suppose v_43(G)=v_43(D)-1, and its actual two-sheet physical unit cycle as defined in Conventions has minimum greater than five and 2ell distinct physical values. Then some proper nonempty cyclic physical segment P, using that same orbit and literal forcing one, satisfies 0<|y-x|<gcd(C_P,2^s-3^r), where 2^s y=3^r x+C_P. The source class in this statement is rational; ordinary integrality is not a premise.
status: refuted
tier: 0
depends_on: ["L8698"]
created: 2026-10-28T21:41:38Z
updated: 2026-10-29T00:49:17Z
---

# theory/g0_cycles/L8701_matched_physical_content_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8701_matched_physical_content_supplier/_refutation|_refutation]]: A full matched rational source survives every proper physical segment comparison at threshold one.

***

**Conventions.** The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/_index|actual two-sheet matching]] is part of the hypotheses. Arbitrary positive rational unit cycles are outside this claim.

**Consequence if supplied.** [[theory/g0_cycles/L8698_segment_content_consumer/_index|L8698 consumes the strict comparison]] to exclude every ordinary integer source in this class. A nontrivial ordinary unit cycle cannot contain five, whose next odd value is one. Requiring physical minimum greater than five therefore loses no such source after choosing its least period.

**Exact failure points.** Restricting the endpoints to canonical return anchors is [[theory/g0_cycles/L8699_anchor_content_supplier/_index|false on a 179-return source]]. Removing actual matching is [[theory/g0_cycles/L8700_unmatched_content_supplier/_index|false on the unit rational 17-cycle through 187/5]]. Neither counterexample refutes this statement.

**Counterexample.** A separate 179-return word with padding sum 508 has
2448 distinct physical values, minimum strictly between 1154 and 1155,
$v_{43}(D)=1$, $v_{43}(G)=0$, and reduced denominator of 1925 bits.
Every one of its 5,990,256 proper nonempty cyclic physical segments has
endpoint distance greater than six fifths of its content. The
[_refutation](_refutation.md) supplies its construction and complete
computed coverage.

**Scope.** Actual matching, all physical phases, positive literal forcing
one, and the exact missing-43 branch do not supply this strict
single-segment comparison on every rational source. An implication
restricted to ordinary integer sources remains open and would need an
additional consequence of that same source's integrality. Coupled
relations using several segments are also outside this refutation.
The counterexample is rational and does not refute L526.

The threshold is exactly one content. Its minimum ratio lies below two,
so it does not refute the stronger parity-aware consumer in
[[theory/g0_cycles/L8702_matched_congruence_consumer/_index|L8702]].
The same source has a strict parity certificate and a fully matched
modulus-780 certificate; their uniform suppliers remain open.


**Standing.** Author-recorded exact computed refutation, tier 0. A second
implementation using prefix subtraction agrees with the discovery
calculation. These author checks do not constitute independent review.

## How to verify

Read the refutation and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/_index|exact full-word and exhaustive segment replay]]. The earlier successful fixtures remain calibration examples.

## Roadmap

The rational statement is settled negatively. The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/_index|general closure supplier]] needs an integer-source restriction, a coupled strict certificate, or a different descent construction.
