---
name: theory/wall/chains/L216_direction_b_confinement/_proof
desc: |
  Proof of L216 (Direction-B confinement): Lemmas O and U by
  termwise word arithmetic on rho's formula; Lemma P by reducing
  tower level 0 mod 3; the sharpened floor from parity against the
  odd bound delta_3(r); D2 by Lemma U at r = 2, Dbar by the
  all-ones prefix bound, Dnvh immediately; D46/D48 by intersecting
  the odd + mod-81 lattice with the two windows.
tags: []
sources: []
created: 2026-07-23T20:50:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/chains/L216_direction_b_confinement/_proof

[[theory/wall/chains/L216_direction_b_confinement/_index|..]]

***

Notation as on the claim page; the tower is
[[theory/wall/chains/L212_chain_structure_theorem/_index|L212]] Theorem T; the
blocked split, Corollary B, and its lattice remark are
[[theory/wall/chains/L213_last_letter_shift/_index|L213]].

**Lemma O.** In rho = sum_i 3^{r-1-i} 2^{E_{i-1}} the i = 0 term is
3^{r-1} 2^0 (odd; E_{-1} = 0), and every other term has
E_{i-1} >= 1, hence is even. QED.

**Lemma P.** Tower level 0 reads 2^E == c rho (mod 3^r); reduce
mod 3. In rho only the i = r - 1 term survives mod 3
(3^{r-1-i} == 0 for i < r - 1), giving rho == 2^{E_{r-2}} (mod 3),
so (-1)^E == c (-1)^{E_{r-2}}, i.e. (-1)^{e_{r-1}} = c. At r = 1,
E_{r-2} = E_{-1} = 0 and the same congruence reads (-1)^E = c --
consistent, since there e_{r-1} = E. So the last letter is even
exactly at c = +1 and odd exactly at c = -1. QED.

**Lemma U.** After position i - 1 there remain r - i letters, each
>= 1, so E_{i-1} <= E - (r - i). Termwise,
rho <= sum_i 3^{r-1-i} 2^{E-r+i} = 2^{E-r} sum_i 3^{r-1-i} 2^i
= 2^{E-r} bar_3(r). The class bound follows at the minimizer. QED.

**Sharpened floor.** A blocked chain of (r, E + delta_3(r), +1) has
e_{r-1} <= delta_3(r) ([[theory/wall/chains/L213_last_letter_shift/_index|L213]])
and e_{r-1} even (Lemma P at c = +1), while delta_3(r) = 3^{r-1} is
odd: so e_{r-1} <= delta_3(r) - 1, hence
E_{r-2} = (E + delta_3(r)) - e_{r-1} >= E + 1, and the i = r - 1
term of rho's formula alone gives rho* >= 2^{E_{r-2}} >= 2^{E+1}.
QED.

**Theorem D2.** r = 1: no blocked chains exist
([[theory/wall/chains/L213_last_letter_shift/_index|L213]] Theorem S.3). r = 2:
Lemma U gives mu_-(2, E) <= 2^{E-2} bar_3(2) = 5 * 2^{E-2}
< 2^{E+1} <= rho* for every blocked chain. QED.

**Theorem Dbar.** Every word has E_{i-1} >= i termwise, so
rho* >= (bar_3(r) - 2^{r-1}) + 2^{E_{r-2}} (replace only the last
term by its actual value). An undercut rho* < bar_3(r) = mu_- would
force 2^{E_{r-2}} < 2^{r-1}, i.e. E_{r-2} <= r - 2; but blockedness
forces E_{r-2} >= E + 1 >= r + 1. Contradiction. *Consequence.* On
every bar-attaining -1 class,
mu_+(r, E + delta_3(r)) = mu_-(r, E) = bar_3(r):
"<=" is [[theory/wall/chains/L213_last_letter_shift/_index|L213]] Theorem S.1;
">=" because unblocked chains of the partner descend
rho-preservingly (so are >= mu_-) and blocked ones cannot undercut
the bar (just proved). QED.

**Theorem Dnvh.** rho* >= 2^{E+1} >= mu_-(r, E). QED.

**Theorem D46/D48.** The census (finite: the extended-cap
enumeration) shows the only very-high non-bar -1 classes in caps
are (4, 6) with mu_- = 179 and (4, 8) with mu_- = 635. A candidate
undercut rho* lies in [2^{E+1}, mu_-), is odd (Lemma O), and
satisfies rho* == 2^{E + delta_3(4)} == -2^E (mod 3^4) (the
completion congruence at the +1 partner plus
[[theory/wall/chains/L213_last_letter_shift/_index|L213]] Lemma L(ii), as in
Corollary B's lattice remark). At (4, 6): -2^6 == 17 (mod 81), and
the members of that class nearest the window [128, 179) are 98 and
179 -- neither lies in it: empty. At (4, 8): -2^8 == 68 (mod 81),
and the only member of 68 mod 81 in [512, 635) is 554 -- even,
excluded by Lemma O: empty. QED.

**Corollary.** Within the extended caps every realized -1 class is
closed by D2, Dbar, Dnvh, or D46/D48 (the machine census assigns
each of the 113 classes its theorem: 37 + 4 + 70 + 2), so C2'b
holds in full on the capped range by theorem. The open residual is
exactly the very-high non-bar classes at r >= 3 beyond the caps:
by Lemma U such a class needs
2^{E+1} < mu_- <= 2^{E-r} bar_3(r), and the band
(2, (3/2)^r (1 - (2/3)^r)] for mu_-/2^E is nonempty only when
bar_3(r) > 2^{r+1}, i.e. r >= 3. C2'b as posed remains open. QED.
