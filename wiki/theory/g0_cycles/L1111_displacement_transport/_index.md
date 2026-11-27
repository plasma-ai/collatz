---
name: theory/g0_cycles/L1111_displacement_transport
desc: "Shortcut steps transport bounded return displacements exactly, so the zero displacement fibre is the depth-J survivor set of a parity descent."
tags: []
sources: []
id: L1111
statement: |
  Let N,K>=1, D=2^N-3^K>0, B=floor(2^(N-K)(3^K-2^K)/D)+1,
  R=floor((3/2)^K)-1 and J=ceil(log2(R+1)). Let S be the set of
  positive integers a<B whose first N iterates under the shortcut
  map T have K odd steps and all N+1 states in [1,B), and put
  delta(a)=T^N(a)-a. For a in S, T(a) is in S iff delta(a) is even,
  and then delta(T(a))=3^(a mod 2)delta(a)/2. For b in S, some p in S
  has T(p)=b iff either T^(N-1)(b) is even and 2b<B, or T^(N-1)(b) is
  odd and b is 2 modulo 3. T is injective on S, and a,T(a),...,T^m(a)
  all lie in S iff 2^m divides delta(a). Hence the a with
  a,T(a),...,T^J(a) all in S are exactly the positive integers with T^N(a)=a and K
  odd steps among their first N. For a 0/1 word w of length N and
  weight K, rho(w)/D is an integer iff the residue modulo 2^(N+J)
  whose first N+J parities are w followed by its first J letters
  lies in [1,B); that residue is then rho(w)/D. For d!=0, v=v_2(d),
  splitting A_d={a in S:delta(a)=d} by its first v parities u makes
  T^v inject each part into A_(3^(weight(u))*d/2^v). For distinct
  a,a' in A_d, j=v_2(a-a')<N, their common prefix has weight k,
  T^j(a)-T^j(a')=3^k(a-a')/2^j, and their length-(N-j) suffixes
  v,v' satisfy rho(v)-rho(v')=D(a-a')/2^j. The partial T-graph
  on S consists of cycles on A_0 and paths of at most J vertices.
  If n_l counts the l-vertex paths and z=|A_0|, then
  C_m=z+sum_l max(l-m,0)n_l, where C_m counts full m-step survivors.
status: proved
tier: 0
depends_on: ['L1148']
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T21:43:31Z
---

# theory/g0_cycles/L1111_displacement_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1111_displacement_transport/_proof|_proof]]: Shortcut steps transport bounded return displacements exactly, so the zero displacement fibre is the depth-J survivor set of a parity descent.

[[theory/g0_cycles/L1111_displacement_transport/evidence/_index|evidence/]]: Complete windows at (8,5), (16,10), (21,13), (27,17), (46,29); all 6300 equal-displacement pairs in the last window; four complete word domains; literal sign and multiplier controls.

***

**Standing.** Author-recorded proof, tier 0.
No independent mathematical review or Lean warrant is claimed.
The exact argument is in [_proof.md](_proof.md).

Here \(\rho(w)=\sum_j3^{K-1-j}2^{p_j}\) for the odd positions
\(p_0<\cdots<p_{K-1}\) of \(w\).
[[theory/g0_cycles/L1148_compact_return_window/_index|L1148 supplies the
compact band \(|\delta|\le R\) and the window invariance
\(T^N(a)<B\)]] used in the proof.

The lemma is an exact identity, not an estimate. It holds with the same
proof for \(5x+1\) in its cells with \(2^N>5^K\), using the numerator
bound with its factor \(1/(5-2)\), where cycles exist. It
therefore converts the zero displacement coefficient into a survival
count but does not bound it.

## Evidence

The route's `transport` section enumerates whole height windows. It
checks the forward and backward transport rules, injectivity, the survival
profiles and the depth-\(J\) survivors at \((8,5)\), \((16,10)\),
\((21,13)\), \((27,17)\) and \((46,29)\). It also checks the word-level
criterion over all words at four cells, and the \(3x-1\) and \(5x+1\)
control cycles. It uses integers only and normally takes a few seconds.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1111_displacement_transport/evidence/main.py
```

## Roadmap

[[research/g0_cycles/phase_sensitive_cycle_counting/_index|The
phase-sensitive cycle argument uses this lemma to restate its open link as
a depth-J survival count]].
