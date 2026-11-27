---
name: theory/models_computation/L9551_distinct_residue_fast/_proof
desc: "An exponential original-source floor for distinct high-odd-density canonical paths implies a precisely matched FAST exclusion."
tags: []
sources: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T08:50:00Z
---

# theory/models_computation/L9551_distinct_residue_fast/_proof

Let $L=\log_2 3$ and suppose the stated source floor holds. Take
a divergent orbit. Its values are distinct; otherwise it would enter a
finite cycle. Given a sufficiently large integer $M$, choose a fixed
tail start $s$ after which all its values are at least $M$.
Set $u=x_s$, a single fixed positive integer.

For a segment of $m$ steps on this tail with $k$ odd inputs, the exact
even ratios are $1/2$ and the odd ratios are at most $(3+1/M)/2$.
Consequently

$$\log_2(x_{s+m}/u)\le k\log_2(3+1/M)-m.$$

Choose $M$ large enough that
$p\log_2(3+1/M)<1+1/C$. If $x_{s+m}\ge2^{(s+m)/C}$ along an
infinite sequence, then

$$\frac{k}{m}\ge
\frac{1+1/C+\bigl(s/C-\log_2u\bigr)/m}{\log_2(3+1/M)}>p$$

for all sufficiently large members of that sequence. At those lengths
$u<2^m$ and the whole prefix is distinct, so the assumed floor gives
$u\ge2^{\beta m}$. This contradicts the fixed value of $u$.

An eventual record cutoff $\tau_i\le C\log_2R_i$ would give
$R_i\ge2^{\tau_i/C}$ at infinitely many times, and is therefore
excluded. An unbounded positive integer orbit is divergent because
it cannot repeat, so every finite set is visited only finitely often.

## Matching and controls

The floor exponent $\beta$ need only be positive; the density threshold
$p$ must still match $C$. A theorem at one density close to one does
not supply all depth constants.

Dropping distinctness gives a false sign-independent proposal. The
native $3x-1$ cycle $5\mapsto7\mapsto10\mapsto5$ has odd density
$2/3$ and canonical source 5 at each length $3j$. It violates every
positive exponential floor with $p\le2/3$. The stated distinctness
condition removes this counterexample without assuming the control's
cycles absent. The conditional argument can be tested for other native
maps with their own multiplier and matching inequality; no corresponding
floor for $5x+1$ is proved here.

The positive integer used in the contradiction is the one fixed tail
start of the original orbit. A different CRT representative for each
length would not contradict anything.
