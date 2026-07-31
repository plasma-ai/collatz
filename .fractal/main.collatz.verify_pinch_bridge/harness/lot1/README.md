# Lot 1 disjoint verification leg

Run from the repository root:

```sh
.fractal/main.collatz.verify_pinch_bridge/tmp/venv_lot1_58_1/bin/python \
  .fractal/main.collatz.verify_pinch_bridge/harness/lot1/verify_lot1.py \
  --debruijn-order 12 --parser-max-factor 24 --recovery-steps 12000
```

The audited run used Python 3.13.12 in that scratch venv. The keeper has no
third-party dependencies and remains runnable after scratch cleanup with any
Python 3.10+ interpreter:

```sh
python3 .fractal/main.collatz.verify_pinch_bridge/harness/lot1/verify_lot1.py \
  --debruijn-order 12 --parser-max-factor 24 --recovery-steps 12000
```

This leg is structurally disjoint from the frozen author evidence. The author
generates one source depth word forward and slices its encoded T-word. This
leg instead:

1. enumerates target-bit paths in the three-state automaton for the code
   `1 -> 10`, `2 -> 110`, proving the four-boundary-letter constant without
   enumerating source words; and
2. uses a binary de Bruijn word as an adversarial finite depth prefix, then
   appends the exact-integer `c=2` threshold rule; and
3. re-encloses `h0` and `c*` with the exact positive series
   `-log(1-z)=sum(z^k/k)` after power-of-two range reduction, rather than the
   author leg's atanh series.

The second construction exposes a quantifier defect. An eventually band-locked
word may have an arbitrary finite prefix. For every `m`, choose an order-`m`
de Bruijn prefix. It contains all depth factors of length `m`. Among them,
the `binomial(m,floor(m/2))` words with exactly `floor(m/2)` depth-two
letters encode to distinct T-factors of the common length
`2m+floor(m/2)`. All lie before the eventual band start. Thus ramp factors are
not `O_c(N)` uniformly over all words at fixed `c=2`.

Every finite prefix has an eventually band-locked continuation. With
`rho_j=(log_2(3)-1)D_j-j` and `tau_j=2log_2(j+2)`, the exact threshold rule
chooses depth two when `rho_j<tau_j` and depth one otherwise. Below the target,
the error rises by `log_2(9/8)-(tau_{j+1}-tau_j)`; above it, the error falls by
`log_2(4/3)+(tau_{j+1}-tau_j)`. The first increments are eventually positive
with divergent sum, the second are bounded away from zero, and both crossing
overshoots are eventually less than one. Hence the rule reaches and thereafter
stays in the strict unit band. The harness supplies a long exact-integer finite
certificate; this paragraph supplies the infinite argument.

The repair is local and preserves the route’s entropy conclusion: replace
`O_c(N)` for ramp factors by `O_{c,J}(N)` (or `O_w(N)`) and likewise carry
the band-start inventory in the displayed counting bound.

Firing inputs:

```sh
# Exact de Bruijn-count mutation: exits nonzero.
.fractal/main.collatz.verify_pinch_bridge/tmp/venv_lot1_58_1/bin/python \
  .fractal/main.collatz.verify_pinch_bridge/harness/lot1/verify_lot1.py \
  --debruijn-order 12 --expected-debruijn-count 4095

# Three-letter parser mutation: exits nonzero on an exact boundary-four path.
.fractal/main.collatz.verify_pinch_bridge/tmp/venv_lot1_58_1/bin/python \
  .fractal/main.collatz.verify_pinch_bridge/harness/lot1/verify_lot1.py \
  --claimed-boundary-max 3

# Certified-interval mutation: exits nonzero when the h0 upper endpoint is
# collapsed onto the registered lower endpoint.
.fractal/main.collatz.verify_pinch_bridge/tmp/venv_lot1_58_1/bin/python \
  .fractal/main.collatz.verify_pinch_bridge/harness/lot1/verify_lot1.py \
  --h0-upper-numerator 3208518

# Recovery mutation: exits nonzero because this exact adversarial prefix has
# no certified tail within 1000 appended anchors.
.fractal/main.collatz.verify_pinch_bridge/tmp/venv_lot1_58_1/bin/python \
  .fractal/main.collatz.verify_pinch_bridge/harness/lot1/verify_lot1.py \
  --recovery-steps 1000
```
