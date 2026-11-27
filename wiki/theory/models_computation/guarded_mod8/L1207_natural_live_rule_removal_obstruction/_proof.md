---
name: theory/models_computation/guarded_mod8/L1207_natural_live_rule_removal_obstruction/_proof
desc: "Masking preserves the live-rule invariant; nine-bit patterns force every carry rule."
tags: []
sources: []
created: 2026-10-24T15:00:00Z
updated: 2026-10-24T19:58:59Z
---

# theory/models_computation/guarded_mod8/L1207_natural_live_rule_removal_obstruction/_proof

## 1. The value and the invariant

Let V be the canonical binary value of a stage satisfying the statement.
Assume A, all B and all 50 live D copies are retained. By
[[theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_proof|L1204]],
all guarded canonical steps with endpoints outside E4 still have their
complete canonical derivations. The set E4 is guarded-forward-closed
and is recognized modulo 128. Thus

    W(n)=V(n) [n outside E4] [3 does not divide n]

is a finite nonnegative integer weighted-automaton value, weak on every
sufficiently large guarded T-step from a source prime to 3. The masks
are implemented by taking the product with finite residue automata.
The mod-3 factor is harmless on these sources, since every T iterate
of a source prime to 3 is prime to 3. No weak step from a source divisible
by 3 is required. Consequently
[[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_index|L1202]]
and then
[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|L1205]]
apply to W.

For any selected B rule or live D copy, L1205 supplies a finite positive
canonical segment lying outside E4 throughout, with source prime to 3,
and W(x0) smaller than the number N of its selected uses. On the entire
segment W=V. Weakness of every retained occurrence and the unit drop
of each selected occurrence give

    V(x0) >= V(x1)+N >= N,

contradicting W(x0)<N. Such a rule cannot be deleted at this stage.

## 2. Constant configurations and carry occurrences

For the carry case use the base U/W family. The proof of L1205 establishes
the following additional construction in its Sections 7 and 9. There are
fixed data P,y,z, a reachable configuration c0, and constants B_W>=0, c>0
such that, for every sufficiently long chosen parity-block word sigma,
a suitable free-bit length F makes at least c*2^F free words v have
configuration c0. Every such start has W(x0)=B_W exactly. Its source is
prime to 3, both endpoints match the fixed low suffix, and the whole
segment is outside E4. The proof of the existence of c0 uses the expanding
endpoint comparison. Once c0 exists, realizing it uses only the recurrent
finite-state steering; no endpoint typicality is needed for this step.
This positive-proportion construction is the consumed interface, not an
inference from the weaker inequality on the L1205 claim card alone.

The constant B_W need not be positive. For example the zero value has
a one-state representation with initial weight 0, both digit matrices
equal to (1), and final weight 1. It gives B_W=0. If trimming leaves
no states, W is identically zero. If there are states but no survivable
components, the fixed top stack of q killing markers kills every path:
there are at most q-1 component crossings, so one marker is traversed
inside a single killed component. All starts with that top stack then
have W=0. In either case use a configuration recording only residue
modulo 3. For fixed remaining family data the start is
x0=A+2^(m+s)v. At least half of its 2^F free choices are prime to 3
when F>=1, since the coefficient of v is invertible modulo 3. This
gives a positive-proportion constant-zero event. For F>=2 each fixed
residue has at least 2^(F-2) choices, so fixing residue 1 supplies a
single configuration c0 and probability constant c=1/4, without requiring
a nonempty survivable-component monoid. The same family arithmetic
supplies the endpoint and E4 conditions. The carry-pattern argument
below intersects this event just as it does a positive constant event.

The first parity is odd, because both U and W begin with 1. Its canonical
carry sweep passes through all F free binary digits. The expanded odd
rules pre-execute only the lowest two carry transitions, below this
interval. In a usual carry transition, a binary digit b and incoming
ternary carry d produce next carry floor((3b+d)/2).

Fix any A copy, specified by prefix residue q modulo 16, binary digit b,
and carry d. Define w5(0)=00, w5(1)=01, w5(2)=11. The nine-bit word

    binary4(q) b reverse(w5(d)) 00

forces this copy when it occurs in the free digits. Reading the four
lower bits right to left first reads 00, taking every incoming carry
in {0,1,2} to zero. Reading w5(d) then produces d. The four higher
bits make the unchanged binary prefix before b equal to q modulo 16.
Thus each such occurrence forces the chosen labelled A rewrite.
Different word occurrences select different binary positions, even
when they overlap. The 16*2*3=96 patterns cover every A copy.

Under uniform free words the number of occurrences of any fixed nine-bit
word has mean (F-8)/512 and variance O(F): indicators at distance at
least nine are independent. Chebyshev gives at least F/1024 occurrences
with probability tending to one. A finite union gives this simultaneously
for all 96 patterns. For large F, its bad proportion is less than c/2,
so it intersects the constant-value configuration set. Since F grows
linearly with the chosen parity length, every selected A rule has
arbitrarily many occurrences on such a segment, while W(x0)=B_W is fixed.
The same unit-drop inequality contradicts its strict removal.

This paragraph uses contextual unit drop at internal A occurrences. An
interpretation with strictness sound only at the left boundary does not
satisfy that premise for A and obtains no extra removal permission from
this proof.

## 3. Iteration and limitations

Initially all A, B and live D copies are present. Sections 1 and 2 show
that any permissible next stage preserves them. A stage may remove some
of the other 14 copies; the argument makes no claim that all or any of
these removals are possible. Induction preserves the same invariant
through any finite sequence, even with a different dimension and value
at every stage. In particular not all B or all D can be removed.

The obstruction concerns actual finite positive numerals and canonical
rewrites. It neither uses a 2-adic orbit as an integer witness nor
certifies the cyclic controls. The underlying growth and family arithmetic
are specific to the +1 map. A different processor, order or restriction
requires a separate argument; this theorem does not rule it out.
