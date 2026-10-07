---
name: krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2
title: 'Theorem 2.2: exponential bounds from a feasible linear program'
desc: |
  Theorem 2.2 of the held 2002 preprint: a feasible LNT_k(lambda)
  solution gives a normalized exponential bound for phi_k^m on the
  paper's m = 2 mod 3 classes. Printed definition and LP index
  conflicts remain explicit; proofs and numerical feasibility are unverified.
tags: []
sources:
- I. Krasikov and J. C. Lagarias, Bounds for the 3x+1 Problem using Difference Inequalities, arXiv:math/0205002v1 (30 April 2002), Theorem 2.2, pp. 3-5.
created: 2026-09-11T00:00:00Z
updated: 2026-10-07T19:32:55Z
---

# Theorem 2.2: exponential bounds from a feasible linear program

[[krasikov_lagarias_2003_bounds_difference_inequalities/_index|Source identity and bounded reading coverage]]

***

## Statement and location

Theorem 2.2 is on **printed page 5, PDF file page 5** of the held
arXiv:math/0205002v1 preprint dated April 30, 2002. Its definitions are on
printed/file pages 3–5. The journal edition has not been compared.

The system is introduced for integers `k >= 2`. The paper's notation is

    [3^k] = {m mod 3^k : m = 2 mod 3}.                         (2.2)

In particular, `[3^k]` does not mean all classes not divisible by three.
For `1 <= lambda <= 2`, suppose the source's linear program
`LNT_k(lambda)` has a feasible solution with principal variables
`{c_k^m : m in [3^k]}`. Then, for every `m in [3^k]` and every real
`y >= 0`, Theorem 2.2 states

    phi_k^m(y) >= Delta_1 c_k^m lambda^y,                      (2.16)

where

    Delta_1 = 1 / (4 max{c_k^m : m in [3^k]}).                (2.17)

These are the source's conclusion and parameter endpoints, including
`lambda = 1` and `y = 0`. No optimum is required: the hypothesis is
feasibility for the chosen parameter and principal variables. The
contextual `k >= 2` restriction comes from the system's introduction,
not a separate quantifier printed in the theorem sentence.

**Textual limitation.** The held preprint has conflicting indices in the
phi definition and LP constraints. The conditional theorem above names
the source's program; this page does not certify a silently corrected
program. The literal discrepancies and the local contextual reading are
separated below. A fully reconciled LP specification remains unresolved
by this extraction.

## Counting and residue conventions

On positive integers use the shortcut map `T(n) = n/2` for even `n` and
`T(n) = (3n+1)/2` for odd `n` (title/file page 1). Write `T^j` for its
`j`-fold iterate, with `T^0` the identity. Page 3 defines, for a target
`a` not divisible by three and `x >= 1`,

    pi_a(x) = #{n : 1 <= n <= x, some T^j(n) = a},

    pi*_a(x) = #{n : n <= x, some T^j(n) = a,
                    T^i(n) <= x for every 0 <= i <= j}.

The counts use integer starting values in the positive-integer iteration
setting; `x` is a real bound and the iteration indices are nonnegative
integers. The second printed display omits `1 <= n`; interpreting it in
the same positive-integer setting is an explicit notation convention
here. The extra condition bounds the whole path up to the target, not
just its endpoints. The source records `pi*_a(x) <= pi_a(x)`.

For a residue class `m mod 3^k` not divisible by three and `y >= 0`,
a contextual reading indicated by the surrounding sentences on page 3 is

    phi_k^m(y) = inf{pi*_a(2^y a) : a = m mod 3^k,
                                  a not in a T-cycle}.

Here `a` ranges over positive targets. **The display itself prints
`a = m mod 3^j`, with `j` instead of `k`.** The sentences immediately
before and after it use `3^k`. The displayed formula above is therefore
an explicitly contextual reading, not a verbatim transcription of that
index. The source asserts that each class has a target outside a cycle;
that existence assertion is not proved here. The infimum excludes cycle
targets, rather than merely excluding the cycle containing 1.

The source records positivity `phi_k^m(y) >= 1`, nondecrease in `y`, and
the three-lift minimum relation (P1)–(P3). Its display (2.1) reads

    phi_k^m(y) = phi_k^(2m)(y-1) if m = 1 mod 3.              (2.1)

This is recorded as a source relation only; the function was defined
for `y >= 0`, so this extraction does not extend it to negative arguments
or use (2.1) to assert a bound for all `y >= 0` in the other residue
classes. The following prose prints “for y ≡ 2 (mod 3)”; the explicit
residue-set definition (2.2) instead restricts `m`.

## Difference system and linear program

Write `alpha = log_2 3`. Proposition 2.1 on printed/file page 3 gives the
source difference system `I_k`, for `k >= 2` and `y >= 2`:

```text
m = 2 mod 9: phi_k^m(y) >= phi_k^(4m)(y-2)
                          + phi_(k-1)^((4m-2)/3)(y+alpha-2).  (2.3)
m = 5 mod 9: phi_k^m(y) >= phi_k^(4m)(y-2).                    (2.4)
m = 8 mod 9: phi_k^m(y) >= phi_k^(4m)(y-2)
                          + phi_(k-1)^((2m-1)/3)(y+alpha-1).  (2.5)
```

The lower-level functions are defined by the three-lift minimum

    phi_(k-1)^m(y) = min{phi_k^m(y), phi_k^(m+3^(k-1))(y),
                        phi_k^(m+2*3^(k-1))(y)}.                 (2.6)

This records the source system used to define the LP; it is not a proof
of Proposition 2.1. Congruence superscripts index classes at the level
of the variable. The source calls a shifted argument `y+beta` advanced
when `beta >= 0` and retarded when `beta < 0` (page 4).

On printed/file pages 4–5, `LNT_k(lambda)` has principal variables
`c_k^m` for `m in [3^k]`, auxiliary variables `c_(k-1)^r` for
`r in [3^(k-1)]`, and objective variable `C_k^max`. Its objective is
to minimize `C_k^max`, display (2.7). The first constraints are:

```text
(L0)  1 <= c_k^m <= C_k^max       for every m in [3^k].    (2.8)

(L1)  c_k^m <= c_k^(4m) lambda^(-2)
               + c_(k-1)^((4m-2)/3) lambda^(alpha-2)
                                  when m = 2 mod 9.      (2.9)

(L2)  c_k^m <= c_k^(4m) lambda^(-2)
                                  when m = 5 mod 9.      (2.10)

(L3)  c_k^m <= c_k^(4m) lambda^(-2)
               + c_(k-1)^((2m-1)/3) lambda^(alpha-1)
                                  when m = 8 mod 9.      (2.11)
```

In (L1)–(L3), `m` ranges over the indicated subset of `[3^k]`.
The literal remaining block on page 4 is headed
“(L4) For all m ∈ [3^k]” and reads

    c_(k-1)^m <= c_k^m,                                      (2.12)
    c_(k-1)^m <= c_k^(m+3^k),                                (2.13)
    c_(k-1)^m <= c_k^(m+2*3^k).                              (2.14)

Page 5 instead defines

    bar_c_(k-1)^r = min{c_k^r, c_k^(r+3^(k-1)),
                       c_k^(r+2*3^(k-1))},                   (2.15)

and states that the auxiliary variable is bounded above by this
minimum. Its auxiliary index set is `[3^(k-1)]`. Thus the adjacent
explanation and (2.15) suggest the three constraints

    c_(k-1)^r <= c_k^(r+j*3^(k-1))
        for r in [3^(k-1)] and j in {0,1,2}.

**This last display is a contextual reconstruction of the three-lift
reading, not the literal (L4) block.** The difference in index set and
shifts is preserved here; no external erratum or journal comparison
settles it in this extraction. Page 5 also labels the LP constraints
“(D4)” and “(D1)-(D3)” in its explanation, whereas page 4 uses L labels.

The page-5 discussion imposes no lower bounds on auxiliary variables.
It asserts that a feasible solution can keep its principal variables
and take auxiliary variables equal to the minima (2.15), all at least
1. It also asserts that a feasible solution can be rescaled to
`min{c_k^m} = 1` while decreasing `C_max`, so that any optimum has
`min{c_k^m} = 1`. These are source assertions about the named program,
not additional author proofs or requirements that the input solution
already be optimal or have auxiliary variables at their maxima.

The denominator in (2.17) uses the actual maximum of the chosen
principal variables. `C_k^max` is an upper bound on that maximum by
(L0). A printed numerical value of the objective is not, by itself, an
exact feasible-point certificate.

## Consumer translation and limits

[[../wiki/theory/g2_divergence/b1/L83_asymptotic_size_floor/_proof|L83's source-use discussion]]
substitutes `x = 2^y a` and uses (L0) to write a scale-free target bound.
With the contextual phi reading above, its direct source domain is a
non-cycle target `a = 2 mod 3`, at `k >= 2`:

    pi*_a(x) >= (1/(4 C_k^max)) (x/a)^(log_2 lambda), x >= a.

This is the consumer's substitution and coefficient weakening, not the
wording of Theorem 2.2. It retains the feasible-solution hypothesis,
the cycle exclusion and the textual qualification on the program.
A statement covering every non-cycle target with `3` not dividing `a`
requires a separate residue-class bridge; it is not a literal clause of
Theorem 2.2. L83's source-use discussion describes its application target
as `a = 2 mod 3`; that target construction and the rest of L83's
proof are not audited here. Even targets within `a = 2 mod 3` are not
excluded. The general-target asymptotic result, including cycle
targets, is separately [[krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Theorem 6.1]].

The [[krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Table 2 support record]]
provides the reported `k = 11` numerical data, whose feasibility remains
numeric-LP grade. The [[../wiki/research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification/_index|exact-LP certification door]]
is a separate open obligation. This extraction constructs no witness,
solves no LP and establishes no new Collatz application.

## Proof pointer and read status

The proof is headed “Proof of Theorem 2.2” on printed/file page 15.
It names Theorems 3.2, 4.1 and 5.1; the roadmap spans pages 5–6 and
Sections 3–5. These are dependency and proof-location pointers only.
Their proofs and the whole statements of those three theorems are not
verified by this extraction.

**Read status: claims checked**, limited to Theorem 2.2's explicit
hypotheses and conclusion (2.16)–(2.17) and the literal definitions and
LP text on pages 3–5, whose printed conflicts are recorded above; the
proof is unread. Theorem 2.2's explicit hypotheses and conclusion
(2.16)–(2.17), the literal definitions/LP text on pages 3–5, and the
discrepancies above have been compared clause by clause with page images.
The map convention was checked on file page 1. The source assertions
and contextual readings are identified separately; a fully reconciled
program and any general-target bridge remain outside that coverage. No
source proof, LP feasibility or independently accepted extraction is
claimed here.
The older [[../wiki/theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83 standing account]]
records a literature-interface audit of its imported statement and
constants. That existing record remains about its original import; no
independent coverage of this new extraction or resolution of the printed
conflicts is claimed here.

The [[krasikov_lagarias_2003_bounds_difference_inequalities/evidence/verify/theorem_2_2_table_2/_index|retained scoped source-fidelity review]]
records PASS for the text of 2026-09-11. That pin excludes this filing link and
later metadata; the verdict grants no source or consumer proof, numerical or LP
certificate, or tier award.
