---
name: theory/g2_divergence/L11544_guarded_return_atlas/_proof
desc: Guarded return states, a literal self-loop and the bounded-defect consumer.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T07:12:31Z
---

# theory/g2_divergence/L11544_guarded_return_atlas/_proof

***

For \(F_1(z)=3z/2\), \(F_0(z)=(z+1)/2\), write
\(F_I(X)=gX+1/2\), \(F_K(X)=gX+9/8\). A state (a,b,u)
means Y=aX+b with next target block u. If the next three source letters
give \(F_w(Y)=qY+h\), its new state is
\((qa/g,qb+h-(qa/g)B_u,v)\), with v the following target block.
All displayed states have binary denominator at most four; the target
six-bit cylinder uv determines the three source letters. The literal
integer source supplies its odd-denominator integrality.

Let \(C=(27/4,27,I)\). The return IIKI, with source word
111100001111, visits

\[
C,\quad(81/4,81,I),\quad(27/4,111/4,K),\quad(9/4,9,I),\quad C.
\]

The return IKI, with word 101001111, omits the second state. From
(1/4,0,I), four I blocks with another I following give C and source
word 011111111111.

For \(I^3K^sI^2\), the source word is

\[
\begin{cases}
111111101000000111111,&s=2,\\
111111101000010001111111,&s=3,\\
111111101000010010\ (110)^{s-4}\ 101111111,&s\ge4.
\end{cases}
\]

The first two cases follow by the same finite recurrence. For all remaining
cases the six target blocks \(I^3K^3\) carry C to
\(A=(3/4,11/4,K)\), with source word 111111101000010010.
At A the target K, source I pair self-loops. Finally target \(KI^2\),
source 101111111 returns to C. These three identities, with their guards,
prove every s, rather than a finite search over s.

Each return has source gain equal to the target gain. At return cuts
\(Y=(27/4)(X+4)\); the positive target grows at least by g per block.
Thus the same ordinary source is unbounded along the returns. A positive
deterministic integer orbit that revisits a bounded set is eventually periodic,
so an unbounded such orbit tends to infinity. This is where one ordinary
integer, rather than a succession of finite lifts, is required.

Both short source words contain a zero. Inspecting each word and each pair
of boundary fragments gives maximum odd burst eight. Adding the all-length
family gives maximum fourteen: its initial and final bursts have length seven,
and repeated internal 110 blocks create no longer burst. Consequently D is
at most 24 or 42, respectively, at every point of the corresponding tail.

For the general bounded-defect statement, the source gain after r blocks is
\(3^{e_r-e_0}(9/8)^r\). All shifted even-step deposits are positive, so

\[
Y_r\ge3^{l-e_0}(9/8)^rY_0\longrightarrow\infty.
\]

An uninterrupted odd burst contains at most u-l complete three-letter
blocks, since each complete all-odd block raises e by one. Its two partial
end blocks contribute at most four letters. Its length is therefore at most
\(3(u-l)+4\), proving the full-D bound. No intercept bound is needed.

The constant residuals for the two short return identities are, respectively,
322915/8192 and 28427/1024 for the signed ternary map, and 23375489/8192
and 911233/1024 for the quinary map. The A self-loop residuals are 5/8 and
39/8. Thus the literal plus-ternary arithmetic, in addition to positive
ordinary integrality, prevents these identities from excluding the controls.

The source's original price and acquisition of this return language are
separate obligations. Nonperiodic concatenations are permitted; recurrence
of an affine state does not force periodic input. Author-recorded proof only.
