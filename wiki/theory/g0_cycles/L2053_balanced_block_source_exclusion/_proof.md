---
name: theory/g0_cycles/L2053_balanced_block_source_exclusion/_proof
desc: "Proof of L2053: Mechanical equal-length blocks with all-one normal prefixes cannot reconstruct a positive integer constant-height source, for any odd block count."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# theory/g0_cycles/L2053_balanced_block_source_exclusion/_proof

***

## Elementary mechanical rotation lemma

Let $N$ be odd, $D=2^a-N^k>0$, and $\gcd(a,k)=1$.
For $k=1$, the numerator is 1. For odd $k\ge3$ define the mechanical
phases $A_i(q)=\lfloor((i+1)a+q)/k\rfloor-\lfloor(ia+q)/k\rfloor$,
$0\le q<k$, and

$$P(q)=\sum_{j<k}N^{k-1-j}2^{A_0(q)+\cdots+A_{j-1}(q)}.$$

Every phase is a cyclic rotation of phase zero because multiplication by
$a$ permutes the residues modulo $k$. A common divisor of $D$ and one
rotation numerator divides the next: the affine rotation identity is
$2^{A_0}P(\operatorname{rot} A)=NP(A)+D$. All factors of $2N$ are
units modulo $D$. Thus that divisor divides every $P(q)$.

Compare phases 1 and 2. Their starting floors are zero and exactly one
interior partial sum changes, at the unique $1\le j<k$ with
$ja+1\equiv-1\pmod k$. The difference $P(2)-P(1)$ is a single term
$N^{k-1-j}2^E$, a unit modulo $D$. Therefore

$$\gcd(D,P(0))=1. \tag{1}$$

This lemma is algebraic and does not exclude arbitrary multiplier or forcing
cycles on its own.

## Source exclusion

Now $N=3^n$, $R=N-2^n$, $B=2^H$. All block numerators are $R$.
Composing the normalized sum rule from L2051 gives

$$S=\frac{(B+1)R P(0)}{2^a-N^k}.$$

For a positive integral source, $S$ is an integer and $a<2nk$.
When $\gcd(a,k)=1$, (1) forces

$$D\mid(B+1)R,\quad\text{hence}\quad D\le(B+1)R. \tag{2}$$

After the exclusions at $H\le20$ and $k=1,3,5$, take $H\ge21$, $k\ge7$.
From $a\ge k(n+H)$ and $a<2nk$, $H<n$, so $n\ge22$ and
$(B+1)R<6^n$. With $t=nk$, L328 and $e^u-1>u$ give

$$D=3^t(2^{a-t\log_2 3}-1)
 >\frac{3^t\log2}{360t^{133/10}}>6^n. \tag{3}$$

The last inequality holds for all $n\ge22,k\ge7$. At $(n,k)=(22,7)$,
it follows from the exact comparison

$$3^{1540}69^{10}>36000^{10}154^{133}6^{220}.$$

The logarithmic margin has derivatives
$k\log3-\log6-13.3/n$ and $n\log3-13.3/k$, both positive throughout
this domain using $\log3>1$ and $\log6<2$. These bounds and the base
comparison are checked exactly. Equations (2) and (3) contradict each other.

If $d=\gcd(a,k)>1$, the block word repeats $d$ times its primitive
mechanical word, with count $k/d$ and total $a/d$. Both $d$ and $k/d$ are
odd, so its full ordinary word repeats that primitive constant-height word
$d$ times and has the same rational fixed source. Apply L2050 or L2052
when $k/d=1,3,5$ and the preceding argument otherwise.

## Boundary and controls

The equal-prefix assumption is essential here. Arbitrary binary increments
need not satisfy (1): at $H=21,n=36$, totals
$57+(0,0,0,1,1,0,1)$ give $\gcd(D,P)=7$.
L2055 supplies a resultant replacement, not a uniform source exclusion.
For forcing $d$, condition (2) becomes $D\mid d(B+1)R$.
For multiplier five, $N=5^n$ and the relevant size bounds change. Negative
sources do not supply the positive-source size premise. The literal control
cycles are checked with L2050 and are not excluded.

**External premise.** The tail consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective bound]]
$|\log_2 3-p/q|>1/(360q^{143/10})$. L328's normalization is independently
reviewed; Rhin's published source proof is consumed as published and is not
verified in the corpus. This argument inherits that qualification.


**Verification record.** Author-recorded proof and exact author checks; no independent review.
