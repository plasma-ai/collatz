---
name: library/collatz/garcia_tal_1999_dossier
desc: |
  The custody-frozen primary source behind the FLOOR import: Garcia-Tal
  (1999), the published collision-free-transversal density theorem for
  generalized 3n+1 maps, held byte-frozen beside its 13-payload
  adjudication manifest. The official PDF held here carries the digest
  the consuming pages' custody assertions rest on.
tags: []
sources: []
created: 2026-08-05T20:24:33Z
updated: 2026-08-05T20:24:33Z
---

# library/collatz/garcia_tal_1999_dossier

[[library/collatz/_index|..]]

[[library/collatz/garcia_tal_1999_dossier/MANIFEST.sha256|MANIFEST.sha256]]:
The 13-payload SHA-256 manifest of the frozen source dossier, verified
13/13 at the GT-FLOOR adjudication; the custody instrument the consuming
pages' "manifest payloads verified" sentences refer to.

[[library/collatz/garcia_tal_1999_dossier/official.pdf|official.pdf]]:
Garcia-Tal (1999): the six-page published proof of the
collision-free-transversal density theorem for generalized 3n+1 maps —
the primary source of the corpus's FLOOR import (L683, tier 2).

[[library/collatz/garcia_tal_1999_dossier/source.pdf|source.pdf]]:
Byte-identical duplicate of official.pdf (same digest), held under its
frozen manifest name so the manifest rows check against held files.

***

Unlike the topical shelves, this folder is a custody dossier: it holds
the byte-frozen source files exactly as the GT-FLOOR adjudication froze
them, under their frozen manifest names rather than `author_year_slug`
naming, so every held file checks verbatim against the held manifest.

## Card catalog

### official.pdf

M. V. P. Garcia and F. A. Tal, *A note on the generalized 3n+1
problem*, Acta Arith. 90 (1999) 245-250, DOI 10.4064/aa-90-3-245-250.
Six pages, A4, 211,308 bytes, PDF 1.2 (the journal digitization,
dvipdfm production). **SHA-256
`dc2ab0a006bdc25430cd14f578439937b37eda3cda0701688be12e49d5c51dd8`** —
the digest the import record's custody sentence quotes, and the custody
L683's provenance section asserts through that record.
Proves the collision-free-transversal density theorem for the Hasse-map
family with parameters `(M, d)`, `M < d^{d/(d-1)}`: synchronized
collision equivalence partitions the positive integers, and every
complete transversal `P` meets every window of length `k` in at most
`2(⌊log_d k⌋+1)(k^{1−δ1} + g(k))` points with `g(k) = O(k^{δ2})`, the
constants map-level — the window-uniform power-saving bound GT(6). At
`(M, d) = (3, 2)` the map is exactly the shortcut `T`. Consumed by
[[spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]],
which composes GT(6) with the collision-freedom embedding (an infinite
orbit's values are pairwise non-equivalent, so the orbit embeds whole in
a complete transversal) and exact dyadic summation into FLOOR — the
statement of [[spine_potential/L683_garcia_tal_floor/_index|L683]]
(tier 2): every divergent positive shortcut orbit has convergent
reciprocal sum. The paper's imported census input (Proposition 1,
Heppner's exceptional drop census, DOI 10.1007/BF01226454) is not
load-bearing as an unread constant: the import record's evidence holds
an independent classical-case re-derivation with explicit
`(δ1, δ2) = (1/20, 199/200)`.

### source.pdf

Byte-identical to official.pdf — same SHA-256
`dc2ab0a006bdc25430cd14f578439937b37eda3cda0701688be12e49d5c51dd8` —
held as a separate file only because the adjudication manifest lists
both names; the byte-identity was itself a verified adjudication fact.

### MANIFEST.sha256

The frozen dossier's SHA-256 manifest: 13 payload rows, all 13 verified
at the GT-FLOOR adjudication (the "13/13 manifest payloads verified"
fact asserted on
[[spine_potential/L528_g2_prime_top_density_kill/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]]).
The two held payloads (official.pdf, source.pdf) check against their rows verbatim
(`shasum -a 256 -c`, ignoring rows for unheld payloads). The other ten
payloads are not held, per the library law that only the PDF is
canonical: they were text and page-image conversions of the PDF
(regenerated from it on demand), the adjudication's audit worksheets —
whose mathematical content is consumed whole on the import record and
in L683's verification home — and fetch traces whose provenance facts
this card carries. Their digests remain checkable against the held
manifest should copies resurface.
