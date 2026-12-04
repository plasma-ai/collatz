---
name: theory/g2_divergence/L11328_literal_joint_potential/evidence
desc: "Exact original-source replays of literal joint charges, complete finite move components, and the initial-budget counterexample."
tags: []
sources: []
created: 2026-10-29T04:22:11Z
updated: 2026-12-04T04:00:12Z
---

# theory/g2_divergence/L11328_literal_joint_potential/evidence

[[theory/g2_divergence/L11328_literal_joint_potential/_index|..]]

[[theory/g2_divergence/L11328_literal_joint_potential/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11328_literal_joint_potential/evidence/main.py
```

The entry point uses integer and rational arithmetic for every acceptance
condition. Decimal values in diagnostic output are for display only.
Dependencies are Python 3.11 or later, its standard library, and the
repository's `tools.Checker` and `tools.evidence_parser` helpers; no extra
mathematical package or external executable is required. Expect roughly
one to two minutes for a full single-process run on a contemporary CPU,
and several seconds for quick mode, with longer times on a busy host.
The `--quick` option omits three large finite enumerations: the complete
rolling banks, the all-endpoint selectors, and the all-row price floors.
All checks use explicit exceptions rather than removable Python assertions.
The entry point reads source tuples, never cached success reports; computed
reports go to the ignored `output/` directory.

The checks support the elementary identities of
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328]],
the finite counterexample of
[[theory/g2_divergence/L11329_initial_joint_envelope/_index|L11329]],
and exact instances of the explicit family in
[[theory/g2_divergence/L11330_full_depth_shadow_excursions/_index|L11330]].
The general identities and the infinite family have written proofs; finite
replays supplement those proofs. They do not prove the open cofinal
supplier in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/_index|the renewal sketch]].

The full evidence covers:

- Complete gcds, original and local norms, accumulated triangle and level
  charges, deadline identities, and native clock fixtures. Native five-map
  and signed three-map cycle controls remain valid controls.
- Source 31: the first available native full-depth pair at cut 8 has
  product budget $65/512$. At cut 12 all 18,223 primitive local rows in
  the necessary price box $1\leq a\leq122$, $|b|\leq122$ have an
  independent-pair product strictly greater than that budget. This is an
  all-row exclusion at that cut, not merely a restricted bank search.
- The unchanged source 129999294555010143092735: empty quality-at-least-one
  causal entry banks at 77 and 78, followed by the complete rolling repair
  through 96 before the first source-floor exit at 100. There are 638,085
  declared literal rows, 13,812 good occurrences and 1,788 distinct good
  original rays. The second good prices at 81, 82, 83, 84 and 96 are
  respectively 32129, 7367, 83, 59 and 29.
- Source 4194303: the analogous declared rolling bank has 728,799 rows.
  The domains are all listed full-depth endpoints, every admitted donor
  offset, and every conductor admitted by the exact partial-clearing rule.
- Complete finite components of triangles and downward conductor moves,
  allowing every same-original-ray endpoint/conductor alias in the
  declared pre-floor universe. The four retained components have 978,
  244, 21 and 8 states. Completion concerns this specified graph; it
  does not exclude arbitrary acquisition of a new ray or endpoint.
- Independent replay of the retained five-level path at common cut 83.
  It changes the second local direction from $(83,20)$ to $(1,1)$,
  keeping $(11,29)$, and pays all intermediate losses exactly. Endpoints
  85 and 87 are charged at cut 83; this is not a claim that they were
  already causally available there.
- All-endpoint certified triangle selectors and exact all-row price-floor
  searches. Search caps raise errors rather than returning an uncertified
  bound. The bounded-depth shadow family is checked at
  $m=1,2,4,8,16,32,64$.

The exact formulas, source integers and tuple witnesses are in the program
and its asset. The finite search domains and admissibility tests are defined
in the implementation; enlarging a domain would be a different experiment.

`assets/README.md` and `util/README.md` describe the files in those
folders.
