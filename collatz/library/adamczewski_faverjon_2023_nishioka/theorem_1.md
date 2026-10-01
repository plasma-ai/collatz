---
name: library/adamczewski_faverjon_2023_nishioka/theorem_1
desc: |
  Transcendence degree transfers at a regular algebraic point in the complex unit disc.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T08:30:44Z
---

# library/adamczewski_faverjon_2023_nishioka/theorem_1

***

Source: [[library/adamczewski_faverjon_2023_nishioka/_index|Adamczewski–Faverjon (2023)]],
published Theorem 1 on p. 1012 and system (1) on p. 1011.
This is Theorem 1.1 in arXiv:2210.14528v1.
Read status: **claims checked** in both versions; proofs not verified.

Fix an integer $q\ge2$ and let $f_1,\ldots,f_m\in\overline{\mathbb Q}[\![z]\!]$
satisfy the finite system

$$
\mathbf f(z)=A(z)\mathbf f(z^q),\qquad
A(z)\in\operatorname{GL}_m(\overline{\mathbb Q}(z)).
$$

Let $\alpha\in\overline{\mathbb Q}$ satisfy $0<|\alpha|<1$ in the complex
absolute value. Assume $\alpha$ is regular for this system: every
$A(\alpha^{q^j})$ is defined and invertible for all integers $j\ge0$.
The values are those of the functions in the complex unit disc.

Then

$$
\operatorname{trdeg}_{\overline{\mathbb Q}}
 \overline{\mathbb Q}(f_1(\alpha),\ldots,f_m(\alpha))
=
\operatorname{trdeg}_{\overline{\mathbb Q}(z)}
 \overline{\mathbb Q}(z)(f_1(z),\ldots,f_m(z)).
$$

This transfers a proved functional algebraic-independence statement to
values. It is not a substitute for proving the functions independent, and
invertibility at $\alpha$ alone is insufficient: regularity concerns the
entire orbit of the evaluation point. No p-adic norm may be substituted for
the complex absolute value in this statement.

For preserving a particular homogeneous relation rather than just counting
transcendence degrees, use
[[library/adamczewski_faverjon_2023_nishioka/theorem_2|Theorem 2]].
The source's new proof first establishes lifting, then derives this theorem;
that proof has not been independently checked in the corpus.
