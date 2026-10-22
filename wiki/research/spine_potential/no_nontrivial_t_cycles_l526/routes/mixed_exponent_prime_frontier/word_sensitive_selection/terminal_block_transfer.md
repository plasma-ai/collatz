---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/terminal_block_transfer
title: A terminal block exposes a small integer obstruction
desc: |
  A two-periodic coefficient bulk followed by a terminal word gives
  a short mismatch integer divisible by the original whole gcd.
  This supplies a selector even when the completed cell is coprime.
  A concrete family closes elementarily; general base cells close
  with a qualified width input and an exact finite check.
tags: []
sources: []
created: 2026-10-20T19:33:33Z
updated: 2026-10-20T19:33:33Z
---

# A terminal block exposes a small integer obstruction

**Standing.** Author-recorded argument by Plasma AI. The periodic
coefficient hypothesis is explicit. The result does not cover an
arbitrary positive word or prove L526.

## Whole-gcd identity

Keep the equal-cell bulk and two periodic coefficient sequences of the
[residual construction](periodic_residual.md), now with zero residual.
Write \(w_0=B_0\cdots B_{d-1}\), \(d=uv\), \(X=2^a,Y=3^k\),
and set
\[
 D_u=X^u-Y^u,\quad D_v=X^v-Y^v,\quad B=D_uD_v,
\]
\[
 U=\sum_{i<u}U_iX^iY^{u-1-i},\qquad
 V=\sum_{j<v}V_jX^jY^{v-1-j},\qquad
 C=UD_v+VD_u.
\]
The exact periodic sums give
\[
 B\rho(w_0)=(X^d-Y^d)C.                                  \tag{1}
\]
Append any nonempty positive word \(W\) of length \(\ell\), sum \(b\),
and numerator \(R=\rho(W)\). The **new original conductor** and
numerator are
\[
 \Delta=2^bX^d-3^\ell Y^d,\qquad
 \rho(w_0W)=3^\ell\rho(w_0)+X^dR.
\]
Define the integer
\[
                   N=RB-(2^b-3^\ell)C.                   \tag{2}
\]
Then direct substitution proves
\[
 2^bB\rho(w_0W)
 =3^\ell Y^dN+\Delta(3^\ell C+RB).                        \tag{3}
\]
All factors of \(3^\ell Y^d\) are units modulo \(\Delta\).
Consequently the **whole** original gcd satisfies
\[
             g=\gcd(|\Delta|,\rho(w_0W))\mid N.            \tag{4}
\]
There is no omitted cofactor and no assumption that
\(B\) is a unit modulo \(\Delta\).
If \(0<|N|<|\Delta|\), (4) excludes the word.

This identity does not use the old bulk conductor as a replacement
for the new one. Nor does it require
\(\gcd(kd+\ell,ad+b)>1\). That is how it avoids the coprime-cell
degeneration of the torsion-only Taylor rule.

## Exact prime-power selection

Choose any \(p\mid\Delta\), put \(e=v_p(\Delta)\),
\(s=v_p(N)\), and \(m=v_p(B)\).
If \(s<e\), equation (3) implies
\[
 m+v_p(\rho(w_0W))=s.
\]
In particular \(s\ge m\), and the selected power is
\[
 p^{s-m+1}\mid\Delta,\qquad
 v_p(\rho(w_0W))=s-m<e.                                 \tag{5}
\]
The exact whole-gcd bound from this prime is
\[
                     g\le|\Delta|/p^{e-s+m}.
\]
The nonzero integer \(N\) names the possible common-prime support
and bounds every remaining exponent by \(v_p(N)\).
If \(0<|N|<|\Delta|\), at least one prime has \(s<e\):
otherwise \(|\Delta|\mid N\). Thus (5) is a uniform existence
selector under an explicit word-dependent size test.

For a factored example, multiplicative orders are computed at the
selected prime power in the actual quotient. One must not impose
\(\operatorname{ord}_p(X/Y)\mid d\) here: the new cell only gives
\((X/Y)^d=3^\ell/2^b\) modulo its conductor. The quotient ideals
\((3-\eta,p^j)\) in the full carrier still identify the original
numerator, as on the residual-selector page.

## What the zero mismatch means

When \(N=0\), the bulk and terminal affine maps have the same
rational fixed point:
\[
 \frac{\rho(w_0)}{X^d-Y^d}
 =\frac{C}{B}
 =\frac{R}{2^b-3^\ell}.
\]
Formula (4) then supplies no bound. This is a genuine exception
to the size argument.

There is a useful way to rule it out when the bulk word is primitive
and \(\ell<kd\). For any positive exponent word, its rational
fixed point and all cyclic rotations have odd numerators and odd
denominators. The affine step relation therefore gives
\[
 v_2(3x_i+1)=e_i
\]
exactly, even for rational \(x_i\). The map on rational 2-adic units
is deterministic. A primitive exponent word of length \(kd\)
has minimal return time \(kd\); a shorter return would repeat its
exponent sequence. A terminal word of length \(\ell<kd\)
cannot return the same point. Thus \(N\ne0\) in this case.
This argument is a nonvanishing test, not a height estimate for \(N\).

## A uniform coprime-cell family

Use the four \((3,5)\) blocks in the
[two-channel construction](two_channel_family.md), with arbitrary
binary channels of coprime periods \(u,v\ge2\), and append \(W=(1)\).
There is no residual flip in the bulk.
Here \(X=32,Y=27,R=1\), and
\[
 N=B+C,\qquad
 \frac{23}{5}\le\frac CB
 =\frac{\rho(w_0)}{X^d-Y^d}\le\frac{37}{5}.
\]
The bounds are weighted averages of block numerators between 23
and 37. In particular
\[
 0<N\le\frac{42}{5}B<\frac{42}{5}32^{u+v}.                \tag{6}
\]
Every allowed pair has \(d\ge6\) and \(d-u-v\ge1\).
Also \(2\cdot27^6<32^6\). Hence
\[
 \Delta=2\cdot32^d-3\cdot27^d>\tfrac12\,32^d
 >\frac{42}{5}32^{u+v}>N,                                \tag{7}
\]
where the middle inequality uses \(32/2>42/5\).
Equations (4) and (7) exclude **every** member of this family,
with no finite remainder.

Its completed cell is
\[
 (K,A)=(3d+1,5d+1),\qquad K<A<2K.
\]
For even \(d\),
\(\gcd(K,A)=\gcd(3d+1,2)=1\), so every completed word is
primitive. This gives infinitely many coprime cells to which
the original torsion-block polynomial has degree zero, while
the mismatch construction still has the size bound (6).
For comparable \(u,v\), it gives \(\log g=O(\sqrt A)\)
with the displayed effective constants.

At \((u,v)=(2,3)\), the completed cell is \((19,31)\) and
\[
 \Delta=985222181=19\cdot23\cdot2254513.
\]
The two channel choices
\[
 (s,t)=((0,0),(1,1,0)),\qquad
 (s,t)=((1,1),(0,1,1))
\]
give respectively
\[
 \begin{array}{c|r|r|r}
 &N&\rho&g\\ \hline
 \text{first}&25375900&12550282879&23\\
 \text{second}&30704190&15392392765&19
 \end{array}
\]
Thus the small-prime selections differ at the same coprime cell.
The exact evidence checks every channel choice in this cell,
including every conductor prime and the corresponding orders.

## Arbitrary base blocks with the qualified width input

The same terminal \((1)\) also closes every positive member built
from the general four blocks in
[the two-channel construction](two_channel_family.md), conditional
on [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's
effective measure]]. Its derivation is tier 1, with Rhin's
published proof and computation still unverified here. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|width
lemma derived from it]] gives
\(\Delta>2^A/(1024K^{14})\) at every positive cell.

Here is the full comparison. Put \(q=X/Y\), and let \(C_0\)
be the numerator of the unmodified floor block.
If the completed conductor
\(\Delta=2X^d-3Y^d\) is positive, then \(q^d>3/2\) and
\(q>1\). The floor prefixes give
\[
 \frac{C_0}{X-Y}
 \le\frac1{3(q^{1/k}-1)}
 <\frac{k}{3\log q}.
\]
The two seam increments are two of the positive terms in \(C_0\),
so every block numerator is less than \(2C_0\).
The bulk fixed point \(C/B\) is a weighted average of the block
numerators divided by \(X-Y\). Since
\(\log q>\log(3/2)/d>1/(3d)\), it follows that
\[
 0<\frac CB<2kd,\qquad
 0<N=B+C<2K\,2^{a(u+v)},\qquad K=kd+1.                    \tag{8}
\]
The inequality \(\log(3/2)>1/3\) follows by integrating
\(1/t>2/3\) on \(1<t<3/2\).

For coprime \(u,v\ge2\),
\(d-u-v\ge d/6\). Also \(ad>K\) because \(a\ge k+2\).
The width lemma and (8) therefore give
\[
 \frac{\Delta}{N}>
 \frac{2^{a(d-u-v)+1}}{2048K^{15}}>
 \frac{2^{K/6+1}}{2048K^{15}}.                            \tag{9}
\]
The last expression exceeds 1 for every \(K\ge2048\).
Indeed \(K/6-10-15\log_2 K\) is \(499/3>0\) at 2048,
and its derivative is positive throughout this range, using
\(\log2>1/2\).
Thus \(0<N<\Delta\) there, giving the selected prime power
by (5).

The remaining cells are finite, and a bound independent of the
channel patterns closes them. Write \(C_{\max}=C_0+\alpha+\beta\).
The weighted-average identity gives the integer envelope
\[
 N\le N_{\max}
   :=B+C_{\max}\frac{B}{X-Y}.                              \tag{10}
\]
Both factors of \(B=(X^u-Y^u)(X^v-Y^v)\) are divisible by
\(X-Y\). Thus (10) is an exact integer, attained when both
channels are constantly 1.

For \(K=kuv+1<2048\), the complete parameter domain is
\[
 \begin{gathered}
 3\le k\le341,\qquad k+2\le a<2k,\qquad \gcd(k,a)=1,\\
 2\le u<v,\quad \gcd(u,v)=1,\quad kuv\le2046,\\
 2^{auv+1}>3^{kuv+1}.
 \end{gathered}                                           \tag{11}
\]
Ordering \(u<v\) loses nothing because (10) is symmetric in
the periods. Positivity forces \(X>Y\). There are 53,733
base-and-period cells after imposing \(X>Y\), and 53,671
also satisfy the last inequality in (11).
The [exact evidence](evidence/_index.md) enumerates precisely
these integer parameters and checks
\[
                         0<N_{\max}<\Delta
\]
in every positive cell. The smallest value of
\(\lfloor\Delta/N_{\max}\rfloor\) is 30, attained at
\((k,a,u,v)=(3,5,2,3)\).
The finite computation is part of this author-recorded
general-base result. It bounds every binary channel pattern
by (10); it is not a census of patterns or a finite test
offered as an unbounded theorem. Equations (8)--(9) close all
larger \(K\), and (10)--(11) close the exact remainder.

The base cell is unrestricted within the stated hypotheses.
Its completed cell is coprime whenever
\(\gcd(kd+1,a-k)=1\), for example when \(a-k\mid d\).
The two periodic channels may have arbitrary binary patterns.
Only this general-base paragraph consumes the qualified L328 input;
the identities, local selectors, and explicit \((3,5)\) family
above are elementary.

## Remaining mathematical obligation

The benefit is the small size of \(N\): it depends on \(u+v\)
rather than \(uv\). Merely applying (3) to an uncompressed word
would give no such saving. Arbitrary word coefficients need not
be the sum of two periodic sequences, and a residual in the bulk
introduces further terms that (2) does not cover.

A broader argument must construct a comparably short description
from original integral words, or control those additional terms.
The present proof supplies neither assertion. It is a whole-gcd
extractor for its stated family and a concrete operation to test
in a broader decomposition.
