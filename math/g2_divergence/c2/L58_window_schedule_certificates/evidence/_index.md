---
name: g2_divergence/c2/L58_window_schedule_certificates/evidence
desc: |
  Machine evidence for L58: Lemma A on true trees (both signs),
  Lemma B's exact residues, the trivial-window regression against
  the L15 table, the windowed k = 2 row certified fresh (917/2500),
  Lemma C on true data, the k = 1 emptiness sweeps, sign transport,
  the retire-XOR-continue cheat, and the stored witness assets
  behind the k = 2..9 table (assets/*.json), each re-verified from
  scratch with its gamma pinned digit-exact. Exact arithmetic;
  ~4 s quick, ~90 s full.
tags: []
sources: []
created: 2026-07-23T21:00:37Z
updated: 2026-07-28T10:09:56Z
---

# g2_divergence/c2/L58_window_schedule_certificates/evidence

[[g2_divergence/c2/L58_window_schedule_certificates/_index|..]]

[[g2_divergence/c2/L58_window_schedule_certificates/evidence/main.py|main.py]]:
Deterministic verifier (exit 0 = green, ~4 s quick / ~90 s full): Lemma A
inequalities and the exact partition identity on backward-BFS tree data (both
signs, k in {2, 5}), the Lemma B residues, the P1 regression reproducing the
L15 certificate table bit-identically, the windowed k = 2 row certified fresh
(r^2500 >= Bhi^917, gamma 3668/10000 > 283/1000), Lemma C on true-tree grids,
the P2 emptiness sweep over all 16383 retirement subsets at D = 4, Corollary S
sign transport, the R2 split exhibit, and every stored k = 2..9 witness asset
re-verified by exact flow recursion and exponent test.

[[g2_divergence/c2/L58_window_schedule_certificates/evidence/verify/_index|verify/]]:
Second-route check for L58 from the fresh-context adversarial round: an
independent flow engine written from Definition G1's specification (not the
evidence code) reproducing the k = 2 windowed row from scratch (identical exact
r both signs, r^2500 >= Bhi^917), Lemma C clean on the fresh bases tree_+1(7)
and tree_+1(11), and the k = 1 emptiness frontier extended to an exhaustive
D = 5 sweep (2^20 - 1 subsets x both signs). Exit 0 = all attacks survived.

***

`main.py` checks every machine-checkable leg of the claim: the
difference inequalities and partition identity on true trees, the
flow-equals-game regression against the L15 table, the fresh
windowed k = 2 certification with its exact integer exponent test,
the round inequality on true data, level-1 emptiness under windows
(including all 16383 binary retirement subsets at depth 4), sign
transport, and the split-constraint cheat. Exact integer/Fraction
arithmetic; exit 0 = green.

The `assets/` directory carries the certificate and transport
witnesses behind the statement's windowed-exponent table (the
k = 2..9 win/trivial/transport JSONs, exactly the coverage the
table's honesty notes declare). Leg 9 re-verifies every stored
witness from scratch -- shape and nondegeneracy, retire-cell
window/depth membership, the flow recursion's retired totals
against r by exact cross-multiplication, and the exact exponent
test r^q >= Bhi^p -- pins each witness's gamma digit-exact to the
table row it backs, and checks each m1_transport witness to be the
Corollary S relabel of its p1_win source. Full mode flow-verifies
all of them (the k = 9 pair at modulus 19683 dominates the
runtime); `--quick` flow-verifies the k = 5 witnesses and
shape-checks the rest.
