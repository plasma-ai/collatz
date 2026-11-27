---
name: theory/models_computation/annular_gluing/L5013_periodic_height_coverage/_refutation
title: "A compact coherent word without a periodic height exclusion"
desc: "Soundness of the primitive-period criterion, a complete finite counterexample to coverage, and failure of the real-interval repair."
tags: []
sources: []
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:00:00Z
---

# A compact coherent word without a periodic height exclusion

***

This is an author-recorded refutation of the [coverage claim](_index.md).
It separates a valid certificate from the false assertion that this
certificate class handles every coherent relaxed failure.

## Windows and complete word

For an odd positive rational \(q\), let
\(a(q)=v_2(3q+1)\) and \(S(q)=(3q+1)/2^{a(q)}\); both numerator and
denominator of \(q\) are odd. Let \(n_t=S^tq\),
\(A_t=\sum_{i<t}a(n_i)\), \(w_t=19t-10A_t\), and

\[
H(n)=\lfloor16\log_2n\rfloor,\quad
j_t=\max\{s\ge t:A_s\le A_t+H(n_t)\},\quad
\mu_t=\max_{t\le s\le j_t}w_s.
\]

Set \(T=j_1=1+J(Sq)\), \(\lambda(n_t)=\mu_t-w_t\),
\(R(n_t)=n_t^{10}2^{\lambda(n_t)}\), and
\(10X(q)=(\mu_1-\mu_0)^+\).
All states needed here are greater than 33, so every horizon is finite
and nonnegative. The closure word consists of the first
\(L=1+\max_{0\le t\le T}j_t\) valuation letters. It includes the
first letter beyond every horizon, thus certifying the exits too.
The exact prefix carries satisfy

\[
C_0=0,\quad C_{t+1}=3C_t+2^{A_t},\qquad
n_t(x)=\frac{3^tx+C_t}{2^{A_t}}.
\]

## Sound local-period exclusion

For every start \(0\le t<L\) and every \(1\le p\le L-t\), take
the word of length \(p\) starting at \(t\). Let its total valuation
be \(B\) and its carry be \(C_v\). Its periodic center in lowest
terms is

\[
\frac bd=\frac{C_v}{2^B-3^p},\qquad d>0.
\]

The integers \(b,d\) are odd, and the center may be negative. The
center follows the repeated word exactly in the odd 2-adic rationals:
the inverse affine step \((2^a y-1)/3\) takes an odd rational to an
odd rational and has precisely the prescribed forward valuation.
Iterating backwards around the fixed point verifies every letter.

Let \(e\) be the longest endpoint for which the substring from \(t\)
to \(e\) repeats these \(p\) letters, allowing an incomplete last
repetition. Any integer \(m\) realizing the full word must satisfy

\[
v_2(F(m))\ge A_e+1,\qquad
F(x)=d3^tx+dC_t-b2^{A_t}.                            \tag{1}
\]

Indeed two odd inputs with the same \(r\)-letter word agree modulo
\(2^{\text{total valuation}+1}\); pulling that congruence back
through the original prefix proves (1). Divide the coefficients of
\(F\) by their full gcd. This gcd is odd since its leading coefficient
is odd. Write the resulting primitive form as \(\widehat F(x)\);
its required valuation is still \(A_e+1\).

Let \(I_k\) be the odd integers in \([2^k,2^{k+1})\). The criterion

\[
\max_{x\in I_k}|\widehat F(x)|<2^{A_e+1},\qquad
\widehat F(x)\ne0\quad(x\in I_k)                    \tag{2}
\]

soundly excludes every integer in that annulus from realizing the word.
An integer divisible by the specified power of two with smaller absolute
value must be zero, and the second condition excludes that case. The
maximum is attained at one of the two extreme odd integers.

Only the longest match for each \((t,p)\) need be tested: a shorter
match has the same form and a weaker divisibility requirement. Thus the
policy includes every local period, every original prefix, and all
common odd factors. The integer-root exception is essential: the four
specified \(3x-1\) and \(5x+1\) control cycles have an integer center
and zero displacement, which prevents a false exclusion.

## Exact counterexample to coverage

The source numerator, denominator and closure word are in
`wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/assets/period_height_witness.json`.
They specify one exact rational \(q\), independently of any search
procedure. Its numerator has 1426 bits and its odd denominator has
1388 bits. The full replay gives

\[
207450897437<q<207450897439,\qquad 2^{37}<q<2^{38},
\]
\[
T=387,\quad A_T=611,\quad u=401,\quad B=635,
\]
\[
\lambda(q)=1224,\quad\lambda(n_T)=1269,\quad
\mu_T-\mu_0=1288,\quad10X(q)=21.
\]

Every \(R(n_t)\), \(1\le t\le T\), is at least \(R(q)\).
These are comparisons with the original source, not assertions of
successive monotonicity. All retained states are greater than 33.
The exact rational comparison
\((1+C_T/(3^Tq))^{10}<2\) proves \(E_T<1/10\).

The closure word has \(L=797\) letters and total valuation 1260.
For every one of the \(797\cdot798/2=318003\) primitive forms,

\[
|\widehat F(q)|\ge64\cdot2^{A_e+1}.                 \tag{3}
\]

Thus no form satisfies (2) over the annulus containing \(q\). The
smallest dyadic surplus at \(q\) is six bits. The best annular form
has \(t=38,p=665,e=715\); its required divisibility exponent is 1131,
whereas its maximum annular displacement has 1138 bits. Every common
odd factor has been removed before this comparison. This verifies the
negation of the claimed coverage with no fixed-period cutoff.

## Tested real-localization repair

For this fixed word, both \(x=207450897437\) and \(x=207450897439\)
satisfy every real horizon condition

\[
2^{A_{j_t}-A_t}\le n_t(x)^{16}<2^{A_{j_t+1}-A_t}
\quad(0\le t\le T),
\]

and every rank comparison

\[
n_t(x)^{10}2^{\mu_t-w_t}\ge x^{10}2^{\mu_0}.
\]

Each condition defines an interval in the original real variable:
the affine states increase with \(x\), while
\(n_t(x)/x=3^t/2^{A_t}+C_t/(2^{A_t}x)\) decreases.
Hence the complete feasible real interval contains both adjacent odd
integers and the rational witness between them. At either of these
integers, every point-height test still satisfies (3). Restricting the
certificate to the real feasible interval therefore does not repair it.

The integers do not realize this word. Their first exact valuation
mismatches occur at indices 0 and 4. Their actual integer windows have
\(X_{16}=0\) and immediate rank descent. They are not integer
counterexamples to \(P_{16}\).

## What the complete residue does prove

For any word of length \(L\), total valuation \(A\), and carry \(C\),
its exact odd cylinder is the single class

\[
r=(2^A-C)3^{-L}\pmod{2^{A+1}},\qquad0<r<2^{A+1}.
\]

For this witness the direct carry computation and the independent
calculation \(q_{\rm num}q_{\rm den}^{-1}\bmod2^{1261}\) agree.
The residue has 1261 bits, so lies outside the source annulus. This
excludes the individual cylinder by exact modular inversion.
It does not bound the least residues of all coherent failing words.
The sound criterion (2), the false relaxed coverage claim, and the open
integer supplier remain separate statements.

## Verification scope

The entry point rebuilds the rational orbit with `Fraction`, computes
all horizon floors using integer powers, checks every rank comparison,
enumerates every \((t,p)\), and verifies the two neighbors and residue.
The required witness is finite and small; the much larger rational
cycle used to discover it is not a premise. The same entry point also
replays examples where the whole-word-period rule fails but the stronger
anchored rule succeeds. These tests document a substantive repair
before its exact limit above.
