---
name: bloom_2026_erdos_problem_251_discussion/proof_claims_20260917
desc: ...
tags: []
sources: []
created: 2026-10-15T23:40:39Z
updated: 2026-10-15T23:40:39Z
---

# bloom_2026_erdos_problem_251_discussion/proof_claims_20260917

<https://www.erdosproblems.com/forum/thread/251/proof-claims>, saved at 2026-09-17T07:37:46Z.

OPEN This is open, and cannot be resolved with a finite computation.

Is

$$\sum \frac{p_n}{2^n}$$

irrational? (Here $p_n$ is the $n$th prime.)

[\#251](https://www.erdosproblems.com/251): [\[Er58b\]](#bib-container251)[\[ErGr80,p.62\]](#bib-container251)[\[Er88c,p.103\]](#bib-container251)

[number theory](https://www.erdosproblems.com/tags/number%20theory) \| [irrationality](https://www.erdosproblems.com/tags/irrationality)

Erdős [\[Er58b\]](#bib-container251) proved that $\sum \frac{p_n^k}{n!}$ is irrational for every $k\geq 1$.

In [\[Er88c\]](#bib-container251) he further conjectures that $\sum \frac{p_n^k}{2^n}$ is irrational for every $k$, and that if $g_n\geq 2$ and $g_n=o(p_n)$ then

$$\sum_{n=1}^\infty \frac{p_n}{g_1\cdots g_n}$$

is irrational. (The example $g_n=p_n+1$ shows that some condition on the growth of the $g_n$ is necessary here.)

The decimal expansion of this sum is [A098990](https://oeis.org/A098990) on the OEIS.

Proof expositions (0)

If you would like to contribute an exposition of a proof related to this problem, please message a moderator or leave your exposition as a comment.

No proof expositions yet.

[Comments (9)](https://www.erdosproblems.com/forum/discuss/251) [Proof claims (1)](https://www.erdosproblems.com/forum/thread/251/proof-claims)

More information and links

This page was last edited 28 September 2025. ([View history](https://www.erdosproblems.com/history/251)) ([View the LaTeX source](https://www.erdosproblems.com/latex/251))

When referring to this problem, please use the original sources of Erdős. If you wish to acknowledge this website, the recommended citation format is:

T. F. Bloom, Erdős Problem \#251, https://www.erdosproblems.com/251, accessed 2026-09-17

From the [external database](https://github.com/teorth/erdosproblems). (You can [help update](https://github.com/teorth/erdosproblems) this.)

Formalised statement? [Yes](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/251.lean)

OEIS [A098990](https://oeis.org/A098990)

Reactions

Likes [ebarschkis](https://www.erdosproblems.com/forum/user/ebarschkis), [Prasannam](https://www.erdosproblems.com/forum/user/Prasannam), [qrdl](https://www.erdosproblems.com/forum/user/qrdl), [jizert](https://www.erdosproblems.com/forum/user/jizert)

Open to collaboration None

Currently working on None

Looks difficult None

Looks tractable None

Could be formalisable None

Working on formalising None

There is 1 proof claim (partial or full) for this problem.

**Appearing on this page is no guarantee of proof correctness, and does not mean that anyone associated with this site has examined any part of the proof.**

[Submit your own proof claim](https://www.erdosproblems.com/forum/thread/251/submit-proof)

A **partial** proof claimed by Stefan Ringer (using GPT 6 Astra, Fable 5.1).

**Summary:** Conditional claim: Under Kuperberg's uniform Hardy–Littlewood conjecture, for each fixed integer $B\ge2$, $\sum_{n\ge1}p_nB^{-n}$ is normal to base $B$, with orbit star discrepancy $D_N^*\ll_B(\log\log N)^{-1/2}$. Periodic rational local gap-polynomial series are rational exactly when they telescope, and normal otherwise. A computable normal form determines all rational linear relations; independent classes have jointly equidistributed orbits.\
Unconditional claim: The classification holds for suitably rough integers. Also, $\sum_{n\ge1}p_nB^{-S_n}$ is normal for $S_n=\sum_{j=1}^n\lceil\log_B\log(j+3)\rceil$.

Proof: The algebra identifies telescopes as precisely those polynomials invisible to every one-point variation. Otherwise, resampling one point in the sieve model yields absolute continuity. A one-sided comparison transfers this to actual orbit limits; the carry recurrence makes them invariant, hence Lebesgue. No local equidistribution is needed.

**Notes:** I believe there is much more to explore here. Unfortunately, I won't be able to invest much more time into this problem at the moment. While I tried to highlight connections to existing literature, possible transfers, and the high level idea of the proof, I think it would still benefit from a proper digestion. If someone wants to build on this or turn this into a formal paper, I'd be open to a collaboration.

\| [External link to proof](https://github.com/StefanRinger/erdos-251/blob/main/paper/prime_gap_normality.pdf) \| [External link to formalisation](https://github.com/StefanRinger/erdos-251/tree/main/lean) \|

Submitted 2026-09-13 16:24:50 by [stefanringer](https://www.erdosproblems.com/forum/user/stefanringer)

▶ Comments (0)
