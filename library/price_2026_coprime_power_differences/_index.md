---
name: price_2026_coprime_power_differences
title: "Price (2026): Coprime Power Differences"
desc: |
  A public, unpublished manuscript proving log K(n) << tau(n) (log(n+2))^2
  for the least k >= 2 with gcd(k^n - 1, 2^n - 1) = 1, and hence an eventual
  bound exp(n^((log 2 + eps)/log log n)) for it and for H(n). Context beside
  the gcd(2^n - 1, 3^n - 1) bounds of the cycle question's divisor lattice
  and gcd-bound door.
tags: []
sources: []
license: unstated
created: 2026-09-05T08:41:37Z
updated: 2026-10-16T00:44:01Z
---

# Price (2026): Coprime Power Differences

[[_index|..]]

[[price_2026_coprime_power_differences/corollary_1_2|corollary_1_2]]: The coprimality thresholds H(n) and K(n) are eventually below exp of
n to the (log two plus epsilon) over log-log n for every positive epsilon.

[[price_2026_coprime_power_differences/formal_source.json|formal_source.json]]: ...

[[price_2026_coprime_power_differences/growth_constant|growth_constant]]: A positive lower bound and the finite upper bound give a common growth
constant by a limit superior, without identifying its value.

[[price_2026_coprime_power_differences/lemma_2_1|lemma_2_1]]: Truncated inclusion-exclusion finds a positive integer avoiding every
forbidden class with logarithm controlled by the total local density.

[[price_2026_coprime_power_differences/lemma_3_1|lemma_3_1]]: A direct prime-power product estimate gives the sharp log-two constant
in the eventual upper bound for log tau(n).

[[price_2026_coprime_power_differences/source_snapshot.json|source_snapshot.json]]: ...

[[price_2026_coprime_power_differences/theorem_1_1|theorem_1_1]]: For every n at least two, the least coprime-partner base K(n) satisfies
log K(n) at most an absolute constant times tau(n) log-squared(n+2).

***

*Coprime Power Differences*, a public manuscript whose author line reads
**GPT 5.6 Sol Pro**, shared by **Liam Price** in a
[partial proof claim](https://www.erdosproblems.com/forum/thread/820/proof-claims#proof-claim-64),
submitted 16 July 2026 at 18:02:16 as displayed by erdosproblems.com. Price's
claim attributes the mathematical work to GPT 5.6 Sol Pro and the formalization
to Claude Fable 5. The manuscript itself has no date or version number.

**Canonical snapshot.** The [public Overleaf
manuscript](https://www.overleaf.com/read/kvjrzdkwkgkx#010e4a) was accessed 5
September 2026. The copy read for this card is a four-page PDF typeset locally
from its unchanged downloaded `main.tex`, using pdfLaTeX with shell escape
disabled and two passes to resolve references. It is a source snapshot, not a
publisher PDF or an attested public build. Neither the typeset file nor its
origin record is held, and the text is not held. No notice is printed on the
four pages of the locally typeset file; the hosting service's
terms (https://www.overleaf.com/legal, read 2026-10-02) say "We don't claim any
ownership of your stuff" and grant readers of a shared project no license; the
term is unstated.

The typeset PDF is not separately hashed. The snapshot's relationship to the
exact text present on 16 July is not known; all page labels below refer to the
acquired September snapshot.

## Mathematics and proof coverage

For $n\ge2$, the manuscript (p. 1) lets $K(n)$ be the least $k\ge2$ with
$\gcd(k^n-1,2^n-1)=1$, Erdős's $H_1(n)$, and $H(n)$ the least $b\ge3$ for
which some $2\le a<b$ has $\gcd(a^n-1,b^n-1)=1$. Its results, with the
snapshot's labels and pages:

- [[price_2026_coprime_power_differences/theorem_1_1|Theorem 1.1]]
  (p. 1; proof pp. 2–3): one absolute constant $C>0$ gives
  $\log K(n)\le C\tau(n)(\log(n+2))^2$ for every $n\ge2$.
- [[price_2026_coprime_power_differences/corollary_1_2|Corollary 1.2]]
  (p. 1; proof p. 4): as $n\to\infty$,
  $\log\log K(n)\le(\log2+o(1))\log n/\log\log n$, and so, for every
  $\epsilon>0$ and all sufficiently large $n$,
  $H(n)\le K(n)<\exp(n^{(\log2+\epsilon)/\log\log n})$.
- [[price_2026_coprime_power_differences/lemma_2_1|Lemma 2.1]]
  (p. 1; proof p. 2): a finite sieve finding a small positive integer
  outside a forbidden set of at most half the residues modulo each of
  finitely many primes.
- [[price_2026_coprime_power_differences/lemma_3_1|Lemma 3.1]]
  (p. 3): the upper half of Wigert's maximal order of $\tau(n)$, with a
  proof included.

Each page states the result and sketches the argument in the corpus's own
words. The
[[erdos_1974_remarks_problems_number_theory/threshold_comparison|threshold existence and comparison]]
is shared with Erdős's 1974 source. One strict inequality in the proof of
Theorem 1.1 (p. 3) fails in the case with no non-compulsory prime divisor;
the weak form holds and suffices, as the theorem page notes.

The manuscript states (p. 1) that it does not address whether $H(n)=3$
infinitely often or whether $\log2$ is optimal. The corpus's
[[price_2026_coprime_power_differences/growth_constant|growth-constant page]]
is not a result of the manuscript: it combines Corollary 1.2 with a separate
lower bound for $H(n)$. The
[[erdos_1974_remarks_problems_number_theory/equation_3|original lower-bound mechanism]]
and the
[[bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|BCZ fixed-base gcd estimate]]
have different conclusions.

**Read status.** Claims checked: Theorem 1.1, Corollary 1.2, Lemma 2.1 and
Lemma 3.1 were read clause by clause against the September snapshot, with
their labels and pages. The proofs were read for the sketches on the
result pages; no independent review of them is recorded.

## Public claim and formal evidence

The claim's summary presents it as answering the upper-bound question for
$H(n)$, and erdosproblems.com explicitly does not certify submitted claims. The
two visible claim comments were also retrieved on 5 September 2026. One, by
Price on 16 July, links the proposed Lean source; the other, by account
`rickyc` on 17 July, reports that GPT Sol independently suggested the same
result. That comment is not a mathematical referee report or formal
verification record. No publication or broader community acceptance is
established by these materials.

The proposed formalization is encoded in a public Lean playground link in
[Price's comment](https://www.erdosproblems.com/forum/thread/proof-claim:2e58a1390acd4e6b89490b881ad2c77a#post-7756).
The library does not hold the link's decoded source. Its selected playground
project is `mathlib-v4.28.0`. Decoding was checked by exact recompression,
allowing only Base64 padding differences.

The source defines $K$ as a minimum over bases at least two and $H$ as a
minimum over $b\ge3$ with a partner $2\le a<b$. It names eventual theorems
`K_lt_exp`, `H_le_K_and_K_lt_exp`, and `H_lt_exp` with the displayed
$\log2+\epsilon$ exponent, and states a quantitative constant $500$ in its
uniform bound. Its header's “built” assertion is a source claim.
**No local Lean build or full code review has been performed**, and this
compilation does not certify the value $500$. It also does not infer proof
identity between the manuscript and the longer formal source: for example,
the divisor lemma is numbered 3.1 in this manuscript snapshot but 3.2 in the
formal source's comments.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result. Since $K(n)>2$, $K(n)=3$ exactly
when $\gcd(2^n-1,3^n-1)=1$, the gcd the cycle question studies at the pair
$(2,3)$, and the manuscript states (p. 1) that it does not address whether
$H(n)=3$, the same condition, holds infinitely often. A prime $p$ dividing that
gcd has $\operatorname{lcm}(\operatorname{ord}_p2,\operatorname{ord}_p3)$
dividing $n$, and that lcm is the index of the lattice of
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73, the cycle area's divisor-lattice structure]].
The manuscript's bound concerns how far past $k=3$ a coprime partner of
$2^n-1$ can lie, not the size of $\gcd(2^n-1,3^n-1)$, which the
[[bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|Bugeaud–Corvaja–Zannier bound]]
controls, nor the gcd of a cycle numerator with $2^A-3^K$ that
[[../wiki/research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound/_index|L372's gcd-upper-bound door]]
needs. It is unpublished and unreviewed. No claim or lead cites the source.
