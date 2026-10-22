---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/evidence
desc: |
  Exact replay of primitive and raw order bases, the literal low-collision
  jump windows at levels 569 and 570, and their factor-16 growth-law
  counterexample. Includes full generators and content certificates.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T11:28:41Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/evidence/main.py|main.py]]: ...

***

The [owner's argument](../_index.md) specifies the recurrence and the
finite assertion refuted. `assets/qualifying_pg.json.gz` holds the
literal sign coefficients, both endpoint pairs, raw normalization
contents, exact primitive update data, and eligibility certificates.
Its large size comes from retaining complete integer polynomials.
No hash or cached success is used to certify them.

`main.py` recomputes the objects and checks the mathematical identities
using `util/primitive.py`. The default run checks the raw recurrence
through order 1711 as well as the primitive one; `--quick` retains all
counterexample checks but reduces the stated implementation controls.
Run the command on the owner page from the repository root. The
computation uses exact integers and prime-field ranks, one thread,
and writes nothing. Its expected full runtime is under a minute.

The four minimal-complexity certificates compare the ranks of each
recurrence system with its augmented matrix at lengths L and L-1.
Consistency at L and inconsistency at L-1 establish the jump
profile independently of Berlekamp–Massey. Direct window ranks
establish full rank and nontrapping independently of Lemma J.
Order, both degree conditions, primitive gcds and a monomial
determinant certify the displayed rational spanning family under
the owner's proved module argument.

The window scores are certified by complete signed-run scans and
the exact inequality `243^250>2^1981`, not floating-point logarithms.
Every failed obligation exits nonzero, including under `python -O`.
The finite product gives no asymptotic selector or lower bound on
all possible integral witnesses.
