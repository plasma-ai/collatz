---
name: theory/g2_divergence/L14075_separation_after_near_rotation_words
desc: |
  Separate endpoints exponentially after two paths follow
  nearly balanced words and then take arbitrary steps.
  Determine the bits if a short transition occurs.
tags: []
sources: []
id: L14075
statement: |
  For positive shortcut T put a=log_3 2. Let p/K be reduced,
  K>=4096, |p/K-a|<1/K^2, b=floor(K/100), M=2^(K/100).
  Suppose two paths of length 2K have prefix odd counts J_i
  with range of J_i-ai at most 1+1/K on each path separately.
  Continue each for any number of steps from 0 to b, possibly
  different. The endpoints are equal or differ by more than M.
  In the equality case, align the paths at their ends. They
  agree from the second state of the common time interval.
  In particular T^q for 0<=q<=b is injective on this set of
  length-2K endpoints. If x and T^q x both admit incoming
  rotation words of length 2K, the actual q steps form the
  suffix of every such word at T^q x. This applies to sites
  in any two specified ternary rotation classes at precision
  floor(2Ka), with the suffix taken on the shortened history.
  For a segment of distinct states through N start the buffer
  at zero, add each bit minus a and clip to [0,1]. If V is
  its total absolute loss, at most 3(2K+2K^2 V) sites have
  another site in the segment at distance at most M.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T19:58:00Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14075_separation_after_near_rotation_words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14075_separation_after_near_rotation_words/_proof|_proof]]: Match two shifted pairs of words. Compare the corresponding
scaled differences at three dates.

***

**After long nearly balanced histories, two distinct endpoints
stay far apart even if their last steps are unrestricted.**

## Separation

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Put
$a=\log_3 2$. Take any reduced $p/K$ with
$$
 K\ge4096,\qquad |p/K-a|<K^{-2},\qquad
 b=\lfloor K/100\rfloor,\qquad M=2^{K/100}.
$$
On a history of length $2K$ let $J_i$ count odd departures
before $i$. Require
$$
 \max_{0\le i\le2K}(J_i-ia)-\min_{0\le i\le2K}(J_i-ia)
                    \le 1+1/K.                               \tag{1}
$$
Let $E$ be the set of all terminal sites of such histories.
Take any two histories satisfying (1) separately and continue
them by $q,q'$ unrestricted steps with $0\le q,q'\le b$.

* Their endpoints are equal or their distance exceeds $M$.
* In case of equality, align the endpoints by discarding
  $|q-q'|$ initial steps of the longer path. The aligned paths
  agree from date one onwards.

In particular every $T^q$ with $0\le q\le b$ is injective on
$E$, and distinct elements of $\bigcup_{q=0}^b T^q E$ are
more than $M$ apart. No common height interval is required.

## Ternary classes

Keep $0\le q\le b$. A rotation word has $J_i=\lfloor ia+u\rfloor$ for some
$0\le u<1$. If $x$ and $T^q x$ both admit incoming rotation
words of length $2K$, then the true intervening $q$ bits
are the suffix of **every** such word at $T^q x$.
The phases need not agree.

More generally put $\ell=\lfloor 2Ka\rfloor$ and
$d=\lceil\ell/a\rceil$. Compose the shortcut branches of any
rotation word of length $d$. Its affine formula modulo $3^\ell$
is constant since it has at least $\ell$ odd branches. Let
$\mathcal R_\ell$ be the set of these constants. If both $x$
and $T^q x$ are in this set modulo $3^\ell$, even in different
classes, then the true intervening $q$ bits are the suffix of
every defining word at $T^q x$. This conclusion uses only
the available length $d$.

## Close visits on one path

Take any segment of distinct positive shortcut states
$x_0,\ldots,x_N$. Start a buffer at zero. At each step add the
departure parity minus $a$, then clip to $[0,1]$. Write $V$
for the sum of absolute amounts clipped. Then
$$
 \#\{i\le N:\exists j\in[0,N],\ j\ne i,\ |x_i-x_j|\le M\}
                   \le 3(2K+2K^2 V).                         \tag{2}
$$
In particular on one fixed path of distinct states, for any
sequence of the indicated $K,N$ with
$K^2(P+1)=o(N)$, only $o(N)$ sites have such a neighbor.
Here $P$ counts the amount clipped above one.

## Comparison and scope

[[theory/g2_divergence/div/L13872_threefold_residence/_index|L13872]]
uses order on a common interval $[X,3X]$ to separate survivors.
The identity of
[[theory/g2_divergence/L14069_two_paths_along_a_critical_rotation/_index|L14069]]
controls two scaled paths. Here three simultaneous word matches
force exact coincidence when the terminal gap is small.
We derive the identity below. All arguments are elementary.

At an arbitrary larger history length one can use a suffix of
length twice an available denominator. This can shorten the
permitted continuation. The estimates do not force many close
visits on an escaping trajectory.

## How to verify

Check the exponent signs in the scaled integer difference.
The two shifts must lie on opposite sides in phase and both
later in time. The sign argument uses the range slack in (1).
For unequal lags shorten the earlier history before applying
the comparison. For (2) count neighbors of the omitted sites.

## Roadmap

The separation bound requires the specified history of the
two paths.
