---
name: theory/wall/wallk/L564_backward_walk_duality_certificates/_proof
desc: |
  Proof for L564: the left-extension pin and the walk inverse give the
  duality and the monotone-pruning completeness lemma; telescoping
  gives the stem carries 4^tau - 3^tau and the two off-stem closed
  forms 1 + 3^tau, 2 + 2*3^tau; the closed forms plus an exhaustive
  pruned enumeration to depth 56 give the census certificate for every
  tau >= 55 with 55 optimal.
tags: []
sources: []
created: 2026-07-27T12:31:08Z
updated: 2026-07-27T12:31:08Z
---

# theory/wall/wallk/L564_backward_walk_duality_certificates/_proof

[[theory/wall/wallk/L564_backward_walk_duality_certificates/_index|..]]

***

## The two recursions, and which letter each one peels

Both are consequences of the carry's splitting identity: for a prefix `u` and
suffix `s`,

```
c_{us} = 3^|s| c_u + 2^(A_u) c_s.
```

**Left extension (prepending).** Taking `u = (a)` a single letter, so `c_u = 1`
and `A_u = a`, gives `c_{as} = 3^|s| + 2^a c_s` and `A_{as} = a + A_s`, hence

```
gamma_{as} = 3^|s| 2^(-a-A_s) + c_s 2^(-A_s)  ==  gamma_s   (mod 3^|s|).
```

This is the **pin**: prepending a letter refines the class by one 3-adic digit
and leaves the coarser digits alone.

**Right extension (appending), which the walk inverts.** Taking `s = (a_tau)`
gives `c_w = 3 c_{w''} + 2^(A_{tau-1})` for `w = (w'', a_tau)`, hence

```
2^(a_tau) gamma_w == 3 gamma_{w''} + 1   (mod 3^tau),
gamma_{w''}      == (2^(a_tau) gamma_w - 1)/3   (mod 3^(tau-1)).
```

Integrality forces `2^(a_tau) gamma_w == 1 (mod 3)`; since `2 == -1 (mod 3)`,
`gamma_w == 1 (mod 3)` forces `a_tau` even and `gamma_w == 2 (mod 3)` forces
`a_tau` odd. On the binary alphabet this determines `a_tau` uniquely, and the
map is exactly `W`. So **the walk peels the LAST letter**, while the pin governs
the FIRST. The two directions are stated separately here because conflating
them is the natural error.

## (1) Duality

`gamma_w` is a unit modulo `3^tau`: only the `i = tau` summand of `c_w` survives
modulo 3, giving `c_w == 2^(A_{tau-1}) != 0 (mod 3)`. So the walk from `gamma_w`
is alive at the first step, and by the right-extension recursion its image is
`gamma_{w''}`, again a unit modulo `3^(tau-1)`; by induction the walk survives
`tau` steps and reads `a_tau, a_{tau-1}, ..., a_1`.

Conversely, let `z` modulo `3^tau` have a walk surviving `tau` steps and let
`w` be the reverse of its read letters. Each step's letter is forced by the
current class modulo 3, and reversing the recursion above reconstructs
`gamma_w == z`. Hence `gamma` is a bijection from `{1,2}^tau` onto the surviving
classes, and in particular there are exactly `2^tau` of them. The three lifts of
a surviving class modulo `3^(tau+1)` are `gamma_s + 3^tau v` for `v in {0,1,2}`;
by the pin, two of them are `gamma_{1s}` and `gamma_{2s}` and the third is dead.

## (2) Completeness of threshold pruning

By the pin, `rep_{3^(n+1)}(gamma_{as})` is a positive integer congruent to
`gamma_s` modulo `3^n`, so it is at least the least positive integer in that
class, namely `rep_{3^n}(gamma_s)`. Representatives are therefore nondecreasing
along left extension. Consequently, if a node's representative exceeds `Y` then
so does every descendant's, and discarding it discards no class with
representative at or below `Y`. A breadth- or depth-first enumeration that keeps
exactly the nodes with representative at most `Y` is **exhaustive** for that
threshold.

## (3) The stems and their off-stem extensions

For `w = 2^tau` (all letters 2), `A = 2 tau` and

```
(4 - 3) sum_{i=1..tau} 3^(tau-i) 4^(i-1) = 4^tau - 3^tau,
```

a telescoping sum, so `c_w = 4^tau - 3^tau` and
`gamma_w == 4^tau 2^(-2tau) == 1 (mod 3^tau)`.

For `w = 2^(tau-1) 1`, the right-extension recursion gives
`c_w = 3(4^(tau-1) - 3^(tau-1)) + 4^(tau-1) = 4^tau - 3^tau` with
`A = 2 tau - 1`, so `gamma_w == 4^tau 2^(1-2tau) == 2 (mod 3^tau)`.

Prepending a `1` to each: `c = 3^tau + 2(4^tau - 3^tau) = 2*4^tau - 3^tau`, with
`A = 2 tau + 1` in the first case and `A = 2 tau` in the second. Using
`2^(-m) == (-1)^m (mod 3)`,

```
gamma(1.2^tau)       == 1 - 2*3^tau == 1 + 3^tau        (mod 3^(tau+1)),
gamma(1.2^(tau-1)1)  == 2 -   3^tau == 2 + 2*3^tau      (mod 3^(tau+1)),
```

and both right-hand sides are already the least positive representatives.

## (4) The census certificate, for every tau

Fix `Y = 5*10^9`. Run the pruned enumeration of (2) to depth 56; it is
exhaustive by (2), and its printed table shows that at depth 55 and at depth 56
the retained set is exactly the two stems. Suppose the retained set at some
depth `d >= 55` is exactly the two stems. The candidates at depth `d+1` are the
four left extensions of those two words. Two are the stems `2^(d+1)` and
`2^d 1`, with representatives 1 and 2 by (3). The other two are
`1.2^d` and `1.2^(d-1)1`, with representatives `1 + 3^d` and `2 + 2*3^d` by (3);
since `3^21 = 10460353203 > Y` and `d >= 55 >= 21`, both exceed `Y`. So the retained
set at depth `d+1` is again exactly the two stems. By induction the retained set
is exactly the two stems at **every** depth `>= 55`, which is clause (4).

Optimality of 55 is the printed `tau = 54` row: the off-stem word
`122112112112211112221211212211112122112121212212111122` has representative
`971546410`, which is below `10^9` and hence below `5*10^9`. So no threshold
smaller than 55 works, for either constant.

## (5) The minima

At each depth the enumeration of (2) retains every class with representative at
most `Y`, so the minimum over any subset of the retained words is exact provided
the minimum found is itself at most `Y` — a pruned subtree can only hold larger
representatives. The evidence prints each minimum together with its word
witness and marks any depth where the value would exceed `Y`, so no reported
value rests on a pruned branch. The least positive odd member of a class is
`rep` when `rep` is odd and `rep + 3^tau` otherwise, since `3^tau` is odd; a
pruned word (`rep > Y`) therefore has least odd member exceeding `Y` in both
parities, so a tabulated odd minimum at most `Y` is exact over ALL off-stem
words, retained or pruned. The minimizer can carry an even `rep`: at `tau = 2`
the tabulated odd minimum is `13 = 4 + 3^2`, attained at the word `12` whose
representative is `4`.

The five depths where the drift restriction changes the answer
(`tau = 39, 40, 41, 42, 43`) are printed side by side with the unrestricted
minima, so the stratum's effect is visible rather than asserted.

## Evidence

[[theory/wall/wallk/L564_backward_walk_duality_certificates/evidence/_index|evidence]]
re-derives the end class from the summand rule, verifies the bijection by brute
force over every residue class, asserts the pin and the monotonicity on every
edge of the enumeration, prints the retained counts and all four per-depth
minima with witnesses, and rebuilds each deep witness and each closed form from
the definition alone.
