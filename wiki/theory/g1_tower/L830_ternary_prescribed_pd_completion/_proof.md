---
name: theory/g1_tower/L830_ternary_prescribed_pd_completion/_proof
desc: |
  Coprime binary and ternary congruences preserve an initial parity
  word; added zero padding controls the whole future pd comparison.
tags: []
sources: []
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# theory/g1_tower/L830_ternary_prescribed_pd_completion/_proof

The
[[theory/g1_tower/L830_ternary_prescribed_pd_completion/_index|claim fixes the map, parameters and pd convention]].
All arithmetic below is exact.

## Realization with the extra residue

The positive carry of the word satisfies
\[
0<C<2^L3^O<2^{L+3(O+A)}=2^M.
\]
It is odd because the word begins with one. Thus its binary seed
residue \(R\) is odd and nonzero. The two moduli \(2^M\) and \(3^A\)
are coprime, so the specified representative \(x\) exists and is unique.
Explicitly,
\[
x=R+2^M\big[(b-R)(2^M)^{-1}\big]_{3^A}.
\]
For \(A=0\), the bracket is zero. In every case \(x\ge R>0\).

The word \(w=v0^H\) has the same final carry \(C\) and one-count
\(O\). The congruence \(3^Ox+C\equiv0\pmod{2^M}\) reduces,
after cancelling the odd factor of each suffix, to
\[
3^{O_i}x+C_i\equiv0\pmod{2^i}\qquad(0\le i\le M).
\]
The resulting states \(x_i=(3^{O_i}x+C_i)/2^i\) are integers.
The congruence at \(i+1\) gives
\(3^{w_i}x_i+w_i\equiv0\pmod2\), which is exactly
\(x_i\equiv w_i\pmod2\). Induction identifies every branch with
the actual shortcut branch. Positivity is preserved.

At the endpoint,
\[
q=\frac{3^Ox+C}{2^M}<3^{O+A}+1.
\]
Since \(q\) is a positive integer, \(1\le q\le3^{O+A}\).
The bound on \(x\) also gives
\[
x<2^M3^A\le2^{M+2A}
  =2^{L+3O+5A}\le2^{4L+5A}.
\]

## Every later score is below the first padded zero

The global estimate in
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|L825's selected-return proof]]
states that
\[
2^{3d(T^kq)-2k}\le(q+1)^3(27/32)^k\qquad(k\ge0).
\]
Here \(q+1\le2\cdot3^{O+A}\) and \(H=3(O+A)\), so
\[
2^{3d(T^kq)-2(H+k)}
\le8(27/64)^{O+A}(27/32)^k<1.
\]
The last inequality follows from \(O+A\ge3\),
\(8\cdot27^3<64^3\), and both ratios being less than one.

At times \(L,\ldots,M-1\), the states have depth zero. Their
absolute scores are at most \(-2L\), with equality at time \(L\).
The displayed estimate puts every score at time \(M+k\) strictly
below \(-2L\). This is a bound on the entire future.

The zero at position \(L\) terminates every one-run in \(v\).
Consequently \(d(T^ix)=r_i\) for \(0\le i\le L\), and no time
after \(L\) can add a new suffix maximum for a position at most \(L\).
The claimed finite characterization of pd follows.

The argument extends the construction in L829; it neither assumes
termination nor promotes finite pd information to H1.
