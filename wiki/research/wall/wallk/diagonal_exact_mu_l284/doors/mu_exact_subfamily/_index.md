---
name: research/wall/wallk/diagonal_exact_mu_l284/doors/mu_exact_subfamily
desc: |
  Dormant mu-exact sub-family program: find further cell families
  where mu_c(r, E) is a closed form rather than a table entry, with
  the c = -1 diagonal as first member. One budget unit off the
  diagonal the composition count already fails (r words at
  E = r + 1), and off the diagonal the signs' minima split (11 vs 7
  at the (2, 10) cell); a second exact member needs new structure.
  Nothing wrong with the route; nobody has pushed.
tags: []
sources: []
status: dormant
created: 2026-07-23T22:20:00Z
updated: 2026-10-07T21:16:46Z
---

# research/wall/wallk/diagonal_exact_mu_l284/doors/mu_exact_subfamily

[[research/wall/wallk/diagonal_exact_mu_l284/doors/_index|..]]

***

**Status: dormant.**

The diagonal is the first member of a hoped-for sub-family: cell
families of the census where the minimum rho is a formula in r
rather than a computed table entry. What made the diagonal exact is
the composition count -- E = r forces every letter to its floor,
leaving one word -- plus the 1-loop realization; the rung identity
then extends the formula along r for free.

What is unbuilt: any second member. Natural candidates are the
near-diagonal bands E = r + k at fixed small k (where the cell is a
polynomial number of compositions and realization thins them), the
maximal-budget edge of the defined window at fixed r, and images of
the diagonal under the exact word-extension ladders (append and
prepend act on cells, and the diagonal's rung is the depth-floor
case of the channel append recursion of
[[theory/wall/wallk/L263_ola3_termwise_identification/_index|L263]]). The
obstruction is
real: off the diagonal the minima split by sign -- already at depth 2
the (2, 10) cell has mu_- = 11 vs mu_+ = 7, distinct witness words --
so any off-diagonal closed form must carry the sign explicitly rather
than transport it. Nothing is wrong with the route; nobody has pushed
it.
