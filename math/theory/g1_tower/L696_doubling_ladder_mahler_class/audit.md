---
name: theory/g1_tower/L696_doubling_ladder_mahler_class/audit
title: Adversarial audit of the doubled-pair candidate
desc: |
  Refutation-first author audit of the doubled-pair candidate: the
  p-adic/real-value fallacy found and excluded, denominator clearing,
  valuation and height legs, H1 quantifiers, sub-criticality, and the
  sign-site mutation controls.
tags: []
sources: []
created: 2026-07-31T21:55:48Z
updated: 2026-07-31T21:55:48Z
---

# Adversarial audit of the doubled-pair candidate

[[theory/g1_tower/L696_doubling_ladder_mahler_class/_index|..]]

***

**Verdict of this author-side audit:** the proof in `_proof.md` remains
author-recorded tier-0 work awaiting independent adversarial verification. No
fatal gap was found. The audit is refutation-first and records the exact checks
actually performed; it earns no verification tier.

## Short dependency chain

1. The run schedule gives explicit starts, one-counts, and anchor scores.
2. Those scores give an exact eventual pd inventory and clearance tending to
   infinity (H1), while the deficit proxy tends to positive infinity
   (sub-criticality) and the zero count is logarithmic (DIV*).
3. Block telescoping converts the L601 per-one seed into a sum over zeros.
4. The paired exponents collapse that zero sum to
   `nu=-1/2-H(q)/(2q^2)`, where `H=x^2+2x^3+4H(x^2)`.
5. One explicit Pade remainder has order 9 and degree cost `11/2` per Mahler
   iterate.  Under rationality, it creates nonzero integers whose 2-adic
   divisibility grows with coefficient 9 and whose ordinary height grows with
   coefficient `(11/2)log_2(3)`.  The exact inequality `3^11<2^18` is the
   contradiction.

## Refutation attempts

### 1. Index shifts in the collapse

I re-derived the seed in two independent coordinate systems.

For run `i`, direct summation over its ones gives

`2^(p_i) 3^(-K_i) (1-(2/3)^d_i)`.

The next run starts one place after the preceding zero, so telescoping gives
`nu=-1-sum_i 2^(z_i)3^(-S_i)`.  Substitution of

`S_(2m+1)=D(3*2^m-2)` and `S_(2m+2)=D(4*2^m-2)`

gives `-1-q^-2(F(q^3)+2F(q^4))`.  Applying
`F(q^2)=q^2+4F(q^4)` gives the displayed one-value identity.  The executable
battery compares five independently assembled residues (carry recurrence,
per-one series, per-zero series, the original two-F collapse, and the reduced
one-H collapse) at 1536 bits for
`D in {1,2,3,5,8,13}`.

Result: no mismatch.  Mutation of the pair coefficient and an off-schedule
run each produce an explicit first differing bit.

### 2. The p-adic/real-value fallacy

A tempting but invalid proof bounds the rationality-assumption tail by the
ordinary real tail.  Equality of the 2-adic series to a rational does **not**
identify that rational with the real sum of the same series.  That argument was
discarded.

The retained proof uses the real place only to bound the finite rational
coefficients `B(q_n)`, `A(q_n)`, and `U_n`.  It never identifies the p-adic
value `H(q_n)` with its real-series value.  This is why (17) in `_proof.md`
bounds the integer through its defining finite expression, not through a real
tail.  This was the highest-risk logical point and survives the audit.

### 3. Incomplete denominator clearing

The possible `q`-exponents are enumerated rather than estimated:

- `B(q_n)`: at most `4*2^n`;
- `U_n`: at most `3*2^(n-1)`;
- their product: exactly `11*2^(n-1)`;
- `4^n A(q_n)`: at most `4*2^n`.

Since `q=2^D/3^D`, multiplication by `3^(11D2^(n-1))` clears all and only an
odd-prime denominator; it does not alter the 2-adic valuation.  The battery
enumerates the monomial exponents for `n=1,...,14` and reaches the exact
maximum every time.

### 4. Cancellation of the Pade leading term

Formal multiplication gives coefficients zero through degree 8 and coefficient
32 at degree 9.  All later coefficients are integers.  At
`v_2(q_n)=D2^n>5`, the leading term has valuation `5+9D2^n`, while any later
term has valuation at least `10D2^n`; hence cancellation is impossible.  The
battery independently evaluates the remainder modulo `2^4096` and recovers the
exact predicted valuation on 19 `(D,n)` cells.

### 5. Height bound accidentally using the desired equality at the real place

Under the 2-adic rationality assumption `H(q)=a/b`, the integer is defined by
the finite rational expression

`3^E (aB(q_n)-bB(q_n)U_n-b4^nA(q_n))`.

At the real place `q_n in (0,1)`, coefficient lengths give `|B|<=27`,
`|A|<=41`, and the **finite positive** `U_n` are bounded by a convergent real
series.  Thus the height bound is independent of any assertion about the real
value of `H(q)`.  No circularity was found.

### 6. Margin sign

The asymptotic comparison is

`9D2^n` versus `11D2^(n-1) log_2(3)`.

After multiplying by two, the required sign is `18>11log_2(3)`, exactly
`2^18>3^11`; the integers are `262144>177147`.  No floating-point comparison
is used.

### 7. H1 weakened to an unbounded subsequence

The score audit gives all eventual pd times, not just first anchors.  A pd time
at offset `j` of a first run satisfies `5j<=d_m+4`, so every such depth is at
least `d_m-floor((d_m+4)/5)`.  Second runs and both zeros are excluded by
explicit score gaps.  Therefore **every** sufficiently late pd time is deep.
The finite cases `d_m<=2` are outside the eventual quantifier.  Positionwise
suffix-max computation agrees on 50,000+ audited positions across the parameter
grid (the report records per-grid counts).

### 8. The class accidentally lies in banked R2 ground

The exact lower bounds for both runs tend to `+infinity` already for
`delta_hat`; the bridge has `delta>=delta_hat`.  Any one-subwindow inside a run
has deficit at least the maximal-run deficit plus its start offset.  Hence
`-delta` tends to negative infinity, the opposite side from R2's
super-critical predicate.  The finite battery computes both `delta_hat` and
the exact `Lambda=3^O+C` deficit through eleven pairs for five values of `D`.

### 9. Sign-blindness

Deleting the odd-branch `+1` rebuilds the carry as zero and the functional
equation as the homogeneous `H=4H(x^2)`, whose analytic solution is zero.  The
nonzero Pade remainder then fails.  This mutation changes the object rather
than merely changing an expected constant, and the report names the failed
predicate.  Thus the proof spends the sign-site.

## Literature audit

The proof consumes no external Mahler-value theorem.  The literature survey was
used only to bound novelty claims:

- [[../library/nishioka_1996_lnm1631/_index|Kumiko Nishioka, *Mahler Functions and Transcendence*, LNM 1631 (Springer, 1996)]],
  is a general reference with separate chapters on one-variable,
  several-variable, and value algebraic-independence theory:
  <https://link.springer.com/book/10.1007/BFb0093672>.
- Nishioka's 1996 Tohoku paper states general algebraic-independence theorems
  for Mahler functions and values at algebraic points:
  <https://doi.org/10.2748/tmj/1178225412>.
- Adamczewski--Faverjon's primary survey/development records both the
  Loxton--van der Poorten several-variable lineage and a flaw in the general
  1982 argument, reinforcing that a page-level theorem import could not be
  made casually:
  <https://faverjon.perso.math.cnrs.fr/AdamczewskiFaverjon_MahlerFiniteAutomata.pdf>.

These are Archimedean/general reference frames, not warrants for the present
2-adic statement.  Searches for the exact functional equation
`H=x^2+2x^3+4H(x^2)` found no exact match; that is not evidence of novelty.
No novelty or priority claim is made.  The specialized proof is written
self-contained so its validity does not depend on that unresolved question.

## Executed checks

Run from this claim directory after filing:

```sh
python evidence/main.py evidence/output/report.json
```

The executed report records 16 checks and zero failures.  This is
computational support at the displayed finite ranges, not verification of the
quantified proof.

## Residual risks for the independent pass

1. Re-derive the zero-series telescope without consulting `_proof.md`.
2. Reconstruct the Pade pair from the order conditions and independently audit
   the coefficient 32.
3. Walk the integer-form denominator clearing term by term, including an even
   rational denominator `b`.
4. Check the interpretation of L601's positional H1 on an abstract word rather
   than an already integral orbit.
5. Search for an implicit use of the real value of a p-adic series; any such
   use would be fatal.
