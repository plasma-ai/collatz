# The statement field

This is the exact `statement:` field of the claim card.

For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
positive integers, call a maximal block of consecutive odd terms of a
T-orbit a maximal odd run, and put h(x) = log2(x + 1), the bit height.
(i) For every integer r >= 1 and every real lam > 1 there is a real
C(r, lam) >= 0 such that for every odd positive integer z the number
D_r(z) of odd terms in the first r maximal odd runs of the orbit
z, T(z), T^2(z), ... (the first of them beginning at z) satisfies
D_r(z) <= lam h(z) + C(r, lam). (ii) For a positive T-cycle let K be
the number of its odd elements and m the number of its odd elements
whose predecessor in the cycle is even (its maximal odd runs), both
over one least period. For every real c > 0 only finitely many
positive T-cycles satisfy m < c ln K, where ln is the natural
logarithm; equivalently, ln K / m tends to 0 along every sequence of
distinct positive T-cycles. The statement is ineffective: the proof
uses Evertse (1984), Theorem 2, whose constant it does not compute,
and gives no value of C(r, lam) and, for each c, no bound on K or m
for the finitely many cycles with m < c ln K. [map: T]

# The Statement section of the card

This is the card's Statement section, which states the conventions
and the consequences the card draws.

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A **maximal odd run** of a T-orbit is
a maximal block of consecutive odd terms. The **bit height** of a
positive integer x is `h(x) = log2(x + 1)`. For an odd positive integer
z, `D_r(z)` is the number of odd terms in the first r maximal odd runs
of the orbit `z, T(z), T^2(z), ...`, the first of them beginning at z.

In a positive cycle, a **circuit** is a maximal odd run with the even
elements that follow it. Over one least period, K is the number of odd
elements and m the number of circuits, that is, of odd elements whose
predecessor in the cycle is even. The natural logarithm is ln.

**Claim (i), a fixed number of runs.** For every integer `r >= 1` and
every real `lam > 1` there is a real `C(r, lam) >= 0` such that every
odd positive integer z satisfies

    D_r(z) <= lam h(z) + C(r, lam).

**Claim (ii), few circuits.** For every real `c > 0`, only finitely
many positive cycles satisfy

    m < c ln K.

Equivalently, `ln K / m` tends to 0 along every sequence of distinct
positive cycles: `ln K = o(m)`.

**Ineffective.** The constant `C(r, lam)` is the constant of
Evertse's Theorem 2, which that theorem asserts to exist and which its
proof does not compute. So the proof gives no value of `C(r, lam)`,
and for a given c it gives no bound on K or m for the finitely many
cycles with `m < c ln K`, and no way to list them.

**Reading.** The published ceiling of Simons and de Weger has the form
`K < k m (log2 3)^m`, exponential in m. Claim (ii) says that no fixed
exponential base is needed: for every `delta > 0`, all but finitely
many positive cycles have `K < e^(delta m)`. It gives no explicit
bound.
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 gives an explicit ceiling, ln K < 1070 m / ln(2 + m)]],
through a different and much longer published theorem.
