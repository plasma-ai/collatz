---
name: research/minimum_source_descent/paid_families
desc: "Paid return grammars, unbounded B-run entrances and rational H1 chains, with the remaining ordinary-source incidence gap."
tags: []
sources: []
created: 2026-10-29T17:07:35Z
updated: 2026-10-29T21:14:16Z
---

# research/minimum_source_descent/paid_families

[[research/minimum_source_descent/_index|..]]

[[research/minimum_source_descent/paid_families/completion_limits|completion_limits]]: Fixed gain donors, a near-periodic gain counterexample, reciprocal bounds and the precise missing completion input.

[[research/minimum_source_descent/paid_families/evidence/_index|evidence/]]: Exact family identities, complete integer histories, rational chain admission and finite compiler dead words.

***

The target remains E_min9: a global least completion pair among positive
divergent shortcut-Collatz sources cannot have its word in
{A=110,B=101}^omega from time zero. The minimum is over all divergent
sources. The finite-completion and attainment hypotheses remain in this
formulation; the
[[research/minimum_source_descent/paid_families/completion_limits|reciprocal-bound argument]]
also derives them conditional on the divergent set being nonempty.
No unrestricted Z9 exclusion, H1 DOMAIN, or whole-conjecture proof is held.

The constructors below have author standing. They use one positive ordinary
source, its actual complete prefix and native congruences. At a target
whose companion has completion ratio c, a head of clock B from the
original donor costs c A_t/B. This price includes every earlier source
block and every switch. Separate realizers of finite cylinders do not
supply an infinite ordinary source.

## Held constructors and uncovered cases

| Construction | Exact ordinary-source scope | What it supplies |
| --- | --- | --- |
| The four fixed {A,AB} ties in the enclosing sketch | The actual tail is in that language; a late use pays its incoming clock | Prices 1/4,3/8,11/16,9/16 locally; the quarter tie is profitable from the original only through block anchor11 without another head |
| [[theory/models_computation/minimum_heads/L12175_paid_bb_return_grammar/_index|L12175 native BB and return grammar]] | A complete native BB cylinder, or the stated infinite return/finite exit language, with its native-zero and dyadic entrances | Full original prices5/6 and5/8, including arbitrarily many BB returns and unbounded internal A-runs |
| [[theory/models_computation/minimum_heads/L12176_cofinite_b_run_entrances/_index|L12176 unbounded B-run supplier]] | All later A-runs at least5 and B-runs at least3; also an actual first A-run of3 or4 and first B-run of any length at least3 | Full original prices13041/16384,161/256 and1449/2048, with no ternary guard |
| [[theory/models_computation/minimum_heads/L12177_admitted_rational_scaling_chains/_index|L12177 rational H1 chain construction]] | A single admitted infinite chain with bounded stretch words and the displayed equations, or one of its three rational classes | A literal divergent donor with exactly the initial scaling price, including forced later ternary denominators and temporary expansion |

The return grammar does not cover the source cylinder AAABBBA. Its
negative-offset repair has an exact obstruction: the two specified donors
that can loop through B leave into a forward invariant region w>7,
where neither the return map nor the universal companion is reachable at
price5/6. This rules out those donors at that price. It does not imply
that their completions are at least the original completion, and it does
not exclude different donors or prices. The complete state path is in
L12175's proof.

The unbounded-B supplier closes a class with the shortest possible initial
A-run. It does not handle an arbitrary prefix before that run or a later
return to A-run length3 or4. Thus the remaining E_min9 obligation is
ordinary-source incidence in a union of paid families, or another actual
smaller divergent source. Last-BB tails at arbitrary anchors, repeated
short A-runs, and long B-runs after an unpaid earlier history remain open.

## The two repeated-short-run repairs and their exact failures

A finite affine word identity multiplies a slope only by powers of2 and3.
The numerator cores5 and161 therefore cannot be joined by a finite affine
switch on a whole source cylinder. This does not obstruct selecting
different initial donors by source-dependent cases.

For the core161 repair, at an exact A-run of length d take

```text
f_(d,c)(x)=a_d(x+5)-c,  a_d=(161/256)(9/8)^(d-3).
```

Across A^d B^m, with next A-run length d', equal affine coefficients
force an output word of length3(d'+m), odd count2(d'+m), and carry

```text
c*9^(d'+m)-c'*8^(d'+m)+644*9^(d'-3)*(9^m-8^m).
```

The clock depends on the next run and pays the change in slope. For
integer centers in [-128,128], the input (d',m)=(3,3) twice leaves no
path from any center. The smaller boxes [-32,32] and [-64,64] also
have explicit finite dead words. Full subsets of states are propagated,
allowing every output choice and lookahead. An empty causal safety
kernel alone would not establish this failure. The comparison input
d'=5, m=3..15 has exact closed kernel {5,6}, which recovers the
proved supplier.

Changing the numerator core within a second declared model also fails:
all910 distinct dyadic initial prices p<8/9 of denominator at most1024,
with slopes p(9/8)^(d-3), centers [-12,12], next d'=3,4 and
m=3..8, have a finite dead word. These are finite compiler failures.
They do not close rational guarded starts, different output clocks,
unbounded offsets, variable source parses, or minimum-specific exclusion
of the residual words. The exact decoders and full-state searches are
retained in the evidence, including a positive carry control.

## A clock-aware continuation outside those failures

The positive native and variable-clock cases make the broader affine
mechanism live. A useful next test is a return across another short
A-run with output counts not prescribed by the next-run formula, keeping
the original source mask and full clock. For a fixed odd core u prime
to3, a general state is

```text
F(x)=(u*3^max(e,0)*x+h)/(2^a*3^max(-e,0)),
alpha=u*3^e/2^a.
```

Writing d=3^max(-e,0), d'=3^max(-e',0) and
v'=u*3^max(e',0), an input block with carry C=5 or7 and an output
word H of length l and odd count j require

```text
a'=a+l-3,  e'=e+j-2,
h'=(3^j*d'*h+2^a*d*d'*C(H)-d*v'*C)/(8*d).
```

This equation is coefficient comparison. Its established positive test is
L12175's native return construction; it permits profitable initial
ternary states with their actual guards. A new return must retain the
same donor admission, prove its complete output word, and pay its
original price. The finite failures above do not constrain all such
states. The unresolved first return is a concrete construction problem,
not a claimed coverage theorem.

For H1, grouped source-dependent rational scales also survive their first
test: the deposit pair113,75 gives price75/113 even though the two
ungrouped deposits have gcd one. But the explicit q=7 modular recurrence
in L12177 has residues0,4,1,1,... and refutes automatic return of an
initially admitted divisor at word level. DOMAIN still needs a return
for the actual minimum, another admissible divisor or a different donor.
Later anchors must pay alpha A_t.

## Controls and verification

Native3x-1 changes all offsets, carries and source guards; its replayed
positive cycles have L=0. Native5x+1 forces a negative slope for the
return grammar and a slope above one for the unbounded-B supplier. Its
replayed cycles have infinite completion. These controls do not belong
to the positive finite-L divergent-minimum hypothesis.

[[research/minimum_source_descent/paid_families/evidence/_index|The exact evidence]]
checks the families, finite failures and native controls without any
scratch dependency. The retained proofs, rather than finite success
counts, justify each unbounded parameter and the infinite concatenations.


[[research/minimum_source_descent/conditioned_heads/_index|The conditioned-head continuation]]
retains switched-reservoir cylinders with unrestricted future, the K27
conditional continuation, and the counterexample to raw mean-kernel
summability. Its clipped first-event estimate and ordinary-source coverage
remain open; finite reservoir rates do not establish either.
