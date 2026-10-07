---
name: theory/g2_divergence/L541_saturation_ledger_and_dfa/_proof
desc: |
  Proof of L541 clause (e), the seam identity: on the 00-free
  (positionally saturated) odd stratum, s_2(3x+1) = s_2(x) - Z(x),
  equivalently c = L - t + 1 and s_2 - c = t - 1 - Z.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T21:55:54Z
---

# theory/g2_divergence/L541_saturation_ledger_and_dfa/_proof

[[theory/g2_divergence/L541_saturation_ledger_and_dfa/_index|..]]

***

Only clause (e) is proved here, with the trailing-block equivalence of clause
(c) in the next paragraph. Clause (a) is derived on the claim page, the bracket
of (c) and clause (d) are proved by `evidence/main.py`, and the open part of
the statement stays open; this page adds nothing to them.

Notation as in the statement: for odd \(x\), \(L(x)\) is the binary length,
\(s_2(x)\) the binary digit sum, \(Z(x)=L(x)-s_2(x)\) the number of binary
zeros, \(t(x)=v_2(x+1)\) the depth toll, and \(c(x)\) the number of binary
carries with column multiplicity in \(2x+(x+1)=3x+1\). Call \(x\) *saturated*
when its binary word contains no \(00\) --- clause (c)'s positional saturation.
The trailing block of \(x\) is a run of exactly \(t(x)\) ones, and the bit above
that block (when there is one) is a \(0\); since a \(0\) is always followed above
by a \(1\) in a saturated word, the word is saturated if and only if the word
above the trailing depth block is.

## 1. The carry automaton for \(3x+1\)

Compute \(y=3x+1\) least-significant bit first, folding the \(+1\) into the
initial carry. With \(b_i\) the \(i\)-th bit of \(x\) and \(c_0=1\), set
\[
  \tau_i = 3b_i + c_i, \qquad y_i = \tau_i \bmod 2, \qquad c_{i+1} = \lfloor
  \tau_i/2 \rfloor ,
\]
and after the top bit of \(x\) flush the remaining carry in the same way with
\(b=0\). Since \(c_0=1\) and \(\tau_i \le 3+c_i\), the carry stays in
\(\{0,1,2\}\), and the transition table is complete:

| \(b_i\) | \(c_i\) | \(y_i\) | \(c_{i+1}\) |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 2 |
| 1 | 2 | 1 | 2 |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 0 | 2 | 0 | 1 |

This is ordinary long multiplication by \(3\) with an initial carry, so it
computes \(3x+1\) exactly.

## 2. Saturation confines the automaton to \(\{1,2\}\)

\(x\) is odd, so \(b_0=1\) and \(c_0=1\): the first step is row \((1,1)\), which
emits \(0\) and leaves \(c_1=2\). Inductively suppose \(c_i\in\{1,2\}\).

- If \(b_i=1\) the automaton takes row \((1,1)\) or \((1,2)\), and
  \(c_{i+1}=2\).
- If \(b_i=0\) then \(c_i=2\) --- because \(c_i=1\) is reached only from row
  \((0,2)\), i.e. only immediately after a \(0\) bit, and two consecutive \(0\)
  bits are exactly what saturation forbids. Row \((0,2)\) emits \(0\) and leaves
  \(c_{i+1}=1\).

So \(c_i\in\{1,2\}\) for every \(i\), and row \((0,1)\) --- the only row that
emits a \(1\) on a \(0\) bit, and the only route to \(c=0\) --- is never taken.
Saturation is exactly the hypothesis that blocks it.

## 3. Counting the ones of \(3x+1\)

Write the saturated word of \(x\) as maximal one-blocks separated by single
zeros,
\[
  x = 1^{a_0}\,0\,1^{a_1}\,0\,\cdots\,0\,1^{a_k}
  \qquad (a_i \ge 1,\ \text{most significant block first}),
\]
so \(k=Z(x)\), \(s_2(x)=\sum_i a_i\), \(L(x)=\sum_i a_i + k\), and
\(t(x)=a_k\).

Read the blocks in automaton order, from the least significant. Each block is
entered at \(c=1\) --- the lowest block because \(c_0=1\), every other block
because the \(0\) below it took row \((0,2)\) --- so its lowest bit takes row
\((1,1)\) and emits \(0\), and its remaining \(a_i-1\) bits take row \((1,2)\)
and emit \(1\) each. Every intervening \(0\) takes row \((0,2)\) and emits
\(0\). Hence the bits of \(x\) emit
\[
  \sum_{i=0}^{k}(a_i-1) = s_2(x)-(k+1)
\]
ones in total. After the top bit the carry is \(2\), so the flush emits \(0\)
then \(1\): exactly one further one. Therefore
\[
  s_2(3x+1) = s_2(x)-(k+1)+1 = s_2(x)-Z(x) = 2s_2(x)-L(x).
\]

Deleting factors of two changes no binary digit, so the same value is
\(s_2\) of the next odd point.

## 4. The three other forms

Kummer's formula for the two-summand addition \(2x+(x+1)\) gives
\(c = s_2(2x)+s_2(x+1)-s_2(3x+1)\). For odd \(x\), \(s_2(2x)=s_2(x)\) and
\(s_2(x+1)=s_2(x)+1-t(x)\) --- the trailing \(t\) ones become zeros and the
\(0\) above them becomes a \(1\). With section 3,
\[
  c = s_2(x) + \bigl(s_2(x)+1-t(x)\bigr) - \bigl(s_2(x)-Z(x)\bigr)
    = s_2(x)+Z(x)+1-t(x) = L(x)-t(x)+1 ,
\]
using \(s_2+Z=L\). Subtracting \(s_2(x)\) from both sides,
\[
  c - s_2(x) = Z(x)+1-t(x), \qquad\text{i.e.}\qquad
  s_2(x)-c = t(x)-1-Z(x) ,
\]
which is the printed seam shape with \(Om=c\), \(Y=s_2(x)\), \(D=Z(x)\), and the
Kummer gauge \(s_2-c\) of clause (b) on the left of the second form. \(\square\)

## 5. Sharpness

At \(x=9=1001_2\) the word has a \(00\), the automaton takes row \((0,1)\) and
reaches \(c=0\), and all four forms fail: \(c(9)=1\) while \(L-t+1=4\), and
\(s_2(27+1)=s_2(28)=3\) while \(s_2(9)-Z(9)=2-2=0\). So the saturation
hypothesis cannot be dropped: \(x=9\) also refutes any uniform extension of the
four identities to all words having at most \(K\) occurrences of \(00\), for
every \(K\ge1\). This does not claim that no individual nonsaturated word could
happen to satisfy one of the identities. The evidence leg records \(x=9\) as
the smallest tested witness and checks the four forms on every saturated odd
word of at most thirty bits.
