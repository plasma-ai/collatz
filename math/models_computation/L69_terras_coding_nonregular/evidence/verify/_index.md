---
name: models_computation/L69_terras_coding_nonregular/evidence/verify
desc: |
  Second-route check for L69, preserved from the fresh-context
  adversarial verification round: an independent min-DFA(R_k) table
  k = 1..16 by a third construction (trie over live residues +
  alphabet-generic Moore refinement) diffed row-by-row against the
  page's table, plus the verifier's core legs: well-definedness,
  saturation identity to j = 64, LTE ladder, reachable-state
  saturation, exact depth-j Nerode partitions, and Lemma B tightness
  witnesses. Exit 0 = all legs green, 16/16 rows identical.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-07-23T20:18:07Z
---

# models_computation/L69_terras_coding_nonregular/evidence/verify

[[models_computation/L69_terras_coding_nonregular/evidence/_index|..]]

[[models_computation/L69_terras_coding_nonregular/evidence/verify/dk_lib.py|dk_lib.py]]: ...

[[models_computation/L69_terras_coding_nonregular/evidence/verify/l69_core.py|l69_core.py]]: ...

[[models_computation/L69_terras_coding_nonregular/evidence/verify/l69_table.py|l69_table.py]]: ...

[[models_computation/L69_terras_coding_nonregular/evidence/verify/run.py|run.py]]: ...

***

**Provenance.** `l69_core.py` and `l69_table.py` were written by the
fresh-context verifier of the regularity band from the L69 statement
text alone, completed
before any author surface -- _proof.md, evidence code, or outputs --
was opened, and are committed here verbatim, together with the
verifier's shared preserved library `dk_lib.py` which
`l69_core.py` imports for the shortcut map. The freeze note
discloses that `l69_core.py` was inherited from a killed session
with two defects fixed pre-exposure from self-derived identities
(the affine identity T^l(s + 2^l m) = T^l(s) + 3^a m and modular
LTE); no author surface informed either fix. The table script is a
genuinely third codepath: the page's evidence builds the automata
by leveled-DAG suffix signatures and predicts counts by the
Theorem-2 formula, while this construction enumerates a trie over
live residues and minimizes by alphabet-generic Moore refinement.

**What it re-establishes.** `l69_core.py`: representative
independence of the coding (WD), ord_{2^j}(3) = 2^{j-2} for
3 <= j <= 64 with the LTE ladder v_2(3^(2^t) - 1) = t + 2 to
t = 40 (ORD), exhaustive reachable-state saturation at the
statement's counts (RS), depth-j Nerode partitions equal to the
state-mod-2^j bucketing exactly for j <= 5 (NER), and tight
witnesses at exactly j (TIGHT). `run.py` then rebuilds the full
k = 1..16 minimal-DFA table -- 3, 4, 7, 10, 14, 22, 33, 48, 69,
102, 155, 232, 350, 514, 757, 1103 -- and fails unless all 16 rows
match the page.

**Running it.** `python3 run.py` (~2 s; exact integer arithmetic in
every verdict; exit 0 = green). The wrapper runs both preserved
checkers in a scratch directory (`l69_table.py` writes a results
file to its cwd) and performs the 16-row diff itself, so the gate
is independent of the preserved scripts' own printing.
