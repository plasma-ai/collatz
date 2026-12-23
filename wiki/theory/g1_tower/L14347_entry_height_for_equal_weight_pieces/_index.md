---
name: theory/g1_tower/L14347_entry_height_for_equal_weight_pieces
desc: |
  Suppose a logarithmic-depth plateau uses at most floor(d/4)
  different complete pieces of 2d letters, each with d long
  gaps. The entry height excludes infinitely many such depths
  for one fixed seed. At selected depths a prefix of 64 percent
  suffices.
tags: []
sources: []
id: L14347
statement: |
  On positive integers take T(x)=x/2 at even x and (3x+1)/2
  at odd x. Set alpha=log_2 3. At integer depth d>=6 put
  M=2^(d-6), a=floor(alpha d)-2, lambda=alpha d-a-1/2.
  A plateau consists of M blocks of departure bits
  1^d 0^(a-d+b), with letters b in {0,1}. Fix 0<f<=1.
  In the first floor(fM/(2d)) consecutive disjoint pieces of
  2d letters starting at the first letter, require d ones per
  piece and at most floor(d/4) different pieces in total.
  There is no restriction on the remaining letters. Uniformly
  over all such plateaus and positive integer entry values y,
  log_2(y+2)/M >= f(8 alpha lambda/(2 lambda+1/2)-lambda)-o(1)
  as d tends to infinity. For f>3/(40 alpha/11-5/2) this gives
  log_2(y+2)>3(M-d) for all large d. If one positive integer
  follows successive plateaus from depth 6 onward, the piece
  condition at such a fixed f holds only finitely often. For
  f=0.64 it holds only finitely often along any sequence of
  depths d tending to infinity with {alpha d} approaching
  {alpha} from above, where braces denote fractional part.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:45:45Z
updated: 2026-12-23T01:03:31Z
---

# theory/g1_tower/L14347_entry_height_for_equal_weight_pieces

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14347_entry_height_for_equal_weight_pieces/_proof|_proof]]: Use the common piece multiplier to separate digit sums.
Equal records at every lag force a large power of three
to divide their nonzero difference. Compare the resulting
height with growth on the earlier plateaus.

***

**Few distinct pieces of equal weight force a large entering
integer even when the letters within each piece are unevenly
distributed.**

## Statement

Use $T(x)=x/2$ on even positive integers and $T(x)=(3x+1)/2$
on odd ones. Set $\alpha=\log_2 3$. At each integer depth $d\ge6$
put
$$
 M=M_d=2^{d-6},\qquad a=\lfloor\alpha d\rfloor-2,\qquad
 \lambda=\alpha d-a-\tfrac12=\tfrac32+\{\alpha d\}.
$$
Braces denote fractional part. Each letter $b\in\{0,1\}$
prescribes $d$ odd departures followed by $a-d+b$ even
departures. A plateau has $M$ letters. Its entry $y$ is a
positive integer realizing these parities from its first step.

Fix $0<f\le1$. Starting at the first letter, take
$n=\lfloor fM/(2d)\rfloor$ disjoint consecutive pieces of
$2d$ letters. Require exactly $d$ letters equal to one per
piece and at most $\lfloor d/4\rfloor$ distinct pieces among
the $n$. Their order is arbitrary. The remaining $M-2dn$
letters are free, and there is no condition on the next state.

Uniformly in the words and entries at fixed $f$, as $d\to\infty$,
$$
 \frac{\log_2(y+2)}M
 \ \ge\ f\left(\frac{8\alpha\lambda}{2\lambda+1/2}
                  -\lambda\right)-o(1).                        \tag{1}
$$
In particular, for
$$
          f>\frac{3}{40\alpha/11-5/2}
$$
the height $\log_2(y+2)$ exceeds $3(M-d)$ at every sufficiently
large depth. This includes $f=1$.

If one fixed positive integer follows successive plateaus at
depths $6,7,\ldots$, the piece condition for such a fixed $f$
can hold at only finitely many depths. For $f=0.64$ the same
conclusion holds along any sequence $d\to\infty$ on which
$\{\alpha d\}\to\{\alpha\}$ from above.

## What it says

The count of permitted patterns grows with the depth.
For example, $0^d1^d$ is an allowed piece even though its two
halves have opposite constant letters. Equal total weight fixes
the multiplier across a piece. The limited number of offsets
then forces divisibility of a nonzero sum of entry values.

## What it does not give

The estimate does not force the pieces to have equal weights
or limit how many distinct pieces can occur. The proof of the
64 percent conclusion uses the indicated approach from above.
Neither conclusion rules out a schedule that avoids the restrictions.

## What was on file and what is new

The [[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|first test for few distinct pieces]]
uses a row for each lag and each piece. With $2d$ letters per
piece, $\lfloor d/4\rfloor$ distinct pieces, zero weight spread
and $f=1$, its inequalities (1) and (2) give at most
$8\alpha/3-\lambda+o(1)$ as a lower bound per letter. Indeed
the allowed lag $r$ there has $dr/n\le8/3+o(1)$ since
$\log_2(n+1)=d+o(d)$. This falls below three.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|Report 9 on excluded words]]
and [[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619(a)]]
use variance or concentration to reduce the cost of recording
sums. Here that saving combines with digits as wide as the
growth across a whole piece.

[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513(b)]]
requires complementary aligned pairs of letters.
[[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_index|L13728(a1)]]
requires deviations of size $o(d)$ from a linear count on
short intervals. The piece $0^d1^d$ need not meet either test.

**The search behind "new".** On 2026-12-23 the comparison
covered the ledger, theory, research and library cards for
“few pieces”, “few distinct pieces”, “equal-weight pieces”,
“balanced pieces” and the logarithmic-depth family. There
was no outside literature search or priority assessment.

## Standing

Proved at tier 0, recorded by Plasma AI. A working argument
gave the estimate and the comparison at selected depths. Two
Astra readers independent of its writer and the card author
checked the entropy count, divisibility and phase limit. The
card author derived the [proof](_proof.md), including the
uniform error and the numerical inequalities. These readings
confer no verification tier.

**Dependency roles.** The proof derives the block identity
of [[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507, proof Lemma 2.1]]
directly from the map. The cited bounds serve as comparisons.
No result on another card is required.

## How to verify

Compare the entropy of the grouped sums with that of all the
digits. Check cancellation separately at every lag. The last
differing digit makes the resulting integer nonzero. For the
fixed seed, take the right limit of the first lag before
estimating the geometric tail.

## Roadmap

To address the whole
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|logarithmic-depth family]]
of [[theory/spine_potential/L527_g1_tower_kill/_index|L527]],
one would also need to handle words with many different pieces
or unequal counts within the pieces.
