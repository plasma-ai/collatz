---
name: theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates
title: "L11906: Adjacent full-context source coordinates"
desc: "Exact neighboring context coordinates retain ordinary integrality, the five-divisible source subset and the closing case."
tags: []
sources: []
id: L11906
statement: "For the affine binary system and full CRT contexts defined in Conventions, compatible rational reference coordinates satisfy the adjacent identity (A2). At a changed wrap letter the two raw wrap divisors are coprime, and the least common multiple of the two adjacent coordinate denominators of a closed rational itinerary is its phase denominator. For C=K and C=K/5, 5*rho_(K/5)=rho_K+mu*M with 0<=mu<=4, and 5 divides rho_K exactly when mu=0. At radius m-1 of a closed word, the raw wrap coordinate is (Z_(i+1)-Z_i)/(2*3^266); the denominators of the two adjacent scaled coordinates at an A/B turn have least common multiple equal to the denominator of Y=Z/5. All identities include ordinary closure and assert no exclusion of it."
status: proved
tier: 0
lean: Collatz.L11906.claim
depends_on: []
created: 2026-10-29T07:59:09Z
updated: 2026-11-24T18:27:42Z
---

# L11906: Adjacent full-context source coordinates

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_proof|_proof]]: Full-context CRT, neighboring denominators, the five-divisible source filter and the period-radius coboundary.

***

## Conventions


Put

\[
a=3^{266},\quad b=2^{422},\quad
\alpha=a/b,\quad\beta=3a/(2b),\quad K_0=K/5,
\]

where

```text
K = 1551848006402113504948370330097145984603738386486617026684794267558205.
```

For \(C\in\{K,K_0\}\), write
\(T_x^C(z)=3^{266+x}z/2^{422+x}+C\), with letters
\(x=0\) (A) and \(x=1\) (B). Put \(s(x)=422+x\),
\(r(x)=266+x\). For a nonempty binary word, start at
\(P=Q=1,S=0\) and append letters by

\[
P\leftarrow3^{r(x)}P,\qquad
S\leftarrow3^{r(x)}S+2^{s(x)}Q,\qquad
Q\leftarrow2^{s(x)}Q,
\]

where the right sides use the old values. Then
\(T_w^C(z)=(Pz+CS)/Q\). Put \(D=Q-P\). A positive-closing
word means \(D>0\); its unique positive rational closed phase is
\(z=CS/D\). A primitive word has no smaller cyclic period.


## Full contexts and ordinary points

A context has \(p\ge0\) past letters and \(f\ge1\) future letters,
including the input letter at the current phase. Its modulus is

\[
M(c)=2^{1+\sum_{h=0}^{f-1}s(w_h)}
     3^{266+\sum_{h=-p}^{-1}r(w_h)}.
\]

The dyadic residue is obtained from the exact valuation at the last
future input, then inverting the previous future rows. The triadic residue
starts at \(C\pmod a\) before the prescribed past, then passes those
past rows forward. The least simultaneous residue is \(\rho_C(c)\).
This defines one residue modulo the full product, not separate choices
of future and past inputs. A symmetric radius \(j\) means \(p=j,f=j+1\).

Every rational closed phase has denominator prime to six. Its numerator
has the exact dyadic valuation of its input letter: in the formula for
\(S\), its first summand has strictly smaller dyadic valuation than all
later summands. Also \(CS/D\equiv C\pmod a\), since
\(S\equiv Q\pmod a\) and \(D\equiv Q\pmod a\).
Rotation and iteration give both full-context residues at every phase.
The maps preserve the common reduced denominator, since it is prime to six.
Thus one ordinary phase forces every rotated phase to be ordinary, with
its exact prescribed valuation. This proves

\[
\text{ordinary closure at offset }C\quad\Longleftrightarrow\quad D\mid CS.
\]

Two ordinary phases with the same complete context differ by a multiple
of \(M(c)\). In a primitive closed word the phases are distinct: equal
values would have equal exact valuations and equal deterministic futures,
forcing a smaller cyclic word period. These facts also explain why local
rational compatibility alone cannot substitute for an ordinary source.

## Standing and verification

The [proof](_proof.md) specifies the adjacent identity and every context
obligation. The declaration named in the `lean:` field,
`Collatz.L11906.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded: author-recorded,
tier 0. Its finite replay, including changed-offset and native controls, is
part of the shared evidence command below.

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

Run from the repository root. The executable evidence index states the
finite coverage and limitations.

## Roadmap

The identities are proved at author standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|source-conditioned exclusion sketch]]
retains the missing inequality on the two actual integer coordinates.
