---
name: research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/evidence
desc: |
  Finite-window probe for the cycle-finiteness fence: the doubling lemma on
  Collatz's 1932 permutation and on a toy reversible two-counter machine's
  compiled permutation (its 5185-letter word in class transpositions with
  {2,3}-smooth moduli), the cycle-free filler, and two of Kohl's computed
  examples; exact integers, exit 0 = every window check passed, nothing
  proved.
tags: []
sources: []
created: 2026-10-06T00:00:00Z
updated: 2026-10-07T00:41:10Z
---

# research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/evidence

[[research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|..]]

[[research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/evidence/main.py|main.py]]: ...

***

`main.py` checks the finite shadows of the lead's provisional premises on
declared integer windows, in exact Python integers, through the shared
`tools.Checker` harness (no Python `assert`, no floating point, no randomness).
The helpers in `util/` build class transpositions and words in them (left
factor first), extract the affine pieces of a permutation and form the doubling
word, and define the toy complete reversible two-counter machine with its
written inverse. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/evidence/main.py
uv run --no-sync python wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/evidence/main.py --quick
```

The full run uses windows of half-width 3000, with the word agreement on
[-5184, 5184), one point of every residue class modulo 2m = 10368, and takes
a few seconds; `--quick` narrows every window to half-width 300 (word
agreement 150, the word's factor coverage not checked) and is a smoke test.
Exit 0 means every stated check on the selected
window passed. The checks, in order: the three pieces of α are canonical class
bijections and its doubling word is ν · τ_{1(6),0(4)} · τ_{3(6),2(8)} ·
τ_{5(6),6(8)}, which agrees with T(2n) = 2α(n), T(2n+1) = 2α^{-1}(n) + 1,
is injective, fixes N_0 and parity, and carries the orbit of 8 under α to the
orbit of 16, while a fault twin with two image classes swapped fails; the toy
machine's permutation and its written inverse invert each other, every
pour-block orbit closes with length 2(x+y)+2 (also for directly encoded
configurations with x + y ≤ 8), no stream-block orbit closes within the cap,
and the doubling word has 5185 class transpositions whose image classes tile
the even integers, whose moduli are all {2,3}-smooth with the image moduli
carrying the slope factors, which agrees with the formula side at one point
of every residue class modulo 10368 (ν(n) lying in the support of exactly one
factor, and every one of the 5184 factors moving some tested point), and
which, iterated as the word itself from doubled pour configurations, keeps
the pour cycle lengths; the
filler h = ν · τ_{1(2),2(6)} has the stated piecewise form, satisfies
h(n) + 1 = 3(n + 1) on even n, sends every odd value to an even one within
twelve steps, and closes no orbit in the window; τ_{0(2),1(6)} · τ_{1(4),2(6)}
closes every orbit in the window with at least twenty distinct lengths; and
the three-factor element recalled from Kohl's 2008 Example 6.7 (J. Symbolic
Comput. 43, 545–581; not held, transcription unverified) closes every orbit
in the window and shows every length ≡ 1 (mod 3) up to 31.

Nothing here is a proof. A window check reaches no statement about all
integers; the "no finite cycle in the window" checks are bounded searches and
cannot tell an infinite orbit from a long one; the toy machine's orbit
structure is known by construction and it is not a Kari-Ollinger instance.
The program proves nothing about the 3n+1 map.
