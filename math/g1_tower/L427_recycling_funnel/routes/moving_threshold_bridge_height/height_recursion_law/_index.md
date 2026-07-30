---
name: g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/height_recursion_law
desc: |
  The route's engine page: a cross-window height recursion, elementary
  from L578(a)-(d), caps the maximum window exit height by the minimum
  one.  It supplies the coefficient input the route originally recorded
  as missing, and turns the W-uniform endpoint law into an EFFECTIVE
  moving threshold in two currencies: no bounded-bank endpoint return
  within K_M(t_-) hops (linear in the stretch-minimum height), nor
  within H_0^M(Q) hops of a late pd anchor of clearance Q (logarithmic,
  via the geometric tail floor).  The surviving gaps are a rate (the
  onset index) and the supply side, both named on the route page.
tags: []
sources: []
status: open
created: 2026-07-29T21:00:00Z
updated: 2026-07-29T20:17:48Z
---

# g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/height_recursion_law

[[g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/_index|..]]

[[g1_tower/L427_recycling_funnel/routes/moving_threshold_bridge_height/height_recursion_law/evidence/_index|evidence/]]: Exact-integer evidence for the cross-window height recursion
(H-REC)/(H-DROP), the derived caps (2.5)/(2.6), the certified
threshold collisions in both currencies, and five planted mutation
controls, over the full battery including the saturation skeletons.

***

**Standing: author-recorded (tier 0), candidate proof; the `u ≠ 1` face is
conditional on the id-free linear-forms import draft exactly as the route's
(1.3) is, the `u = 1` face on L328 (tier read live) alone.** No claim id is
requested. No novelty assertion of any kind is made (L580's external-novelty
flag remains blocking).

This page extends the route's §§1–7 and repairs its recorded obstruction.
The route originally recorded, as its exact obstruction, the arrow

\[
t_-\to\infty\ \not\Longrightarrow\ \log B_w=o(t_-)
\quad\text{uniformly in the tested stretch,}
\]

and states that the restoring input is a cross-window upper height law (HC)
which "H1/TENDING alone supplies neither" of. The input is in fact available
from the standing rows alone, with an exponential-in-\(J\) constant — a shape
(HC) excludes but which suffices, because the value floor it collides with is
itself exponential in \(t_-\).

## 1. The two new legs

Setting and notation are the route's §2 exactly: a late stretch of \(J\ge1\)
consecutive-pd witness windows on a divergent positive shortcut-\(T\) orbit
under H1, past L577's initial-segment fence and past the value-floor index
(every odd value in the span \(\ge6\), L578(c)'s hypothesis, divergence
consumed at L29(i) and nowhere else). Window \(i\) runs from the pd anchor
\(p_i\) of depth \(\delta_i\), exit \(e_i=p_i+\delta_i\), to the next pd anchor
\(p_{i+1}\); it carries \(\tau_i\) steps, \(O_i\) odd and \(E_i\) even, and
\(t_i=\log_2x_{e_i}+1\).

**(H-REC) — the upward recursion.** For every window of the stretch,

\[
\boxed{\quad t_{i+1}<102\,t_i+89.\quad}\tag{H-REC}
\]

*Proof.* From time \(e_i\) to time \(e_{i+1}\) the orbit takes exactly
\(\tau_i+\delta_{i+1}\) steps, of which \(E_i\) are even and
\(O_i+\delta_{i+1}\) are odd (the run \(p_{i+1},\dots,e_{i+1}-1\) is all odd,
and no anchor lies inside an odd run). An even step multiplies the value by
\(1/2\); an odd step multiplies it by \(\tfrac32\bigl(1+\tfrac1{3x}\bigr)\).
Hence, exactly,

\[
t_{i+1}=t_i+\sum_{\rm odd}\Bigl[(L3-1)+\log_2\bigl(1+\tfrac1{3x_j}\bigr)\Bigr]-E_i
\le t_i+(O_i+\delta_{i+1})\bigl[(L3-1)+\log_2\tfrac{19}{18}\bigr],
\]

using \(E_i\ge0\) and the value floor \(x_j\ge6\) (the same span-form carry cap
L578(c) uses). Now L578(d) gives \(O_i\le\tau_i<90t_i+80\); and L578(a)
(\(Q_i\le5\delta_i\)) with the canonical-witness identity
\(Q_i=3\delta_{i+1}-2\tau_i\) (L578(b) with L578(e)'s canonical choice — the
same step `pd_pair_three_log_exclusion` (0) takes) and \(\delta_i<t_i\) give

\[
\delta_{i+1}<\tfrac13\bigl(5t_i+2(90t_i+80)\bigr)=\tfrac{185t_i+160}{3}.
\]

So \(O_i+\delta_{i+1}<151.667\,t_i+133.334\), and
\((L3-1)+\log_2\tfrac{19}{18}<0.66298\), whence
\(t_{i+1}<101.55\,t_i+88.41\). ∎

**(H-DROP) — the downward bound.** For every window of the stretch,

\[
\boxed{\quad t_{i+1}>\tfrac25\,t_i.\quad}\tag{H-DROP}
\]

*Proof.* Only the \(E_i\) even steps decrease \(\log_2x\), so
\(\log_2x_{e_{i+1}}\ge\log_2x_{e_i}-E_i>(t_i-1)-\tfrac35t_i\) by L578(c). ∎

Neither leg uses per-hop reset-toll accounting, the record-drop account
\(\sum(5\delta_n-Q_n)=S_a-S_b\), off-fiber or K5 selection, \(q_{217}\), or any
H1 implication beyond the route's own late-window setup.

## 2. The height comparison and the coefficient cap

Let \(t_-=\min_{i<J}t_i\), \(t_+=\max_{i<J}t_i\), and let \(H\ge J\) be the
number of all-anchor hops in the stretch. Iterating (H-REC) forward from the
minimising index and (H-DROP) backward from it (and \(102>5/2\)):

\[
\boxed{\quad t_+<102^{\,J-1}\,(t_-+1).\quad}\tag{2.5}
\]

Composed with the route's (2.1) \(B_w<153\sum_{i<J}t_i+134J\le153Jt_++134J\),
and \(J\le H\), \(t_-\ge\log_26+1>1.63\):

\[
\boxed{\quad B_w<2\,H\,102^{\,H}\,(t_-+1).\quad}\tag{2.6}
\]

This is the route's missing coefficient input — not of (HC)'s polynomial shape
\(AH^rt^s\), but exponential in \(H\) with the height entering linearly.

## 3. The effective moving threshold

**Moving-threshold law, minimum-height currency (candidate proof;
import-conditional on the `u ≠ 1` face).** With \(C_M=C_{\rm
A}\log3\log2\max(\log M,0.16)\), \(C_{\rm A}=24\cdot\frac75 30^6 3^{9/2}\) as
on the import draft, put

\[
\boxed{\quad
K_M(t)=\left\lfloor
\frac{\tfrac25 t-C_M\bigl(\log_2(t+1)+5\bigr)}{9\,C_M}
\right\rfloor .\quad}\tag{3.2}
\]

If both endpoint mantissas of the stretch are \(\le M\) and \(u\ne1\), then

\[
\boxed{\quad H>K_M(t_-).\quad}\tag{3.3}
\]

*Proof.* Suppose \(1\le H\le K_M(t_-)\). By (2.6) and the route's (1.3),
\(X<\frac{14427}{10000}H\bigl(2e\,H\,102^{H}(t_-+1)\bigr)^{C_M}\); by the
route's (2.2), \(X>2^{\frac25t_--1}\). Taking \(\log_2\), a contradiction
follows as soon as

\[
\tfrac25t_--1\ \ge\
\log_2\tfrac{14427}{10000}+\log_2H
+C_M\bigl[\log_2(2e)+\log_2H+H\log_2 102+\log_2(t_-+1)\bigr],
\]

and \(2\log_2H\le1.5H\), \(\log_2 102<6.68\), \(\log_2(2e)<2.45\) reduce the
right side to \(0.53+C_M[2.45+8.18H+\log_2(t_-+1)]\); substituting
\(9C_MH\le\frac25t_--C_M(\log_2(t_-+1)+5)\) from \(H\le K_M(t_-)\) leaves
\(\frac25t_--2.55\,C_M+0.53\), which is \(\le\frac25t_--1\) because
\(C_M>1.3\cdot10^{12}\). The right side is increasing in \(H\), so it suffices
to check \(H=K_M(t_-)\). ∎

\(K_M(t)\to\infty\) effectively — linearly, slope \(1/(22.5\,C_M)\) — and it is
non-trivial from \(t\approx200\,C_M\); the evidence prints
\(K_M(200\,C_M)=3\), \(K_M(1000\,C_M)=38\) and \(K_M(10^4C_M)=437\) with the collision certified at
\(H=K_M\) and at \(H=\lfloor K_M/2\rfloor\).

## 3b. The threshold indexed by the CURRENT clearance

The route's *second* seam reads: "TENDING permits large spikes followed by much
smaller (but still tending) clearances, so the tail minimum need not be
comparable to the current \(Q_n\). Replacing every future depth in a
\(K(Q_n)\)-window by \(Q_n/5\) would silently assume monotonicity not present in
L577(E)." Monotonicity is indeed absent — and unnecessary. (H-DROP) supplies a
**geometric** tail floor, which is enough.

Let the stretch begin at the pd anchor \(p_0\) carrying clearance \(Q\). Then

\[
t_0\ \ge\ L3\,\delta_0\ \ge\ \tfrac{L3}{5}\,Q\ >\ \tfrac{19}{60}\,Q ,
\]

by L578(a) (\(Q\le5\delta_0\)) and \(x_{e_0}+1=3^{\delta_0}m_0\ge3^{\delta_0}\);
and (H-DROP) iterated gives \(t_i>(2/5)^it_0\), so over \(J\le H\) windows

\[
\boxed{\quad t_-\ >\ T(H,Q):=\tfrac{19}{60}\bigl(\tfrac25\bigr)^{H-1}Q .\quad}
\tag{3.4}
\]

Define

\[
\boxed{\quad
H_0^M(Q)=\max\{H\ge1:\ H\le K_M(T(H,Q))\}\quad(0\ \hbox{if none}).\quad}
\tag{3.5}
\]

**Clearance-indexed moving threshold (candidate proof, import-conditional).**
No bounded-bank (\(m\le M\), \(u\ne1\)) endpoint return occurs within
\(H_0^M(Q)\) consecutive-anchor hops of a late pd anchor of clearance \(Q\);
and \(H_0^M(Q)\to\infty\) effectively.

*Proof.* Suppose a return at \(H\le H_0^M(Q)\) hops, spanning \(J\le H\)
windows. By (3.4), \(t_->T(H,Q)\ge T(H_0^M(Q),Q)\), since \(T\) decreases in
\(H\). \(K_M\) is nondecreasing wherever it is positive — its bracket
\(\frac25t-C_M(\log_2(t+1)+5)\) has derivative
\(\frac25-\frac{C_M}{(t+1)\ln2}>0\) for \(t+1>\frac52C_M/\ln2<3.61\,C_M\), far
below \(K_M\)'s own onset at \(t\approx200\,C_M\) — so
\(K_M(t_-)\ge K_M(T(H_0^M(Q),Q))\ge H_0^M(Q)\ge H\), contradicting (3.3). ∎

This is the requested form: a threshold that moves with the **current**
clearance. Its growth is logarithmic, \(H_0^M(Q)\sim\log_{5/2}(Q/C_M)\) — the
evidence prints \(H_0^M(10^3C_M)=1\), \(H_0^M(10^6C_M)=8\),
\(H_0^M(10^{12}C_M)=22\), \(H_0^M(10^{24}C_M)=52\),
\(H_0^M(10^{48}C_M)=111\), each with its collision certified at \(H=H_0^M\) and
its monotonicity margin checked. It is trivial below \(Q\approx632\,C_M\approx
8\cdot10^{14}\).

Both halves of the route's §3 obstruction are therefore repaired: the
coefficient half by (2.5)/(2.6), the current-to-tail half by (3.4). What
remains genuinely open is not a comparison at all but a **rate**: H1 gives no
effective index past which the clearances are large, so the onset of the
eventually-always statement is still ineffective — exactly as L580(b)'s finite
prefix is unbounded.

**Reading (the form L580(b) lacked).** Under H1, at a pd anchor
\(t_i\ge L3\,\delta_i\ge\frac{L3}{5}Q_i>\frac{19}{60}Q_i\), so for every \(V\)
there is an index past which every late stretch has
\(t_-\ge\frac{19}{60}V\): **eventually always, no bounded-bank
(\(m\le M\), \(u\ne1\)) endpoint return occurs within
\(K_M\!\bigl(\tfrac{19}{60}V\bigr)\) consecutive-anchor hops.** L580(b) gives
this only per fixed \(K\) and with no rate; the threshold here is explicit. The
onset index remains ineffective — H1 supplies no rate — exactly as L580(b)'s
finite prefix is unbounded.

**The `u = 1` face, import-free.** Substituting the route's (1.5)
\(X<520HO^{133/10}\) (L328, tier read live) and \(O\le B_w\) into the same
collision gives \(H>K_1(t_-)\) with

\[
K_1(t)=\left\lfloor\frac{\tfrac25t-\tfrac{133}{10}\log_2(t+1)-24}{100}\right\rfloor,
\]

non-trivial from \(t\approx900\): the evidence prints \(K_1(10^3)=2\),
\(K_1(10^4)=37\), \(K_1(10^6)=3997\), \(K_1(10^9)=3999995\), each with its
collision certified at \(H=K_1\). This face
carries no Diophantine import beyond L328 and no astronomical constant. (It is
not new territory: L427(a) already voids the `u = 1` diagonal for G1 purposes,
and L376 prices it at any distance. It is recorded because it is the same
composition with its constant made small, and it shows the composition is not
an artifact of the astronomical \(C_M\).)

## 4. Relation to the obstruction as originally recorded

- The recorded arrow (3.1) is **repaired**, not merely named: (2.5) is exactly
  the \(t_+\)-versus-\(t_-\) comparison the obstruction said H1 does not give,
  and it comes from L578(a)–(d) with no H1 content.
- The original countermodels are inadmissible twice over. First, as constructed they
  violate the exact even-step budget \(5E+c_6O<3(\log_2x_e+1)\) of L578(b)/(c)
  (the harness tests only its `E`-only corollary \(E<\frac35t\)); a corrected
  countermodel exists at fixed \((t_-,H,J)\) with \(t_+\) as large as the
  budgets allow. Second — and decisively — (2.5) caps \(t_+\) at
  \(102^{J-1}(t_-+1)\), so **no** countermodel family can send \(t_+\to\infty\)
  with \((t_-,J)\) fixed. At \(J=2,\ t_-=20\) the cap is \(2142\).
- The originally proposed restoring input (HC) was the right *kind* of input
  but the wrong *shape*: polynomial in \(H\) is unnecessary. And (HF)'s second
  half — the current-to-tail floor modulus \(\psi\) — is not needed either:
  (H-DROP) supplies \(\psi(Q)=\frac{19}{60}(2/5)^{H-1}Q\) geometrically (§3b).
  The route's §5 schedule \(Q_n=n^3\) at squares, \(n\) otherwise, refutes
  *monotonicity*, which the argument never uses. The restoring-input analysis
  is therefore superseded in full; what it was reaching for is proved, at a
  weaker growth rate than it hoped (logarithmic in \(Q\), not
  \(\exp(cQ/C_M)\)).

## 5. Scope, stated loud

- Two currencies, both effective: the stretch's **minimum** window exit height
  (\(K_M\), linear in \(t_-\)) and the **current** clearance at the stretch's
  first pd anchor (\(H_0^M\), logarithmic in \(Q\), §3b). Neither is a rate:
  the onset index of the eventually-always statement stays ineffective, because
  H1 supplies no rate at which the clearances grow.
- \(K_M\) is astronomical in its onset: non-trivial only from
  \(t\gtrsim200C_M\approx2.6\cdot10^{14}\). Nothing on any finite battery
  reaches it, exactly as with `pd_pair_three_log_exclusion`'s \(\delta^*(M)\)
  and as L580 consumes Evertse.
- The statement is about consecutive-pd stretches (the pd substream), so it
  does not subsume L580(b), which is unconditional and covers arbitrary anchor
  pairs. It is the effective refinement on the substream the rank-1 door's
  fragment ledger reads, and it extends
  `pd_pair_three_log_exclusion` from \(W=1\) to all \(W\).
- Every quantifier is the eventually-always TENDING form. H2-overlap check, run
  and recorded: (H-REC)/(H-DROP)/(2.5)/(2.6)/(3.3) contain no H1 implication —
  they hold for any stretch of positive-clearance consecutive-pd windows past
  the value floor — so, exactly like the route's (1.3) and (2.3), they survive
  deleting the tower horn and register no progress against H2; H1 enters only
  to make late clearances positive and to send \(t_-\to\infty\), and weakening
  it to "\(Q\) unbounded" breaks precisely that step (the route's §5 schedules
  are the witnesses, re-derived in this page's evidence).

## 6. Verification

```sh
python3 evidence/main.py
```

Exact integers and `Fraction` only. (H-REC), (H-DROP), (2.5), (2.6), the
standing per-window budgets, and the bridge identity are checked on every
consecutive-pd window pair and every \(J\le4\) stretch of the battery — odd
seeds below 2000, the long orbits 27, 703, 26623, 670617279, and the Mersenne
seeds, plus the saturation skeletons \(2^N-1,2^N-3,2^N-5\) for
\(2\le N\le200\) (596 members). Five planted mutations must fire, and do: a no-growth (H-REC)
(24,221 firings), a fake (H-DROP) at \(4/5\) (44), a reversed Mersenne carry
(182,087), dropped-`+1` anchor coordinates (182,087), and a fake threshold
whose \(9C_M\) denominator is replaced by \(C_M\) (3 — the certified collision
breaks, so the constant is doing work). The thresholds are certified by rational
\(\log_2\) brackets (power-of-two reduction, `atanh` series with geometric
tail), never by floating point. The imported linear-forms bound is consumed as
published and is not sampled.
