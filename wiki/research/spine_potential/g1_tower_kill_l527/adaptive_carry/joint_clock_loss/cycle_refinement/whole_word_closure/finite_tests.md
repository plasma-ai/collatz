---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/finite_tests
desc: Exact retained witnesses and fixed-data minima distinguish failed amplification tests from open asymptotic questions.
tags: []
sources: []
created: 2026-10-28T02:12:43Z
updated: 2026-10-28T02:12:43Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/finite_tests

***

All means below are certified by integer logarithm enclosures. An interval
$(a,b)$ means the mean lies strictly between those rational decimals.
All retained cycles are generalized cycles, not asserted actual orbits.
The [evidence entry point](evidence/_index.md) reconstructs every integer
bank from the exponent and toll data. A search score does not certify a
bound; the replay does.

## Whole-word and free-anchor tests

The long native inputs have $(h,t)=(4,34)$ and $(100,61)$, with means in
$(15.692240038,15.692240039)$ and $(14.372778719,14.372778720)$.
Varying both boundary exponent pairs and optimizing the full integer shift
improves the three small control examples to means
$4.761937283\ldots$, $2.798638958\ldots$ and $3.386964626\ldots$
for positive three, negative three and natural five. It does not improve
the two long inputs in the tested menus. The five witnesses and 61
targeted native search witnesses are retained in the attack-cycle asset.

Let $W$ be the interior of the long input, with its entry and exit removed,
and $V$ the interior of an input of approximately half its period. After
installing two paid boundaries, finite exponent menus give:

| $h$ | interior | resulting $t$ | certified mean interval |
|---|---|---:|---|
| 4 | $WW$ | 66 | $(-206.487193268,-206.487193267)$ |
| 4 | $WV$ | 49 | $(-220.441619599,-220.441619598)$ |
| 4 | $VW$ | 49 | $(-220.516849871,-220.516849870)$ |
| 100 | $WW$ | 120 | $(-269.041612241,-269.041612240)$ |
| 100 | $WV$ | 89 | $(-270.532204782,-270.532204781)$ |
| 100 | $VW$ | 89 | $(-270.525380426,-270.525380425)$ |

The saved 27 splice outputs include $W,WW,WWW,WV,VW,WVW$ and repetitions
of all three small control interiors. Each selected exponent tuple is
rechecked by the complete bank optimizer. The saved tuples do not assert
optimality over arbitrary boundary exponents; search ranking used floating
approximations before exact replay.

Removing the source-one anchor gives 29 further word/closure outputs.
Replacing one old boundary recovers the input means. Replacing both by
one unrestricted-anchor closure gives $t=33$ and mean
$14.427052523\ldots$ at $h=4$, and $t=60$ and mean
$14.146192060\ldots$ at $h=100$. The tested $WW$ outputs have means
$-207.440690268\ldots$ at $t=65$ and $-268.470372074\ldots$ at $t=119$.
The source-one restriction alone therefore does not explain these failed
amplifiers. All-bank optimality at the selected exponents follows from
[[theory/g1_tower/L8487_unrestricted_closure_toll_minima/_index|one-toll minimization]].
It does not cover arbitrary exponent changes.

## Two free tolls

The modular product optimizer is checked against 295 completely enumerated
small problems and 1000 rectangle counts. It then completes all 24 saved
nonhomogeneous two-toll problems. At $t=2$, the three controls improve from
$2.328058856\ldots$, $3.277755123\ldots$, $3.471175733\ldots$ to
$4.317815543\ldots$, $5.988995170\ldots$, $5.253288049\ldots$ respectively.
These comparisons concern the same fixed exponents, allowing a second
toll to vary.

For the native repeated interior at $t=17$, the optimal means are
$0.459251805\ldots$ for the adjacent pair and $0.398238942\ldots$ for a
separated pair. Natural five gives $0.550256567\ldots$ and
$0.679509493\ldots$. The improvements at fixed data supply no scaling law.

For constant exponents, 21 clustered-correction witnesses include twelve
one-toll and nine two-toll minima. At $t=200$, the two-toll means are
$-0.076595541\ldots$, $-0.790515157\ldots$, $-0.056473068\ldots$ for
$(q,s,D,K)=(3,1,5,8),(3,-1,3,4),(5,1,3,7)$.
They obey the exact product inequality of
[[theory/g1_tower/L8488_clustered_correction_product_bound/_index|the clustered obstruction]].

Sixty additional exact two-toll minima use separated positions, six
exponent/control choices and periods $4,6,8,12,24$. None contradicts
$\prod C_i>\max(q^D,2^K)^{t-2}$. This is a finite observation:
the consecutive-block proof does not establish the count-only extension.
Together the nonhomogeneous, clustered and separated tests give 93
completed two-toll optimizations. Every saved problem is recomputed without
a bank bound; an exhausted search cap is an error, not a minimum.

## Bounded radix branches

The branched construction uses width 16, $L=8,32$, terminal exponents
$256,1024,4096$ and native floors $1,4,10,100$. Negative three and natural
five use $L=32$, floors $1,4$ and terminal exponents $256,1024$.
The finite beam is a selection procedure, not a proof of minimal period.
Paid early-stopping outputs and fully bounded outputs are stored separately.

For $L=32$, the native fully bounded witnesses give:

| $h$ | terminal $K$ | original radix period | branched period | certified new mean interval |
|---|---:|---:|---:|---|
| 1 | 256 | 171 | 63 | $(2.806781655,2.806781656)$ |
| 1 | 1024 | 743 | 227 | $(2.776646875,2.776646876)$ |
| 1 | 4096 | 2873 | 914 | $(2.884952861,2.884952862)$ |
| 4 | 256 | 87 | 42 | $(3.061067459,3.061067460)$ |
| 4 | 1024 | 328 | 166 | $(2.952867551,2.952867552)$ |
| 4 | 4096 | 1287 | 670 | $(3.025357313,3.025357314)$ |
| 10 | 4096 | 616 | 422 | $(2.762135513,2.762135514)$ |
| 100 | 4096 | 68 | 64 | $(1.019264938,1.019264939)$ |

At terminal $K=1024$ the bounded control means are
$2.874175083\ldots$ and $2.860456634\ldots$ for negative three at
$h=1,4$, and $2.711489009\ldots$ and $2.262255674\ldots$ for natural five.
The missing assertion is unbounded terminal $K/t$ at fixed $h,L$.
No finite ratio or plateau proves its limiting behavior.

## Constant-exponent minima and strict runs

Twenty-nine complete product minima refute a universal stationary-minimum
rule. For $q=3,D=1,K=4$, banks $(1,5)$ and tolls $(77,1)$ have product
$77<13^2$. Even $q^D/2^K>1/2$ does not repair the rule: with
$D=6,K=10$, banks $(5,7)$ and tolls $(3523,17)$ give
$59891<295^2$. All equations and units are checked exactly.

A longest cheap-run function without a strict-decrease requirement can
be infinite: the bank-one fixed edge at $(D,K)=(1,2)$ repeats forever.
For the repaired question, iterate
$$
T(n)=\left\lceil 3^Dn/2^K\right\rceil,
$$
retaining only $T(n)<n$ and $T(n)$ prime to $6$, with the toll
$C=2^KT(n)-3^Dn$. This is the least-residue successor, not an
optimization over arbitrary successor banks.
The profitable version additionally requires $\log_2C<.99K$.
The complete censuses through starting bank $10^7$ give:

| $(D,K)$ | longest legal strict run | longest profitable strict run |
|---|---:|---:|
| $(5,8)$ | 13 | 13 |
| $(17,27)$ | 13 | 11 |
| $(29,46)$ | 13 | 11 |
| $(41,65)$ | 19 | 15 |

These are finite maximum lengths, not upper bounds for arbitrary starting
banks. A proposed positive constant times
$X^{1-.01K/(K-D\log_23)}$ cannot bound a nonzero nondecreasing maximum:
its exponent is negative for all four pairs. Retaining only strict runs
repairs the infinite fixed-bank example, but supplies no global run law.

The completeness of the constant-exponent product searches has a finite
integer justification. Put $a=q^D$, $b=2^K$ and $g=b-a>0$.
The bank-one cycle supplies product $g^t$. Any better tuple can be rotated
so its first toll is its smallest, less than $g$. Enumerate the other
tolls above that minimum while their product can still be below $g^t$.
For $t\ge2$, $b^t-a^t>g^t$, so every improving toll is smaller than the
closure modulus. The last toll is therefore its unique nonzero residue
modulo that modulus; stepping to the next representative cannot improve.
This justifies the exhaustive higher-period recursion.

For two edges, sort $a,b$ and write the smaller bank as $m$ and the bank
difference as $2u$. The smaller toll is $r=|b-a|m-\min(a,b)2u>0$,
and the product is $r(r+2(a+b)u)$. A product below $g^2$ needs $r<g$,
so the residue of $-2\min(a,b)u$ modulo $g$ fixes $r$ and $m$.
The product bound also gives a finite bound on $u$. Exact floor sums
discard intervals that contain no residue below the improving threshold.
The natural-unit check and the original signed edge equations are then
verified. The case of equal banks is minimized at bank one.
