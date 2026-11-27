---
name: theory/g0_cycles/L2571_atomic_native_literal_descents/_proof
desc: "Full-modulus carry matching selects exact finite targets, including a four-source-phase closed cancellation and a coprime descent."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2571_atomic_native_literal_descents/_proof

***

Fix a literal source w with native conductor q. For a requested q0|q set
R=|2^A-m^K|/gcd(|2^A-m^K|,|b|q0). The closed target belongs to the q0-grid
exactly when its binary carry is zero modulo R. This equivalence follows
directly by reducing b C/(2^A-m^K) and keeps every prime power.

For a split into binary words L,V at length t, with V of weight k_V,

    C(LV)=m^k_V C(L)+2^t C(V).

Enumerate all half words, group right halves by weight and carry modulo R,
and match C(V)=-m^k_V 2^(-t)C(L) mod R. The inverse exists because R is odd.
Every length-A weight-K word has exactly one such split, so this search is
complete. Only after a match does it reconstruct all phases and test native
admission, positivity, nontriviality and primitive rank against the original
source. A target word or numerator is never an input to selection.

The exact input cells and complete lists of lower target words are retained
in `wiki/research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/assets/cells.json`.
The checker recomputes them and independently uses positive exponent
compositions on the small controls. The rational test family is
w_r=(1^(5r-3),2,3,3r-2), of counts (5r,8r).

| Source and requested grid | R | admitted classes | lower classes |
| --- | ---: | ---: | ---: |
| w_3, q0=13 | 186793 | 8 | 8 |
| w_3, q0=1 | 2428309 | 0 | 0 |
| 11311213, q0=233 | 7 | 15 | 1 |
| w_2, q0=13 | 499 | 7 | 7 |
| w_4, q0=13 | 62167915 | 7 | 7 |
| 3x-1 through 5 | 1 | 1 | 0 |
| 3x-1 through 17 | 139 | 1 | 0 |
| 5x+1 through 13 | 3 | 2 | 1 |
| 5x+1 through 17 | 3 | 2 | 0 |
| offset 59, word 111115 | 5 | 6 | 5 |
| offset 59, word 121213 | 5 | 6 | 0 |
| offset 59, word 13211251147 | 4546751 | 1 | 0 |
| offset 31, word 312231413111 | 253457 | 1 | 0 |

Negative 3x+1 conjugates fail the positive-target guard. The native
conductor-13 fifteen-cycle is also an input cell: its first strict move
needs two exchanges. All sources and full moduli are explicit in the assets.

For aligned binary words let h_(i+1)-h_i=target_bit_i-source_bit_i. Equal
counts close h. Minimize max h-min h over relative cyclic rotations to
define the flux width. Separately minimize half the Hamming distance to
define exchange support; these two minima need not have the same alignment.
The retained cell has 80 admitted binary words in its eight classes. The
fifteen-cycle has minimum width three and six changed bits; each five-cycle
has minimum width four. For w_2 all seven lower classes have width three;
for w_4 all seven have width six. The latter source has conductor 808182895
and maximum 4234214322527/808182895. Thus a fixed width-three rational
cancellation rule fails even where lower targets exist.

The atomic algorithm enumerates all simultaneous exchanges up to its stated
support, rejects any new conductor not dividing the current conductor,
and takes the least primitive rank (breaking ties by the word). It always
requires rank below the current and original primitive ranks. A retained
factor guard additionally requires the new conductor to be comparable with
the desired grid denominator by divisibility. After an accepted shorter
cycle, the primitive-aware version searches from its primitive word.
This normalization changes the next move neighborhood, not the rank.

The retained source's single-exchange greedy path has four strict steps to
v=(1,2,1,2,2), with phases (319,485,367,557,421)/13. Its complete closed
four-source-phase certificate is
[[theory/g0_cycles/L2569_periodic_affine_phase_certificates/_index|L2569's second witness]].
For w_4, unguarded greedy descent discards the factor 13 and stops after six
steps at period twenty, conductor 12433583, maximum 770799631/12433583.
The factor guard and primitive normalization repair this test: single moves
take seven steps, double moves four, both ending at maximum 557/13. From
the native thirteen-conductor fifteen-cycle, double moves take two steps
to the same five-cycle. The eight-source takes one double move to
12121222, with phases (1907,2977,2291,3553,2723,4201,3209,2465)/233.

**Dependency roles.** [[theory/g0_cycles/L2569_periodic_affine_phase_certificates/_index|L2569]]
certifies the selected target using actual source phases and both incident
equations. [[theory/g0_cycles/L2572_native_cyclic_edit_support/_index|L2572]]
supplies the necessary support bound used by the adaptive variant. That
variant chooses the least exchange support among all exact admitted lower
targets and gives minimum supports three, two and six on w_3, the
eight-source and w_4 respectively. It still permits an empty output.

The same atomic rule takes the 5x+1 through-13 cycle to the through-17
cycle and raw offset-59 six-cycle to its least six-cycle. The other declared
least controls have no strict output in their same-count cells. The
offset-59 eleven-cycle has lower-period targets at different counts despite
its empty same-count lower cell. This prevents inferring complete rank
coverage from a same-count search. Nothing here proves a second admitted
word in an arbitrary ordinary cell.
