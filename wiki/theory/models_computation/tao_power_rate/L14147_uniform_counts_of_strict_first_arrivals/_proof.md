---
name: theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_proof
desc: |
  Count words with bounded odd counts in every suffix at a
  suitable predecessor. The final path from that predecessor
  enforces the strict height bound.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_proof

***

For [[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
we use the unrestricted case of `eng_first_visit_supply`
as specialized in `fa_trivial_class` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
Here $j=0$, $q=1$, $i=0$, $\epsilon=1/2$, $c'=2$ and
$\zeta=1/4$ in that theorem. Indeed $2^{-2\sqrt n}\le1/4$
and $H-n\log_2 3\ge(2-\log_2 3)n-A\sqrt n>0$ for large $n$,
so the modulus and width conditions hold.

## Reaching a suitable class

Use `ll_guarded_words` and `ll_guarded_counts` from
`paper/parts/p04_backward_tree/inverse_words.tex`.
Write $\theta=\log_2 3$, $D=32$ and
$\mu=1-(11/20)\theta>1/16$. A guarded word has at most
$(11/20)b+D$ ones in every suffix of length $b$. Its affine
offset is at most
$$
                   M=3^D\sum_{b\ge1}2^{-\mu b}.
$$
Indeed a one at distance $b$ from the end, counting itself,
contributes $2^{-b}$ times three to the power of the number of
later ones. This follows by composing the shortcut steps.

There is a fixed class $r\bmod3^m$ prime to three such that the
guarded count at every positive $z$ in that class, with $l$ steps
and $k$ odd departures, is
$$
 2^l3^{-k}\left(\beta(z)2^{-l}\binom lk+o(l^{-1/2})\right),
 \qquad\beta(z)\ge1/4
$$
uniformly in $z$ and $|2k-l|\le B\sqrt l$ for each fixed $B$.
Here `ll_words_progressions` converts the residue probability
to a count of distinct positive starts.

Choose a positive integer $G$ so large that
$$
 2^{-G}(1+3M)<1/16,\qquad
                 (15/16)2^{15G/16}>3^{D+1}.
$$
For each $y$ prime to three choose $G\le g<G+2\cdot3^m$
with $2^gy\equiv1+3r\bmod3^{m+1}$. Two has order $2\cdot3^m$
there, since cubing raises the three-adic valuation of
$4^{3^j}-1$ from $j+1$ to $j+2$ starting at $j=0$.
Then $z=(2^gy-1)/3$ is positive, odd and in the desired class.
It goes to $2^{g-1}y$ and then to $y$ by $g-1$ halvings.

Take $l=H-g$, $k=n-1$. For large $n$ these are valid counts,
$l\sim2n$ and $|2k-l|\le A\sqrt n+|g-2|$. Since $g$ is bounded,
one fixed $B$ suffices. The fair case of `lem_binomial_estimates`(ii)
in `paper/parts/p07_machinery/probability_and_analysis.tex`
gives $2^{-l}\binom lk\gg_B l^{-1/2}$ by Stirling's formula.
Appending the path from $z$ gives distinct starts with the
required counts, numbering at least a constant times
$$
          \frac{2^l}{3^k\sqrt l}
           =3\cdot2^{-g}\frac{2^H}{3^n\sqrt l}.
$$
Both the constant and the threshold can be chosen independently
of $y$.

## Earlier heights

If $1\le b<g$ then $T^{H-b}x=2^by$. For $g\le b\le H$ let
$k_b$ and $u_b$ be the odd count and offset of the last $b$
steps. The full offset is $2^{-g}(1+3U)$ where $U\le M$ is the
guarded offset. Each shorter suffix omits only nonnegative terms,
so $u_b<1/16$. Also $k_b\le1+D+(11/20)(b-g)$. Since $y\ge1$,
$$
 \frac{T^{H-b}x}{2^{b/16}y}
  =2^{15b/16}3^{-k_b}(1-u_b/y)
  \ge\frac{15}{16}\frac{2^{15g/16}}{3^{D+1}}
            2^{(\mu-1/16)(b-g)}>1.
$$
This checks every earlier time and excludes every earlier visit.
