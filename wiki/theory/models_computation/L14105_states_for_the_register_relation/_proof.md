---
name: theory/models_computation/L14105_states_for_the_register_relation/_proof
desc: |
  Separate the live states by a triangular matrix.
  Count carry and residue pairs using equal durations
  below and a mean neighborhood bound above.
tags: []
sources: []
created: 2026-12-19T02:19:02Z
updated: 2026-12-19T02:19:02Z
---

# theory/models_computation/L14105_states_for_the_register_relation/_proof

[[theory/models_computation/L14105_states_for_the_register_relation/_index|..]]

## 1. Live prefixes

Use the notation of the statement. For given placements
$E_i$ realization is equivalent to
$$
                  2^E\equiv cR\pmod {3^r}.                     \tag{1}
$$
Indeed $2^E-cR=3^r v_0$ by telescoping. Conversely, discard
the first $i$ terms of $R$ and divide both sides of (1)
by $2^{E_i}$ modulo $3^{r-i}$. This gives integrality
at each backward step. The numerator there is positive and
odd by induction. Two generates the units modulo $3^r$.
Its order is $2\cdot3^{r-1}$ since it has order two modulo
three and $v_3(4^{3^a}-1)=a+1$ by cubing.

A prefix is live if some suffix completes it. Before the
one on the $X$ track the first column must be $(0,1)$.
At each subsequent column the next register bit forces
whether to place a term. Subtract the contribution of
all earlier terms at this bit. The next coefficient is
odd and later placements cannot affect the bit. If no
term remains, require the bit already supplied.

After $n>0$ columns before the power bit let $j=r-k$
placements have been made. Put
$$
 b_i=n-E_{j-i}\quad(1\le i\le j),\qquad
 F=\sum_{i=1}^j3^{i-1}2^{-b_i}.
$$
Then $1\le b_1<\cdots<b_j=n$. The placed sum divided
by $2^n$ is $3^k F$. Store the triple
$$
           (k,C,t)=(k,\lfloor3^k F\rfloor,F\bmod3^j).          \tag{2}
$$
The denominator of $F$ is a unit modulo three. Its residue
uses the whole placed sum, including the unread carry.

A suffix with register value $U$ must have exactly one
power bit, at some relative position $q\ge0$. Acceptance
is now equivalent to
$$
 \begin{aligned}
 U&=C+S,\qquad S=\sum_{i=1}^k3^{k-i}2^{u_i},
       \qquad 0\le u_1<\cdots<u_k<q,\\
 2^q&\equiv c(3^k t+S)\pmod {3^r}.
 \end{aligned}                                                 \tag{3}
$$
The first equality keeps the integer carry. The congruence
is (1) divided by $2^n$. For $k=0$ take $S=0$ with no
placement restriction. Every list of $b_i$ gives a prefix
by using its placed sum for the low $n$ bits. Every $S$
with the indicated ordering admits arbitrarily late $q$
since $3^k t+S$ is a unit by the last placement. Thus
every triple from a list occurs and is live.

After the power bit, only zeros on $X$ and one prescribed
remaining integer on the register track are possible. Its
value is the unread carry, possibly zero. Let $B$ count
these distinct live continuations. By $b_i\ge i$,
$$
 F\le (3/2)^j-1,\qquad C\le3^r(2^{-j}-3^{-j})<3^{r-1}.
$$
In particular $B=O((3/2)^r)$ by applying the bound at $k=0$
just before the power bit.

## 2. A triangular matrix

Count the start, all distinct triples and the $B$ final
continuations. These suffice for the live states of a
deterministic automaton. Indeed equal suffix languages stay
equal after any common next letter. A single dead state
handles the empty suffix language.

Choose one reaching prefix and one accepting suffix for
each proposed live state. Order the start first, then
triples in increasing $C$, breaking ties by decreasing $k$
and then arbitrarily. Put the final continuations last.
Each chosen suffix will fail at every later prefix.

Let $s_2$ be the binary digit sum and put
$d_k=\sum_{i=0}^{k-1}s_2(3^i)$. In (3), $s_2(S)\le d_k$
since carries only decrease digit sum. For each triple
choose placements far enough apart to attain $d_k$ and
all at positions at least $L>d_r+\lceil r\log_2 3\rceil+1$.
This includes $S=0$ at $k=0$. Choose $q$ afterwards by (3).

* A larger carry would require $S-\Delta$ for some
  $0<\Delta<3^{r-1}$. Either this is negative or its
  low $L$ bits contain $L-s_2(\Delta-1)>d_r$ ones.
* At equal carry a smaller $k$ cannot supply enough ones.
  At equal $C,k$ a different $t$ fails (3) since $S$ is fixed.
* At the start choose an accepted word with the initial
  term $3^{r-1}$ and all remaining blocks widely separated
  above it. Choose the power bit by (1). At any triple this
  register minus $C$ has digit sum
  $s_2(3^{r-1}-C)+d_{r-1}>d_k$.
* After the power bit no earlier suffix containing a power
  bit works. Each final continuation uses its own register
  value with no power bit, distinguishing it from all others.

Thus the matrix of acceptance on these prefixes and
suffixes has ones on the diagonal and zeros below it.
If $N_{r,k}$ counts the triples at $k$, the minimum
complete deterministic size is exactly
$$
                  D=2+B+\sum_{k=0}^{r-1}N_{r,k}.              \tag{4}
$$
Indeed every live prefix in the matrix needs a different
state. The prefix $(1,0)$ has no accepting continuation.

The same live states are necessary with nondeterminism.
Choose one accepting path per diagonal entry. Two paths
using the same state at their cuts could be spliced in
both directions. Completeness also requires a reachable
state after $(1,0)$, necessarily distinct from the live
ones. Deleting the deterministic dead state and its incoming
moves attains the bound $D-1$ when missing moves are allowed.

Over any field a linear representation as in the statement
gives the same triangular pattern with nonzero diagonal.
The matrix factors through the representation dimension by
cutting each product between prefix and suffix. Its rank
is $D-1$. The partial deterministic automaton gives equality
by its transition matrices with zero rows for missing moves,
an initial basis vector and an accepting indicator.

## 3. Counting from below

Put $\theta=\log_2 3$. Take $1\le k\le\lfloor r/5\rfloor$
and
$$
              m=\left\lfloor\frac{\theta k}{2-\theta}\right\rfloor .
$$
Then $1\le m<4k\le j$ since $3^5<2^8$, and
$4^m\le3^{m+k}<(4/3)4^m$.

First take every list $1\le b_1<\cdots<b_m=2m$.
Write $F_m$ for its offset as in (2). The integer
$2^{2m}F_m$ determines the list. Its least binary power
identifies the largest position by oddness of the
coefficient. Subtract that term and continue. Two distinct
offsets with the same residue modulo $3^m$ therefore differ
by at least $3^m/4^m\ge3^{-k}$. The residue and
$\lfloor3^k F_m\rfloor$ together identify the list.

For each unit $u\bmod3^{j-m}$ extend the list to length
$j$ with
$$
 F\equiv F_m+3^m u\pmod{3^j},\qquad
 \lfloor3^k F\rfloor=\lfloor3^k F_m\rfloor .
$$
Prescribe $b_{m+2},\ldots,b_j$ to be multiples of the order
of two modulo $3^{j-m}$. After division of the tail by
$3^m$ these terms contribute a fixed multiple of three
modulo $3^{j-m}$. The required residue of $2^{-b_{m+1}}$
is a unit, so it is attained. Choose representatives of
all the positions in increasing order, sufficiently far
out that the real tail stays below the distance to the
next carry boundary. Prefix lengths may vary.

Reducing the residue in (2) modulo $3^m$ recovers the
old residue, so the extensions all count separately. The
central binomial estimate gives
$$
 N_{r,k}\ge\binom{2m-1}{m-1}\,2\cdot3^{j-m-1}
            \gg 3^r/\sqrt k .
$$
Summing over the indicated $k$ proves the lower bound.

## 4. Counting from above

Use the unrestricted average in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031 proof §2]].
For a ternary integer $a$ let $K_a$ be the real closure
of all finite offsets admitted at $a$, without a weight
test. With ternary Haar probability $da$ and real length
of the closed neighborhood, that estimate is
$$
               \int |K_a^{[2^{-h}]}|\,da\ll(1+h)^{-1/2}.
$$
A finite offset $F$ in (2) is admitted for every
$a\equiv t\bmod3^j$. The earlier congruences follow by
dropping the final terms. No condition on an infinite
continuation is needed.

At fixed $k$ take one rectangle per triple,
$$
 [C3^{-k},(C+1)3^{-k})\ \times\
                 \{a:a\equiv t\bmod3^j\}.
$$
They are disjoint and each has product volume $3^{-r}$.
Every point in the real interval is within $3^{-k}$ of
the witnessing offset. Taking $h=\lfloor k\theta\rfloor$
gives
$$
                 N_{r,k}\ll 3^r/\sqrt{1+k}.
$$
Sum in (4) and use the bound on $B$.

## 5. Arbitrary codes

Bounded depths give a finite union by testing each fixed
code and its language. Conversely, suppose one deterministic
automaton works for $I$ and $f$ as in the statement. Fix
$(r,c)\in I$. Use the register with the spaced placements
chosen at the start in section 2. Its digit sum $d_r$
excludes every smaller depth. At any larger depth (1)
still holds modulo $3^r$ with the sign of that depth.

Read the entire register and all coordinates of $f(r,c)$
with zeros on $X$. Let the common length be $l$. Append
$i$ all-zero columns for $0\le i<3^{r-1}$. For each $i$
there is a suffix of $h$ all-zero columns followed by a
one on $X$ alone with
$$
                    2^{l+i+h}\equiv cR\pmod {3^r}.
$$
Indeed $R$ is a unit and $h$ can be arbitrarily large.
The selected pair therefore accepts. At another prefix
$i'$ the same suffix would multiply the power by
$2^{i'-i}$. This is neither sign of one modulo $3^r$,
since the order is $2\cdot3^{r-1}$ and
$0<2|i'-i|<2\cdot3^{r-1}$. No depth at that code can
accept. Thus at least $3^{r-1}$ states are necessary,
which excludes unbounded depths. Determinization gives
the same obstruction to a single nondeterministic machine.
