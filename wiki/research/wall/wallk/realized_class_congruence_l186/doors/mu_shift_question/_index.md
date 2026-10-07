---
name: research/wall/wallk/realized_class_congruence_l186/doors/mu_shift_question
desc: |
  The class-shift question: does the sign flip act on per-class
  minima as the pure exponent relabeling
  mu_c(r, E) = mu_{-c}(r, E + 3^(r-1))? The congruence makes the
  shift well-posed (2^(3^(r-1)) == -1 mod 3^r); table evidence 60/60
  in-range pairs, effective only at r <= 3 (at r = 4 the shift 27
  exits the E <= 20 cap). Resolved at r <= 6 by successor rows
  (L224; L245 the closure arc); the r >= 7 residual is open.
tags: []
sources: []
status: open
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:59:08Z
---

# research/wall/wallk/realized_class_congruence_l186/doors/mu_shift_question

[[research/wall/wallk/realized_class_congruence_l186/doors/_index|..]]

***

**Status: open** (the r >= 7 residual; r <= 6 is resolved by
successor rows -- see below).

**The question.** Does the sign flip act on per-class minima as a
pure relabeling of the exponent total:
mu_c(r, E) = mu_{-c}(r, E + 3^(r-1)) whenever the class (r, E, c) is
realized? (Only that direction can hold: (1, 1, -1) is realized by
1 -> 1 while (1, 0, +1) is not.) The claim's congruence makes the
question well-posed: because 2^(3^(r-1)) == -1 (mod 3^r), the
residue class permitted to sign c at exponent total E is exactly the
class permitted to sign -c at E + 3^(r-1), so the bookkeeping
constraint is shift-symmetric and cannot itself refute the
relabeling.

**The evidence and its fence.** The census table agrees on every
in-range pair: 60/60 pairs mu_c(r, E) = mu_{-c}(r, E + 3^(r-1))
under caps r <= 4, E <= 20. The fence is loud: the agreement is
effective only at r <= 3, because at r = 4 the shift is 27 and
E + 27 exits the cap -- there are zero in-range r = 4 pairs (the
evidence checks this emptiness explicitly). Extending the table is
not routine: bar-attaining witnesses grow doubly exponentially in r,
so value-fenced enumeration cannot reach the classes that matter.

**What resolving it would mean.** If the relabeling holds, the
per-class sign-variance explained by this claim is entirely a
relabeling -- class data carries no sign content at all beyond the
congruence. If it fails anywhere, the failure is a genuine
value-free sign datum living in class minima, exactly the kind of
object the wall program hunts. The resolution at r <= 6 belongs to
successor rows (L224, inside the closure arc around L245); what
remains open here is r >= 7.
