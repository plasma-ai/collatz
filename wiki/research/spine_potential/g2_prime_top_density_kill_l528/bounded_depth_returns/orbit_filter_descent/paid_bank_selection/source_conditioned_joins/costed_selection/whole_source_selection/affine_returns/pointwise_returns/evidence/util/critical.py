"""Exact finite prefix of the critical formal tape."""


def run():
    p2 = p3 = 1
    odd = c = run1 = run0 = max1 = max0 = 0
    word = []
    rows = []
    for t in range(10001):
        if not p2 * (t + 3) <= 3 * p3 < 3 * p2 * (t + 3):
            raise ArithmeticError("linear multiplier bounds")
        if t in (10, 100, 1000, 10000):
            rows.append(dict(t=t, odd=odd, multiplier_bound_checked=True,
                             carry_bitlength=c.bit_length(),
                             max_odd_run=max1, max_even_run=max0))
        bit = int(3 * p3 < 2 * p2 * (t + 4))
        if bit:
            c = 3 * c + p2
            p3 *= 3
            odd += 1
            run1 += 1
            run0 = 0
        else:
            run0 += 1
            run1 = 0
        max1, max0 = max(max1, run1), max(max0, run0)
        word.append(str(bit))
        p2 *= 2
    if max1 > 5 or max0 > 1:
        raise ArithmeticError("proved global run bounds")
    report = dict(first_bits="".join(word[:80]), rows=rows,
                  scope="formal tape only; exact inequalities checked, no ordinary realization asserted")
    return report
