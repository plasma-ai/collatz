---
name: theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_proof
desc: |
  Apply the finite factor profile at one length and then at
  an arbitrarily small fixed proportion of the word. Test
  long prefixes to obtain the assertion for the infinite word.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-23T03:37:38Z
---

# theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_proof

***

Use the words and indices of
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151]].
Write $h_i=\log_2 x_i$ and $\theta=\log_2 3$. Any subword inherits
the upper bound on factor counts at every length for which the
bound holds on the full word.

## The profile

Let $a=\theta-1$ and $u_+=\max(u,0)$. Put
$$
 C(c)=(1+\theta)c+\left\lfloor\frac{ca}{\theta}\right\rfloor
                       (\theta c-\theta/a)_+ .
$$
By [[theory/g2_divergence/L14402_factor_counts_and_initial_height/_index|L14402]], if $n\to\infty$, $m/n\to\alpha\in(0,1)$,
$\limsup h_0/n\le b$ and $\mathrm{fc}_w(m)\le cm$, then
$$
                     1\le b+C(c)\alpha.
$$
Distinctness holds for the $n$ inputs. No condition on the
next output is needed.

## All lengths

If $h_0<(1-\epsilon)n$ along a sequence of counterexamples
with $n\to\infty$, take $b=1-\epsilon$ and
$0<\alpha<\min(1,\epsilon/C(c))$. Test at
$m=\lfloor\alpha n\rfloor$. Then $b+C(c)\alpha<1$, contrary
to the profile inequality.

## One length

Fix $c''>c'+C(c)$. If $N\ge c''m$ for arbitrarily large $m$
with $h_0\le c'm$ and $\mathrm{fc}_w(m)\le cm$, retain the
first $\lceil c''m\rceil$ inputs. The same test bound holds
on this prefix. Now $\alpha=1/c''$ and $b=c'/c''$ give
$1\le(c'+C(c))/c''<1$, a contradiction.

## The whole word

A periodic tail of period $p$ from time $a$ gives at most $a+p$
factors at any length. Otherwise a repeated state would force such
a tail, so all states are distinct. For arbitrary $c\ge1$ take
$c'=1$ in part 2. For every $m\ge\max(m_0,h_0)$ use the first
$\lceil c''m\rceil+1$ inputs. Since $N=\lceil c''m\rceil$, this
prefix must contain more than $cm$ different factors. They also
occur in the infinite word, proving part 3.
