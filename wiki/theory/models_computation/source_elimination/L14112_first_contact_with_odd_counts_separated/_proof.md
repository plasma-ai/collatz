---
name: theory/models_computation/source_elimination/L14112_first_contact_with_odd_counts_separated/_proof
desc: |
  The retained words see few terminal residues.
  Force every smaller arrival to encode a missed offset.
tags: []
sources: []
created: 2026-12-19T05:40:17Z
updated: 2026-12-19T05:40:17Z
---

# theory/models_computation/source_elimination/L14112_first_contact_with_odd_counts_separated/_proof

[[theory/models_computation/source_elimination/L14112_first_contact_with_odd_counts_separated/_index|..]]

***

## 1. How many offsets can survive

A forward word with $j$ odd steps at zero-based positions
$p_1<\cdots<p_j$ has additive numerator
$$
              C=\sum_{i=1}^j 2^{p_i}3^{j-i}.
$$
At depth $c$ back from $z$ the source is $(2^c z-C)/3^j$.
Integrality suffices for legality by reducing successively
modulo powers of three from the terminal end. Each legal
inverse step preserves positivity. At fixed length and count
$C$ determines the word by reading the lowest set position
and subtracting the corresponding term.

Let $J$ be large and $F=\lfloor J/200\rfloor$. Say a word
represents $d$ if $C-3^j=d$. Ignore trailing zeros. There are
$\gg2^J/J^3$ represented positive odd $d\le2^J$ prime to three.
Indeed for $m=J-\lceil2\log_2 J\rceil$ fair bits the mean of
$C$ is $m2^{m-2}$, by averaging the contribution at each
position. All but $o(2^m)$ words have $C\le2^J$. The prefix
$001$ gives $d=1$, and each later one updates $d$ to
$3d+2^{p_i}$. Thus a fixed fraction works and multiplicity
is at most $m$ by fixed-count uniqueness.

In every representation of such a $d$ the first bit is zero
since $C$ is even. Placing ones as early as possible gives
$d\ge3^j-2^{j+1}$. Thus $3^j\le2^{J+1}$ for large $J$,
so $C<2^{J+2}$. All ones lie in the first $J+2$ positions.
Discard $d$ having any representation with $j>.60J$.
Padding to $J+2$ bits, the binomial tail costs
$2^{(H_2(.60)+o(1))J}$ with binary entropy $H_2(.60)<1$.

Consider all integers
$$
 1000J\le u\le2000J,\quad 0\le r<.9u,\quad 0\le l\le F,
 \quad 0\le a,b\le F,\quad 1\le s\le2^F .
$$
At depth $c=u-r-l$, take either trimming schedule and
either convention on multiples of three. For each count $j$
the retained words depend only on
$$
                        z\bmod 2^a3^{j+\max(1,b)}.
$$
Indeed higher counts cannot return or compete. For words
through count $j$ the modulus determines legality, labels
and the test for multiples of three at every step.
At fixed count and depth the ordering is by decreasing $C$,
independent of $z$. Induction thus covers repeated selection.

There are at most $2s\,2^a3^b$ retained words per count and
root residue. For each such word with $j\le .60J$, prepend
$l$ arbitrary bits in forward order and append $r$ zeros.
Discard every $d$ represented by the resulting word. Summing
even over all widths and root classes costs at most
$$
             J^{O(1)}2^{5F}3^{.60J+2F}=o(2^J/J^3),
$$
since $.025+.61\log_2 3<1$. This counts the two binary
factors, the prefix, the quota and the sum over quotas.
Fix a remaining $d$.

## 2. Force the offset at a terminal

Put $e=\lfloor\log_3 J\rfloor$. Choose $u$ in the indicated
range with $2^u\equiv-d\bmod3^e$, possible since two has
order $2\cdot3^{e-1}$ there. For $B\ge1000u$ take
$Y=2^B$, $M=4u$. Sample odd $y\in[Y,2Y)$ with
$P=2^u y\equiv d\bmod3^M$. Put
$$
 W=3^M/2^{M+u},\qquad L=2^{u/10}y/W,\qquad r_0=\lceil.9u\rceil.
$$
An arrival at $y$ is special if it takes at least $u$ steps
and its final $u$ bits represent $d$. It ends with at least
$u-J-2$ halvings.

For a fraction $1-o(1)$ of the sample, every arrival from
below $L$ is special, as is every arrival from below $y$
ending in at least $r_0$ halvings. We adapt
[[theory/models_computation/source_elimination/L14111_largest_ancestor_at_first_contact/_proof|L14111 §§1 and 2]].

Use thresholds and required final halvings $(A,r')=(L,0)$
or $(y,r_0)$. Restart a violation at the last site below $A$.
This preserves more than $u$ steps by
$T^i x+1\le(3/2)^i(x+1)$, since $y/L=2^{-u/10}W$ in the
first case and $(3/2)^{u-r_0}(y+1)<2^{r_0}y$ in the second.
Thus it preserves the violation. With $H=\lfloor B/2\rfloor$,
$A\ge Y2^{-3u}$ and sample spacing $2\cdot3^M$, the long-path
count of §1 there costs $O((H+1)3^M2^{-.03H})=o(1)$ for
durations above $H$. At shorter durations the restart is
at least $A/2$, so the product correction is $1+O(H/A)$.
The multiplier must exceed $D=W2^{-1-u/10}$ or $D=1/2$,
respectively.

Apply the same affine inverse maps formally to $d/2^u$.
Write $V_i$ for the negative of the result at depth $i$.
With $j$ odd inversions the actual site is
$$
                   2^{i-u}(P-d)/3^j-V_i .
$$
Thus $V_i$ is integral when $i\ge u$ and $j\le M$. At depth
$u$ write $k$ for the count. Then
$$
 V_u=(C-d)/3^k,\qquad |V_u|\le2^{u-r'-k},
$$
since $C\le2^{u-r'-k}(3^k-2^k)$ by placing ones last
before the required zeros, and $d\le2^{u-r'}$.
A violation excludes $V_u=1$. If $V_u=0$ the actual site
is divisible by three and only doubles can follow.
Here $3^k-2^k\le C=d$, so the total multiplier is
$O(2^{J-u})$, impossible.

Otherwise $V$ doubles or becomes $(2V+1)/3$. Through
the $M$th odd inversion it stays negative or stays above
one. An odd inverse requires $V\le-2$ or $V\ge4$, and
multiplies its magnitude by at most $3/4$. Consequently
$$
  1\le |V_i|\le 2^i3^{-j}E,\qquad
  E=2^{-r'}(3/2)^{u-r'}(9/8)^{M-u+r'}.
$$
Indeed the first bound from depth $u$ gives
$2^{i-j-r'}(3/4)^{j-k}$, and $k\le u-r'$.
For $r'=0$, $E/W=(27/32)^u$. For $r'=r_0$,
$E\le(2^{-.9}(3/2)^{.1}(9/8)^{3.9})^u$ with base below
one. Thus $E/D$ decays exponentially, forcing the path
to pass the $M$th odd inverse.

Stop there and put $R=2^i/3^M\ge1/E$. There are at most
$2RE$ nonzero signed choices for $V_i$. For each the site
advances by $2^{i+1}$ through the sample. The remaining
inverse word must cross multiplier $DR>1$. The prefix-free
estimate of §2 there applies unchanged since
$3^H=o(Y/3^M)$. It costs at most $2(DR)^{-2}$ per choice.
Summing over the doubling sequence of $R$ gives
$O((E/D)^2)=o(1)$, proving both exclusions.

## 3. First contact

For a successful terminal, $3^e\mid y+1$ gives a nonspecial
arrival by $e$ odd inversions. The least positive $n$ with
a nonspecial arrival is odd by removing any initial halving,
and $L\le n\le(2/3)^e(y+1)-1<y$. Its final halving run has
length $r<r_0$ by the second exclusion. Immediately after
the last odd step it reaches $z=2^r y$ at a date $t\ge e$
by growth. Any earlier smaller visitor could follow the
remaining path through that odd step and the $r$ halvings,
giving a nonspecial arrival.

But each representation padded to $u$ bits with $k$ ones
starts at $(P-d)/3^k-1$ by the inverse formula. Another
$M-k$ odd inversions give the positive original
$2^{M-k}(P-d)/3^M-1<L$ visiting $z$. Hence this is first
contact. Every smaller visitor to $z$ appends to a special
arrival at $y$. The depth-$u$ source there exceeds $y$
since $k\le .60J$, so the visitor takes more than $u-r$
steps to $z$. For each such visitor its source at every
tested cut is prime to three since the depth-$u$ source is
$-1\bmod3$ and $T$ preserves units. At depth $u-r-l$ the
last steps to $z$ must form a word excluded from retention
by §1. This works at every $0\le l\le F$.

A retained state reachable from below $n$ would extend by
its suffix to a smaller visitor at $z$. Thus on the complete
row each state reachable from below $n$ has at least $s$
competitors on each side in its group, even among units.

Take $B=\lfloor\log_2 X\rfloor-1$ and $J=\lfloor B/(3000K)\rfloor$
with $K>\max(1000,4\log_2(3)/\eta)$. Then $B\ge1000u$ and
$M\le8B/(3K)$. Distinct $y$ give distinct sites and originals
since $n$ determines its first contact and $y$ is its odd
part. Fixing one $r$ by pigeonhole gives a common interval
and $\gg Y/(u3^M)\ge X^{1-\eta}$ starts for large $X$.
Taking $\delta=1/(10^6 K)$ suffices.
