---
name: theory/g2_divergence/L14335_binary_followers_from_correlated_digits/_proof
desc: |
  Recover independent choices at fixed path lengths. Replace a
  small fraction of large blocks by uniform base-nine integers.
  Use the finite-place rational Subspace Theorem to distinguish
  their residues in a short octal observation.
tags: []
sources: []
created: 2026-12-23T00:43:56Z
updated: 2026-12-23T00:43:56Z
---

# theory/g2_divergence/L14335_binary_followers_from_correlated_digits/_proof

***

Use the notation of
[[theory/g2_divergence/L14335_binary_followers_from_correlated_digits/_index|L14335]].
All logarithms and entropies are binary except for $\ln$.
Write $[u]_b$ for the least nonnegative residue, using modular
inverses for denominators prime to $b$. Put
$$
 a=\log 9,\qquad v=a-3=\log(9/8)>0.
$$
We use the finite-place rational Subspace Theorem in Section 5.
The rest of the proof compares two bounds for the entropy of
the same observation.

## 1. Independent paths with fixed endpoints

Work on the graph of positive transition probabilities. There
are two paths of equal length with the same endpoints that give
different words. Otherwise both endpoint states would determine
the label word at each length, bounding its entropy by twice
the logarithm of the number of states.

Fix such paths from $u$ to $v_0$. There is a fixed length $r$
such that every pair of states connected by a path of length
$r$ admits two differently labeled paths of that length.
Indeed for each outer pair prepend a path to $u$ and append a
path from $v_0$, using irreducibility. All path lengths between
the given endpoints are congruent modulo the period, as is
seen by closing them with a common return path. The lengths of
closed walks at $v_0$ have this same greatest common divisor.
A finite subset already has that divisor. After division by it,
nonnegative sums of these lengths attain all residues modulo
the first length, hence all sufficiently large integers. Thus
we can insert a closed walk at $v_0$ to reach every sufficiently
large admissible length. There are only finitely many outer pairs.

A bridge is a path conditioned on its two endpoint states and
length. Each length-$r$ bridge law contains a mixture component
of common weight $p>0$ choosing fairly between two paths with
distinct label words. Take the minimum over admissible pairs
of twice the smaller conditional probability of the two paths.

Cut at every $r$ steps and at the end, retaining the state at
every cut, including the initial state. Given this record the
original path law is a product of bridge laws, by factorization
of the edge probabilities. In particular the probability of any
specified word, even after averaging over records, is at most
$(1-p/2)^{\lfloor m/r\rfloor}$. This proves the individual
word bound on the card.

For (2) sample the two choices in each block independently
and fairly. Use the same proof with a constant record, $p=1$
and the prescribed pair in each block. Different concatenations
have the same probability $2^{-m/r}$. Thus a uniform exponential
probability bound proves the count.

## 2. The observation under conditioning

If either bound fails, there is a sequence with $m\to\infty$
and probability $2^{-o(m)}$ of $E(m,q)$. Indeed one can take
successive proposed exponents $1/j$ and arbitrarily large
violations for each. Allow $q$ and the initial law or prescribed
pairs to vary along the sequence.

Condition the original experiment on $E(m,q)$ and denote the
resulting word by $W$. The relative entropy of the conditioned
experiment with respect to the original is $o(m)$. Keep its
record from Section 1 and couple its successive paths to fresh
independent original bridges given that record. At each step,
given the record and both pasts, couple the conditioned law
given its own past to the original bridge law with disagreement
probability equal to total variation. Such a coupling first
matches the common mass. It preserves the required conditional
laws on both sides. Write $\widetilde W$ for the new word.

By the chain rule, the expected sum of the divergences of the
successive conditional laws from the original bridges is at most
$o(m)$, since the record itself costs nonnegative divergence.
For probability vectors $P,Q$, the divergence in bits satisfies
$$
         D(P\Vert Q)\ge \|P-Q\|_1^2/(2\ln 2).
$$
Indeed grouping the entries according to $P_i>Q_i$ cannot
increase divergence by the log sum inequality. Binary divergence in
natural logs has second derivative at least four in the first
probability, with minimum zero at the second probability.
The difference of those probabilities is $\|P-Q\|_1/2$.
Cauchy-Schwarz now gives $o(m)$ expected path disagreements
over $O(m)$ bridges. Each affects at most $r$ letters. If the
mean fraction of mismatched letters is $\epsilon_m$, the mask
and the directions of change have entropy at most
$mH_2(\epsilon_m)+m\epsilon_m=o(m)$ by subadditivity and
concavity of binary entropy.

For a binary word $w$ of any length $d$ let
$$
 A(w)=\sum_{i=0}^{d-1}9^{d-1-i}8^i w_i,\qquad
             0\le A(w)\le 9^d-8^d .
$$
Iterating the recurrence gives $8^dP_d=9^dP_0-qA(w)$.
For an integer $t$ with $1\le t\le\delta m$ define
$$
           y(A)=[-q8^{-m}A]_{9^m},\qquad f(A)=[y(A)]_{8^t}.
$$
Under the conditioning choose any witnessing extension and
states. Then $P_m\equiv y(A(W))\pmod{9^m}$ and
$|P_m|\le9^m+q(9/8)^m<2\cdot9^m$ eventually. The next $t$
binary letters determine $P_m\bmod 8^t$ by the same recurrence
since nine is odd. The integer $(P_m-y(A(W)))/9^m$ has only
boundedly many possibilities. Hence $H(f(A(W)))\le t+O(1)$.

A known translation of $A$ translates $y$ by a known residue
up to one wrap modulo $9^m$. Knowing whether that wrap occurred
suffices to translate $f$ as well. The mismatch mask and
directions specify $A(\widetilde W)-A(W)$. We conclude
$$
                 H(f(A(\widetilde W)))\le t+o(m).               \tag{3}
$$

## 3. Entropy from a partially covered block

Choose $D$ fixed with $(1-p)^D<1/100$. Group the full bridges
into cells of $D$ consecutive bridges, leaving fewer than $Dr$
letters at the end. Partition the cells as evenly as possible
into $K$ consecutive blocks, appending any leftover letters to
the last. Here $K$ is fixed later and the block lengths are
$m/K+O(Dr)$.

Given the record, realize the bridge mixtures independently.
Reveal the mixture indicators and in each cell containing a
fair choice retain just the first such choice. Reveal all paths
except the retained choices. Given this information the retained
choices are independent fair bits. The expected total length of
cells with no retained choice is at most $m/100$.

In a block of length $d$ let $Z$ be its own numerator $A$.
Number its positions from the right starting at zero. A retained
choice changes $Z$ by $9^j$ times a unit at three, where $j$
is the rightmost differing position, counted from that end.
Indeed the first nonzero term after removing $9^j$ is a signed
power of eight modulo nine. These changes add because $A$ is
linear in the letters.

Read the $d$ base-nine digits from low to high. At every such
$j$ cover the interval up to the next marked position or the end
of the block, stopping after at most $2Dr$ digits. If there are
$u$ unsuccessful cells between successive marks, their distance
is at most $(u+2)Dr$, so at most $uDr$ digits between the marks
are uncovered. At either edge one further cell length suffices
in addition to the unsuccessful cells and any leftover letters.
This also bounds the loss if there are no marks. Writing $b_i$
for the uncovered length of block $i$ gives
$$
                       \mathbb E\sum_i b_i\le m/100+O(KDr).     \tag{4}
$$

Fix the revealed data and consider a block with uncovered
length $b$. For any $U$ modulo $9^d$ independent of $Z$,
and any $0<\lambda\le\alpha=1/(8\cdot9^{6Dr})$, we have
$$
 H([U-Z]_{9^d})\ge H(U)+\lambda\bigl(ad-H(U)-ab\bigr).           \tag{5}
$$
To see the gain on one covered interval of length $l$, put
$Q=9^l$. For a law $P$ on this cyclic group and its translate
$P'$ by a unit, averaging the two divergences to their mean gives
$$
 H((P+P')/2)-H(P)\ge \frac{\|P-P'\|_1^2}{8\ln 2}.
$$
For the uniform law $u_Q$, using $\ln x\le x-1$ and then
averaging the $Q$ successive translates gives
$$
 \log Q-H(P)
 \le \frac{Q}{\ln2}\|P-u_Q\|_1^2
 \le \frac{Q^3}{\ln2}\|P-P'\|_1^2 .
$$
Thus the gain is at least $\lambda$ times the deficit.

Apply the entropy chain rule to the covered intervals and
the intervening uncovered intervals in digit order. For each
output interval condition further on all lower input digits
and the choices whose marks lie below it. They determine the
lower output digits and the carry. In a covered interval the
conditional input law is translated by a known amount and
averaged with its unit translate from the independent current
choice. Later choices have no effect. On uncovered intervals
there is just a translation. The input law given lower digits
is unchanged by the exposed choices. We can take $U$ independent
of all choices by realizing the independent product of its law
and the construction of $Z$. Summing gives (5), since the
uncovered intervals lose at most $ab$ of the total deficit.

## 4. Replacing blocks

Continue to fix the revealed data. In the full numerator a block
contributes $uZ$ with fixed integer $u$. Let $T$ be the sum of
the remaining contributions, independent of $Z$. Take $U$ fresh
and uniform in $[0,9^d)\cap\mathbb Z$ and put
$$
                G=f(T+uU),\qquad B=[U-Z]_{9^d}.
$$
Given $B$ one bit specifies whether $U-Z$ is $B$ or $B-9^d$,
since $0\le Z<9^d$. One more bit specifies the wrap of $y$.
Consequently $G$ can be recovered from $B,f(T+uZ)$ and these
two bits, so $H(f(T+uZ))\ge H(G\mid B)-2$.

Given $G$, the block $Z$ retains its law and is independent
of the conditional $U$. Use (5) conditionally and then
$H(B)=H(U)=ad$ to obtain
$$
 \begin{aligned}
 H(B\mid G)&\ge (1-\lambda)H(U\mid G)+\lambda a(d-b),\\
 H(G\mid B)&\ge \lambda H(G)+(1-\lambda)H(G\mid U)-\lambda ab .
 \end{aligned}
$$
Given $U$, translation in reverse costs at most one wrap bit.
Thus $H(G\mid U)\ge H(f(T))-1$, and
$$
 H(f(T+uZ))\ge
 \lambda H(f(T+uU))+(1-\lambda)H(f(T))-3-\lambda ab .          \tag{6}
$$

In reverse order let the block lengths be $d_i$, and set
$s_i=d_1+\cdots+d_i$, $s_0=0$. From the definition of $A$
the coefficient of block $i$ is
$u_i=8^{m-s_i}9^{s_{i-1}}$. Independently activate each
block with probability $\lambda$ and denote this set by $I$.
With $I$ fixed let $B_i$ be independent uniform integers
in $[0,9^{d_i})$ for $i\in I$ and zero otherwise. Iterating
(6) conditions on the previous activation decisions, leaving
each remaining block independent of the other contributions.
After all replacements the law depends only on the block lengths
and activation decisions. Average over the revealed data using
(4) and the fact that conditioning lowers entropy. This gives
$$
 H(f(A(\widetilde W)))\ge
 H\left(f\left(\sum_i u_iB_i\right)\,\middle|\, I\right)
       -3K-\lambda a\bigl(m/100+O(KDr)\bigr).                  \tag{7}
$$
The loss for uncovered digits is multiplied by $\lambda$.

## 5. Distinct full residues

Fix the parameters in this order,
$$
 0<\lambda<\min(\alpha,2\delta/a,1/4),\quad
 t=\lfloor a\lambda m/2\rfloor,\quad \rho=\lambda/10,
$$
and then $K$ sufficiently large and fixed. This gives
$1\le t\le\delta m$ for large $m$. With probability at least
$19/20$ the active length is at least $(\lambda-\rho)m$,
and every prefix of length $s$ in reverse order contains
complete inactive blocks of total length at least
$(1-\lambda)s-\rho m$. Indeed the centered partial sums of
$d_i(1_{i\in I}-\lambda)$ have final variance
$\lambda(1-\lambda)\sum_i d_i^2=O(m^2/K)$. The probability
their maximum absolute value exceeds $\rho m/2$ is at most
this variance divided by $(\rho m/2)^2$. To see this, stop at
the first excess and use the zero conditional mean of the
remaining sum in the final second moment. A partial block
costs at most $\max_i d_i<\rho m/2$ for the chosen $K$ and
large $m$.

Fix any such $I$. Suppose two lists $B_i,B'_i$ give the same
observation $f$ but distinct full residues $y,y'$. Set
$$
 J=y-y',\qquad h=\log|J|,\qquad 3t\le h\le am ,
$$
since $8^t\mid J$. Using the rational powers of eight with
their ordinary real values and their residues modulo $9^m$,
write
$$
 \Delta_i=-q8^{-s_i}9^{s_{i-1}}(B_i-B'_i),\qquad
 J\equiv\sum_i\Delta_i\pmod{9^m},\qquad
 |\Delta_i|\le q2^{vs_i}.
$$
Select every inactive block with $vs_{i-1}\le h-\rho m$.
For such a block put
$$
 Z_i=J-\sum_{j<i}\Delta_j\in 8^{-s_{i-1}}9^{s_i}\mathbb Z,
 \qquad |Z_i-J|\le Kq2^{vs_{i-1}}=o(|J|).                       \tag{8}
$$
Indeed multiplying by $8^{s_{i-1}}$ clears earlier denominators.
The current term is zero and later terms vanish modulo $9^{s_i}$.
Thus each $Z_i$ is nonzero for large $m$.

If the selected length totals $\ell$, then uniformly
$$
                          3t+a\ell\le h+o(m).                  \tag{9}
$$
Suppose instead that the left side exceeds $h$ by at least
$\eta m$ infinitely often for some $\eta>0$. Pass to fixed
selected indices and endpoint orders. Take a rational subspace
of least dimension containing the vectors $(J,(Z_i))$ for
infinitely many of these instances and restrict to them.
Every coordinate is a nonzero linear form on this subspace.

Give $J$ the interval $[0,0]$ and $Z_i$ the interval
$[s_{i-1},s_i]$. Choose a basis of coordinate forms greedily
by increasing left endpoint, starting with $J$, and another
by decreasing right endpoint. Write $L$ for the sum of left
endpoints in the first basis and $R$ for the sum of right
endpoints in the second. Then
$$
                              R-L\ge\ell .                     \tag{10}
$$
For almost every $u\in[0,m]$, the forms starting before $u$
and those ending after $u$ together span the dual. Inside
each selected interval the two spans share its nonzero form.
The respective ranks count the basis choices made before
reaching $u$ in each order. If the dimension is $k$, the
integrals of these ranks are $km-L$ and $R$. Subtracting
$km$ proves (10).

At two take the first basis, at three the second, and at
infinity the first with $J$ subtracted from every other
form. These three bases are fixed on the subsequence.
With $|p|_p=p^{-1}$, the product of their absolute values
at the respective places is at most two raised to the power
$$
 (-3t+3L)-aR+h+vL+O_{K,C}(\log m)
       \le h-3t-a\ell+O_{K,C}(\log m).                         \tag{11}
$$
Here $8^t\mid J$ gives the first term at two. The denominators
and the factors of nine in (8) give the other finite-place
terms. The real differences use the bound in (8) and
$q\le m^C$. Finally $3+v=a$.

Scale all coordinates by $8^m$, leaving the joint product
unchanged. The coordinates are now integers of size at most
$2^{O(m)}$. Use a fixed basis of coordinate forms as integer
parameters for the subspace. In these parameters each basis
above consists of independent rational forms. The violation
makes (11) at most $-\eta m/2$ eventually, so the product
is bounded by a fixed negative power of the integer sup norm.
The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
places the parameter vectors in finitely many proper rational
subspaces. One would recur infinitely often, contrary to
minimality. In dimension one the product is bounded below
by a positive constant already by the product formula applied
to the nonzero integer parameter. This proves (9).

For $h\le vm+\rho m$ use the reverse prefix of length
$(h-\rho m)/v$ to obtain
$$
 \ell\ge(1-\lambda)(h-\rho m)/v-\rho m .
$$
The prefix estimate applies also to real cuts, by the same
partial block allowance. Since $h\ge3t>\rho m$ eventually
and $a(1-\lambda)>v$, this gives
$$
                3t+a\ell-h\ge 3t-(a+1)\rho m .
$$
For $h>vm+\rho m$ every inactive block qualifies. Thus
$\ell\ge(1-\lambda-\rho)m$ and
$$
                3t+a\ell-h\ge3t-a(\lambda+\rho)m .
$$
Both lower bounds grow linearly in $m$, contradicting (9).
Hence equal observations on
these choices of $I$ force equal full residues.

## 6. Counting exact ties

Before the multiplication by $-q$, the residue
$$
              \sum_i 8^{-s_i}9^{s_{i-1}}B_i\pmod{9^m}
$$
determines the whole list. Reduce modulo $9^{d_1}$ and
invert the power of eight to get $B_1$. Subtract its term,
divide by $9^{d_1}$ and repeat with the remaining precision.
Multiplication by $-q$ therefore leaves at most
$\gcd(q,9^m)\le q$ lists per full residue.

On each good choice of $I$, the independent list has entropy
at least $a(\lambda-\rho)m$, and its observation loses at
most $\log q$ bits. On all other choices use nonnegativity.
By (7), with fixed $D,r,K$,
$$
 H(f(A(\widetilde W)))\ge
 \frac{19}{20}\bigl(a(\lambda-\rho)m-\log q\bigr)
             -a\lambda m/100-O(1).
$$
The linear coefficient is $169a\lambda/200>a\lambda/2$
and $\log q=O(\log m)$. This contradicts (3) for the chosen
$t$. The two uniform bounds follow.
