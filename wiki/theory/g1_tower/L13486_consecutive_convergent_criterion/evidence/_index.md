---
name: theory/g1_tower/L13486_consecutive_convergent_criterion/evidence
desc: |
  Exact checks of the two-convergent criterion on integers that follow
  sampled windows: the window identity, the contact and cross
  determinant of the convergents, the bounds on the minor vector, the
  valuation and size of the cleared integer, three controls, and the
  table of the claim page.
tags: []
sources: []
created: 2026-11-29T09:02:13Z
updated: 2026-11-29T11:30:44Z
---

# theory/g1_tower/L13486_consecutive_convergent_criterion/evidence

[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|..]]

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/_index|verify/]]: Independent verification records for L13486: refutation_review/ holds
the fresh-context refutation-charge whole-claim review of the claim as
frozen on 2026-11-29 (verdict refutation-failed; grade pass, tier 1
asserted on its conditions), the record L13486's tier 1 cites.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/main.py

The full run takes about 25 seconds; `--quick` takes a few seconds and
uses fewer depths, shorter windows and a shorter table. Exit status 0
means every check passed.

The run builds positive integers that follow sampled windows of 16 to 96
blocks at depths 7 to 14, and iterates each T-orbit step by step to
confirm its parity word. The convergents are found from the matrix
`T_m` and its vector of minors: a degree m is tried only when `T_m`
has rank m, which clause (i) proves of every convergent degree, and
it is kept when the minor vector gives a coprime pair of degree m.
Integers, rationals and polynomials are exact; an inequality with a
logarithm is decided in ball arithmetic at 256 bits and counts only when
it is certain.

**What is checked.**

1. The window identity and the bounds `1 - u <= eta_N < 2`, at every N.
2. Clause (i) of [the claim](../_index.md): the exact contact `m + m'`
   and the monomial cross determinant of consecutive convergents; the
   contact of the last convergent.
3. Clause (ii) at four slopes: the size and the 2-adic bound of every
   coordinate of the minor vector, and the height below `ht(m)`.
4. Clause (iii), at `N = 2m+1` and at the least of the contact and n:
   the cleared integer is 0 or has the stated valuation, it has the
   stated size, and (A) never holds while it is not 0.
5. Clause (iv) on every instance, and the bound `eps < 1/100` at every
   depth from 7 to 60.
6. Three controls: the height bound fails without its spread term; the
   valuation bound fails one past the exact contact; two convergents
   that are not consecutive can have a cross determinant that is not a
   monomial.
7. The table of the claim page.

**What is not checked.** On the sampled orbits the cleared integer is
never 0 and (A) never holds, so the run meets no instance in which
clause (iii) forces the vanishing or clause (iv) excludes an integer:
it checks the inequalities of [the proof](../_proof.md) on true orbits,
and the clauses themselves rest on the proof. The rank statement of
clause (i) is not tested, since the search for convergents assumes it.
The run proves no general statement.
