---
name: research/models_computation/ct_finite_orbits/five_generators/charts
title: Separating the four affine charts in the five-swap construction
desc: |
  One swap performs two different transfers in four affine charts.
  Tests at 3 and 37 separate the unintended passages from the ones
  implementing a block of counter moves.
tags: []
sources: []
created: 2026-12-16T17:05:37Z
updated: 2026-12-16T17:05:37Z
---

# Separating the four affine charts in the five-swap construction

***

Part of the [[research/models_computation/ct_finite_orbits/five_generators/_index|five-generator proof]].

Use physical rational coordinate $z$, positive rationals $a>h$,
and define
$$
 H=ah,\quad C=a/h,\quad f=(1+h)/(a-h),\quad
 A=h/f,\quad R=(1-H)/(h-a).
$$
The five physical forward maps are
$$
 D(z)=hz,\quad E(z)=az+1-H,\quad F(z)=f(z-1)+h,\quad
 B'(z)=h B(z-1)+h,\quad G'(z)=h G(z-1)+h .
$$
Use the four chart coordinates
$$
 O(x)=1+x,\quad I(x)=h+hx,\quad
 S(x)=R+fhx,\quad L(x)=hR+fh^2x .
$$
Here $x$ is the rational payload. Then $D$ takes $O$ to $I$
and $S$ to $L$, keeping $x$ fixed. $E$ takes $I$ to $O$
by $x\mapsto Hx$, and $S$ to $L$ by $x\mapsto Cx$.
The identity $R=h+f(h-1)$ gives the two desired uses of $F$.
It takes $O(x)$ to $I(x/A)$, and $I(x)$ to $S(x)$.
The last two maps take $O$ to $I$ multiplying the payload by $B,G$
respectively.

## Two marker primes

The following finite conditions suffice. They may be strengthened
by any additional source tests. Require $z$ integral at 2 and 5
and impose
$$
 h\equiv2,\ a\equiv-1\pmod5,\qquad
 h\equiv-1\pmod8,\quad v_2(C-1)=1.
$$
On the physical sources require $D$ to be 1 modulo 5,
$E$ to be $-1$ modulo 4, and $F$ to be odd.
Both $B',G'$ require source $(1,1)$ and target $(2,-1)$
in the order $(z\bmod5,z\bmod4)$.

The four labels are
$$
 O=(1,1),\quad I=(2,-1),\quad S=(1,-1),\quad L=(2,1).
$$
On the four labels $D,E,B',G'$ have the exact chart destinations
given above. Indeed $E,F$ both act by $z\mapsto3-z\bmod5$,
since $f\equiv-1\bmod5$. At 2 one has $v_2(f)\ge2$
and $R\equiv-1\bmod4$. The map $D$ flips the odd residues and
$E,F$ have targets respectively 1 and $-1$ modulo 4.
Thus $F$ also has two potential extra uses from $S$ to $I$
and from $L$ to $S$.
Off these four labels, either the point is even and only $D$ acts,
or the point has residue outside $\{1,2\}\bmod5$ and only $E,F$
can act. On odd points outside the labels the residues
outside $\{1,2\}\bmod5$ are invariant under E and F. Even points
remain even.

For clarity, an infinite component of a locally finite graph would
contain an infinite simple path. Off the labels such a path must
alternate E and F. After a forward E one must take F forward from
residue 1 modulo 4, then E forward from residue $-1$, and so on.
If E is always backward, the F immediately before it must be backward.
The resulting repeated affine pair has slope $af$ or its inverse.
Here $v_2(af)>0$ and $v_3(af)=-3w<0$ by the conditions below.
Either orientation has a denominator prime. The valuation there of
the difference from the rational fixed point tends to minus infinity
unless that difference vanishes, impossible on a simple path in the
fixed lattice. Indeed, for $z\in t+D_0^{-1}\mathbb Z$ and fixed
center $c$, $v_p(z-c)\ge\min(v_p(t-c),-v_p(D_0))$. Thus every
component off the four labels is finite.

## Tests on F

In addition choose the following distinct prime conditions.
The first column gives the local requirements and the second
the condition on the physical source of $F$.

$$
\begin{array}{c|l|l}
 37&h\equiv f\equiv8,\quad C\equiv26\bmod37&z\equiv0\bmod37\\
 3&v_3(h)=-w,\quad v_3(C-1)=2w,\quad w\ge1&
        z\equiv1\bmod3^{w+1}\\
 p_Y& v(1+h)=U+1,\quad v(C-1)=2U+1,\quad U\ge1&
        z\equiv1\bmod p_Y^U\\
 p_+&v(h)=1,\quad v(C)=2& v(z)\ge0\\
 p_-&v(h)=-1,\quad v(C)=-2&v(z)\ge-1
\end{array}
$$
Here $p_Y,p_+,p_-$ are odd and distinct from $3,5,37$.
The condition at 3 already separates the source and target of $F$.
Indeed $v_3(f)=-2w$, so $F(z)/h\equiv1\bmod3$
on the source, giving target valuation $-w$.

## Excursions through S and L

Temporarily keep only $D,E$ on $S,L$. Each connected component
there is finite. Indeed, an infinite simple path would alternate
them and have slope C or its inverse each two steps by the labels.
The opposite valuations at $p_+,p_-$ rule this out by the preceding
fixed-point argument. Call such a component a
strip. Fix a physical $S$-coordinate $s$ in the strip, or put
$s=z_L/h$ if only an $L$ point is available. Every point of the
strip has the form $s_n$ on $S$ or $h s_n$ on $L$, where
$$
              s_n=R+C^n(s-R),\qquad n\in\mathbb Z.
$$
This follows directly from the two affine formulas. A strip can be
entered or left only via $F$. The following claims separate all
possibilities, including strips consisting of one point.

**First claim.** If any $S$ point in the strip is a target of
$F$, neither an $S$ nor an $L$ point there can be a source of
$F$. Set $s=F(z)$ at this target. Then $s\equiv0\bmod37$,
since $F$ acts as $8z$ modulo 37. Since $R\equiv27\bmod37$
and $C$ has order three, $s_n\equiv0\bmod37$ requires
$3\mid n$. The same holds for $h s_n$.

At 3 put $y_n=s_n/h$. The recursion is
$$
                y_{n+1}=C y_n+h^{-2}-C .
$$
Thus $y_0\equiv1\bmod3$ and $y_n\equiv1-n\bmod3$ in
both time directions. A source of $F$ at either $s_n$ or $h s_n$
would have valuation zero, forcing $y_n\equiv0\bmod3$.
This contradicts $3\mid n$.

**Second claim.** All inverse $F$ exits from a given strip have
the same source label for the forward move, either $I$ throughout
or $L$ throughout. Indeed, writing $z=F^{-1}(s)$, one has
$$
               F^{-1}(s_n)=h+C^n(z-h).
$$
The input $z$ is odd, $h$ is odd and $C^n$ is odd also
for negative $n$. Hence the right hand side is congruent to
$z\bmod4$, giving the claim by the marker labels.

**Third claim.** A strip without inverse exits has at most one
outgoing $F$ edge. If it has an $S$ source use that point as $s$.
At $p_Y$ one has $v(f)=-U$ and $v(R)\ge-U$, by
$R=h+f(h-1)$. Consequently every $s_n\equiv1\bmod p_Y$, since
$v(C^n-1)\ge2U+1$. Thus no $h s_n$ can be a source,
as $h\equiv-1\bmod p_Y$.
At $p_+$ one has $v(R)=-1$. An $S$ source at $s_n$
would require $v(s_n-R)=-1$, whereas this valuation equals
$-1+2n$. Hence only $n=0$ works.
If there are instead $L$ sources, choose $h s$ to be one.
At $p_-$ one has $v(hR)=-2$. Any $L$ source must satisfy
$v(h s_n-hR)=-2$ whereas the actual valuation is $-2-2n$.
Again only $n=0$ works.

It follows that the strips without inverse exits are finite pieces
attached by at most one edge, so may be deleted. This deletes the
sources of all unwanted $F$ edges. In particular every remaining
strip with inverse exits to $L$ has no attachment to $O,I$
by the second claim, since all those inverse exits end on
deleted strips. By the second claim a strip with an
attachment to $I$ has only such exits. Its successive passages
between attachment points multiply $x$ by integer powers of $C$
as desired. All these deletions preserve finiteness of components
since the graph has finite degree.
