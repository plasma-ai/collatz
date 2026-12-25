---
name: theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms
desc: |
  Pairing binary digits in a base-nine logarithm gives uniform
  Fourier decay in the conductor. A positive weight improves
  the exponent. Class energies distinguish the effect of pruning.
tags: []
sources: []
id: L15045
statement: |
  For n>=2 let N=8^(n-1). Let L be the discrete logarithms base
  9 modulo 8^n of (1+sum_(i=1..n-1) e_i(8/9)^i)/9, e_i in {0,1}.
  Put F(t)=sum_(u in L) exp(2 pi i t u/N) / 2^(n-1).
  For t nonzero modulo N, |F(t)| <= 0.9846 (N/gcd(t,N))^(-1/148.93).
  Write t=8^s t' with 8 not dividing t', M=N/8^s. Then F(t)
  is the normalized transform at n-s,t', zero if t'=4 mod 8.
  For n-s>=3 the bounds in classes t'=+/-3,+/-2,+/-1 mod 8
  are respectively 0.9846 M^(-1/148.93), 0.8310 M^(-1/47.70)
  and 0.5232 M^(-1/21.78). For n>=3 let A=L or delete all
  words constant from index floor(n/2) on, and put u=0 or
  2^floor(n/2) respectively. The sum over t mod N with t=b
  mod 8 of the squared modulus of the unnormalized transform of A equals
  (N/8)(u+4(2^(n-2)-u)cos^2(5 pi b/8)).
  [map: binary digits of the 9/8 recurrence]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_proof|_proof]]: Linearize the upper digits by a binomial congruence.
Expose the lower ones in order and bound the paired factors
by a positive step function. Orthogonality gives the energy.

[[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/evidence/_index|evidence/]]: Positive integer weights and certified tangent bounds for the three shifts.

***

**The decay depends on the order of the character.**

## Statement

Take the odd starting residues of $8x_{i+1}=9x_i-e_i$ with
$e_i\in\{0,1\}$ for $0\le i<n$. Thus $e_0=1$. Use the discrete
logarithm, normalization and reduced frequency of the statement above.
The worst exponent is $1/148.93$. The two stronger estimates use
the length after reduction. The class energy after deletion uses
the original length and unnormalized sums.

## What it says

One low bit moves the next factor of the high digit product by a
known multiple of $1/8$. Averaging the two choices gives decay
without computation. A weighted version gives the stated constants.
Even after pruning, some frequency in class 3 has unnormalized
magnitude at least $\sqrt{|A|}$. Hence an estimate uniform on primitive
characters with a constant independent of length cannot have
exponent greater than $1/6$ relative to the size of the set.

## What it does not give

Pruning spoils the exact zero in class 4. Neither estimate controls
the signed sums against the logarithms of small integers.

## What was on file and what is new

[[research/kills_and_linear_floor/open_leads|The base-nine phase estimate, item 10]]
reports exponent $1/336$ from a fourteenth moment. L14056 treats
additive characters of the starts, and L14336 compares translates
before taking logarithms. Here the pairing works in the logarithmic
coordinate and the class formula accounts for singletons.

**The search behind "new".** The ledger, theory, research and library
were searched on 2026-12-24 for `1/336`, `log_9 S_n`, legal residues,
discrete logarithms and digit pairing. No literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The pairing and the proposed
weight construction come from working notes. An Astra reader independent
of the notes and of the card author checked the reduction and verified
the weights by maximizing sinusoids. The card author derived the
integer linearization and the class formula and checked the weights
by tangent bounds. No external result or review tier is assumed.

## How to verify

Read [[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_proof|the pairing and class proof]].
From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/evidence/main.py
```

## Roadmap

The remaining estimate in item 10 concerns cancellation between
prefixes and the actual small targets. A bound that uses only the
magnitudes here cannot distinguish translated digit controls.
