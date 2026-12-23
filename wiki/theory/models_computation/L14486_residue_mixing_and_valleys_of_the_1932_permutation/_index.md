---
name: theory/models_computation/L14486_residue_mixing_and_valleys_of_the_1932_permutation
desc: |
  For Collatz's 1932 permutation, a relative error bound for
  passage between residue classes is exact when their moduli
  share no prime above three. No nonzero power permutes a
  nontrivial partition into sets each containing a residue
  class. Finite cycles obey a primitive word condition and a
  sign rule at valleys. Finiteness of the orbit of eight stays open.
tags: []
sources: []
id: L14486
statement: |
  On Z put P(3j)=2j, P(3j+1)=4j+1, P(3j+2)=4j+3.
  For positive M=2^a 3^b u, N=2^A 3^B v with gcd(uv,6)=1 put
  m=gcd(u,v), H=1+ceil(log_3 m), rho=(1+2 cos(pi/7))/3.
  Let nu_A be the law modulo 2^A from zero after A independent
  uniform choices of 2x/3, (4x-1)/3, (4x+1)/3 with modular
  division. It has full support. Among positive x in any one
  class modulo M, for n>=b+A the relative natural density with
  P^n(x)=s modulo N equals nu_A(s mod 2^A)/(3^B v) times
  (1+error), with absolute error in this factor at most
  (m-1) rho^floor((n-b-A)/H). Equality to the main term for
  all s holds iff m=1. For M=3^b, N=2^A, b,A>=1 the zero
  classes fail equality at n=b+A-1. No nonzero power of P
  permutes a nontrivial partition of Z into sets each containing
  a whole residue class of positive modulus. On every least lap
  above one the binary word of upward and downward steps is
  primitive. Between successive valleys w,w' (starts of upward
  runs), let i,j be the upward and downward run lengths and
  lambda=(4/3)^i (2/3)^j. Then abs(w'/lambda-w)<=1-(3/4)^i.
  For distinct valleys sign(w'-w)=sign(lambda-1), so multiple
  valleys require both slope signs relative to one. If always
  i<=j the cycle is (2,3), and always i>=2j is impossible.
  [map: Collatz's 1932 permutation]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:45:12Z
updated: 2026-12-23T06:31:56Z
---

# theory/models_computation/L14486_residue_mixing_and_valleys_of_the_1932_permutation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14486_residue_mixing_and_valleys_of_the_1932_permutation/_proof|_proof]]: A ternary prefix and a binary suffix leave a walk on the common
modulus prime to six. Long stretches of small Fourier phases
force divisibility by powers of three. On a cycle, order within
each branch and a bound on the accumulated rounding errors
restrict the runs between valleys.

***

**Every sufficiently late iterate of Collatz's 1932 permutation
sends some members of any given residue class into any other.
The relative error depends on the shared prime factors above
three. On a finite cycle the up and down runs determine which
way consecutive distinct valleys move.**

## Statement

Use $P(3j)=2j$, $P(3j+1)=4j+1$, $P(3j+2)=4j+3$ on
$\mathbb Z$. For two positive moduli write
$$
 M=2^a3^b u,\quad N=2^A3^B v,\quad \gcd(uv,6)=1,
 \quad m=\gcd(u,v).
$$
Let $\nu_A$ be the output law modulo $2^A$ starting at zero
and making $A$ independent uniform choices among the maps
$2x/3,(4x-1)/3,(4x+1)/3$, dividing modulo $2^A$.
This law gives positive mass to every class. At $A=0$ there
is just one class.

Let $p_n(r,s)$ be the natural density of $P^n(x)\equiv s$
modulo $N$ relative to the positive $x\equiv r$ modulo $M$.
For $n\ge b+A$ put $H=1+\lceil\log_3 m\rceil$ and
$\rho=(1+2\cos(\pi/7))/3$. Then
$$
 \left|\frac{3^B v\,p_n(r,s)}{\nu_A(s\bmod 2^A)}-1\right|
 \le (m-1)\rho^{\lfloor(n-b-A)/H\rfloor}.
$$
For any fixed $r$ the left side vanishes for every $s$ exactly
when $m=1$. For $M=3^b,N=2^A$ with $b,A\ge1$, equality to the
limiting law fails at $n=b+A-1$ for $r=s=0$.

No nonzero power of $P$ permutes a partition of $\mathbb Z$
into at least two sets each containing a full residue class
of positive modulus. The number of sets may be infinite.

On a finite cycle above one, the up and down word of the least
lap is primitive, meaning it is no proper power. Call the start
of each maximal cyclic run of rises a valley. Between consecutive
valleys $w,w'$ write $i,j$ for the numbers of rises and falls
in order, and $\lambda=(4/3)^i(2/3)^j$. Then
$$
 |w'/\lambda-w|\le 1-(3/4)^i.
$$
For $w'\ne w$ the sign of $w'-w$ equals that of $\lambda-1$.
A cycle with multiple valleys needs slopes both above and below
one. If every $i\le j$ the only cycle is $(2,3)$. No cycle
above one has every $i\ge2j$.

## What it says

The limiting law is uniform at every odd modulus. Modulo four
the probabilities in order from zero are $(1,3,2,3)/9$.
The power obstruction applies even if each part has its own
modulus and only a subset of it is periodic. On cycles,
$w$ is the unique nearest even integer to $w'/\lambda$.
The sign qualification matters since the cycles through two
and four each have just one valley.

## What it does not give

The density varies the starting integer. It gives no frequency
law for any single orbit, including the
[[problems/collatz/collatz_1932_permutation/_index|open orbit of eight]].
The run restrictions leave cycles with slopes on both sides of
one possible. They concern a different map from the usual
$3x+1$ recurrence.

## What was on file and what is new

[[../library/keller_1999_finite_cycles_periodically_linear_permutations/_index|Keller's 1999 paper]]
gives the permutation and its inverse, and proves finiteness
of the number of cycles of each given length for a family
including a conjugate of $P$. The
[[research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|class transposition analysis]]
describes a dihedral orbit question.
[[theory/models_computation/L977_ct_cycle_finiteness_undecidable/_index|L977]]
treats uniform decision problems for words of transpositions.
Here the estimates are for this one permutation. They give
passage densities between arbitrary classes, a partition
obstruction for every power and restrictions within a least lap.

**The search behind "new".** The 2026-12-23 corpus comparison
covered the claim and standing ledgers, problem pages, related
research and the Keller and Kohl library cards. Search terms
included 1932, Keller, valley law, class transpositions and
residue partitions. No literature priority is claimed.

## Standing

Proved at tier 0. Working notes on the 1932 permutation give
the binary and ternary block argument, the obstruction for
partitions into individual residue classes and the valley
estimates. A separate mathematical reader reported checking
the block argument and the statements and proofs of the
structural results. The reader's model is unrecorded and
independence from the writers is unconfirmed. That reading
is separate from this card. The card author derived each
argument here, including the common modulus estimate, the
extension to arbitrary powers and the primitive word test.

An independent mathematical reader (Codex, GPT family)
checked the statement and proof on this card before inclusion.
That reading concerns the card, not the original working notes.

**Dependency roles.** The proof is elementary. The papers
and corpus results above are comparisons only.

## How to verify

In the [proof](_proof.md) check the free ternary lift after
conditioning on the input, then the uniform lifts modulo $v$.
The first large frequency in each block must be selected before
the random choice at that frequency. For the cycle argument,
check order across the two upward branches and the strict
rounding bound before taking signs.

## Roadmap

The remaining orbit question is whether the two-sided orbit
through eight is finite. A restriction on a single infinite
itinerary would be needed to use the density law there.
