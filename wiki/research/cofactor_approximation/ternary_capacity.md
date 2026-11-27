---
name: research/cofactor_approximation/ternary_capacity
title: "Ternary capacity and the actual-tail supplier"
desc: "Finite literal capture catalogues fail; unbounded arithmetic selection and later forward tails remain distinct possibilities."
tags: []
sources: []
created: 2026-10-28T13:12:00Z
updated: 2026-10-28T13:45:44Z
---

# Ternary capacity and the actual-tail supplier

***

For \(n_h=12\cdot8^{2^h-1}-3\), positive even \(h\), a guarded inverse
word can supply a smaller ordinary donor without using the later cofactor
tail. For example, with words acting left to right,

\[
W=PVPVVUVVVVV,\qquad W(n)=\frac{16384n-9795}{19683}
\]

is guarded exactly when \(n=10110\pmod{19683}\), and then
\(0<W(n)<n\). Final integrality gives every earlier ternary guard;
each inverse letter preserves positivity on its ordinary guarded inputs.
For normalized originals the cylinder is exactly \(h=70\pmod{486}\).
Use \(\operatorname{ord}_{3^j}(2)=2\cdot3^{j-1}\), together with
\(2^{70}-1=249\pmod{1458}\) and
\(2^{3\cdot249}=2483\pmod{6561}\). This is an original-preserving
capture class, not a complete induction.

The attempted supplier was to cover the ternary parameter ball by these
words, optionally after finite excursions along the initial packet.
[[theory/models_computation/L9251_ternary_capture_capacity/_index|The
ternary capacity bound]] refutes that supplier. Direct inverse contractions
cover less than \(1/20\) of the ball, and including every finite packet
head still covers less than \(3/10\). Prefix-free word weights and an
exact rational transfer calculation control the infinite collection.
Increasing a fixed finite catalogue cannot give universal normalized
capture. Covering all punctured ternary annuli at once also fails, since
deleting the center does not change the measure.

Two repairs remain mathematically distinct. An unbounded selection of
words could cover all actual positive parameters while missing most of the
ternary ball; this needs arithmetic information on the particular countable
family. Alternatively, a donor can meet the target after it leaves its
growing packet. The latter has an ordinary witness at \(h=2\):
\(n=6141\), \(m=4093<n\), and
\(S^{25}(6141)=S^{52}(4093)=8\). The target's initial packet has only
six letters, so this is outside the excluded prefix supplier.

The [[theory/models_computation/L9243_normalized_terminal_comparison/_index|terminal
comparison condition]] is a possible later-tail supplier with actual
completion and original-price hypotheses. Universal encounter is open.
The approximation, successor transfer and all-original occurrence gaps
remain separate.

The additional target [[theory/models_computation/L9252_binary_block_positive_exclusion/_index|GE_bin]]
makes an unresolved part of all-original occurrence explicit: exclude a
positive ordinary shortcut orbit whose parity word is an infinite
concatenation of 1101110 and 1110110. Every block expands, while all odd
runs have length at most three. No normalized occurrence or universal
actual capture theorem held here excludes that class. Eventually periodic
block codes give negative rational points; the positive-integer exclusion
for arbitrary aperiodic codes remains open.

## Native controls and ordinary integrality

For the accelerated odd map
\(T_{a,b}(x)=(ax+b)/2^{v_2(ax+b)}\), the native inverse branches are
\(I_k(y)=(2^k y-b)/a\), when the result is a positive odd integer.
For \(3x-1\), the cycle \(5\mapsto7\mapsto5\) has reverse word
\(I_2 I_1(y)=(8y+5)/9\). Its slope is below one yet it fixes the
actual integer five. Ordinary payment therefore needs the affine price
threshold as well as the slope. The fixed point one is a distinct cycle.

For \(5x+1\), \(1\mapsto3\mapsto1\) and
\(13\mapsto33\mapsto83\mapsto13\) are distinct native positive
cycles. Their inverse maps have denominator five and their own guards.
Neither the literal S alphabet nor its weight identity
\(1/16+3/16+3/4=1\) is silently transferred to these maps. The capacity
theorem is an obstruction to a supplier, compatible with these controls,
and asserts no generic convergence.

Every accepted donor is an ordinary integer below the unchanged original.
Negative shadows certify guards and bound a catalogue; they never replace
the positive donor. Haar measure controls finite clopen catalogues here,
not individual members of an unrestricted countable parameter family.
The [[theory/models_computation/L9251_ternary_capture_capacity/evidence/_index|exact
evidence]] also replays the displayed payer, later-tail witness and cycles.
