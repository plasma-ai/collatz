---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry
title: "Paired carries and the full original bank"
desc: "A conditional Collatz induction uses native paired words, integer source decrease and an unchanged bank of smaller originals; exact obstructions leave universal acquisition open."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-30T01:27:00Z
---

# Paired carries and the full original bank

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/_index|evidence/]]: Portable exact checks of the native trace, residual and carry fixtures, controls, valuation families and finite original-price inverse banks.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/signature_controls|signature_controls]]: Exact all-phase controls and a finite prime-valuation test eliminate unjustified crossing and terminal-clock shortcuts.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/traces|traces]]: Explicit ordinary source and paid-head formulas, their finite cycle lift, 26 decreasing centered returns, and the noncentered adjacent repair.

***

This is an editable whole-conjecture sketch at author standing. The
Collatz conjecture remains open. Write E(x)=x/2 and O(x)=(3x+1)/2,
with each letter used only at its actual parity. An original p<n is
**paid** when its convergence is available in strong induction on n;
its later endpoints remain paid by that original even if they exceed n.

## Whole argument and open constructor

1. **[GAP 1: proved consumer.]** Strongly induct on the ordinary positive
   original n. The base is 1 and an even n decreases by E. Every smaller
   positive original is available throughout the argument, with its own
   finite history. Never reprice an expanded source as a new original.
2. **[GAP 2: proved conditional clauses.]** An odd n=2 modulo 3 has
   smaller predecessor (2n-1)/3 with word O. An odd n=4 modulo 9 has
   smaller predecessor (8n-5)/9 with word OOE. These clauses use the
   induction hypothesis; they are not unconditional convergence
   certificates for their entire infinite domains.
3. **[GAP 3: proved adjacent entrance.]** Pair n with the smaller original
   n-1. The construction in [[theory/models_computation/source_elimination/L12885_adjacent_paid_lifting/_index|L12885]] merges when its b is odd;
   when a=v2(n+1)=1, source OE decreases n. The remaining a>=2,
   even-b branch reaches (9z+2,z), with Conv(z) supplied by n-1.
   The immediate predecessor 6z+1 does not pay the inherited n there.
4. **[GAP 4: open universal acquisition.]** From each remaining actual
   state construct a finite native block that meets a path from some
   original q<n, reaches 1, goes below n, or ends at a strictly smaller
   positive source value than the stored macro entry. Keep both literal
   clocks, full affine data and the unchanged original price. The same
   requirement must hold at every boundary the constructor creates.
5. **[GAP 5: proved conditional termination.]** If GAP 4 holds, infinitely
   many nonclosing boundaries would give an infinite strictly decreasing
   sequence of positive integer source values. Every individual block
   is finite, so some closure occurs and strong induction proves C.

Conversely C supplies a finite source path to 1 at every boundary. Thus
the unrestricted acquisition obligation is C-equivalent, not a proved
strictly weaker keystone. The proposed tool acting on this equivalent
form is a source-conditioned inverse native-word constructor retaining
binary parity, ternary inverse divisibility, original price, and the
paired integer carry. No universal pointwise selection law is supplied.

## What the tested constructors establish

- [[theory/models_computation/source_elimination/L12882_one_sided_residual_plateau/_index|L12882]] gives the primitive integer residual and an infinite
  ordinary obstruction to strict one-sided residual descent. Common-root
  cancellation alone can increase the source.
- [[theory/models_computation/source_elimination/L12883_fixed_paired_bank_noncoverage/_index|L12883]] rules out every finite bank of concrete centered word
  pairs on a specified actual source family, even with independent
  clocks, arbitrary fixed rational output ratios and isolated numerical
  mergers. Parameterized unbounded words and other original heads lie
  outside that obstruction.
- [[theory/models_computation/source_elimination/L12884_moving_center_rank_failure/_index|L12884]] shows why unrestricted changing rational centers do not
  give a well-founded rank, even with a terminating paid head.
- [[theory/models_computation/source_elimination/L12885_adjacent_paid_lifting/_index|L12885]] supplies exact adjacent and valuation clauses. Its
  uniform-overlap calculation bounds necessary even work but does not
  force the actual source to provide it.
- [[theory/models_computation/source_elimination/L12886_unbounded_paid_carry/_index|L12886]] refutes a uniform synchronous carry bound with actual
  terminating inputs. Its separate terminal-head tests fail only for
  the stated restricted forward policies; the full bank pays their
  original sources immediately.
- [[theory/models_computation/source_elimination/L12887_original_bank_separation/_index|L12887]] pays the specified t=7429 original by a different
  originally smaller head using OOE. A distinct t*=7429+2^2048 shares
  the tested binary trace but has no smaller predecessor at clock zero.
  The complete inverse search through source and head depths 16 also
  misses t*, with exactly that finite scope.

[[theory/models_computation/source_elimination/L13047_guarded_original_merger/_index|A later native merger pays that same t* original]]
with the originally smaller power p=2^(N-1)-1. Its complete clocks are
N+7368 and N+7358; the certificate extends to every positive t in the
specified class modulo 2^3417. Thus t* is not an unpaid original. Its
clock-zero and early-word exclusions remain useful restricted tests.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/traces|The ordinary entrance and exact two-clock traces]]
retain 26 source-decreasing centered junctions. The local adjacent state
at clocks 310/310 also has the noncentered source decrease OE to clock
312. These facts do not force another decreasing block at every boundary.
In particular the t=7429 trace is already covered by the full original
bank; its selected-head failures are not evidence of unpaid acquisition.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/signature_controls|The signature controls and exact terminal-head test]]
separate zero residual, rational crossing, integer descent and actual
payment. The complete finite checks have their own
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/evidence/_index|portable evidence entry point]].

## Failure assessment and next construction

The failed selectors are strict one-sided residual minimization,
bounded concrete pair banks, unrestricted rational recentering, bounded
carry, and the specified valuation packets using one paid head. A
coordinated residual repair reaches an adjacent state, but cannot be
made into a universal theorem by extending its finite search horizon.
Allowing the full smaller-original bank succeeds on the restricted
counterfamilies and on t=7429. It changes the live question to original
price acquisition at a source-dependent cut.

The next construction is an inverse bank with variable word length and
source-dependent cut selection. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/_index|numerical-carry extension retains the exact word language and full original price]].
Its calibrated donor has a nonpower original coefficient and a nonzero
numerical defect. The extension disproves convex carry substitution,
computes complete even-budget minima, and excludes every genuinely
separated two-even-block payer with first even length at most four
on the specified forced source segment of t*. This last conclusion
uses a finite terminal-exponent reduction, not a length cutoff.

A useful new theorem must force some paid original into the exact
language at some source cut, or force a correct integer source decrease.
Joint numerical-shadow and price selection for arbitrary originals remains
open beyond the excluded terminal repairs and the successful later-merger
cylinder. At late
cuts the lower bound in [[theory/models_computation/source_elimination/L12887_original_bank_separation/_index|L12887]] charges total odd letters from
the original, not additional letters after an already retained prefix.
No bound on carry size, terminal-head time, or a finite word catalogue
currently supplies this selection theorem.

## Controls and integrality

The primitive arithmetic exists for 3x-1 and 5x+1 as well. Their actual
cycles defeat sign crossing and rational-rank shortcuts; H9 itself fails
even with terminating paid inputs. Successful clauses use the exact
3x+1 constants and native congruences. Ordinary integrality enters the
residual, parity and inverse-divisibility tests, finite valuations,
well-founded source rank and strong induction on one fixed original.
No density statement, rational orbit or changing finite realizer replaces
that original. The two huge examples are distinct individually specified
ordinary integers, not a single infinite 2-adic counterexample.
