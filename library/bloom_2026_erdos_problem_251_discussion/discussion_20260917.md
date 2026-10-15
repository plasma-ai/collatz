---
name: bloom_2026_erdos_problem_251_discussion/discussion_20260917
desc: ...
tags: []
sources: []
created: 2026-10-15T23:40:39Z
updated: 2026-10-15T23:40:39Z
---

# bloom_2026_erdos_problem_251_discussion/discussion_20260917

<https://www.erdosproblems.com/forum/discuss/251>, saved at 2026-09-17T07:37:41Z.

[![Logo](https://www.erdosproblems.com/static/EPLogo.png)](https://www.erdosproblems.com/)

[Forum](https://www.erdosproblems.com/forum) [Inbox](https://www.erdosproblems.com/dm) [Favourites](https://www.erdosproblems.com/favourites) [Tags](https://www.erdosproblems.com/tags)

[More](javascript:void(0))

[FAQ](https://www.erdosproblems.com/faq) [Prizes](https://www.erdosproblems.com/prizes) [Problem Lists](https://www.erdosproblems.com/lists) [Definitions](https://www.erdosproblems.com/definitions) [Links](https://www.erdosproblems.com/links)

[Forum](https://www.erdosproblems.com/forum)

Menu

[Inbox](https://www.erdosproblems.com/dm) [Favourites](https://www.erdosproblems.com/favourites) [Tags](https://www.erdosproblems.com/tags) [FAQ](https://www.erdosproblems.com/faq) [Prizes](https://www.erdosproblems.com/prizes) [Problem Lists](https://www.erdosproblems.com/lists) [Definitions](https://www.erdosproblems.com/definitions) [Links](https://www.erdosproblems.com/links)

Go

Go

[Dual View](#) [Random Solved](https://www.erdosproblems.com/random_solved) [Random Open](https://www.erdosproblems.com/random_open)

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

Order by [oldest first](https://www.erdosproblems.com/forum/thread/251?order=oldest) or [newest first](https://www.erdosproblems.com/forum/thread/251?order=newest). (The most recent comments are highlighted in a red border.)

- I got Astra to write up a construction showing that a sparse perturbation of the prime gaps can have a rational dyadic sum while retaining the prime growth scale, every fixed eventual congruence, and asymptotically the same short-block statistics. This is a countermodel to certain weaker hypotheses, not a solution of [\[251\]](https://www.erdosproblems.com/251).

  Using zero-based indexing, write $p_{0}=2$, $g_{n}=p_{n+1}-p_{n}$, and

  $$A=\sum_{n\ge0}\frac{g_{n}}{2^{n+1}}.$$

  As Terence Tao observed here on 7 October 2025, summation by parts converts the prime series to the gap series; in this indexing,

  $$\sum_{n\ge0}\frac{p_{n}}{2^{n+1}}=2+A.$$

  Here is the construction. Fix a prefix to leave unchanged and $0\lt \varepsilon\lt 1$. There is one set $S$ of upper Banach density zero and one nondegenerate interval $I\subset(A,\infty)$ such that, for every $r\in I$, nonnegative integer corrections $e_{n}$, supported on $S$, satisfy

  $$\sum_{n\ge0}\frac{g_{n}+e_{n}}{2^{n+1}}=r,
  \qquad
  e_{n}\le (\log(n+3))^\varepsilon\quad\text{eventually}.$$

  The support is chosen before the target value. Both rational and irrational targets occur. Moreover, for every fixed positive integer $q$, eventually

  $$q\mid e_{n},\qquad q\mid E_{n},
  \qquad E_{n}=\sum_{i\lt n}e_{i}.$$

  Consequently $Q_{n}=p_{n}+E_{n}$ is increasing, agrees with the protected prime prefix, satisfies $Q_{n}\sim n\log n$, and eventually agrees with $p_{n}$ modulo each fixed $q$. The later $Q_{n}$ are not asserted to be prime.

  For integer block lengths $m=m(X)\ge1$ with $m=o(\log\log X)$, let $\mu^{g}_{X,m}$ and $\mu^{g+e}_{X,m}$ be the empirical laws of consecutive $m$-gap blocks starting in $[X,2X)$. Then

  $$d_{\mathrm{TV}}(\mu^{g}_{X,m},\mu^{g+e}_{X,m})
  =O_{\varepsilon}\!\left(\frac{m}{\log\log X}\right).$$

  Their distance therefore tends to zero; neither empirical law is asserted to converge.

  The construction uses pairs $(Md,M(D-d))$ at adjacent indices, with positive integers $M,D$ and an integer digit $0\le d\le D$. Their ordinary sum $MD$ is fixed, but their dyadic contribution varies with $d$. A preceding correction preserves cumulative congruences. Spacing these clusters makes the support sparse, while overlapping tail intervals allow the free digits to prescribe the sum.

  The quantitative hypotheses in Johan Land’s conditional irrationality result and StefanRinger’s announced conditional normality result are not shown to survive these modifications. There is no contradiction: absolute statistical agreement tending to zero can still erase every occurrence of a sufficiently rare pattern. The construction also does not establish a sharp boundary at $\log\log X$.

  The construction is [Proposition 1.1 of the short paper](https://github.com/wcook04/plectis-erdos/blob/605b2735ee308e1d1c621c81b8a363e1d4e05925/paper/251/erdos-251-prime-gap-dyadic-series.pdf). Its general form works for any convergent dyadic series with nonnegative integer coefficients and corrections below any prescribed bound tending to infinity; the block-law rate above belongs to the prime-gap specialisation.

  For the actual primes, §4.1 studies the complete tails $T_{N}=\sum_{j\ge1}g_{N+j}2^{-j}$ and their shifts $\sigma_{h}(N)=T_{N+h}-T_{N}$, for integers $h,N\ge1$. The recurrence

  $$\sigma_{h}(N+1)=2\sigma_{h}(N)-(g_{N+h+1}-g_{N+1})$$

  shows that if $|\sigma_{h}(N)|,|\sigma_{h}(N+1)|\lt 1$ and the gaps differ, at least one shift is nonintegral. The gap difference lies in $(-3,3)$; being nonzero and even, it is $\pm2$. Section 6.3 of the [longer record](https://github.com/wcook04/plectis-erdos/blob/605b2735ee308e1d1c621c81b8a363e1d4e05925/paper/251/erdos251-prime-gap-reasoning-surface.pdf) uses Schlage-Puchta’s nonconcentration result to show that this joint event has density zero. Rationality would make $\sigma_{h}(N)$ eventually integral for some fixed $h\ge1$. Thus producing these rare events arbitrarily far out for every fixed $h\ge1$ would prove irrationality. Obtaining the simultaneous tail bounds at mismatching indices remains open.

  Which quantitative prime-pattern estimates can be weakened while still controlling the rare configurations and the full tails used in these arguments? References to related perturbation constructions would also be welcome.

  The pair identities, congruence buffer and abstract filling argument have a formal elementary core. The scheduling, density and block-law arguments are ordinary proofs; I am not presenting the full construction as Lean- or Comparator-verified. The [verification record](https://github.com/wcook04/plectis-erdos/blob/10931bb790b9dd109cc860d41f930a9363b4f3fa/docs/EXTERNAL_VERIFICATION.md) concerns selected formal statements, not this entire theorem.

  AI tools contributed substantially to the research, code and drafting under my direction. I am responsible for the claims and for correcting errors. These notes have not had independent mathematical review; formal checks apply only to the statements identified, not to novelty or to the papers as a whole.

  This is one of eight Erdős problems in [Plectis](https://github.com/wcook04/plectis-erdos), not eight claimed solutions. The [website](https://wcook04.github.io/plectis/) links the other seven and shows the wider research environment I’m opening in stages. Further formalisation and supporting material are in progress. Results and unsuccessful approaches are kept together for reuse; corrections and ideas I use will be credited, with contributors’ agreement.

  **[williamwkcook](https://www.erdosproblems.com/forum/user/memeister27)** — [20:38 on 11 Sep 2026](https://www.erdosproblems.com/forum/thread/251#post-8973)
  👍 0
  📝 0
  🤖 0

- By summation by parts, this is equivalent to the irrationality of $\sum_n \frac{p_{n+1}-p_n}{2^n}$. It is possible that a sufficiently quantitative and uniform version of the prime tuples conjecture can resolve this problem, if it gives sufficient statistical control on the binary expansion of about $\log \log n$ consecutive prime gaps $p_{n+1}-p_n$ (which is usually of size $\asymp \log n$) to show that the binary expansion of $\sum_n \frac{p_{n+1}-p_n}{2^n}$ cannot be periodic. The theory of Shannon entropy may be helpful in this regard.

  **[TerenceTao](https://www.erdosproblems.com/forum/user/TerenceTao)** — [17:17 on 07 Oct 2025](https://www.erdosproblems.com/forum/thread/251#post-926)
  👍 0
  📝 0
  🤖 0

  - Your comment suggested that a sufficiently quantitative and uniform prime-tuples conjecture might resolve this problem. I got to a conditional proof that assumes Kuperberg’s uniform version of the Hardy–Littlewood prime-tuples conjecture (Conjecture 1.3). The argument uses growing quadratic patterns of consecutive primes and an averaging step to control the infinite tail.

    Write-up here: https://github.com/beetree/math_erdos_251/blob/main/erdos_251_conditional_proof.pdf

    Terence, I think you used a stronger version of Kuperberg in a 2023 paper "The convergence of an alternating series of Erdős". If you have any ideas or pointers for me, I'd be super appreciative. I'm using much less than the full Kuperberg in my argument but I don’t see how to establish even the specialized estimates unconditionally. I’d welcome ideas for weakening or replacing that input. I'm real stuck, and do need help to see this through to an unconditional proof.

    Thanks!

    **[Johan Land](https://www.erdosproblems.com/forum/user/JohanLand)** — [01:50 on 06 Sep 2026](https://www.erdosproblems.com/forum/thread/251#post-8820)
    👍 1
    📝 0
    🤖 0

    - Formalization of conditional proof completed, if helpful: https://github.com/beetree/math_erdos_251

      **[Johan Land](https://www.erdosproblems.com/forum/user/JohanLand)** — [05:17 on 06 Sep 2026](https://www.erdosproblems.com/forum/thread/251#post-8823)
      👍 0
      📝 0
      🤖 0

  - Congrats, Johan, beat me to it! I've been working on this problem for a while as well.

    My current proof gives a normality result under a local prime-pattern hypothesis implied by Kuperberg’s Conjecture 1.3. For each fixed degree and base, the input is a one-sided, averaged bound on tuple-count errors involving only tuples of size \\O(\log\log X)\\.

    Writing \\g_n=p\_{n+1}-p_n\\, the result is that

    $$\sum_{n\ge1}\frac{P_{n\bmod m}(g_n)}{b^n}$$

    is normal to base \\b\\, for every fixed integer base \\b\ge2\\, fixed period \\m\\, and rational polynomials \\P_0,\ldots,P\_{m-1}\\, provided at least one is nonconstant. For each fixed base and period, the components corresponding to each positive power of the gaps and each index class modulo \\m\\ also have jointly equidistributed orbits along the powers of \\b^m\\. This gives linear independence over \\\mathbb Q\\ together with \\1\\.

    Summation by parts then gives normality of \\\sum p_n/b^n\\, so conditional irrationality in \#251 follows.

    The mechanism is local pattern transfer into a sieve model, followed by averaging over the position of a single interior point to obtain phase cancellation. Moving that point changes just two adjacent gaps, reducing the cancellation step to a one-variable polynomial phase whose leading coefficient is nonzero in at least one index class. The tail is controlled using only first-moment averages of the gaps, without assuming higher gap moments.

    Like you, I haven't managed to make the prime result unconditional. For testing purposes I studied some related series: I've obtained unconditional normality for the "rough number" series \\\sum r_n/b^n\\, where \\r_n\\ enumerates the integers \\r\\ with no prime factor at most \\z(r)=r^{c/\log\log r}\\, for sufficiently small base-dependent \\c\\. I've also obtained irrationality and nonnormality for a class of B-free series, including squarefree numbers.

    For powers of the primes, I'm still stuck even conditionally: For \\\sum p_n^2/2^n\\, my current argument encounters a carry term requiring look-ahead of order \\\log X\\, rather than \\\log\log X\\. I'd be particularly interested in whether your rare-pattern and tail-selection method could help there. Working on that now.

    I'm almost done with Lean implementation and will share the write-up soon (+ AI attribution). Excited to see where Terence or future models may take this!

    **[StefanRinger](https://www.erdosproblems.com/forum/user/StefanRinger)** — [16:25 on 07 Sep 2026](https://www.erdosproblems.com/forum/thread/251#post-8882)
    👍 0
    📝 0
    🤖 0

    - Awesome! :) I'll probably come back to this problem.

      **[Johan Land](https://www.erdosproblems.com/forum/user/JohanLand)** — [04:51 on 08 Sep 2026](https://www.erdosproblems.com/forum/thread/251#post-8889)
      👍 0
      📝 0
      🤖 0

- The last conjecture below the main problem statement has an (overly simple) negative answer. The idea is elementary, just make the series telescope by choosing positive integers $(c_n)$ such that

  $$\frac{p_n}{g_1\cdots g_n} = \frac{c_n}{g_1\cdots g_{n-1}} - \frac{c_{n+1}}{g_1\cdots g_n},$$

  i.e. $c_{n+1}=c_n g_n - p_n$. Thus, one can define $(c_n)$ recursively, by only making sure that

  $$c_{n+1} \equiv -p_n \ (\text{mod} \ c_n)$$

  and that it is bounded from below by something that grows slowly but steadily. Afterwards one just sets

  $$g_n := \frac{c_{n+1}+p_n}{c_n}.$$

  I got ChatGPT 5.4 Pro [figure out the proof](https://chatgpt.com/share/69df7105-03cc-838a-a4a5-cbb6301e199d) and [write up the details](https://web.math.pmf.unizg.hr/~vjekovac/files/Erdos_problem_251.pdf) with only minimal orchestration from my side.

  It is possible that Erdős also wanted $(g_n)$ to be increasing, but then it would be weird to emphasize $g_n\geq2$ and switch the notation from $a_n$ to $g_n$ for this particular problem in \[Er88c\].

  **[Vjeko_Kovac](https://www.erdosproblems.com/forum/user/Vjeko_Kovac)** — [11:13 on 15 Apr 2026](https://www.erdosproblems.com/forum/thread/251#post-5416)
  👍 1
  📝 0
  🤖 0

  - Thanks! I ran standard [check](https://chatgpt.com/share/69dfc4df-87f0-83a1-986e-59aa310c9c25) which found no issues.

    It seems this proof is a bit stronger than $g_n = o(p_n)$. It may be of interest to see what the best provable statement is.

    **[Nat Sothanaphan](https://www.erdosproblems.com/forum/user/natso26)** — [17:06 on 15 Apr 2026](https://www.erdosproblems.com/forum/thread/251#post-5428)
    👍 1
    📝 0
    🤖 0

- [\[ScPu11\]](https://arxiv.org/pdf/1105.1451) by D. C. Schlage Puchta seems related to this problem. (See Theorem 2).

  **[Alfaiz](https://www.erdosproblems.com/forum/user/Alfaiz)** — [03:28 on 15 Apr 2026](https://www.erdosproblems.com/forum/thread/251#post-5404)
  👍 1
  📝 1
  🤖 0

**All comments are the responsibility of the user. Comments appearing on this page are not verified for correctness. Please keep posts mathematical and on topic.**

[Log in](https://www.erdosproblems.com/forum/login?next=%2Fforum%2Fthread%2F251) to add a comment.

[Back to the forum](https://www.erdosproblems.com/forum/)
