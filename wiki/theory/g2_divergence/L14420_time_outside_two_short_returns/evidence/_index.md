---
name: theory/g2_divergence/L14420_time_outside_two_short_returns/evidence
desc: |
  Check all suffix transitions and 16-bit words, first
  returns through eight steps, and positive examples for
  the sharp constants.
tags: []
sources: []
created: 2026-12-23T03:05:54Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14420_time_outside_two_short_returns/evidence

[[theory/g2_divergence/L14420_time_outside_two_short_returns/_index|..]]

[[theory/g2_divergence/L14420_time_outside_two_short_returns/evidence/main.py|main.py]]: ...

***

Run either command from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14420_time_outside_two_short_returns/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14420_time_outside_two_short_returns/evidence/main.py --quick
~~~

Both modes take a few seconds and perform the same exact integer
checks with the standard library and repository tools.

- For all 18 states and both bits, check the potential inequality
  and the terminal payment in [[theory/g2_divergence/L14420_time_outside_two_short_returns/_proof|Section 2 of the proof]].
- For $1\le x\le2^{16}$, verify that all departure words of
  length 16 occur, test the two count inequalities and both
  duration bounds, and check every pattern ending on bit 16
  against the actual charged state. The numbers of matches
  for $A,B,Q$ are $32,1,8192$.
- From $288n-7$ for $1\le n\le512$, check the first return
  through eight steps, its word and landing, and which regular
  returns have even landing parameter. This covers two lifts
  of all 38 returning classes modulo 256.
- Check the eight departures from $507$ and the middle period
  of five lifted copies of each word $1101101011010$,
  $1110110110$ and $0$.

The proof supplies the lifting to all starts, telescoping
over arbitrary durations, the bounds on intervening constants
and the limiting statements.
