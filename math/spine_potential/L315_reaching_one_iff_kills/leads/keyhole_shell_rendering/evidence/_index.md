---
name: spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence
desc: |
  Exact stdlib evidence for the keyhole rendering of integrality: the forward
  direction on every admissible pinned-spine rung, tail-zero sets computed
  rung by rung, the exhaustive 2^19 converse with no non-integral seed, the
  (S) check at every consecutive spine pair, and the spread-ladder existence
  certificate -- density windows, the greedy spread ladder, the master
  prefix carrying transport, identity and integrality, and the convergent
  (T) inequality at every audited record.
tags: []
sources: []
created: 2026-07-31T05:07:58Z
updated: 2026-07-31T05:07:58Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/main.py|main.py]]: ...

[[spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/spread_ladders_exist.py|spread_ladders_exist.py]]: ...

***

`main.py` is stdlib-only, exact integers, and exits nonzero if any check
fails. Its exit-determining checks:

1. **Admissibility of the pinned spine.** Every rung of
   \((5,3),\ldots,(149,94)\) has odd \(1<D_j<2^{A_j}\); the zero seed's lift
   counts \(\ell_j(0)\) are printed.
2. **Forward direction.** \(r_j(n)=0\) for every natural \(n\le Q_j\) at
   every spine rung, and \(r_j(Q_j+1)\ne0\) at every rung — the threshold is
   sharp.
3. **Tail-zero cuts.** For every tail start, the initial segment
   \(\{0,\dots,\min_j\ell_j(0)-1\}\) vanishes at every deeper rung and
   \(\min_j\ell_j(0)\) does not — the cut is sharp at every start.
4. **Exhaustive converse.** Over all \(2^{19}\) seeds on
   \((5,3),(8,5),(19,12)\), the all-zero fiber is exactly
   \(\{0,\dots,6\}\) — no non-integral seed appears.
5. **(S) on the spine.** \(Q_{j'}<2^{A_j}\) at every consecutive pair.
6. **The two readings differ.** On tight rungs the residues of natural seeds
   leave zero already at \(n=2\); on spine rungs only at \(n=\ell_j(0)\).

`spread_ladders_exist.py` is stdlib-only, exact integers, every search
bounded up front, and exits nonzero if any check fails. It certifies the
spread section: the density windows \(Q\in[n,4n]\) are inhabited for every
target \(n\le64\) and recur (eight rungs listed at \(n=7\)); the greedy
ladder with targets \(n_m=m+1\) is admissible with (T)-growth, (S) and (LC)
at every junction; the master prefix — tight rungs, the pinned spine, and
spread rungs in one ladder — passes (LC) at every junction and its spread
tail's zero-residue naturals are exactly \(\{0,\dots,\min_jQ_j\}\); and the
approximation records \(K\le700\), found by exact ratio comparison, are the
convergent denominators \(1,2,5,12,41,53,306,665\) with
\(Q_i>q_{i+1}/2-1\) at every admissible record with a known successor.

Both drivers take an optional JSON output path defaulting to `output/`
beside themselves.

Exact rerun:

```sh
python3 evidence/main.py
python3 evidence/spread_ladders_exist.py
```
