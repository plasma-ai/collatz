---
name: theory/spine_potential/L1565_shifted_mersenne_shadow_join/_proof
desc: Literal affine words, original payment and an infinite subfamily with no forward height saving through the join.
tags: []
sources: []
created: 2026-10-28T06:40:00Z
updated: 2026-10-28T06:40:00Z
---

# theory/spine_potential/L1565_shifted_mersenne_shadow_join/_proof

***

Put \(P=9^r\), \(n=8^r-5\), \(Q=(n+1)/4=2^{3r-2}-1\),
and \(m=2^{2r+2}-1\). A word is chronological, with 1 denoting an
odd step and 0 an even step of the shortcut map.

## The literal merger and original payment

The word \((110)^r\) at \(n\) is literal and ends at \(P-5\).
Its boundaries are \(9^j8^{r-j}-5\), \(0\le j\le r\): at each
nonterminal boundary the next three steps have parity 110 and replace
one factor 8 by 9. The first \(2r+2\) steps at \(m\) are odd and
end at \(9P-1\), by \(T(x)+1=3(x+1)/2\) at odd inputs.

The two suffixes have affine maps

\[
 F_{00101101}(x)=\frac{81x+476}{256},\qquad
 F_{00001100}(x)=\frac{9x+80}{256}.
\]

Consequently they have the identical value

\[
 F_{00101101}(P-5)=F_{00001100}(9P-1)
                  =\frac{81P+71}{256}.                 \tag{1}
\]

When \(P\equiv-23\pmod{256}\), both suffixes are literal. Indeed
the representative inputs \(-28,-208\) follow exactly these words,
and a length-eight parity word depends only on its input modulo 256.
Here negative inputs certify a finite congruence; both actual inputs
are ordinary positive integers. Direct exponentiation gives

\[
 9^{13}\equiv-23\pmod{256},\qquad 9^{32}\equiv1\pmod{256}.
\]

Thus \(r\equiv13\pmod{32}\) suffices. The two complete clocks
are \(3r+8\) and \(2r+10\), with \(2r+4\) odd letters each.

The donor height is \(J(m)=2^{2r+2}\). Since \(Q\ge8^{r-1}\),

\[
 J(n)=4Q^9\ge 2^{27r-25}>2^{2r+2}\qquad(r\ge3).       \tag{2}
\]

Every exponent under consideration is at least 13, so payment is strict.

## No original prefix saving on the smaller exponent class

If \(r\equiv13\pmod{256}\), then \(P\equiv-23\pmod{2048}\).
This follows from \(9^{13}\equiv-23\pmod{2048}\) and

\[
                 v_2(9^{2^j}-1)=j+3.                  \tag{3}
\]

For completeness, the case \(j=0\) is \(9-1=8\), and squaring
adds exactly one valuation since \(9^{2^j}+1\equiv2\pmod8\).

During the initial \((110)^r\), each boundary with \(j<r\)
has shifted depth two and cofactor at least \(Q\). Each of its next
two odd steps multiplies \(J\) by \(3^9/2>1\). At the terminal
boundary \(P-5\), the shifted depth is zero and its cofactor
\(P-4>4Q\). This proves the original height floor through that prefix.

The eight subsequent states, after \(P-5\), are

\[
 \frac{P-5}{2},\quad\frac{P-5}{4},\quad
 \frac{3P-11}{8},\quad\frac{3P-11}{16},\quad
 \frac{9P-17}{32},\quad\frac{27P-19}{64},\quad
 \frac{27P-19}{128},\quad\frac{81P+71}{256}.            \tag{4}
\]

At \(P=-23\), the starting state and these eight states are

\[
                 -28,-14,-7,-10,-5,-7,-10,-5,-7.
\]

Their shifted depths are at most two. The extra three bits in the
modulus 2048 ensure that every actual state in (4) has the same
residue modulo eight as its displayed template, so its shifted depth
is also at most two. Each positive state \(x\) in this tail is at
least \((P-5)/256\), since every step is at least a halving. Its
odd cofactor therefore satisfies

\[
 q(x)\ge x/4\ge(P-5)/1024>P/2048.
\]

As \(Q<8^r/4\), for \(r\ge80\) we get

\[
 \frac{q(x)}Q>\frac{(9/8)^r}{512}>2,
 \qquad J(x)\ge q(x)^9>4Q^9=J(n).                    \tag{5}
\]

The strict numerical bound follows from \(9^8>2\,8^8\).
Equations (4)--(5), together with the initial prefix calculation,
prove the full no-saving assertion.

## Controls and scope

For the shortcut map with odd branch \((ax+b)/2\), the suffix
carry pair in (1) is

\[
 b(4a^3+16a^2+32a+128),\qquad b(16a+32).
\]

Applied to the same affine rows \(P-5,a^2P-1\), their constant
numerators agree at \((a,b)=(3,1)\), with common value 71.
At \((3,-1)\) they are \(-881,-89\), and at \((5,1)\) they
are \(-1937,87\). Thus the joining identity used by the proof fails
on both native controls; their prefix behavior is not assumed to
match the plus-three prefix either.

The statement concerns one ordinary source and an explicit ordinary
positive donor at each exponent. It proves no all-source convergence
and no eventual joining assertion on the missing exponent classes.
