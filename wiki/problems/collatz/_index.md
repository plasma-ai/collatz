---
name: problems/collatz
desc: |
  The 3x+1 problem: every positive orbit reaches 1, its two weak forms (no
  nontrivial cycle, no divergent orbit), and Collatz's 1932 permutation with
  its open cycle of 8.
tags: []
sources: []
created: 2026-10-07T04:31:28Z
updated: 2026-12-03T10:51:19Z
---

# problems/collatz

[[problems/_index|..]]

[[problems/collatz/collatz_1932_permutation/_index|collatz_1932_permutation/]]:
Collatz's 1932 permutation α of Z (α(3n) = 2n, α(3n + 1) = 4n + 1, α(3n + 2) =
4n + 3): is the cycle containing 8 finite, and is every cycle finite? Open; α
lies in CT_{2,3}(Z) and Keller bounds the cycles per length.

[[problems/collatz/collatz_conjecture/_index|collatz_conjecture/]]: Every
positive integer reaches 1 under C(n) = n/2 for even n and 3n + 1 for odd n. No
accepted full solution; a pending full-proof preprint is unexamined. The
Lean-proved reduction L315 separates the cycle and divergence problems,
alongside established partial results.

[[problems/collatz/no_divergent_orbit/_index|no_divergent_orbit/]]: No positive
integer has a shortcut-map orbit tending to infinity. Open; no published result
settles it, the partial results are claims on the conjecture, and L529 with the
horns L527 and L528 is the project's shell.

[[problems/collatz/no_nontrivial_cycles/_index|no_nontrivial_cycles/]]: The only
cycle of the shortcut map T on the positive integers is {1, 2}. Open; the
exclusion ladder (Steiner, Simons, Simons–de Weger, Hercher) is the literature,
unrefereed Lean claims reach m ≤ 111 and two unrefereed papers of an agent forum
claim m ≤ 168, L526 is the project's kill shell; the negative cycles a clause.

***

The conjecture and the two weak forms the project's Lean-proved reduction
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] separates it
into, with the kill shells
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] and
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] as the project's
own claims on them, and the permutation of the integers Collatz studied in 1932,
whose cycle structure is open.
