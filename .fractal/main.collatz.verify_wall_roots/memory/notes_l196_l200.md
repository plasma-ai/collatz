---
name: notes_l196_l200
desc: |
  Compact derivation notes supporting the filed L196 and L200 verdicts.
created: 2026-07-29T12:58:17Z
updated: 2026-07-29T12:58:17Z
---

# notes_l196_l200

The contract-complete findings are in `report.md`; runnable exact-arithmetic
legs and frozen output are in `harness/`.

## L196 realization lemma

For reduced \(c=p/q\in(0,1)\), restrict \(t\) to one class modulo
\(\operatorname{lcm}(2,q)\).  On each of the four claimed families,
\[
\log_2 x_0=t+C+\varepsilon_t,\qquad \varepsilon_t\to0
\]
(with a fixed parity-dependent \(C\) for JUMP_X).  The rational floor phase
is fixed on that progression.  If its limiting phase is nonintegral, the
positive distance to the nearest integer eventually dominates
\(\lvert c\varepsilon_t\rvert\); if it is integral, the correction has a fixed
one-sided sign.  Thus \(k(t)\) is eventually affine, with increment
\[
\frac{p\,\operatorname{lcm}(2,q)}q.
\]
Since both \(k(t)\) and \(t-k(t)\) tend to infinity, the claimed words exist,
the non-recession \(U_{\rm PRIMARY}\) reads and gamma endpoints stabilize,
and the members exceed every threshold.  The four rows and their two Farkas
cancellations are therefore uniform in rational \(c\), not extrapolations
from the finite grid.  `harness/verify_l196.py` attacks the most extreme
phases by backward reconstruction at \(c=1/1000\) and \(999/1000\), among
four other exact rates.

## L200 consequence counterexample

For every \(t\ge5\), set
\[
x_t=\begin{cases}
2^t,&t\text{ odd},\\
3\cdot2^{t-1},&t\text{ even}.
\end{cases}
\]
Then \(x_t\in[2^t,2^{t+1})\), and the \(c=2\) scheduled data are
\[
(k_t,T^{k_t}(x_t),D)=
\begin{cases}
(2t,2,(1-t,0,0,0,0)),&t\text{ odd},\\
(2t+1,2,(2-t,0,0,0,0)),&t\text{ even}.
\end{cases}
\]
For the even case,
\(\lfloor2\log_2(3\cdot2^{t-1})\rfloor=2t+1\) follows from
\(8<3^2<16\); after \(t-1\) halvings, the orbit starts
\(3,5,8,4,2,1,2,1,\ldots\) and ends at 2 because \(t\) is even.

The class
\[
C_t=\{x:x\equiv x_t\pmod {2^{k_t+4}}\}
\]
has the singleton \(x_t\) in its scale block.  Its \(k_t\) word is fixed by
the first \(k_t\) bits, and a lift by
\(\ell2^{k_t+4}\) changes the endpoint by
\(3^o\ell2^4\).  Hence endpoint mod 16, every \(U_{\rm PRIMARY}\) valuation
increment, and both gamma endpoints for \(m\in\{0,2,4\}\) are class-forced.
Along either parity subsequence the full increment vector is affine and
unbounded.  This is precisely the sporadic one-class-per-scale possibility
that L199 retains.  It does not challenge L200's correct \(k>B\) pinning law;
it falsifies the two broader vacuity consequences as literally written.

A nondegenerate two-parameter version makes consequence (ii)'s own notation
literal. For odd \(t\ge5\), \(w\ge1\), put
\[
z_w=\frac{2^{2w}-1}{3},\qquad x_{t,w}=2^t z_w.
\]
Then \(z_w\) is odd, \(T(z_w)=2^{2w-1}\), the scale exponent is
\(s=t+2w-2\), and exact squaring gives the scheduled length
\(k=2s=2t+4w-4\). After reaching 1, the remaining \(t+2w-4\) steps are
odd in number, so the endpoint is 2 and
\[
o=\frac{t+2w-1}{2},\qquad D=(1-t,0,0,0,0).
\]
Thus the response is genuinely symbolic in both \(t\) and \(w\), with the
same \(2^{k+4}\)-class forcing argument.
