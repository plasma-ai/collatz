---
name: theory/models_computation/recursive_capture/L5856_mixed_guard_obstruction/_proof
desc: "Exact argument and scope for L5856."
tags: []
sources: []
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T04:44:00Z
---

# theory/models_computation/recursive_capture/L5856_mixed_guard_obstruction/_proof

***

## A literal inverse cylinder

Composing P,U,P,U,U and nine V letters gives

\[
 W(n)=\frac{524288n-206321}{531441}.
\]

Final integrality is equivalent to n=155176 mod531441 and forces every
intermediate ternary guard: a failed guard gives a negative 3-adic valuation
that cannot later disappear. Every positive representative is at least
155176; its output is nonnegative and its slope is below one with negative
offset, so W(n)<n. Six ordinary literal replays begin with 155176->153087.

For h odd write h=1+2z. Then n_h+3=64^(4^z). The order of 64 modulo
3^12 is 3^10, and the order of 4 modulo 3^10 is 3^9. These follow from
the elementary binomial valuations

\[
 v_3(64^a-1)=2+v_3(a),\qquad
 v_3(4^{3^j}-1)=j+1.
\]

Hence the guard is periodic in h with period 2*3^9=39366. Exact modular
enumeration of the odd representatives gives the unique class 32101.
CRT makes it meet every odd binary class. For example
h=250478593 is 1 mod16384 and 32101 mod39366. This gives certificates
inside binary holes, not merely on inputs already supplied by that catalogue.

## A reverse-minimum obstruction with unbounded P depth

The completed S orbits of all m<7 avoid 7; they are retained and rerun in
the evidence. Thus 7 has no smaller inverse ancestor. In w=x+1 coordinates
every inverse word has the form lambda*w-c with lambda>0 and c>=0.
A word legal at 7 with lambda<1 would give a nonnegative endpoint below 7,
a contradiction. Therefore every such word has lambda>=1 and W(7)>=7.

A word with at most E ternary divisions has all its guards determined by
the initial residue modulo 3^E, regardless of its P depth. Thus a word
legal at n=7 mod3^E is legal at 7, and

\[
 W(n)=W(7)+\lambda(n-7)\geq n\qquad(n\geq7).
\]

This is a complete obstruction for the stated query language; it is not
restricted to a finite list of inverse words.

## Lifting actual positive integers into each obstruction

For every odd h, n_h=7 mod27. Suppose z is specified modulo 3^{E-3}
with 64^{4^z}-3=7 mod3^E. Its three lifts modulo 3^{E-2} give three
different residues at the next trit: changing z by 3^{E-3} changes 4^z
with valuation E-2, and hence changes 64^{4^z} with valuation E.
The displayed binomial valuations also show that the three differences
give all three multiples of 3^E. Exactly one lift therefore works.
Induction proves the unique z class, or equivalently the unique odd h
class modulo 2*3^{E-3}. CRT combines it with any odd residue modulo 2^D.
Each intersection contains infinitely many ordinary positive integers h,
so it supplies actual integer n_h, not a formal 3-adic-only witness.

The binary-depth16 supplier has 7525 missing odd classes by
[[theory/models_computation/recursive_capture/L5854_guarded_run_interchange/_index|the guarded catalogue theorem]].
Each still has these obstruction progressions for any fixed inverse budget.
The evidence checks the unique lifts through E=32; the all-E conclusion
uses the preceding induction. One E=32 witness is
h=696308463521251329, also 1 mod16384.

Finally all m<61 have completed S orbits avoiding 61, as the evidence
checks directly. Since n_1=61, an inverse-only replacement for the entire
nested family fails even at unbounded depth. The orbit of 61 descends
after forward motion; this is no counterexample to the target conjecture.
