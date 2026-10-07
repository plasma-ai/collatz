---
name: research/g2_divergence/c1/deviation_cell_derivation_l106/doors/column_closing_law
desc: |
  Open door: prove the general column-closing law -- the exact l at
  which column j of the (m, +-1) deviation table closes, for all j.
  The named open item of the claim. The mechanism is identified
  (rotation sweeps of chain constants mod m^a covering the boundary
  residues of the window); what is missing is a proved
  window-covering exactness statement.
tags: []
sources: []
status: open
created: 2026-07-23T20:25:00Z
updated: 2026-10-07T20:46:11Z
---

# research/g2_divergence/c1/deviation_cell_derivation_l106/doors/column_closing_law

[[research/g2_divergence/c1/deviation_cell_derivation_l106/doors/_index|..]]

***

**Status: open** (the claim's named open item; nothing on the claim
page depends on it -- in the verified range every closing is decided
by the exact finite window test).

**The target.** Column j of the m = 3 deviation table opens at
l = ord_{2^j}(3) with Delta = +1 (claim clause (c)) and, empirically
in the verified range, closes again after finitely many rows: the
recorded support of column j is an interval of l-values. The target
is the proved general law -- for every j, the exact largest l with
Delta(l, j) != 0 -- turning the finite table into a theorem for all
(l, j).

**The identified mechanism.** By Lemma A (the boundary law (A)) a +1
cell is one where (1,0) lies in pi_j(S) and (1,1) does not, so it dies
when (1,1) enters pi_j(S) while (1,0) stays: some state with multiplier
== 1 (mod 2^j) and value == 1 (mod 2^j) becomes reachable. Through the
dictionary (clause (b)) this is a window-covering question: does the constant
set C_3(l, a) (a a multiple of ord_{2^j}(3)) meet the residue class
2^l u (mod 3^a) inside the window 2^l (u - 3^a) < c <= 2^l u for
some u == 1 (mod 2^j)? The odd-children rotation acts on constants
unipotently (4 has order 3^{a-1} mod 3^a), sweeping them through
residue classes mod 3^a, so as l - a grows the window admits sweeps
long enough to hit the boundary residues. A proved closing law is a
proved exactness statement for that covering -- the same
window-covering exactness type as the ray-sum exactness questions of
the ancestry decomposition
([[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55]] is
the frame where that exactness currency is minted).

**What opening it would take.** A quantitative equidistribution
statement for the unipotent rotation sweep inside dyadic windows --
precise enough to give both directions: covering above the closing
length (the cell is 0 for all larger l) and non-covering below it
(the recorded nonzero cells are exactly right). The finite table
gives sharp targets to calibrate against: any candidate law must
reproduce closing after l = 17 in column 6 and the column supports
of the 12-cell table exactly.
