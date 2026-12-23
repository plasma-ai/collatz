---
name: theory/g2_divergence/L14443_synchronized_arrivals_on_periodic_tails
desc: |
  For a fixed eventually periodic start, count synchronous
  arrivals with a prescribed odd count deficit below any fixed
  cutoff scaled by whole laps. The counts stabilize or are
  eventually quasipolynomial with explicit degree and leading
  term. A cutoff relative to the least unit also detects escape.
tags: []
sources: []
id: L14443
statement: |
  Use T(2u)=u and T(2u+1)=3u+2 on positive integers. Fix x>=1.
  Write J_t for the number of odd departures before t. For each
  integer q>=1 let V_q consist of positive y with T^t y=T^t x
  and J_t(x)-J_t(y)=q at some common date t>=0. Units are prime
  to three. Suppose x is eventually periodic with least shortcut
  period P and K odd departures per period. For integers b>=0 let
  B_b be the union over n>=0 with b+nK>=1 of 2^(-nP) times the
  units in V_(b+nK). Its minimum w_b exists. Fix 0<=p<K and put
  q=p+nK. Eventually the least unit in V_q is 2^(nP) w_p.
  Put tau_l=w_(p+l)/3^l for l>=0. For any fixed real C>0 count
  y in V_q with y<C 2^(nP). The count and its unit restriction
  eventually stabilize if C<tau_1. Otherwise both are eventually
  quasipolynomial in n with degree r=max{l>=1 : tau_l<=C}.
  For h the number of elements of B_(p+r) at most 3^r C, one has
  1<=h<infinity and the full leading term on every residue class
  of the quasipolynomial is h(Pn)^r/(2*3^(r-1) r!). For units
  multiply it by 2/3. These counts eventually agree with testing
  only at t=3q+floor(log_2 x), also at t=2q+floor(log_2 x)
  on cycles other than 1,2. At x=1, C=(4/3)^r gives h=1 and
  degree r for each fixed r>=1 in the unrestricted count.
  For arbitrary x and fixed a in {2,3}, put s=aq+floor(log_2 x)
  and let D_q impose the two tests defining V_q at date s. Its
  least unit W_q exists. The number N_q of y in D_q with 5y<6W_q
  is eventually one if x reaches one. On any other cycle tail it
  eventually obeys the law above with C=6w_p/5 and r>=17 in each
  phase. On escape eventually N_q=#D_q=O_x(3^q) with more than
  2^(7q/20) units. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:07:23Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14443_synchronized_arrivals_on_periodic_tails

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14443_synchronized_arrivals_on_periodic_tails/_proof|_proof]]: Locate first meetings on a periodic tail and count inverse
words by their odd positions. Removing initial odd departures
gives the degree. On escape a uniform product bound places
every visitor inside the cutoff.

***

**A fixed scaled cutoff determines how many odd departures
can vary freely before a synchronized meeting.** Their number
gives the degree of the eventual counting polynomial on each
refined phase.

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers, continuing
at one. Write $J_t(y)$ for the number of odd departures at
dates $0,\ldots,t-1$ from $y$. A unit is prime to three and
may be even. Fix a positive integer $x$. For integers $q\ge1$
put
$$
 V_q=\{y\ge1\mid T^t y=T^t x,\ J_t(x)-J_t(y)=q
                    \text{ for some integer }t\ge0\}.
$$

**Periodic tails.** Let $x$ eventually enter a cycle of least
shortcut period $P$ with $K$ odd departures per lap. For each
integer $b\ge0$ define
$$
 B_b=\bigcup_{\substack{n\ge0\\ b+nK\ge1}}
       \{2^{-nP}y\mid y\in V_{b+nK},\ 3\nmid y\},\qquad
 w_b=\min B_b .
$$
The minima exist. Fix an integer $0\le p<K$ and put $q=p+nK$.
For large $n$ the least unit of $V_q$ is $2^{nP}w_p$. The
numbers $\tau_l=3^{-l}w_{p+l}$ increase strictly to infinity.
Keep the index $p+l$ unreduced.

Fix any real $C>0$. Count all $y\in V_q$ with $y<C2^{nP}$,
or just the units among them. Both counts stabilize if
$C<\tau_1$. Otherwise put
$$
 r=\max\{l\ge1\mid \tau_l\le C\},\qquad
 h=\#\{b\in B_{p+r}\mid b\le3^r C\}.
$$
Then $1\le h<\infty$. Both counts are eventually
quasipolynomial in $n$. On every residue class modulo some
fixed integer they eventually agree with polynomials of
degree $r$. The full count has leading term
$$
                     \frac{h(Pn)^r}{2\cdot3^{r-1}r!}.       \tag{1}
$$
Multiply (1) by $2/3$ for the unit count. Equality is included
in both tests defining $r,h$ even though the cutoff is strict.

The counts eventually agree with requiring the meeting and
odd count difference at the single date $3q+\lfloor\log_2 x\rfloor$.
For a cycle other than $1,2$ the date $2q+\lfloor\log_2 x\rfloor$
also works. Earlier meetings are allowed in both tests.

**A cutoff for every start.** Fix $a\in\{2,3\}$. At each deficit
$q\ge1$ use
$$
 s=aq+\lfloor\log_2 x\rfloor,\qquad
 D_q=\{y\ge1\mid T^s y=T^s x,\ J_s(x)-J_s(y)=q\}.
$$
Its least unit $W_q$ exists. Let $N_q$ count all $y\in D_q$
with $5y<6W_q$, including multiples of three.

- If $x$ reaches one then $N_q=1$ eventually.
- On any other cycle tail $W_{p+nK}=2^{nP}w_p$ eventually
  and the count obeys (1) with $C=6w_p/5$ and $r\ge17$
  on every phase.
- If $T^i x\to\infty$ then every member of $D_q$ is eventually
  below the cutoff, with exponentially many units.

More precisely, for all large $q$ on escape we have
$$
    2^{7q/20}<\#\{y\in D_q\mid 3\nmid y\}\le N_q
        =\# D_q\ll_x 3^q .                                   \tag{2}
$$

## What it says

At $C=\tau_r$ one has $h=1$ for every fixed $r\ge1$.
Consequently, for both choices of deadline in $W_{q+r}$,
$$
 \#\{y\in V_q\mid 3^r y<W_{q+r}\}
  =\frac{(Pq/K)^r}{2\cdot3^{r-1}r!}+O_{x,r}(q^{r-1})
$$
across all phases. For example, at $x=1$ we have $P=2$, $K=1$ and $w_b=4^b$.
The number of synchronized arrivals below $(4/3)^r4^q$
therefore has leading term $(2q)^r/(2\cdot3^{r-1}r!)$.
At date $2q$ alone only $4^q$ can qualify.

For the cutoff relative to $W_q$, either choice of $a$ gives
the same test for reaching one. The counts are bounded along
some unbounded subsequence of deficits exactly in that case.

## What it does not give

The cutoff and phase are fixed in the polynomial law. The
lower coefficients can depend on the refined residue class.
There is no estimate forcing a bounded subsequence at an
arbitrary fixed $x$. The escape bounds do not identify a
limiting exponential rate or produce a visitor smaller than $x$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
compares maxima at consecutive odd depths.
[[theory/g2_divergence/L14002_counts_at_one_fixed_start/_index|L14002]]
matches equal odd counts after an initial delay and gives the
logarithmic asymptotic for a growing relative cutoff. For an
eventually periodic odd unit $x$ and $k=nP$ past entry, matching
$2^k x$ at date $2k$ with equal odd counts is exactly the test
against $x$ with deficit $nK$ there. Here every fixed scaled
cutoff gives an exact eventual count on refined cycle phases.
[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_index|L14035]]
concerns smaller visitors with unrestricted arrival times in
progressions. [[theory/g2_divergence/L14073_common_arrival_clocks_and_minima/_index|L14073]]
bounds arrivals subject to a floor on the path.
[[theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_index|L14179]]
already supplies large families at prescribed odd counts and dates
for any target prime to three. The point of (2) is also to place
the entire synchronized list below its own cutoff.

**The search behind "new".** On 2026-12-23 the comparison covered
the claim ledger for synchronized arrivals, odd count deficits,
least units and quasipolynomial counts, and the related results
above. No outside literature search or priority assessment was made.

## Standing

Author-recorded at tier 0. The argument comes from working notes
on synchronized visitors and ordered odd positions. Separate Astra
readers independent of the original writers and the card author
checked the cutoff law, the deadlines and the escape estimates.
The card author derived the counting argument, including the
unit restriction, equality at the thresholds and the two
applications. These readings confer no higher tier.

**Dependency roles.** The proof is self-contained. It includes
the elementary reciprocal sum estimate used in
[[theory/g2_divergence/L14002_counts_at_one_fixed_start/_proof|the proof of L14002, section 1]].
The cited claims are comparisons.

## How to verify

In the [[theory/g2_divergence/L14443_synchronized_arrivals_on_periodic_tails/_proof|proof of the counts]],
first minimize without a deadline on the periodic tail. Check the
opposite final branches for first meetings, the ordering at equal
residues and the sign of the inverse correction at equality.
For escape check that a fixed site can occur at just one date
across all visitors, then recover the backwards choices after
padding by halvings.

## Roadmap

An $o(q^{17})$ bound along an unbounded subsequence for every
fixed start would exclude both kinds of miss.
