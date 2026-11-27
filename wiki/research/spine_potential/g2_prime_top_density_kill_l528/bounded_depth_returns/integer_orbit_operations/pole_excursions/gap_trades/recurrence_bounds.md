---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/recurrence_bounds
title: "Inverse banks, recurrence, and reference height"
desc: "A conditional finite-language consumer, finiteness of paid inverse words at a fixed target, and a necessary growing-height payment for late cycle references."
tags: []
sources: []
created: 2026-10-28T07:40:00Z
updated: 2026-10-31T21:28:12Z
---

# Inverse banks, recurrence, and reference height

***

This is the author proof of
[[theory/g2_divergence/pole_excursions/L8409_inverse_bank_recurrence/_index|L8409's conditional recurrence consumer and finite-reference limits]].
Use the notation of the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/_index|source-descent sketch]].
The bank is a hypothesis, not a construction at the minimum source.

## A forced recurrent word

A positive ordinary source cannot have an infinite odd run: $r$ odd steps
require $2^r\mid x+1$. An infinite tail avoiding $110$ therefore eventually
has no adjacent ones. Otherwise the next zero after an adjacent pair ends
an odd run with $110$. Such a tail has at most $(L+1)/2$ odd inputs in
$L$ steps and multiplier at most $\sqrt3(\sqrt3/2)^L\to0$.
This contradicts
[[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676's divergent-orbit conclusion $P_t\to\infty$]].
Hence every divergent positive orbit contains $110$ infinitely often.
This does not force arbitrarily long powers of it.

Its inverse $(8x-5)/9$ still needs $x\equiv4\pmod9$ and
$P_t<9/8$ to be paid. Recurrence alone supplies neither condition.
The density argument uses $3/4<1$; for $5x+1$, the word $10$ has gain
$5/4$. The positive $3x-1$ cycle $5,7,10$ also has recurrent $110$.

## A conditional finite-bank consumer

Let a finite bank consist of nonempty words $V$, each with an actual
target $t$, $P_t\ge1$, and a positive literal inverse $m$ at $z_t$ with
$P_V>P_t$. An occurrence of $V$ in the actual future after all target
cuts gives a delayed-template event. The two inputs to the same word
differ by a multiple of $2^{|V|}$, so their endpoints differ by a multiple
of $3^{O(V)}$. Removing leading zeroes retains the odd count and increases
the gain. Thus the corresponding shortest odd-start suffix satisfies
[[theory/g2_divergence/pole_excursions/L8406_delayed_template_criterion/_index|L8406's exact inequality $G_t(u)>P_t$]].
On divergence, $z_u\ne z_t$, so the valuation is finite.

Form the finite prefix automaton of infinite binary words avoiding the
bank. Suppose every reachable strongly connected component with an
internal zero edge admits a potential $h$ and integers $p,q>0$ such that
$3^q<2^p$ and, on each internal edge $i\to j$ labelled $b$,

$$
h_j\ge h_i+p b-q.
$$

An infinite path eventually remains in one component. In a component
with such a potential, summation bounds its odd count by $(q/p)L+O(1)$,
so its multiplier tends to zero. A component with no zero edge gives
an eventually all-ones path, impossible for a positive ordinary source.
Therefore a divergent actual orbit cannot avoid the bank forever.
This is a one-event consumer with no bound on the waiting time.

For source $31$ the paid bank $\{110\}$ passes with $p=1000$, $q=630$,
$h_{\emptyset}=0$, $h_1=370$; the separate $11$ state has only a one loop.
The exact inequality is $3^{630}<2^{1000}$.
The source in
[[theory/g2_divergence/pole_excursions/L8408_paid_merge_donor_separation/_index|L8408 defeats this coverage test at all inverse lengths on its stated fixed targets]].
Every paid bank entry at a minimum-completion divergent H2 source would
already contradict minimality, independently of its recurrence. Thus this
consumer does not acquire its own premise.

## Finite paid banks at fixed targets

For fixed $x>0$ and $\rho>0$, only finitely many literal positive inverse
words at $x$ have multiplier greater than $\rho$. For any such source $m$,

$$
m+1\le (x+1)/P_V<(x+1)/\rho.
$$

There are finitely many possible $m$. If $x$ is nonperiodic, each can
hit it at most once. If $x$ is periodic, its positive cycle has multiplier
$Q<1$, since its return equation is $x=Qx+C$ with $C>0$. Each added lap
decreases the inverse word's multiplier by $Q$, so only finitely many
returns of each $m$ remain above $\rho$.
This proves finiteness without deciding whether any particular candidate
will meet the target. No effective stopping time for a complete enumeration
is proved here. In particular it supplies no nonempty paid bank
at the minimum source.

## A fixed-cycle moving-target horizon

Let $p=A/B<0$, in lowest terms with $B>0$, be a phase of a negative
rational shortcut cycle. Its denominator is prime to three, since it
divides $3^h-2^\ell$. Set $H=B+|A|$ and $\beta=\log_3(3/2)<1$.
For a cycle factor $V$ ending at $p$ and beginning at $p_0$, with length
$L$ and odd count $a$, the inverse at $x>0$ is

$$
m=p_0+2^L(x-p)/3^a.
$$

The phase $p_0$ is 3-adically integral, and the inverse word has no
denominator except a power of three. Thus it is an ordinary integer
exactly when $a\le v_3(x-p)=v_3(Bx-A)$. Consequently

$$
3^a\le Bx-A\le H(x+1),\qquad
P_V\le(3/2)^a\le[H(x+1)]^\beta.
$$

At a divergent actual target $x=z_t$, where
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924's completion bound at $z_t$ gives $x+1\le\kappa(n)P_t$]],
this gives

$$
\frac{P_V}{P_t}
\le[H\kappa(n)]^\beta P_t^{\beta-1}\longrightarrow0.
$$

A fixed finite phase palette therefore supplies paid inverses only at
finitely many target cuts. A paid factor with a changing reference must have

$$
H>\frac{P_t^{1/\beta-1}}{\kappa(n)},\qquad
1/\beta-1=\frac{\log2}{\log(3/2)}.
$$

This is a necessary height payment. It does not exclude one early event,
changing references, or unbounded donor delay at a fixed early target.

## Controls and verification record

The phase-height bound has a $5x+1$ cousin with exponent $\log_5(5/2)<1$;
it is not itself the missing multiplier-three occurrence mechanism.
The finite-bank argument has a positive-shift cousin using $3x+1$ as
coordinate. For $3x-1$, a positive cycle phase can equal the target,
making $Bx-A=0$: at $x=5$, all inverse words $(110)^r$ are integral,
give $m=5$, and have unbounded gain $(9/8)^r$. Both finiteness claims
must retain their positive-sign and nonzero-budget hypotheses.

These statements have author standing, tier 0. The evidence checks the
finite automaton potential, ordinary paid bank entries, rational phase
guards, and both controls. The displayed arguments carry the all-length
and divergent quantifiers. They leave the actual acquisition step open.
