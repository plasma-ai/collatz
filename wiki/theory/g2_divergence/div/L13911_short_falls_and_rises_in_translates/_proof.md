---
name: theory/g2_divergence/div/L13911_short_falls_and_rises_in_translates/_proof
desc: |
  Count words near the critical slope. Otherwise the affine
  map in the tested direction reduces the width of the interval.
tags: []
sources: []
created: 2026-12-16T09:22:55Z
updated: 2026-12-16T09:22:55Z
---

# theory/g2_divergence/div/L13911_short_falls_and_rises_in_translates/_proof

***

Use the notation of [[theory/g2_divergence/div/L13911_short_falls_and_rises_in_translates/_index|the statement]].
Put $\alpha=\log_3 2$. A word of $k$ departure parities with $J$
ones takes $v$ to
$$
           v'=3^J2^{-k}v+C,\qquad 0\le C\le (3/2)^J-1 .
$$
Here $2^k C$ is an integer fixed by the word. Moving every one
to the end increases or preserves $C$. Thus the word fixes $v$
modulo $2^k$ and $v'$ modulo $3^J$.

## Counting words of either sign

Use the parity word with $\beta=\alpha$ for rises, its bitwise
complement with $\beta=1-\alpha$ for falls. A violation is a
subword of length $h$ with more than $\lceil\beta h\rceil$ ones
in the chosen encoding. On the original parities this means more
than $\lceil\alpha h\rceil$ ones for rises or fewer than
$\lfloor\alpha h\rfloor$ for falls. The respective multipliers
are strictly above $3$ and strictly below $1/3$.

Take an upper convergent $p/q$ to $\beta$ with $q\ge3$.
In a word of length $k$ with $A$ encoded ones, mark the last
bit of the earliest ending violation of length at most $q$,
then restart strictly after that bit. Each marked bit is one,
since a final zero could be dropped. The $r$ selected violations
are disjoint. Between marks every subword of length $l$ has at
most $\lceil pl/q\rceil$ ones, by tiling with blocks of length
$q$ and one remainder.

In each of the $r+1$ intervening pieces, including the initial
and final pieces, cut at the first length $l$ with ones count
$a<pl/q$, then restart. Every earlier prefix attains its ceiling.
Thus $d=pl-qa$ lies in $[1,p]$ and determines $l\bmod q$.
Together with $\lfloor l/q\rfloor$ it specifies the cut word.
Give it weight $2^{-2d-\lfloor l/q\rfloor}$. The sum over pairs
is at most $2/3$, so all ordered lists including the empty list
have total weight at most three. An unfinished tail of length
$l\ge0$ is determined by $l$. Give it weight $2^{-\lfloor l/q\rfloor}$,
summing to $2q$. Each piece therefore has a description with
total weight over all possibilities at most $6q$.

Multiply the product of the piece weights by $(12q)^{-r-1}$.
Summing over $r\ge0$ gives total weight at most one. The sum of
the payments $d$ is at most $pk-qA+(q-p)r+q(r+1)$, since a tail
has excess below one. Using $p-q\beta<1/q$ and
$\log_2(12q)\le2q$, the negative binary logarithm of the word
weight is at most
$$
                  3k/q+6qr+4q+2q(\beta k-A).                 \tag{1}
$$

## One interval

It suffices to take $0<\epsilon<1$. Set $e=\epsilon/4$.
For each sign choose the convergent with $3/q<e/4$ and take
$Q$ to be the larger denominator. Fix $c_0,\delta>0$ so
$6Qc_0+2Q\delta<e/4$ and $\delta<1/10$.

Let the current interval have $U$ consecutive integers and put
$k=\lceil\log_2 U\rceil$. Consider only words with fewer than
$c_0 k$ disjoint violations of lengths at most $Q$. For each
direction the corresponding $r$ is then below $c_0k$.

**Forward.** Start with $v$ in the interval. If
$\alpha k-J\le\delta k$, (1) with $A=J$ costs at most
$ek/2+4Q$ bits. Since the weights sum to at most one and each
word specifies at most one $v$ in the interval, these words
account for $O_\epsilon(U^e)$ values of $v$. Otherwise
$3^J2^{-k}<3^{-\delta k}$. For a fixed $J$ the possible $v'$
then lie in an interval of length at most
$$
                        U3^{-\delta k}+(3/2)^k.
$$

**Backward.** Start with $v'$ in the interval. Now $A=k-J$ and
$\beta k-A=J-\alpha k$. Each word allows at most $1+U/3^J$
possible $v'$. Its binary log multiplicity is at most
$1+(\log_2 3)\max(0,\alpha k-J)$. If $J-\alpha k\le\delta k$,
adding this to (1) costs at most $ek/2+4Q+1$ bits, since
$2q>\log_2 3$. Multiplying the weight of each word by
$2^{ek/2+4Q+1}$ therefore bounds its multiplicity from above.
These words account for $O_\epsilon(U^e)$ endpoints in total.
Otherwise $2^k3^{-J}<3^{-\delta k}$. For fixed $J$, the
inverse formula puts the possible $v$ in an interval of length
at most
$$
                      U3^{-\delta k}+2^{k-J},
$$
since $2^k3^{-J}C\le2^{k-J}$.

Both lengths are $o(U^{1-\delta})$ since $\log_2 3>1$,
$\log_2(3/2)<.6$ and in the backward case $J>\alpha k$.
For all large $U$ each nonempty set can be covered by
$\lfloor U^{1-\delta}\rfloor$ consecutive positive integers.
There are at most $k+1$ such intervals in each direction.

## Iterating the width bound

First handle actual falls. Since $Q$ is fixed, every downward
violation of length at most $Q$ from a sufficiently large start
ends below a third of that start. The finitely many multipliers
are strictly below $1/3$ and the intercepts are bounded. Discard
endpoints admitting any history of length $n$ visiting a site
below this cutoff. There are $O_Q(n+1)$ such endpoints, each
an iterate through time $n$ of a site below the cutoff. All
upward violations give actual rises by positivity.

Use $U_0=X$, $U_{i+1}=\lfloor U_i^{1-\delta}\rfloor$, stopping
as soon as $U_i\le X^e$. Take a positive integer $D$ with
$(1-\delta)^D\le e$, so at most $D$ rounds are needed. For large
$X$ every round before stopping uses between $eK/2$ and $K$
steps. Their total is at most $n=DK$. Put $c=c_0e/3$.
A failing path in either test has fewer than $c_0 k$ disjoint
violations of the tested sign in each round of $k$ steps.

In the forward test process the word from its start. Each
exceptional value of $v$ in a round determines the final image
at time $n$ by iteration. In the backward test process the word
from its end. Each exceptional value of $v'$ determines the
requested endpoint by iterating forward for the number of steps
already processed. In both cases keep every possible child
interval for the next round. At stopping, each remaining value
again determines one requested output. There are at most
$(D+1)(K+1)^D$ intervals in total and each costs
$O_\epsilon(X^e)$ outputs. This proves both bounds after absorbing
the logarithmic factors and bounded $X$ into the constants.

On a distinct segment the time-$n$ images of sites with room
for the forward test are distinct. At most $2n$ dates lack room
for one of the two tests. On the set of all periodic sites, $T$
is a permutation. This proves the visit assertions.

## Why the forward count uses images

Starting at $5$, extend backwards through odd values $y$ prime
to three. Of the choices $(2^g y-1)/3$ with $2\le g\le7$,
exactly two are integral and prime to three, since the powers
of two run through all six units modulo nine. Both are greater
than $y$ and smaller than $2^7 y$. After $l$ extensions there
are $2^l$ distinct starts by uniqueness of the forward odd
returns. None ever has consecutive odd departures, including
after arrival at $5$. Each two steps then have nonpositive net
change, and one step at most doubles. Thus no rise is possible.
Taking $l=\lfloor\log_2(X/5)/7\rfloor$ gives $\gg X^{1/7}$
failing starts through $X$ at every horizon.
