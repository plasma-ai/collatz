---
name: library/anashin_2011_van_der_put_automata/theorem_4_2
desc: |
  Anashin's Theorem 4.2: a 1-Lipschitz p-adic map has a finite automaton
  realization exactly when its normalized van der Put coefficients form
  a finite rational p-adic set and have finite p-kernel.
tags: []
sources: []
created: 2026-09-11T02:42:44Z
updated: 2026-09-11T03:13:23Z
---

# library/anashin_2011_van_der_put_automata/theorem_4_2

***

Vladimir Anashin, *Automata finiteness criterion in terms of van der Put
series of automata functions*, arXiv:1112.5089v1 [cs.FL], 21 December 2011.
The [[library/anashin_2011_van_der_put_automata/_index|source digest records the
held version and its coverage]]. The statement is on manuscript page 7,
[PDF page 7](anashin_2011_van_der_put_automata.pdf#page=7), zero-based PDF
index 6. All locations below refer to this eleven-page manuscript, not the
journal version.

The following reading-status and proof-coverage account is the historical
author account at revision `0858dab15f111a8cb1750ae4fe5cb53962e2b0b9`. The
independent fresh-context review and its broader contextual exposure are
recorded separately.

**Read status: claims checked**, limited to Theorem 4.2 and the definitions
and supporting statements explicitly identified below. The source proof has
not been read or verified. The statement and conventions were compared clause
by clause with primary page images; this is author checking, not independent
fidelity acceptance or a Collatz claim tier.

## Statement

Let $p$ be a prime and let $f:\mathbb Z_p\to\mathbb Z_p$ be a 1-Lipschitz
function. Write its normalized van der Put expansion, in the notation of
(3.9), as

$$
f(x)=\sum_{m=0}^{\infty} b_m p^{\ell(m)}\chi(m,x)
\qquad(x\in\mathbb Z_p),\qquad b_m\in\mathbb Z_p,
$$

where $\ell(0)=0$ and $\ell(m)=\lfloor\log_p m\rfloor$ for $m\geq1$.
The characteristic functions $\chi$ and normalization are specified below.
Then $f$ is the automaton function of a finite automaton **if and only if**
the following two conditions hold simultaneously:

1. **(i)** The set $B_f=\{b_m:m=0,1,2,\ldots\}$ is a finite subset of
   $\mathbb Q\cap\mathbb Z_p$.
2. **(ii)** The $p$-kernel of the entire sequence $(b_m)_{m\geq0}$ is finite.

Thus finite automaton realization implies both (i) and (ii); conversely,
both (i) and (ii), for the given 1-Lipschitz map and its coefficients, imply
that a finite automaton realizing $f$ exists. Neither condition is omitted.
The source's global prime convention is stated on page 3 and made explicit
for this criterion on page 4. The theorem covers any prime $p$, including 2;
it is not asserted here for composite bases.

“Finite automaton realization” is existential: there is a finite reachable
initial transducer of the kind below with automaton function $f$. It does
not say that every presentation of $f$ has finitely many states. The source
explicitly notes on page 6 that different automata can have the same function.

## Automaton and arithmetic conventions

Pages 2–3 define an initial transducer
$\mathfrak A(s_0)=\langle I,\mathcal S,O,S,O_{\rm out},s_0\rangle$.
Here $I$ and $O$ are finite nonempty input and output alphabets, $\mathcal S$ is a nonempty
state set, $s_0\in\mathcal S$ is the initial state, and
$S:I\times\mathcal S\to\mathcal S$ and
$O_{\rm out}:I\times\mathcal S\to O$ are the transition and output
functions. The notation $O_{\rm out}$ merely distinguishes the source's
output function from its output alphabet. For the theorem, both alphabets
are the $p$ digits $\mathbb F_p=\{0,\ldots,p-1\}$.

The transducer reads one input digit and emits one output digit at each step.
Words are written $\chi_{n-1}\cdots\chi_1\chi_0$ and are read from the
right: $\chi_0$ first. They represent
$\sum_{i=0}^{n-1}\chi_i p^i$, so this is least significant digit first.
Only reachable transducers are considered: for each $s\in\mathcal S$,
some finite input word carries $s_0$ to $s$. “Finite” means
$\lvert\mathcal S\rvert<\infty$; otherwise the reachable transducer is
infinite. The general definition permits infinite state sets.

For every $z=\sum_{i\geq0}\chi_i p^i\in\mathbb Z_p$, equation (1.1) on
page 3 defines the automaton function by its output digits, with
$\delta_i(z)=\chi_i$ for every $i\geq0$:

$$
\delta_i(f_{\mathfrak A(s_0)}(z))=O_{\rm out}(\delta_i(z),s_i)
\quad(i\geq0),\qquad
s_{i+1}=S(\delta_i(z),s_i)\quad(i\geq0).
$$

The second formula is the source's state recursion with its index shifted by
one. Theorem 2.2 on page 4 states that every such automaton function is
1-Lipschitz, and that every 1-Lipschitz $f:\mathbb Z_p\to\mathbb Z_p$ is
an automaton function, allowing an infinite state set. This does not supply
finite-state realization without Theorem 4.2's additional conditions.

For clarity, the standard arithmetic notation used here is
$\mathbb Z_p=\{\sum_{i\geq0}x_i p^i:x_i\in\{0,\ldots,p-1\}\}$,
with $|p|_p=p^{-1}$. A nonzero difference whose first nonzero digit is at
position $k$ has norm $p^{-k}$, and $|0|_p=0$. “1-Lipschitz” means

$$
|f(x)-f(y)|_p\leq |x-y|_p\qquad\text{for every }x,y\in\mathbb Z_p.
$$

This spells out the source's terminology; it is not a separately numbered
source display. Likewise, a rational member of $\mathbb Z_p$ is a rational
number whose denominator in lowest terms is not divisible by $p$.

## Coefficients and kernel

Section 3, pages 6–7, defines $n(m)=\ell(m)+1$. Thus $n(0)=1$, and for
$m>0$, $n(m)$ is determined by $p^{n(m)-1}\leq m\leq p^{n(m)}-1$.
The source writes $\lfloor\log_p0\rfloor=0$ by convention; $\ell$ above
avoids presenting this as an ordinary real logarithm. Its characteristic
function definition on page 6 and congruence display (3.8) on page 7 give,
for every integer $m\geq0$ and every $x\in\mathbb Z_p$,

$$
\chi(m,x)=
\begin{cases}
1,&|x-m|_p\leq p^{-n(m)},\\
0,&\text{otherwise},
\end{cases}
\qquad
\chi(m,x)=1\ \Longleftrightarrow\ x\equiv m\pmod{p^{n(m)}}.
$$

For a continuous $f:\mathbb Z_p\to\mathbb Z_p$, (3.6) gives the unique
van der Put coefficients $B_m\in\mathbb Z_p$ in
$f(x)=\sum_{m\geq0}B_m\chi(m,x)$. Equation (3.7) specifies

$$
B_m=
\begin{cases}
f(m),&0\leq m<p,\\
f(m)-f(m-m_{n-1}p^{n-1}),&m\geq p,
\end{cases}
$$

where in the second case
$m=m_0+m_1p+\cdots+m_{n-1}p^{n-1}$, $n=n(m)$,
$m_j\in\{0,\ldots,p-1\}$ for $0\leq j<n$, and $m_{n-1}\ne0$.
Theorem 3.1, attributed there to Anashin–Khrennikov–Yurova [3], states that
$f$ is 1-Lipschitz if and only if it has the representation (3.9) with
$b_m\in\mathbb Z_p$ for every $m\geq0$. Comparing (3.6) and (3.9), the
normalization is

$$
B_m=p^{\ell(m)}b_m\qquad(m\geq0).
$$

In particular $b_m=B_m=f(m)$ for $0\leq m<p$, including $m=0$.
Theorem 4.2's rationality, finite-set and kernel conditions concern the
normalized $b_m$, not the unnormalized $B_m$.

The definition immediately before Theorem 4.1 on page 7 is, with its
subsequence-scale variable renamed $r$,

$$
\ker_p(b)=
\left\{(b_{jp^r+t})_{j\geq0}:
 r,t\in\mathbb Z_{\geq0},\ 0\leq t<p^r\right\}.
$$

Finiteness means finitely many distinct infinite subsequences, with equality
at every index $j$. The scale $r=0$ is included and gives the original
sequence. Neither a finite sample of coefficients nor a bounded collection of
scales substitutes for conditions (i) and (ii).

**Printed discrepancy.** The prose immediately before (3.8) prints the ball's
coset as $m+p^{\lfloor\log_p m\rfloor-1}\mathbb Z_p$, while the page 6
definition and the modulus in (3.8) use exponent
$\lfloor\log_p m\rfloor+1$. The definition retained here follows that
explicit norm inequality and congruence display. The discrepant prose is not
silently transcribed as if it printed the latter exponent. No other edition
or erratum has been consulted.

## Proof pointer and coverage limits

The heading “Proof of Theorem 4.2” begins on manuscript/PDF page 8 (PDF index
7). Only the heading and page number were image-checked there; the proof and
its end location have not been read. Theorem 3.1's external reference [3]
and the Section 3 background references [9, 11] have not been opened, so
proof-level dependency closure is unresolved. All definitions needed for the
statement above are available in the inspected manuscript packet. The
optional automaticity and algebraic-series reformulations are not extracted.

| Manuscript/PDF page(s) | Zero-based PDF index/indices | Inspected scope retained here |
| --- | --- | --- |
| 1 | 0 | Title, author, version and date. |
| 2–3 | 1–2 | Initial/reachable/finite transducer, input order, domain/base and (1.1). |
| 4 | 3 | Prime scope and Theorem 2.2 statement. |
| 6–7 | 5–6 | Definitions (3.6)–(3.8), normalization Theorem 3.1/(3.9), kernel definition and Theorem 4.2. |
| 8 | 7 | Proof heading and printed page number only. |

The source's Proposition 2.1, alternative criterion Theorem 4.5, source
proofs and bibliography have not received statement/proof coverage here.
The journal version and the 2006 Anashin companion are outside this reading.

The [[library/anashin_2011_van_der_put_automata/evidence/verify/theorem_4_2/_index|attached independent fresh-context review record]]
reports source-statement/convention fidelity PASS for the frozen revision. It
read the complete selected pages 1, 2, 3, 4, 6, 7 and 8 as images and text,
including visible proof context. That exposure neither changes the author
coverage table above nor verifies a proof or optional result. The printed
discrepancy, external proof closure and application obligations remain as
stated; no tier or new verdict attaches to this filing/status text.

## Tracking-dictionary use: an unresolved application

The [[research/spine_potential/g1_tower_kill_l527/routes/tracking_dictionary_excess_census/_index|tracking-dictionary
route invokes the criterion to restrict finite-state forecast instruments]].
Its dictionary describes the forecast bit from the strict past, and its
attribution paragraph combines a prefix split for $\Phi$ with the unnamed
van der Put criterion to assert an infinite-state forecast automaton.

There are two notation collisions to resolve when applying the source. The
route's `b_N` denotes a forecast **bit**, whereas the source's $b_m$ denotes
a normalized van der Put **coefficient**; these are not identified by the
citation. In the displayed prefix split, the route uses `p` for a prefix,
whereas the source uses $p$ for the prime base (specialized to 2 here).

Theorem 4.2 supplies a criterion for a specified whole-input map on
$\mathbb Z_2$. To use it for that assertion, the application must identify
which map is realized by the forecast instrument and its input/output
encoding, establish the 1-Lipschitz hypothesis, identify its normalized
coefficients, and show failure of (i) or (ii). Any transfer from a statement
about $\Phi$ to the forecast map also needs an argument. Merely displaying
an infinite-state realization does not exclude a finite realization of the
same function.

These are application obligations, not conclusions of the source theorem.
The inspected consumer excerpts do not supply this explicit coefficient/kernel
application. No prefix-split proof, assessment of the route's restriction,
or claim about the uninspected remainder of the consumer is made here.
