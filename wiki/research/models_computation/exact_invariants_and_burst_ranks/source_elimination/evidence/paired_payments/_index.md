---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_payments
title: Guarded paired-payment evidence
desc: Exact native payment fixtures, finite complete inverse searches and original-rank controls.
tags: []
sources: []
created: '2026-10-27T00:00:00Z'
updated: 2026-12-04T04:00:12Z
---

# Guarded paired-payment evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_payments/main.py|main.py]]: ...

***

This directory supports the guarded original-rank payments and their stated
limitations. It does not supply a source for every original, prove exit from
every infinite two-block itinerary, or prove Collatz convergence.

From the repository root, run the full evidence with:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_payments/main.py
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_payments/main.py
```

The two invocations perform the same checks. There is no reduced mode. The
entry point reads `assets/fixtures.json` relative to its own `__file__`, imports
the arithmetic in `util/`, and uses the repository's shared `tools.Checker` and
`tools.evidence_parser`. It needs no other evidence directory, generated cache,
network access, or third-party mathematical library. It writes no artifacts.
Every failure is an explicit exception or a failed harness check; Python
optimization does not remove a mathematical check.

## Definitions and guards

The physical branches are $O(n)=(3n+1)/2$ on odd positive integers and
$E(n)=n/2$ on even positive integers. Every tested word is replayed with all
parity, integrality, and positivity guards. The routine `native_residue`
constructs its starting residue one parity bit at a time, independently of
the closed affine formula used elsewhere in the checks.

An original has $R=2^i w$, $U=3^i w$, $i\ge3$, and positive $w$ coprime to
$6$. Payment always means a canonical positive even, $3$-free rank $Q<R$ for
this unchanged original. Its incoming physical state is $Q-1$. For a positive
physical state $n$, the helper `rho` removes its powers of $2$ and replaces the
full power $3^t$ in the odd part plus one by $2^t$.

The initial word `EOEEEO` takes $U-1$ to $3m-1$, where
$m=(3U+31)/64$ and $U\equiv11\pmod{64}$. The two paired blocks retained in the
asset have $m$ residues $2469887$ and $4007935$ modulo $2^{22}$. Their driver
maps are $(3^{14}m+B_j)/2^{22}$, with $B_0=6867833$ and $B_1=6886265$;
their upper maps preserve the relation $3m-1$. Both affine maps and both
physical cylinders are recomputed.

## Early and later fixed payments

For $k\ge0$, positive odd $u$ with $3^k u\equiv3\pmod4$, and
$x=2^k u-1>0$, put $m=2^{k+2}u-1$. The words

```text
3m-1 -- EE O^k EE --> (3^(k+1)u-1)/4
x    -- O^k E O  --> (3^(k+1)u-1)/4
```

are native. The general identities follow by iterating
$O^k(v-1)=(3/2)^k v-1$ on its odd-run guard. The code retains five literal
fixtures, including $k=0$, and checks their affine coefficients in the free
parameter $u$. These fixtures illustrate the identity; they are not an
exhaustion of its unbounded parameter.

For the paired cylinders, $k=10$ and $9$, respectively. Their residue classes
force the exact valuation and the displayed guard. Here $Q=x+1=(m+1)/4$ is
canonical and

$$256Q=3^{i+1}w+95.$$

The complete original-unit guard for block residue $r_j$ is

$$w\equiv(64r_j-31)3^{-(i+1)}\pmod{2^{28}}.$$

Payment is exactly $(256\,2^i-3^{i+1})w>95$. The coefficient is greater
than $95$ at every $i=3,\ldots,10$, and negative at $i=11$.
Its recurrence $C_{i+1}=2C_i-3^{i+1}$ preserves negativity thereafter.
The code checks this finite table and the recurrence's formal coefficients,
as well as literal fixtures at $i=3,10,11$ on both cylinders.

The length-$36$ later word retained in the asset has affine data

$$a=3^{18}=387420489,\quad b=16795251878,\quad D=2^{36}.$$

Its shifted carry is $B=b-a+D=85127308125$, with $v_3(B)=1$, and its complete
guard is $U\equiv66266770059\pmod{2^{36}}$, equivalently
$w\equiv66266770059\,3^{-i}\pmod{2^{36}}$. Its terminal state $z$ has the
canonical incoming rank $Q=2(z+1)/3$, with incoming word `O`, and

$$2^{35}Q=3^{i+17}w+B/3.$$

The analogous exact coefficient table pays at every $i=3,\ldots,13$ on
this guard; the coefficient is negative from $i=14$ onward by the same
recurrence argument. Boundary fixtures include $i=3,11,13,14$. The $i=11$
fixture is the same unchanged original as the finite exclusion below, and
this payment occurs at its clock $36$.

## Variable even tail

Let $P$ be the length-$32$ prefix obtained by removing the last four `E`
letters from the fixed word. It has the same numerator $a n+b$ and
$C_0=b-a=16407831389\equiv2\pmod3$. For any $i\ge3$ and even $f\ge i$, put
$D_f=2^{32+f}$. The complete guard for $P E^f$ is

$$w\equiv(1-ba^{-1})3^{-i}\pmod{D_f}.$$

The inverses are modulo $D_f$. This residue is odd. If it is divisible by
$3$, adding $D_f$ makes it a positive unit modulo $6$, so the guarded family
is nonempty for every allowed $i,f$. This construction does not show that an
arbitrary original unit satisfies the guard or later enters it.

At the native endpoint,

$$z=\frac{3^{i+18}w+C_0}{2^{32+f}}\equiv2\pmod3.$$

The even raw rank $H=2(z+1)/3$ supplies the literal incoming word `O`.
If $t=v_3(H)$, then the canonical rank $Q=2^tH/3^t\le H$ supplies
`O` repeated $t+1$ times from $Q-1$ to the same $z$. The exact price is

$$\frac HR=
\frac{3^{i+17}}{2^{i+31+f}}
+\frac{C_0}{3\,2^{i+31+f}w}
+\frac{2}{3\,2^i w}.$$

For $f\ge i\ge3$ and $w\ge1$, each term is bounded, respectively, by

$$\frac{3^{17}}{2^{31}}\left(\frac34\right)^3,
\qquad\frac{C_0}{3\,2^{37}},
\qquad\frac{2}{3\,2^3}.$$

Their exact rational sum is checked to be less than $1/6$, giving $Q<R/6$
on the complete guard at every allowed reserve. This uniform bound is the
monotone inequality just displayed, not an extrapolation from sampled
reserves. Five fixtures test the native word, full guard, exact price, and
normalization; they include a longer-than-minimal tail and nonzero $t$.

## Complete finite exclusions

The retained negative original is

$$i=11,\quad w=241274545,\quad R=494130268160,
\quad m=2003487272959.$$

All its clocks $0$ through $28$ along `EOEEEO` followed by the first upper
block are retained as exact meeting states. The code exhausts canonical
incoming words with zero, one, or two nonempty even runs at those meetings.
There is no chosen cap on the run lengths: the unchanged original rank gives
the following necessary finite cutoffs.

For $O^s E^e O^t$, with $s,e\ge1$ and $t\ge0$, put
$h=\lfloor\log_2(R-1)\rfloor$. Any paying canonical source has $s\le h$.
At a terminal inverse odd cut

$$0\le t\le v_3(y+1),\qquad z=2^t(y+1)/3^t-1,$$

the equation $2^e z+1=(3/2)^sQ$ forces
$2^{e+h}z<3^hR$. This bounds $e$. Each retained $e$ forces
$s=v_3(2^e z+1)$ and $Q=2^s(2^e z+1)/3^s$ by canonicality.

For $O^s E^e O^t E^f O^r$, with $s,t,e,f\ge1$ and $r\ge0$, define

$$M_1=\left\lfloor\frac{3^h(R-1)}{2^h}\right\rfloor,
\quad M_2=\left\lfloor\frac{M_1-1}{2}\right\rfloor+1,
\quad j=\lfloor\log_2 M_2\rfloor,
\quad M_3=\left\lfloor\frac{3^jM_2}{2^j}\right\rfloor-1.$$

The first odd endpoint is at most $M_1-1$, the next odd start plus one is at
most $M_2$, and its odd endpoint is at most $M_3$. At terminal odd cut $z$,
this gives $2^f z\le M_3$. Then each intermediate inverse odd cut and the
same first-even-run bound exhaust all remaining possibilities. For the
retained original, $h=38$, $j=60$, the maximum first-even cutoff is $22$,
and the maximum second-even cutoff is $56$. Exact bounds are in the asset.

The full run replays all $930$ one-even-run and $4705$ two-even-run integral
candidates inside these necessary bounds, then checks that none has $Q<R$.
It also checks every canonical pure odd predecessor. Known positive examples
test both search procedures, including `OEEOEEEO` from $13$ to $2$ with
$Q=14<R=16$. The exclusions say nothing about three or more even runs or
later original clocks; the same original is explicitly paid at clock $36$.

## Order and changed-map controls

The literal paths $9\xrightarrow{OE}7$,
$9\xrightarrow{OEOOO}26$, and $7\xrightarrow{OOO}26$ exhibit the opposite
order pair with ranks $8,10$ and odd-run endpoints $27,15$. Thus an
unconditional switch between rank-decreasing and endpoint-decreasing source
rewrites can cycle. A second guarded instance is retained as well.

Two exact native edges also rule out a positive weight
$F(2^i w)=wH(i)$ decreasing on all such edges. The endpoint-decrease edge
from rank $704$ to $4010$ forces $H(6)/H(1)>2005/11$. The rank-decrease
merger from rank $254$ to $64$ forces $H(6)/H(1)<127$. These constraints
are incompatible. This is a limitation of that weight family, not a
statement about every possible potential or guarded reset rule.

Finally, the named $3x-1$ and $5x+1$ controls preserve the even branch and
change only the odd branch. The code checks exact altered endpoints or the
first failed physical parity guard, as appropriate. These controls do not
inherit the $3x+1$ mergers.

`assets/README.md` and `util/README.md` describe the files in those
folders.
