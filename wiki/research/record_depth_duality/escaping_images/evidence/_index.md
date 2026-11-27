---
name: research/record_depth_duality/escaping_images/evidence
desc: "Reconstruct native escaping images, signed dyadic comparisons, complete ancestry witnesses and original-root interval exclusions."
tags: []
sources: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T11:27:10Z
---

# research/record_depth_duality/escaping_images/evidence

[[research/record_depth_duality/escaping_images/_index|..]]

[[research/record_depth_duality/escaping_images/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/evidence/main.py
```

Inputs are literal integers or exact formulas in `main.py` and
`util/`, together with the compact native roots and words in
`assets/retained_grafts.json`. The asset contains mathematical witnesses,
not cached successes; the checker recomputes every guarded path and inspects
all possible predecessors of its complete unary target. No private artifact
is read. The full default
runs the following obligations with Python integers and rational arithmetic.

* Signed reflection and canonical least-endpoint identities for every
  positive source below $2^m$, $m=1,\ldots,12$, in $3x+1$, $3x-1$
  and $5x+1$: 8178 cylinders per map. Full-period affine envelopes,
  fiber cardinalities and image lower bounds are checked through $m=16$.
  The two strict matching-rate comparisons use integer powers.
* Direct path classification of every source at dyadic cuts
  $q=4,\ldots,9$ for all three maps, independently compared with
  leaf-to-root heights and explicit set images: 224 image levels.
  Each level checks nesting and the native exit/collision loss identity.
* Complete pressure profiles for $3x+1$ at
  $q=8,10,12,14,16,18,20,21,22,23,24$, and both controls at
  $q=8,12,16$. Every image time with size above $4q$ is checked.
  This is exactly the listed finite set of cuts, not every intervening
  cut and not an eventual pressure theorem.
* The entire component of root 13721237 below $2^{24}$, reconstructed
  by all native predecessors. It has 4185 vertices, root height 152,
  and image sizes 97 and 80 at times 57 and 73. An explicit set-image
  computation independently checks the height histogram. The 77-state
  forward-closed subset below 4096 is also regenerated from source 2754.
* The sibling counterfamily at every $n=1,\ldots,256$; complete unary
  components at $n=1,2,5,12,41,53,306,665$ for plus-three, and
  $n=12,53,665$ for each native control. The construction retains signed
  affine rows and an original-root congruence. The checker inspects
  **every possible predecessor of every vertex**, so the huge ambient
  interval need not be enumerated. These are existence certificates,
  not survivor minima or characteristic-word floor evidence.
* The geometric inverse reserve: 177450 native positions and 4938
  eligible height bounds at $q=8,10,12,16$.
* Complete original-root unary interval covers, compared with every
  escaping root by a separate native traversal at $q=4,\ldots,12$.
  Larger exact covers use $q=16,41,53,76,166,306,665$, including
  both height boundaries and all residue cases. Each cover retains the
  original source and current ancestor in the same integer parameter.
* Every start through 4095 to its first visit to one: 205759 prefixes
  checking an integer consequence of the odd-run envelope and 50659
  completed odd runs checking their exact divisibility. Native guarded
  standard-power transport reproduces the displayed small-displacement
  witnesses. Projected gap paths at lengths 24,82,106,612,1330 test the
  loss of self-image closure. The 397-step square-root-cut witness is
  replayed with exact integer square comparisons, including every record.
* Complete dyadic deficit profiles for every $q=1,\ldots,24$ in the
  plus-three map and every $q=1,\ldots,12$ in both controls, at lags
  $8,16,24,32,64$. Original forward trajectories and explicit set images
  independently check the ranks through $q=10$. The zero-deficit and
  lower-containment counterexample at $q=12$ retains its actual source paths.
* Native two-cut gluing at larger exponents $q=12,16,24$ for plus-three,
  and $q=10$ for both controls. Every escape classification and maximum
  exit time is compared; every height and rank is reconstructed at
  $q\le16$, but not in the largest case. Signed component differences
  and absorbed credits are checked at every relevant time for
  $q=12,16,20$. Consecutive forests are reused for these comparisons.
* Every word in the two-block flat-cover construction for $j=1,\ldots,12$,
  including all 4096 words at $j=12$ and dyadic exponent 43. These are
  native path certificates, not complete ambient forests. Gap-domain class
  counts for the first eight characteristic prefixes and the native
  $5,3,6$ versus $G_B(5)=7$ distinction are also checked.
* Fixed complete-unary graft witnesses at $n=1,2,3,8,12,41,53,306,665$.
  Every target predecessor and both endpoint excursions are checked.
  At $n=1,2,3$ the whole larger components, of sizes 226,19,73, are
  reconstructed and all incoming old components included. The larger
  witnesses use exact sparse paths, not scans of their ambient intervals.
  A deliberately invalid target-root residue must be rejected.

The ten top-level checks report success or a nonzero exit. The full
default takes several minutes, with its largest memory use in the gluing
of the complete graph at $2^{24}$. `--quick` reduces canonical lengths to
eight, period lengths to ten, independent graph cuts to $q\le7$,
pressure tests to $q\le12$, sibling parameters to 32, unary component
lengths to 53, reserve sources to 511, and unary cover cuts to 53.
It also reduces run-budget starts to 511, while retaining all standard
transport and square-root-cut witnesses. It still checks the complete
4185-vertex component. A quick pass does
not cover the larger exclusions or pressure profiles.
For the dyadic additions, quick mode stops the plus-three census at $q=12$,
the flat-cover construction at $j=6$, and the retained-graft parameter at
$n=53$; it retains the control census through $q=12$ and both control
gluing checks. The default covers all rows listed above.

All obligations use explicit exceptions and the shared `Checker`;
`python -O` does not remove them. A construction or cover execution
cap is an error, never an empty certificate. The independent algorithms
are checks within the author's work, not an independent verification
tier. Uniform pressure, the cumulative dyadic deficit bound, a uniform
cover-length bound, the distinct-source floor and boundedness remain open.
