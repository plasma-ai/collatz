---
name: lothaire_2002_algebraic_combinatorics_words/proposition_2_2_24
desc: "Proposition 2.2.24: the standard recursion gives characteristic prefixes for n at least one; a published-source word identity, not a gap-floor theorem."
tags: []
sources: []
created: 2026-10-28T03:33:43Z
updated: 2026-10-28T03:33:43Z
---

# lothaire_2002_algebraic_combinatorics_words/proposition_2_2_24

***


## Imported statement and convention

For irrational $\alpha=[0;1+d_1,d_2,\ldots]$, $d_1\ge0$, $d_i>0$ for
$i>1$, set $s_{-1}=1$, $s_0=0$ and $s_n=s_{n-1}^{d_n}s_{n-2}$.
For $n\ge1$, these words are prefixes of $c_\alpha$ and converge to it.

Locator: Proposition 2.2.24, chapter file page 67 (PDF page 28), in the
edition identified by the [[lothaire_2002_algebraic_combinatorics_words/_index|source card]].
The statement and proof were read on the page image on 2026-10-28.
This is a published-source import, not a complete proof reconstruction or
an independent audit. The proof uses the morphism identity of Corollary
2.2.22. Its explicit induction is for $n\ge1$; that is the scope used
here. When $d_1=0$, the initializer $s_0=0$ is not a prefix of $c_\alpha$.

## Consumer

[[../wiki/theory/models_computation/L9537_dyadic_characteristic_floor_transfer/_index|L9537]]
uses only this word identity, with $0=A$, $1=B$ and $d_1=a_1-1$.
It separately marks the uniform arithmetic floor as open.
